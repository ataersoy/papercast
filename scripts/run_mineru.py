#!/usr/bin/env python3
"""Run MinerU on one PDF, discover its outputs, and emit a JSON manifest.

This wrapper isolates three fragile concerns in one tested place:
  1. locating the `mineru` binary (env var > --mineru-bin > PATH),
  2. the version-dependent output layout (MinerU nests outputs under
     <out>/<stem>/ or <out>/<stem>/auto/ depending on the release), and
  3. graceful failure: if MinerU is absent it prints the sentinel
     "MINERU_UNAVAILABLE" and exits non-zero so a caller can branch to a
     fallback path deterministically instead of parsing error text.

Stdlib only -- safe to run under the MinerU env's interpreter without importing
torch/mineru itself.

Usage:
    run_mineru.py <pdf> --out-dir <dir> [--lang en] [--backend pipeline]
                  [--method auto] [--mineru-bin PATH] [--extra "..."]
    run_mineru.py --probe <content_list.json> [--middle <middle.json>]

Normal mode prints one JSON line:
    {"ok": true, "stem": "...", "md": ".../x.md",
     "content_list": ".../x_content_list.json", "middle": ".../x_middle.json",
     "images_dir": ".../images", "out_dir": "..."}

--probe mode inspects an existing content_list.json (and optional middle.json)
and prints the OBSERVED schema: top-level shape, the per-block type vocabulary,
and which page-index key is present. Run this ONCE on the first paper before
trusting parse_mineru.py across the corpus, then record the result in
AGENT_BRIEFING.md.
"""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

# Candidate key names (MinerU has drifted across versions; probe to confirm).
TYPE_KEYS = ("type", "block_type", "category")
PAGE_KEYS = ("page_idx", "page_id", "page", "page_no", "page_index")


def find_mineru(explicit):
    """Resolve the mineru executable: --mineru-bin > $MINERU_BIN > PATH."""
    for cand in (explicit, os.environ.get("MINERU_BIN")):
        if cand and Path(cand).exists():
            return cand
    return shutil.which("mineru")


def discover_outputs(out_dir, stem):
    """Glob the output tree for the markdown + JSON sidecars (layout varies)."""
    root = Path(out_dir)

    def first(patterns):
        for pat in patterns:
            hits = sorted(root.glob(pat))
            if hits:
                return str(hits[0])
        return None

    md = first([f"**/{stem}.md", "**/*.md"])
    content_list = first(["**/*content_list*.json"])
    middle = first(["**/*middle*.json", "**/*_model.json"])
    images = first(["**/images"])  # a directory
    return {
        "md": md,
        "content_list": content_list,
        "middle": middle,
        "images_dir": images,
    }


def run(args):
    mineru = find_mineru(args.mineru_bin)
    if not mineru:
        print("MINERU_UNAVAILABLE", file=sys.stderr)
        print(json.dumps({"ok": False, "error": "MINERU_UNAVAILABLE"}))
        return 3

    pdf = Path(args.pdf).resolve()
    if not pdf.exists():
        print(json.dumps({"ok": False, "error": "PDF_NOT_FOUND",
                          "pdf": str(pdf)}))
        return 4
    stem = pdf.stem
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [mineru, "-p", str(pdf), "-o", str(out_dir),
           "-b", args.backend, "-m", args.method, "-l", args.lang]
    if args.extra:
        cmd += args.extra.split()

    print("[run_mineru] %s" % " ".join(cmd), file=sys.stderr)
    proc = subprocess.run(cmd)
    if proc.returncode != 0:
        print(json.dumps({"ok": False, "error": "MINERU_RUN_FAILED",
                          "returncode": proc.returncode}))
        return proc.returncode

    found = discover_outputs(out_dir, stem)
    ok = bool(found["md"] and found["content_list"])
    manifest = {"ok": ok, "stem": stem, "out_dir": str(out_dir)}
    manifest.update(found)
    if not ok:
        manifest["error"] = "OUTPUTS_NOT_FOUND"
    print(json.dumps(manifest))
    return 0 if ok else 5


def _iter_blocks(obj):
    """Yield block dicts from a content_list (flat list) or middle.json shape."""
    if isinstance(obj, list):
        for b in obj:
            if isinstance(b, dict):
                yield b
    elif isinstance(obj, dict):
        # middle.json: {"pdf_info": [{"para_blocks"|"preproc_blocks": [...]}, ...]}
        pages = obj.get("pdf_info") or obj.get("pages") or []
        for pg in pages:
            if not isinstance(pg, dict):
                continue
            for key in ("para_blocks", "preproc_blocks", "blocks", "layout_dets"):
                for b in pg.get(key, []) or []:
                    if isinstance(b, dict):
                        yield b


def probe(args):
    path = Path(args.probe)
    if not path.exists():
        print("FAIL  not found: %s" % path)
        return 1
    obj = json.loads(path.read_text(encoding="utf-8"))

    shape = "list" if isinstance(obj, list) else "dict(%s)" % ",".join(
        sorted(obj.keys())[:6]) if isinstance(obj, dict) else type(obj).__name__

    all_keys, type_vocab = set(), {}
    type_key_seen, page_key_seen = set(), set()
    n = 0
    for b in _iter_blocks(obj):
        n += 1
        all_keys.update(b.keys())
        for tk in TYPE_KEYS:
            if tk in b:
                type_key_seen.add(tk)
                type_vocab[str(b[tk])] = type_vocab.get(str(b[tk]), 0) + 1
                break
        for pk in PAGE_KEYS:
            if pk in b:
                page_key_seen.add(pk)
                break

    print("=== MinerU schema probe: %s ===" % path)
    print("  top-level shape     : %s" % shape)
    print("  blocks inspected    : %d" % n)
    print("  block keys (union)  : %s" % ", ".join(sorted(all_keys)))
    print("  TYPE key in use     : %s" % (", ".join(sorted(type_key_seen)) or "NONE"))
    print("  PAGE key in use     : %s" % (", ".join(sorted(page_key_seen)) or "NONE"))
    print("  block-type vocab    :")
    for t, c in sorted(type_vocab.items(), key=lambda kv: -kv[1]):
        print("      %-22s %d" % (t, c))
    summary = {
        "shape": shape, "n_blocks": n,
        "type_key": sorted(type_key_seen), "page_key": sorted(page_key_seen),
        "type_vocab": type_vocab, "keys": sorted(all_keys),
    }
    print("  JSON: %s" % json.dumps(summary))
    # Helpful nudge for the agent.
    if not type_key_seen or not page_key_seen:
        print("  WARNING  expected type/page keys not found -- update parse_mineru.py "
              "TYPE_KEYS/PAGE_KEYS before relying on eq-page detection.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Run MinerU and report its outputs.")
    ap.add_argument("pdf", nargs="?", help="PDF to convert (omit in --probe mode).")
    ap.add_argument("--out-dir", help="Output directory for MinerU.")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--backend", default="pipeline",
                    help="MinerU backend (pipeline = CPU/GPU-native, no hallucination).")
    ap.add_argument("--method", default="auto", help="auto | txt | ocr")
    ap.add_argument("--mineru-bin", default=None)
    ap.add_argument("--extra", default=None,
                    help="Extra args appended to the mineru command, e.g. '-f true'.")
    ap.add_argument("--probe", default=None, metavar="content_list.json",
                    help="Inspect an existing content_list.json schema and exit.")
    ap.add_argument("--middle", default=None, help="Optional middle.json for --probe.")
    args = ap.parse_args()

    if args.probe:
        return probe(args)
    if not args.pdf or not args.out_dir:
        ap.error("provide <pdf> and --out-dir (or use --probe).")
    return run(args)


if __name__ == "__main__":
    raise SystemExit(main())
