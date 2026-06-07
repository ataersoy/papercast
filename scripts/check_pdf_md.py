#!/usr/bin/env python3
"""Validation gates for a PDF -> Markdown conversion (papers/markdown/<slug>.md).

Mirrors the contract in MARKDOWN_SPEC.md. Exit 0 = clean, 1 = a hard check
failed. Soft checks are reported as counts and never fail the build.

Usage:
    check_pdf_md.py <file.md>
"""
import re
import sys

# (regex, human-readable description) -- any match is a hard failure.
FORBIDDEN = [
    (r'\\label\{',           r'\label{ (LaTeX label leaked from source)'),
    (r'\\begin\{equation\}', r'\begin{equation} (use bare $$ blocks)'),
    (r'\\eqref',             r'\eqref (resolve to (N) in prose)'),
    (r'\\cite\{',            r'\cite{ (citations must be plain text)'),
    (r'includegraphics',     r'includegraphics (no image includes)'),
    (r'reference-type',      r'reference-type (pandoc span leaked)'),
    (r'\]\{\.',              r']{. (attribute span leaked)'),
    (r'(?m)^:::',            r'::: (fenced-div marker)'),
    (r'<table',              r'<table> (use markdown pipe tables)'),
    (r'<tr\b|<td\b',         r'<tr>/<td> (use markdown pipe tables)'),
]


def main():
    if len(sys.argv) != 2:
        raise SystemExit('usage: check_pdf_md.py <file.md>')
    path = sys.argv[1]
    try:
        with open(path, encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print('FAIL  file not found: %s' % path)
        return 1

    hard = []  # list of (ok, label)
    hard.append((bool(text.strip()), 'file is non-empty'))

    fm = re.match(r'^---\n(.*?)\n---\n', text, flags=re.DOTALL)
    hard.append((bool(fm), 'YAML frontmatter present'))
    if fm:
        block = fm.group(1)
        hard.append((bool(re.search(r'(?m)^source_pdf:\s*\S', block)),
                     'frontmatter has non-empty source_pdf'))
        hard.append((bool(re.search(r'(?m)^source_txt:\s*\S', block)),
                     'frontmatter has non-empty source_txt'))

    n_dd = text.count('$$')
    hard.append((n_dd >= 2, 'at least one $$ display block'))
    hard.append((n_dd % 2 == 0, '$$ delimiters balanced (even count)'))

    for pat, label in FORBIDDEN:
        hard.append((not re.search(pat, text), 'no ' + label))

    # Leftover LaTeX delimiters \( \) \[ \]  (a \\[ line-break is allowed).
    hard.append((not re.search(r'(?<!\\)\\[\(\)\[\]]', text),
                 r'no leftover \( \) \[ \] delimiters'))

    # Soft, report-only counts.
    n_eq = n_dd // 2
    n_equnc = text.count('<!-- eq:uncertain -->')
    n_tbunc = text.count('<!-- table:uncertain -->')
    n_tblrows = len(re.findall(r'(?m)^\|', text))
    n_fig = len(re.findall(r'(?m)^\*Figure\b', text))

    print('=== check: %s ===' % path)
    ok_all = True
    for ok, label in hard:
        print('  [%s] %s' % ('PASS' if ok else 'FAIL', label))
        ok_all = ok_all and ok
    print('  ----')
    print('  display equations : %d' % n_eq)
    print('  table rows (|)    : %d' % n_tblrows)
    print('  figure captions   : %d' % n_fig)
    print('  eq:uncertain      : %d' % n_equnc)
    print('  table:uncertain   : %d' % n_tbunc)
    print('  RESULT: %s' % ('CLEAN' if ok_all else 'FAILED'))
    return 0 if ok_all else 1


if __name__ == '__main__':
    raise SystemExit(main())
