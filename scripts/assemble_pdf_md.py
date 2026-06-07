#!/usr/bin/env python3
"""Assemble the final papers/markdown/<slug>.md = YAML frontmatter + title block +
the normalized MinerU body (from parse_mineru.py --emit draft).

This is the deterministic P5 "assemble" step. Metadata (title/authors/year/venue/doi)
is supplied on the command line -- the operator reads it once from the paper's first
page (papers/text/<slug>.txt) since there is no vision pass. Everything structural
(frontmatter keys, title block, Sources links) follows MARKDOWN_SPEC.md exactly, so the
result passes check_pdf_md.py. Run clean_pdf_md.py + check_pdf_md.py afterwards.

Stdlib only.

Usage:
    assemble_pdf_md.py --draft draft.normalized.md --out papers/markdown/<slug>.md \
        --slug <slug> --source-pdf "papers/<original filename>.pdf" \
        --title "<full title>" --authors "A; B; C" --year 2026 \
        --venue "<journal>" --doi "<doi or empty>"
"""
import argparse
import re
from pathlib import Path


def _strip_leading_dup_title(body, title):
    """MinerU's body usually repeats the paper title as a leading `# Title`. The title
    block already carries it, so drop that one duplicate H1 to avoid printing it twice."""
    lines = body.split("\n")
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines):
        m = re.match(r"#\s+(.*)", lines[i])
        if m and m.group(1).strip().lower() == title.strip().lower():
            del lines[i]
    return "\n".join(lines)


def _yaml_str(s):
    """Double-quote a YAML scalar, escaping embedded quotes/backslashes."""
    return '"%s"' % s.replace("\\", "\\\\").replace('"', '\\"')


def build(meta, body):
    authors = [a.strip() for a in meta["authors"].replace("||", ";").split(";") if a.strip()]
    pdf_name = Path(meta["source_pdf"]).name           # original filename (with spaces)
    txt_rel = "papers/text/%s.txt" % meta["slug"]
    body = _strip_leading_dup_title(body, meta["title"])

    fm = [
        "---",
        "title: %s" % _yaml_str(meta["title"]),
        "authors: [%s]" % ", ".join(_yaml_str(a) for a in authors),
        "year: %s" % (meta["year"] or ""),
        "venue: %s" % _yaml_str(meta["venue"]),
        "doi: %s" % _yaml_str(meta["doi"]),
        "source_pdf: %s" % _yaml_str(meta["source_pdf"]),
        "source_txt: %s" % _yaml_str(txt_rel),
        'extracted_with: "mineru"',
        "tags: []",
        "---",
        "",
        "# %s" % meta["title"],
        "",
        "**%s** · **%s** · **%s**" % (", ".join(authors), meta["venue"], meta["year"]),
        "**DOI:** %s" % meta["doi"],
        "**Sources:** [PDF](../%s) · [TXT](../text/%s.txt)" % (pdf_name, meta["slug"]),
        "",
        "---",
        "",
    ]
    return "\n".join(fm) + body.lstrip("\n")


def main():
    ap = argparse.ArgumentParser(description="Assemble final <slug>.md from a draft body.")
    ap.add_argument("--draft", required=True, help="Normalized body (parse_mineru --emit draft).")
    ap.add_argument("--out", required=True)
    ap.add_argument("--slug", required=True)
    ap.add_argument("--source-pdf", required=True, help='e.g. "papers/<original filename>.pdf"')
    ap.add_argument("--title", required=True)
    ap.add_argument("--authors", required=True, help="';'-separated author list.")
    ap.add_argument("--year", required=True)
    ap.add_argument("--venue", default="")
    ap.add_argument("--doi", default="")
    a = ap.parse_args()

    body = Path(a.draft).read_text(encoding="utf-8")
    out = build({
        "slug": a.slug, "source_pdf": a.source_pdf, "title": a.title,
        "authors": a.authors, "year": a.year, "venue": a.venue, "doi": a.doi,
    }, body)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(out, encoding="utf-8")
    print("[assemble] wrote %s  (%d display eqs)" % (a.out, out.count("$$") // 2))


if __name__ == "__main__":
    main()
