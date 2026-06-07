#!/usr/bin/env python3
"""Turn MinerU output into (a) the equation/table page set and (b) a normalized
Markdown draft that obeys MARKDOWN_SPEC.md.

This is the deterministic heart of the pipeline -- it runs with NO LLM tokens and
produces the final draft body (there is no vision pass). It emits:
  * a page-stats summary (which pages bear display equations / tables) for sanity
    checking the layout, and
  * a spec-shaped draft body: $$...\tag{N}$$ equations (MinerU's printed numbers kept),
    *Figure N:* caption lines, and pipe tables, free of the tokens check_pdf_md.py forbids.

Two modes (one JSON read, two possible emits):

    parse_mineru.py --content-list <content_list.json> --emit eq-pages
        -> prints {"eq_pages":[...], "table_pages":[...], "n_pages":N, ...}

    parse_mineru.py --content-list <content_list.json> --mineru-md <stem.md>
                    --emit draft --out draft.normalized.md
        -> writes a spec-shaped draft body (no frontmatter/title block; the
           assemble step adds those).

Defensive by design: the content_list schema has drifted across MinerU versions,
so block TYPE and PAGE keys are resolved from candidate lists (confirm the real
names once with `run_mineru.py --probe`). If the JSON can't be understood it exits
non-zero with PARSE_FAILED so the caller can fall back to pure vision rather than
trusting a wrong page set.

Stdlib only. Imports the cleaning helpers from the sibling clean_pdf_md.py.
"""
import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from clean_pdf_md import clean_display_blocks, normalize_delimiters, tidy  # noqa: E402

TYPE_KEYS = ("type", "block_type", "category")
PAGE_KEYS = ("page_idx", "page_id", "page", "page_no", "page_index")
TEXT_KEYS = ("text", "content", "md", "latex", "table_body", "html")

EQ_HINTS = ("equation", "formula")          # substring match on the type value
TABLE_HINTS = ("table",)


def _get(block, keys):
    for k in keys:
        if k in block and block[k] not in (None, ""):
            return block[k]
    return None


def _block_type(block):
    val = _get(block, TYPE_KEYS)
    return str(val).lower() if val is not None else ""


def _page(block):
    val = _get(block, PAGE_KEYS)
    try:
        return int(val)
    except (TypeError, ValueError):
        return None


def _blocks(obj):
    if isinstance(obj, list):
        return [b for b in obj if isinstance(b, dict)]
    if isinstance(obj, dict):
        out = []
        for pg in obj.get("pdf_info") or obj.get("pages") or []:
            if not isinstance(pg, dict):
                continue
            for key in ("para_blocks", "preproc_blocks", "blocks", "layout_dets"):
                out += [b for b in (pg.get(key) or []) if isinstance(b, dict)]
        return out
    return []


def page_sets(content_list):
    """Return (eq_pages, table_pages, n_pages) as sorted 1-based page lists."""
    blocks = _blocks(content_list)
    if not blocks:
        raise SystemExit("PARSE_FAILED: no blocks in content_list")

    eq, tbl, maxp = set(), set(), -1
    saw_type, saw_page = False, False
    for b in blocks:
        t = _block_type(b)
        p = _page(b)
        if t:
            saw_type = True
        if p is not None:
            saw_page = True
            maxp = max(maxp, p)
        if p is None:
            continue
        page1 = p + 1  # MinerU page_idx is 0-based; render_pages.py is 1-based
        if any(h in t for h in EQ_HINTS):
            eq.add(page1)
        elif any(h in t for h in TABLE_HINTS):
            tbl.add(page1)
        else:
            # text block with inline math is also worth a look-over
            txt = _get(b, TEXT_KEYS)
            if isinstance(txt, str) and re.search(r"(?<!\\)\$", txt):
                eq.add(page1)

    if not saw_type or not saw_page:
        raise SystemExit(
            "PARSE_FAILED: type/page keys not found "
            "(run run_mineru.py --probe and update TYPE_KEYS/PAGE_KEYS)")
    return sorted(eq), sorted(tbl), (maxp + 1 if maxp >= 0 else 0)


# --------------------------------------------------------------------------- #
# HTML table -> GitHub pipe table (best-effort lossy: complex spans are flattened) #
# --------------------------------------------------------------------------- #
class _Table(HTMLParser):
    """Parse one <table> into rows of cells. Best-effort LOSSY: colspan is expanded
    into padding cells and rowspan/nesting are tolerated (content kept, structure not),
    so a complex table still yields a usable pipe table instead of being dropped.
    `flattened` records whether any span/nesting was collapsed (for a review marker)."""

    def __init__(self):
        super().__init__()
        self.depth = 0
        self.flattened = False          # any colspan/rowspan/nested -> lossy
        self.rows = []
        self._row = None
        self._cell = None
        self._colspan = 1

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "table":
            self.depth += 1
            if self.depth > 1:
                self.flattened = True   # nested table: keep its text in the current cell
            return
        if self.depth > 1:
            return                      # inside a nested table: ignore structure, keep text
        if tag == "tr":
            self._row = []
        elif tag in ("td", "th"):
            try:
                self._colspan = max(1, int(a.get("colspan", 1) or 1))
                rowspan = int(a.get("rowspan", 1) or 1)
            except ValueError:
                self._colspan, rowspan = 1, 1
            if self._colspan > 1 or rowspan > 1:
                self.flattened = True
            self._cell = []
        elif tag == "br" and self._cell is not None:
            self._cell.append(" ")

    def handle_endtag(self, tag):
        if tag == "table":
            self.depth -= 1
            return
        if self.depth > 1:
            return
        if tag == "tr" and self._row is not None:
            self.rows.append(self._row)
            self._row = None
        elif tag in ("td", "th") and self._cell is not None:
            cell = html.unescape("".join(self._cell)).strip()
            cell = cell.replace("\n", " ").replace("|", r"\|")
            cell = re.sub(r"\s+", " ", cell)
            if self._row is not None:
                self._row.append(cell)
                for _ in range(self._colspan - 1):
                    self._row.append("")     # expand colspan so columns line up
            self._cell = None
            self._colspan = 1

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)


def _html_table_to_pipe(html_src, n):
    """Return (pipe_markdown, flattened) or (None, False) if no rows parsed."""
    p = _Table()
    try:
        p.feed(html_src)
    except Exception:
        return None, False
    rows = [r for r in p.rows if r]
    if len(rows) < 1:
        return None, False
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    header = rows[0]
    sep = ["---"] * width
    body = rows[1:]
    lines = ["| " + " | ".join(header) + " |",
             "| " + " | ".join(sep) + " |"]
    for r in body:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines) + "\n\n**Table %d:** \n" % n, p.flattened


def convert_html_tables(text):
    """Replace every <table>...</table> with a GitHub pipe table (best-effort lossy).
    Tables whose spans/nesting were collapsed get a `<!-- table:flattened -->` marker;
    a table that yields no rows gets `<!-- table:unparsed -->`."""
    counter = {"n": 0}

    def repl(m):
        counter["n"] += 1
        pipe, flattened = _html_table_to_pipe(m.group(0), counter["n"])
        if pipe is None:
            return "<!-- table:unparsed -->\n"
        if flattened:
            return "<!-- table:flattened (col/row spans collapsed - check vs PDF) -->\n" + pipe
        return pipe

    return re.sub(r"<table\b.*?</table>", repl, text,
                  flags=re.DOTALL | re.IGNORECASE)


# --------------------------------------------------------------------------- #
# Draft normalization                                                          #
# --------------------------------------------------------------------------- #
def format_figure_captions(t):
    """Rewrite MinerU's figure-caption paragraphs ('Fig. N. <caption>') into the spec's
    italic form '*Figure N: <caption>*'. Only a number IMMEDIATELY followed by a period
    is a caption; 'Fig. 10a shows ...' / 'Fig. 13a illustrates ...' prose references
    (number followed by a letter) are left as body text."""
    return re.sub(r"(?m)^(?:Fig\.?|Figure)\s*(\d+)\.\s+(.+)$",
                  lambda m: "*Figure %s: %s*" % (m.group(1), m.group(2).strip()), t)


def normalize_draft(md_text):
    t = md_text
    # equation environments -> bare $$ (the gate forbids \begin{equation})
    t = re.sub(r"\\begin\{equation\*?\}", "$$", t)
    t = re.sub(r"\\end\{equation\*?\}", "$$", t)
    t = normalize_delimiters(t)
    # KEEP MinerU's \tag{N}. Probing the corpus showed the pipeline backend captures the
    # paper's PRINTED equation numbers correctly (e.g. \tag{1}..\tag{25} on the test paper),
    # and there is no vision pass to re-derive them. clean_display_blocks preserves them.
    # strip leaked source tokens the gate forbids
    t = re.sub(r"\\label\{[^}]*\}", "", t)
    t = re.sub(r"\\eqref\{[^}]*\}", "(eq.)", t)
    t = re.sub(r"\\cite[tp]?\{[^}]*\}", "", t)
    t = re.sub(r"(?m)^.*\\includegraphics.*$", "", t)
    # drop markdown image embeds (spec keeps figures as caption lines only)
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    # figure-caption paragraphs -> spec's *Figure N: ...* lines
    t = format_figure_captions(t)
    # HTML tables -> pipe (best-effort lossy)
    t = convert_html_tables(t)
    # canonical $$ blocks + whitespace tidy
    t = clean_display_blocks(t)
    t = tidy(t)
    return t


def main():
    ap = argparse.ArgumentParser(description="MinerU output -> eq-pages / draft.")
    ap.add_argument("--content-list", required=True)
    ap.add_argument("--mineru-md", help="MinerU <stem>.md (required for --emit draft).")
    ap.add_argument("--emit", choices=("eq-pages", "draft"), required=True)
    ap.add_argument("--out", help="Output path for the normalized draft.")
    args = ap.parse_args()

    try:
        content_list = json.loads(Path(args.content_list).read_text(encoding="utf-8"))
    except Exception as e:
        raise SystemExit("PARSE_FAILED: cannot read content_list: %s" % e)

    if args.emit == "eq-pages":
        eq, tbl, n = page_sets(content_list)
        union = sorted(set(eq) | set(tbl))
        coverage = (len(union) / n) if n else 0.0
        result = {"eq_pages": eq, "table_pages": tbl, "eq_table_pages": union,
                  "n_pages": n, "coverage": round(coverage, 3)}
        print(json.dumps(result))
        if coverage > 0.70:
            print("[parse] note: %.0f%% of pages carry equations/tables -- expected for a "
                  "math-heavy paper; only worth a look if it suggests MinerU mis-tagged the "
                  "layout (cost is unaffected -- there is no vision pass)."
                  % (coverage * 100), file=sys.stderr)
        return 0

    # emit == draft
    if not args.mineru_md or not args.out:
        ap.error("--emit draft needs --mineru-md and --out")
    md = Path(args.mineru_md).read_text(encoding="utf-8")
    draft = normalize_draft(md)
    Path(args.out).write_text(draft, encoding="utf-8")
    n_flat = draft.count("<!-- table:flattened")
    n_unparsed = draft.count("<!-- table:unparsed -->")
    n_fig = len(re.findall(r"(?m)^\*Figure \d", draft))
    print("[parse] wrote %s  (%d display eqs, %d figure captions, %d tables flattened, %d unparsed)"
          % (args.out, draft.count("$$") // 2, n_fig, n_flat, n_unparsed), file=sys.stderr)
    n_glyph = len(re.findall(r"\?{2,}", draft))
    if n_glyph:
        print("[parse] WARNING %d '??'/'????' OCR-failure run(s) -- MinerU could not read some "
              "glyphs; review and fix manually (no vision pass to repair them)." % n_glyph,
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
