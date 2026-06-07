# Changelog

All notable changes to this project are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/), and the project aims to follow
semantic versioning.

## [0.1.0] — 2026-06-07

Initial public release.

- Deterministic, $0-LLM PDF→Markdown pipeline: MinerU (GPU, via SLURM) →
  stdlib-Python normalization → assemble → gate.
- Output contract (`MARKDOWN_SPEC.md`) enforced by `check_pdf_md.py`: YAML
  frontmatter, `$$…\tag{N}$$` equations (MinerU's printed numbers kept), GitHub
  pipe tables (complex tables flattened lossily), `*Figure N:*` captions.
- Schema-drift-defensive MinerU parsing with a `--probe` helper.
- Cluster settings via `config.env` + `slurm/submit.sh`.
- Validated end-to-end on one paper (25 equations, 4 tables, 13 figure captions;
  gate CLEAN).
