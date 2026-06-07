#!/usr/bin/env python3
"""Deterministic cleanup for PDF -> Markdown vision transcriptions.

Unlike tex-to-md/clean_md_math.py (which is coupled to pandoc output and
RENUMBERS equations from main.tex), this script is format-agnostic and
PRESERVES the paper's original equation numbers. It only normalizes math
delimiters and display-block formatting and tidies whitespace -- it never
summarizes, reorders, or renumbers content.

Operations:
  1. Normalize LaTeX delimiters to dollar form:
       \\[ ... \\]  ->  $$ ... $$   (display)
       \\( ... \\)  ->  $ ... $     (inline)
     A line-break "\\\\[2pt]" is left untouched.
  2. For each $$ ... $$ display block: drop \\label{}, strip LaTeX % comments,
     convert split->aligned, remove blank lines inside the block, and reflow to
     canonical
         $$
         <body>
         $$
     form. Any \\tag{...} already present (the paper's number) is preserved.
  3. Collapse 3+ blank lines, strip trailing whitespace, single final newline.

Usage:
    clean_pdf_md.py <input.md> [output.md]   # in-place if output omitted
"""
import re
import sys


def normalize_delimiters(text):
    # Display  \[ ... \]  ->  $$ ... $$   (skip the \\[ line-break form).
    text = re.sub(r'(?<!\\)\\\[(.*?)(?<!\\)\\\]',
                  lambda m: '$$' + m.group(1) + '$$', text, flags=re.DOTALL)
    # Inline   \( ... \)  ->  $ ... $
    text = re.sub(r'(?<!\\)\\\((.*?)(?<!\\)\\\)',
                  lambda m: '$' + m.group(1) + '$', text, flags=re.DOTALL)
    return text


def clean_display_blocks(text):
    """Normalize every $$ ... $$ block to canonical fenced form."""
    def repl(m):
        body = m.group(1)
        body = re.sub(r'\\label\{[^}]*\}', '', body)
        body = re.sub(r'(?<!\\)%.*', '', body)            # strip LaTeX comments
        body = body.replace('\\begin{split}', '\\begin{aligned}')
        body = body.replace('\\end{split}', '\\end{aligned}')
        # A blank line inside $$ is a paragraph break that breaks rendering.
        lines = [ln.rstrip() for ln in body.split('\n') if ln.strip()]
        body = '\n'.join(lines).strip()
        return '$$\n' + body + '\n$$'

    return re.sub(r'\$\$(.*?)\$\$', repl, text, flags=re.DOTALL)


def tidy(text):
    text = re.sub(r'[ \t]+\n', '\n', text)                # trailing whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)                # collapse blank runs
    return text.strip() + '\n'


def main():
    if len(sys.argv) < 2:
        raise SystemExit('usage: clean_pdf_md.py <input.md> [output.md]')
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src
    with open(src, encoding='utf-8') as f:
        text = f.read()
    text = normalize_delimiters(text)
    text = clean_display_blocks(text)
    text = tidy(text)
    with open(dst, 'w', encoding='utf-8') as f:
        f.write(text)
    print('[clean] wrote %s  (%d display equations)' % (dst, text.count('$$') // 2))


if __name__ == '__main__':
    main()
