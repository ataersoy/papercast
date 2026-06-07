#!/usr/bin/env bash
# Download MinerU model weights ONCE on the login node (which has internet), into a
# bundle-local cache, so SLURM compute nodes -- often air-gapped -- find them locally.
#
# Run after env/setup_hpc.sh, from the bundle root:
#     bash env/prestage_models.sh
#
# The cache dir is exported as HF_HOME so both this download and later runs (the
# SLURM job sources env/cache.env) share it. Keeping it inside the bundle means it
# travels with the workspace and is reused by every paper.
set -euo pipefail

BUNDLE="$(cd "$(dirname "$0")/.." && pwd)"
PREFIX="${PREFIX:-$BUNDLE/.venv-mineru}"
CACHE="${MINERU_CACHE:-$BUNDLE/.cache}"
SOURCE="${MINERU_MODEL_SOURCE:-huggingface}"   # huggingface | modelscope | local

mkdir -p "$CACHE"
export HF_HOME="$CACHE/huggingface"
export MODELSCOPE_CACHE="$CACHE/modelscope"
export MINERU_MODEL_SOURCE="$SOURCE"

# Persist the cache env so the SLURM job and manual runs reuse it.
cat > "$BUNDLE/env/cache.env" <<EOF
# Sourced by slurm/mineru.sbatch and manual runs. Edit if you move the cache.
export HF_HOME="$HF_HOME"
export MODELSCOPE_CACHE="$MODELSCOPE_CACHE"
export MINERU_MODEL_SOURCE="$SOURCE"
EOF
echo "[prestage] cache env written to env/cache.env (HF_HOME=$HF_HOME)"

# shellcheck disable=SC1091
if [ -f "$PREFIX/bin/activate" ]; then source "$PREFIX/bin/activate"; fi

echo "[prestage] downloading MinerU models from: $SOURCE"
if command -v mineru-models-download >/dev/null 2>&1; then
    # MinerU 2.x/3.x ships a downloader. -s = source, -m = model set. We use the
    # `pipeline` backend only, so fetch just those weights (smaller; avoids the VLM
    # models and the interactive prompt that omitting -m can trigger).
    mineru-models-download -s "$SOURCE" -m pipeline || {
        echo "[prestage] mineru-models-download failed; falling back to a warm-up run." >&2
        WARMUP=1
    }
else
    echo "[prestage] mineru-models-download not found; using a warm-up run instead."
    WARMUP=1
fi

if [ "${WARMUP:-0}" = "1" ]; then
    # A tiny 1-page warm-up run forces the first-use auto-download on the login node.
    TMP=$(mktemp -d)
    python - "$TMP/warmup.pdf" <<'PY'
import sys, fitz
d = fitz.open(); p = d.new_page(); p.insert_text((72, 72), "warmup")
d.save(sys.argv[1]); d.close()
PY
    mineru -p "$TMP/warmup.pdf" -o "$TMP/out" -b pipeline -m auto -l en || true
    rm -rf "$TMP"
fi

echo "[prestage] done. Models cached under: $CACHE"
echo "[prestage] compute nodes will reuse this cache via env/cache.env."
