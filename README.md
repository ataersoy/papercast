# papercast

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

**A deterministic, $0-LLM pipeline that converts academic-physics PDFs into faithful,
verbatim Markdown on a SLURM/GPU cluster.** [MinerU](https://github.com/opendatalab/MinerU)
does the full transcription on the GPU; small stdlib-Python scripts then normalize its output
to a strict, checkable Markdown contract. No paid API, no LLM tokens.

It's built for math-heavy papers (dense `align` blocks, resistance matrices, two-column
layouts) where you need **every equation and table preserved**, one `.md` per paper, suitable
for a searchable literature corpus.

## What it is — and isn't

- **Is:** verbatim transcription to Markdown with a machine-checked output contract
  (`MARKDOWN_SPEC.md`), enforced by `scripts/check_pdf_md.py`.
- **Isn't:** a summarizer, a RAG indexer, or a cloud service. It runs on *your* cluster.

## The $0-LLM design, and its honest trade-offs

MinerU (Apache-licensed, best-in-class open-source document model) transcribes the PDF on a
GPU for free. Deterministic post-steps then handle math delimiters, HTML→pipe tables, and
figure captions. Because there is **no vision/LLM correction pass**, fidelity is MinerU's
*raw* accuracy — high, but you should verify per paper:

- **Equation numbers come from MinerU.** Usually correct (it reads the printed `\tag{N}`),
  but spot-check them.
- **Complex tables are flattened lossily.** Column/row spans are dropped (content kept) and
  marked `<!-- table:flattened -->`; check those against the PDF.
- **Un-OCR'd glyphs surface as `??` / `????`.** The parser reports a count; you fix the ones
  you can identify and leave the rest visible for review.
- **Two-column reading order** isn't auto-verified — eyeball section order.

## Requirements

- A SLURM cluster with at least one CUDA GPU node (an A100 is ideal; ~20 GB disk for the
  MinerU models, ≥16 GB RAM).
- A recent NVIDIA driver (the pinned torch build targets CUDA 12.6 — see Install).
- Python 3.10+ (the env builder uses 3.12). One of: **conda/mamba**, **uv**, or a
  **module system + venv**.

## Install (on a login node with internet)

```bash
git clone https://github.com/ataersoy/papercast.git
cd papercast

bash env/setup_hpc.sh        # builds .venv-mineru (prefers conda > uv > module+venv)
bash env/prestage_models.sh  # downloads MinerU pipeline models into .cache/
```

**Match torch to your GPU driver.** Run `nvidia-smi` and read the top-right "CUDA Version".
`env/requirements.txt` defaults to a CUDA 12.6 torch build; if your driver is older/newer,
change `cu126` there (e.g. `cu121`, `cu124`, `cu128`) and re-run `setup_hpc.sh`. A mismatch
shows up as "CUDA driver too old" and an invisible GPU.

## Configure for your cluster

```bash
cp config.example.env config.env     # config.env is gitignored
# edit config.env: SLURM_ACCOUNT / SLURM_PARTITION / SLURM_GRES / limits
```

Discover the right values with `sacctmgr show assoc user=$USER format=account`, `sinfo -s`,
and `scontrol show partition <name>`. Leave `SLURM_ACCOUNT` empty if your cluster has no
accounts. You submit through `slurm/submit.sh`, which passes these as `sbatch` CLI flags
(overriding the generic `#SBATCH` defaults), so you never edit a tracked file. Always submit
from the repo root (the job locates the bundle via `$SLURM_SUBMIT_DIR`; `submit.sh` handles
this for you).

## Convert a paper (the P1–P5 pipeline)

A worked demo paper ships under `papers/sample/`. Put your own PDFs in `papers/`.

```bash
source .venv-mineru/bin/activate
source env/cache.env
PDF="papers/sample/tsiapkinis-2026-ijhmt.pdf"   # the bundled demo; or papers/<your-file>.pdf
SLUG="<firstauthor>-<year>-<kebab-title>"
OUT="out/$SLUG"; mkdir -p "$OUT" papers/markdown papers/text

# P1 — MinerU draft on a GPU node (blocks until done) + plain-text extraction
bash slurm/submit.sh "$PDF" "$OUT/mineru"
cat "$OUT/mineru.manifest.json"           # -> MD + content_list.json paths
python - "$PDF" "papers/text/$SLUG.txt" <<'PY'
import sys, fitz
doc = fitz.open(sys.argv[1]); parts=[]
for i,p in enumerate(doc):
    parts.append("\n\n%s\nPage %d\n%s\n\n" % ("="*40, i+1, "="*40)); parts.append(p.get_text("text"))
open(sys.argv[2],"w",encoding="utf-8").write("".join(parts)); doc.close()
PY

# (first run only) confirm MinerU's JSON schema matches the parser's assumptions
python scripts/run_mineru.py --probe "$OUT"/mineru/*/*/*content_list*.json

# P2 — normalized draft body (deterministic, 0 tokens)
MD=...   # from the manifest
CL=...   # from the manifest
python scripts/parse_mineru.py --content-list "$CL" --mineru-md "$MD" \
       --emit draft --out "$OUT/draft.normalized.md"

# P3 — fill metadata from page-1 text; fix any ?? glyphs the parser flagged (see below)

# P4 — assemble frontmatter + title block + body
python scripts/assemble_pdf_md.py \
  --draft "$OUT/draft.normalized.md" --out "papers/markdown/$SLUG.md" --slug "$SLUG" \
  --source-pdf "$PDF" --title "<title>" --authors "<A; B; C>" --year <YYYY> \
  --venue "<journal>" --doi "<doi>"

# P5 — clean + gate (must exit 0)
python scripts/clean_pdf_md.py "papers/markdown/$SLUG.md"
python scripts/check_pdf_md.py "papers/markdown/$SLUG.md"
```

A clean run prints `RESULT: CLEAN` and a summary (display equations, table rows, figure
captions, `eq:uncertain`/`table:uncertain` counts).

## The operator step (P3) — human or LLM agent

P3 is the only non-mechanical step: read the paper's first page (from `papers/text/$SLUG.txt`)
to fill the frontmatter metadata, and resolve the `??`/`????` glyphs MinerU couldn't OCR —
fix the ones you can identify confidently, leave the rest visible. This is text-only and works
equally well done by hand or driven by an LLM agent. `AGENT_BRIEFING.md` is the in-depth
runbook (originally written for an agent operator) and explains the design and every step.

## Output contract

Every `papers/markdown/<slug>.md` conforms to **`MARKDOWN_SPEC.md`** (YAML frontmatter,
`$$ … \tag{N} $$` display math, GitHub pipe tables, `*Figure N: …*` captions, a list of
forbidden tokens). `scripts/check_pdf_md.py` is the authoritative gate.

## Project layout

| Path | What it does |
|---|---|
| `slurm/submit.sh` · `slurm/mineru.sbatch` | submit + run MinerU on a GPU node |
| `scripts/run_mineru.py` | wrap the MinerU CLI; emit a JSON manifest; `--probe` schema |
| `scripts/parse_mineru.py` | normalize MinerU output → spec-shaped draft body |
| `scripts/assemble_pdf_md.py` | prepend frontmatter + title block |
| `scripts/clean_pdf_md.py` · `scripts/check_pdf_md.py` | tidy + gate |
| `scripts/render_pages.py` | optional page→PNG rasterizer (human spot-checks) |
| `env/` | environment setup + model prestaging + pinned requirements |
| `AGENT_BRIEFING.md` | full design rationale + operator/agent runbook |
| `MARKDOWN_SPEC.md` | the normative output contract |

## License

This project is licensed under the **Apache License 2.0** (see `LICENSE`).

**Dependency note:** the pipeline uses **PyMuPDF**, which is licensed under the **GNU
AGPL-3.0** (a strong copyleft license), directly in `scripts/render_pages.py` / the text
step and transitively via MinerU. If you distribute or offer over a network a work combining
this pipeline with PyMuPDF, the AGPL terms apply to that combined work (or obtain a commercial
PyMuPDF license from Artifex). MinerU is Apache-2.0; PyTorch is BSD-3-Clause. See `NOTICE`.

## Status & limitations

v0.1.0. Validated end-to-end on one dense math paper (25 equations, 4 tables, 13 figure
captions, gate CLEAN); not yet exercised at corpus scale. See the trade-offs above — this is
a faithful *first-pass* transcriber, not a substitute for a human proofread of the equations.

## Citation

If you use this in research, please cite it — see `CITATION.cff` (GitHub's "Cite this
repository" button).
