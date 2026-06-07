# `papers/markdown/<slug>.md` structure contract (verbatim PDF conversion)

This is the structure the `pdf-to-md` skill guarantees for a converted paper. It
doubles as the checklist enforced by `check_pdf_md.py`. If a conversion breaks any
item below, treat it as a bug and fix it before reporting the paper as done.

The guiding principle is **faithful, verbatim transcription** — all body text,
every equation, every table — *not* a summary. (This is the deliberate difference
from the summarized files that previously lived in `papers/markdown/`.)

## 1. YAML frontmatter (top of file)

```
---
title: "<full paper title>"
authors: ["<Author 1>", "<Author 2>"]
year: <YYYY>
venue: "<journal or conference>"
doi: "<doi string or empty string>"
source_pdf: "papers/<original filename>.pdf"
source_txt: "papers/text/<slug>.txt"
extracted_with: "mineru"
tags: []
---
```

`source_pdf` and `source_txt` must be present and non-empty — `literature-corpus-lookup`
uses them to escalate from the Markdown (tier 1) to the text/PDF (tiers 2–3).

## 2. Title block (after frontmatter)

```
# <Paper title>

**<Author 1>, <Author 2>** · **<Venue>** · **<Year>**
**DOI:** <doi>
**Sources:** [PDF](../<original filename>.pdf) · [TXT](../text/<slug>.txt)

---
```

## 3. Sections

- Follow the paper's own numbering and hierarchy: `## <N>. <Title>`,
  `### <N.M> <Title>`, `#### <N.M.K> <Title>`.
- Transcribe prose **verbatim** — do not summarize, paraphrase, or drop sentences.

## 4. Math

- **Inline:** `$ … $`.
- **Display:** a fenced `$$` block whose number is the **paper's original
  equation number**, e.g.

  ```
  $$
  J_e = J_q(x) + J_m h(x) \tag{5}
  $$
  ```

- Preserve the printed numbers; an unnumbered display equation gets no `\tag`.
- No blank lines inside a `$$` block. Multi-line math uses `aligned`, `cases`, or
  `bmatrix` — never `split`.
- No `\label{}`, `\begin{equation}`, `\eqref`, or LaTeX `%` comments inside `$$`.

## 5. Tables

A GitHub pipe table read from the page image, followed by a bold caption:

```
| nW | $R_{qq}^{L}$ | … |
|:--:|:--:|:--:|
| 3  | …            | … |

**Table N:** <caption text>
```

No raw HTML tables (`<table>`, `<tr>`, `<td>`).

## 6. Figures

No images. Each figure becomes one italic caption line, numbered as in the paper:

```
*Figure N: <caption text>*
```

## 7. Uncertainty flags

Where an equation or table cannot be read with confidence even from the page image,
transcribe best-effort and append on the next line:

- `<!-- eq:uncertain -->`
- `<!-- table:uncertain -->`

These are reported as counts, not failures — they mark spots for human review.

## 8. Must NOT appear anywhere

`\label{`, `\begin{equation}`, `\eqref`, `\cite{`, `includegraphics`,
`reference-type`, `]{.` attribute spans, leading `:::` fences, raw `<table>`/`<tr>`/`<td>`,
or a leftover `\(` `\)` `\[` `\]` math delimiter. `check_pdf_md.py` greps for all of these.
