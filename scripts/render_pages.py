#!/usr/bin/env python3
"""Render PDF pages to PNG images via fitz (optional human spot-check aid).

The deterministic pipeline does not need page images (there is no vision pass), but
rendering a page is handy when a human wants to eyeball a flagged table or a `??` glyph
against the original. PyMuPDF (fitz, already in the .venv) avoids the poppler/pdftoppm
dependency the Read tool would otherwise need. Writes one PNG per page to an output dir.

Usage:
    render_pages.py <pdf> <out_dir> [--dpi N] [--pages A-B]

  --pages  1-based inclusive range, e.g. "3-5" or "7" (default: all pages)
  --dpi    render resolution (default: 200; raise to ~300 for dense small math)

Prints the written PNG paths, one per line.
"""
import argparse
from pathlib import Path

import fitz  # PyMuPDF


def parse_pages(spec, n_pages):
    """Return a 0-based range of page indices from a 1-based 'A-B'/'A' spec."""
    if not spec:
        return range(n_pages)
    start, _, end = spec.partition('-')
    a = int(start) - 1
    b = int(end) if end else a + 1
    return range(max(a, 0), min(b, n_pages))


def main():
    ap = argparse.ArgumentParser(description='Render PDF pages to PNG via fitz.')
    ap.add_argument('pdf', type=Path, help='Path to the source PDF.')
    ap.add_argument('out_dir', type=Path, help='Directory for the PNG pages.')
    ap.add_argument('--dpi', type=int, default=200)
    ap.add_argument('--pages', default=None, help='1-based inclusive range, e.g. 3-5')
    args = ap.parse_args()

    pdf_path = args.pdf.resolve()
    if not pdf_path.exists():
        raise SystemExit('PDF not found: %s' % pdf_path)

    doc = fitz.open(pdf_path)
    try:
        args.out_dir.mkdir(parents=True, exist_ok=True)
        written = []
        for i in parse_pages(args.pages, doc.page_count):
            pix = doc[i].get_pixmap(dpi=args.dpi)
            out = args.out_dir / ('page-%03d.png' % (i + 1))
            pix.save(out)
            written.append(str(out))
    finally:
        doc.close()

    print('\n'.join(written))
    print('[render] %d page(s) @ %ddpi -> %s' % (len(written), args.dpi, args.out_dir))


if __name__ == '__main__':
    main()
