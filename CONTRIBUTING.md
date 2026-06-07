# Contributing

Thanks for your interest. This is a small, deterministic pipeline (a handful of
stdlib-Python scripts plus one SLURM job); contributions that keep it simple and
faithful are very welcome.

## Testing a change

The output contract in `MARKDOWN_SPEC.md` is enforced by `scripts/check_pdf_md.py`.
Any change to the normalization scripts must still produce a CLEAN gate on a real
MinerU run:

```bash
python scripts/parse_mineru.py --content-list <…content_list.json> --mineru-md <…md> \
       --emit draft --out /tmp/draft.md
python scripts/assemble_pdf_md.py --draft /tmp/draft.md --out /tmp/out.md --slug test \
       --source-pdf "papers/<file>.pdf" --title "…" --authors "A; B" --year 2026
python scripts/clean_pdf_md.py /tmp/out.md
python scripts/check_pdf_md.py /tmp/out.md   # must exit 0
```

## The one non-obvious gotcha: MinerU schema drift

MinerU's `content_list.json` block schema has changed across versions (the TYPE key
has been `type` / `block_type` / `category`; the PAGE key `page_idx` / `page_id` / …).
`scripts/parse_mineru.py` resolves these from candidate tuples (`TYPE_KEYS`, `PAGE_KEYS`,
`EQ_HINTS`, `TABLE_HINTS`) and **fails loud** (`PARSE_FAILED`) rather than guess.

Before changing page/table detection, run the probe on your MinerU output and confirm
the real keys:

```bash
python scripts/run_mineru.py --probe <…content_list.json>
```

If you bump the pinned `mineru` version, re-run the probe and update those tuples (and
note the confirmed schema in `AGENT_BRIEFING.md` §4).

## Style

- Scripts are **stdlib-only** (plus PyMuPDF where unavoidable). Please don't add
  dependencies to the deterministic post-processing path.
- Keep changes faithful to the source paper: normalize formatting, never summarize,
  reorder, or renumber content.

## Pull requests

Describe what you changed and paste the `check_pdf_md.py` output for a paper you tested
against. Small, focused PRs are easiest to review.
