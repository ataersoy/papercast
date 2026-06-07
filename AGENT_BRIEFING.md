# Agent briefing — Deterministic MinerU PDF→Markdown pipeline

**Read this first.** This runbook targets an *operator* — a human or an LLM agent —
running the pipeline on an HPC cluster (CUDA GPU, SLURM). The job: convert
academic-physics PDFs into faithful, verbatim Markdown for a literature corpus. This
document brings you to the knowledge level of the person who designed the pipeline,
then tells you exactly how to run and extend it. For a quickstart aimed at first-time
users, see `README.md`; for the output contract, `MARKDOWN_SPEC.md`.

---

## 1. Mission & why this design

Convert ~12 math-heavy interfacial heat/mass-transfer papers (dense `align` blocks,
resistance matrices, two-column layouts) to Markdown that preserves **every equation
and table faithfully**, at **zero LLM cost**.

We compared five approaches:

| Approach | Math accuracy | LLM cost / corpus | Notes |
|---|---|---|---|
| Pure Claude-vision (transcribe every page) | Highest | $18–48 | Heaviest tokens |
| paper-to-md (Docling + LLM cleanup) | Weakest engine | ~$3–10 | Docling math trails MinerU |
| Marker (local) | Good | ~$0 | OSS, restrictive license, needs GPU env |
| Hybrid: MinerU + scoped vision verify | Near-highest | ~$0.6–1 | The earlier design — vision pass now removed |
| **MinerU only (deterministic)** | **Best OSS** (CDM 95.77) | **$0** | Apache-licensed; **chosen** — no LLM at all |

**The approach — "trust the local engine, normalize deterministically."** MinerU does the
full transcription on the GPU for $0, **including the printed equation numbers** (`\tag{N}`).
Stdlib-Python post-steps then normalize its output to the contract in §3 (math delimiters,
HTML→pipe tables, `*Figure N:*` caption lines) with no LLM anywhere in the loop.

**The trade-off (read this).** There is no vision pass to correct MinerU, so fidelity is its
*raw* accuracy. In practice that is high — on the test paper all 25 equations and 4 tables
matched the gold reference — but you must account for:

- **Equation numbers are MinerU's.** Usually correct; *spot-check* `\tag{N}` per paper.
- **Complex tables are flattened lossily** (col/row spans dropped) and marked
  `<!-- table:flattened -->`; simple grids convert cleanly.
- **Un-OCR'd glyphs surface as `??`/`????`.** `parse_mineru.py` warns with a count; you fix
  the ones you can identify (P3) and leave the rest visible for human review — there is no
  vision step to repair them.
- **Two-column reading-order** errors can't be caught downstream either — spot-check section order.

**Why on HPC:** MinerU needs ~20 GB (PyTorch + models) and ≥16 GB RAM — too much for the
author's MacBook. The cluster has the GPU/RAM/disk, so the **whole pipeline runs here**.

---

## 2. The corpus & output conventions

- PDFs to convert live under `papers/` (transferred alongside this bundle).
- **Output** one Markdown file per paper at `papers/markdown/<slug>.md`.
- **Slug** = `{firstauthor-lastname}-{year}-{2–4 kebab-case title words}`, lowercase.
  Example: `homes-2024-resistivities-vapor-liquid-interface`.
- Also emit `papers/text/<slug>.txt` (plain-text fitz extraction) — a downstream
  `literature-corpus-lookup` tool escalates markdown → txt → pdf, so the `.txt` and the
  frontmatter `source_pdf`/`source_txt` links must exist.
- **Verbatim, not summarized**: transcribe all body prose, every equation, every table.

---

## 3. Output contract (MARKDOWN_SPEC.md) — what `check_pdf_md.py` enforces

Full spec is in `MARKDOWN_SPEC.md`; the load-bearing rules:

- **Frontmatter** (required, all fields; `source_pdf`/`source_txt` non-empty):
  ```
  ---
  title: "<full title>"
  authors: ["<A1>", "<A2>"]
  year: <YYYY>
  venue: "<journal>"
  doi: "<doi or empty>"
  source_pdf: "papers/<original filename>.pdf"
  source_txt: "papers/text/<slug>.txt"
  extracted_with: "mineru"
  tags: []
  ---
  ```
- **Title block** after frontmatter: `# Title`, an authors·venue·year line, `**DOI:**`,
  a `**Sources:**` line linking `../<file>.pdf` and `../text/<slug>.txt`, then `---`.
- **Math**: inline `$ … $`; display as a fenced block carrying the **paper's printed
  number**:
  ```
  $$
  J_e = J_q(x) + J_m h(x) \tag{5}
  $$
  ```
  MinerU emits the paper's printed numbers in `\tag{}` and `parse_mineru.py` keeps them
  verbatim (do **not** renumber). Unnumbered display equations get no `\tag`. No blank lines
  inside `$$`. Multi-line uses `aligned`, `cases`, or `bmatrix` — never `split`.
- **Tables**: GitHub pipe tables + `**Table N:** caption`. **Raw HTML tables fail the
  gate.**
- **Figures**: no images; one italic line each — `*Figure N: caption*`.
- **Forbidden anywhere** (hard-fail): `\label{`, `\begin{equation}`, `\eqref`, `\cite{`,
  `includegraphics`, `reference-type`, `]{.`, leading `:::`, `<table>/<tr>/<td>`, and
  leftover `\( \) \[ \]` delimiters.

The deterministic `scripts/parse_mineru.py` removes/handles all of these and **keeps**
MinerU's `\tag{N}` numbers (probing confirmed MinerU reads the printed numbers correctly).

---

## 4. MinerU specifics (engine)

- Package: **`mineru[core]==3.2.3`** (Apache-based license). Pinned to freeze the
  `content_list.json` schema. Python **3.10+** (env uses 3.12).
- CLI: `mineru -p <pdf> -o <out_dir> -b pipeline -m auto -l en`
  (`scripts/run_mineru.py` wraps this; `--formula`/`--table` default on, so we omit them).
  Backend **`pipeline`** = CPU/GPU-native, **no hallucination**, ~86 OmniDocBench —
  the right choice for faithful scientific extraction.
- Output per PDF (layout varies by version — `run_mineru.py` globs for it):
  `<stem>.md`, `*content_list*.json`, `*_middle.json`, `images/`.
- `content_list.json` is the routing key: a list of blocks, each with a **type**
  (`text`/`title`/`equation`/`table`/`image`) and a **page index**. We read it to find
  which pages have display equations or tables.

> **SCHEMA UNCERTAINTY — do this once.** The exact key names have drifted across MinerU
> versions. Before trusting the page detection, run on your first paper:
> ```
> python scripts/run_mineru.py --probe <out>/.../<stem>_content_list.json
> ```
> It prints the real TYPE key (`type` vs `block_type`) and PAGE key (`page_idx` vs
> `page_id` …) and the block-type vocabulary. If they differ from the defaults in
> `scripts/parse_mineru.py` (`TYPE_KEYS`, `PAGE_KEYS`, `EQ_HINTS`, `TABLE_HINTS`),
> update those tuples and **record the confirmed schema here in §4** for future runs.
> The parser fails loudly with `PARSE_FAILED` rather than guessing.
>
> _Confirmed schema (mineru 3.2.3, probed on a 12-page physics paper):_
> top-level shape = **flat list**; `type_key = type`; `page_key = page_idx` (0-based);
> equation type value = **`equation`**; table type value = **`table`**. Other observed
> types: `text, header, chart, image, page_number, list, footer, page_footnote`.
> Block keys include `table_body` (HTML), `table_caption`, `image_caption`, `chart_caption`.
> The `parse_mineru.py` defaults (TYPE_KEYS/PAGE_KEYS/EQ_HINTS/TABLE_HINTS) are CORRECT as-is.
> Detection on this paper: **25 equation blocks, 4 table blocks** — matches the gold reference.

---

## 5. The pipeline — commands to run per paper (end-to-end on HPC)

Set once (submit from the bundle root — the sbatch resolves itself via `$SLURM_SUBMIT_DIR`):
```bash
BUNDLE=$(pwd)                                  # the papercast/ root
PDF="papers/<original filename>.pdf"
SLUG="<firstauthor-year-kebab-title>"
OUT="out/$SLUG"; mkdir -p "$OUT" slurm/logs papers/markdown papers/text
source .venv-mineru/bin/activate
source env/cache.env                           # prestaged model cache
```

**P1 — MinerU draft (GPU via SLURM) + fitz text:**
```bash
sbatch --wait slurm/mineru.sbatch "$PDF" "$OUT/mineru"      # blocks until done
cat "$OUT/mineru.manifest.json"                              # md + content_list paths
# fitz plain text for corpus tier-2:
python - "$PDF" "papers/text/$SLUG.txt" <<'PY'
import sys, fitz
doc = fitz.open(sys.argv[1]); parts=[]
for i,p in enumerate(doc):
    parts.append("\n\n%s\nPage %d\n%s\n\n" % ("="*40, i+1, "="*40)); parts.append(p.get_text("text"))
open(sys.argv[2],"w",encoding="utf-8").write("".join(parts)); doc.close()
PY
```
Read the manifest to get `MD=<...>.md` and `CL=<...>content_list.json`.

**P2 — normalized draft (deterministic, 0 tokens):**
```bash
python scripts/parse_mineru.py --content-list "$CL" --emit eq-pages       # JSON: page stats (informational)
python scripts/parse_mineru.py --content-list "$CL" --mineru-md "$MD" \
       --emit draft --out "$OUT/draft.normalized.md"
```
The draft is spec-shaped: `$$…\tag{N}$$` equations (MinerU's numbers kept), `*Figure N: …*`
caption lines, and HTML tables converted to pipe tables (complex ones flattened lossily and
marked `<!-- table:flattened -->`). The `--emit draft` run prints counts and **WARNS** if any
`??`/`????` un-OCR'd glyphs remain — note them for P3. (The `eq-pages` `coverage` number no
longer drives cost — there is no vision pass — it is just a layout sanity check; a high value
only hints MinerU may have mis-tagged the layout.)

**P3 — metadata + glyph fixups (you, cheap, text-only):** read `papers/text/$SLUG.txt`
(page 1) for title/authors/year/venue/doi. Then resolve the `??`/`????` runs the parser
flagged by reading the surrounding text — fix the ones you can identify **confidently** in
`$OUT/draft.normalized.md` (e.g. a "temperature difference, ????" → `ΔT`), and leave the rest
visible for human review. Do **not** vision any pages; there is no LLM step.

**P4 — assemble:**
```bash
python scripts/assemble_pdf_md.py \
  --draft "$OUT/draft.normalized.md" --out "papers/markdown/$SLUG.md" --slug "$SLUG" \
  --source-pdf "$PDF" \
  --title "<title>" --authors "<A; B; C>" --year <YYYY> --venue "<journal>" --doi "<doi>"
```
Prepends the frontmatter + title block (per MARKDOWN_SPEC.md) to the draft body and drops
MinerU's duplicate leading title line.

**P5 — clean, gate:**
```bash
python scripts/clean_pdf_md.py "papers/markdown/$SLUG.md"
python scripts/check_pdf_md.py "papers/markdown/$SLUG.md"     # must exit 0
```
Fix-and-rerun on any FAIL. Report: output path, page count, display-eq count, figure-caption
count, table count (and any flattened), and the count of `??`/`????` glyphs left for review.

---

## 6. SLURM notes

- Set your cluster's SLURM account/partition/gres in `config.env` (copy from
  `config.example.env`) and submit via `bash slurm/submit.sh <pdf> <out_dir>`. `submit.sh`
  passes them as `sbatch` CLI flags, which override the generic `#SBATCH` defaults in
  `slurm/mineru.sbatch`. Discover values with `sacctmgr show assoc user=$USER format=account`,
  `sinfo -s`, `scontrol show partition <name>`.
- The sbatch resolves the bundle root via `$SLURM_SUBMIT_DIR` (so submit from the repo root —
  `submit.sh` does this for you), **not** `$0` — under SLURM `$0` is the spooled copy, which
  breaks the old `dirname "$0"` trick.
- Submit **blocking** with `--wait` so the caller proceeds when MinerU finishes (`submit.sh`
  adds it). Logs land in `slurm/logs/mineru-<jobid>.{out,err}`; MinerU's own logs go to `.err`,
  the JSON manifest to `<out>.manifest.json`.
- Models are prestaged on the login node (`env/prestage_models.sh -m pipeline`) into `.cache/`
  and reused via `env/cache.env`. If your compute nodes are air-gapped, prestaging on a node
  with internet (e.g. the login node) is **required**; if they have internet, it is just a
  cache optimization.

---

## 7. Test & acceptance (run this first)

Use the included demo under `papers/sample/` (a CC-BY physics paper) as your first run.
Pick a slug like `<firstauthor>-<year>-<kebab-title>`.

1. `setup_hpc.sh` + `prestage_models.sh`; confirm `mineru --version` (3.2.3).
2. `run_mineru.py --probe` → confirm the JSON schema matches §4.
3. Run P1–P5 to `papers/markdown/<slug>.md`.
4. Acceptance: `parse_mineru.py --emit draft` output has **zero** `<table>` and zero
   forbidden tokens; `check_pdf_md.py` exits 0; equation/table/figure counts match what you
   see in the PDF; and the `??`/`????` glyph count is reported so you can fix or accept them
   in P3. (For reference, the pipeline was validated end-to-end on one dense math paper —
   25 numbered equations, 4 tables, 13 figure captions, gate CLEAN.)

---

## 8. Risks & guardrails (read before scaling to the full corpus)

- **MinerU schema drift** → always `--probe` first; the parser exits `PARSE_FAILED`
  rather than emit a wrong page set.
- **HTML tables must never reach the gate** → all `<table>`s are converted to pipe tables;
  complex/spanned/nested ones are **flattened lossily** (spans dropped) and marked
  `<!-- table:flattened -->`. Check every flattened table against the PDF.
- **Equation numbers are MinerU's** — kept verbatim, usually correct, but **spot-check**
  `\tag{N}` per paper; there is no vision pass to catch a mis-read number.
- **Un-OCR'd glyphs (`??`/`????`)**: MinerU's mojibake for symbols it can't read. Fixed only
  where you can identify them confidently (P3); the rest stay visible — **report the count**.
- **Two-column reading order**: MinerU's pipeline usually handles columns, but nothing
  downstream catches an interleave — spot-check section order against the `.txt` in P3.
- **CUDA/torch mismatch**: `requirements.txt` pins `torch==2.12.0+cu126` to match this
  cluster's driver (570 / CUDA 12.8). On a newer/older driver, bump `cuXXX` (see the file).
- **Never trust silence**: report the glyph count, any flattened tables, and the engine used.

---

## 9. Bundle map

```
papercast/
├── AGENT_BRIEFING.md   ← you are here
├── README.md           quickstart + how this bundle got here (transfer)
├── MARKDOWN_SPEC.md    the full output contract
├── env/                setup_hpc.sh · requirements.txt · prestage_models.sh (+cache.env)
├── slurm/              mineru.sbatch (+ logs/)
└── scripts/            run_mineru.py · parse_mineru.py · assemble_pdf_md.py
                        · render_pages.py · clean_pdf_md.py · check_pdf_md.py
```
