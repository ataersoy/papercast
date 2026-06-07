#!/usr/bin/env bash
# One-time MinerU environment setup on the HPC login node.
#
# Adapts to whatever the cluster provides, in this order of preference:
#   1. conda/mamba  -> isolated env "mineru" with Python 3.12  (most robust on HPC)
#   2. module + venv -> `module load` a Python 3.10+, then a venv
#   3. uv            -> uv venv with a pinned standalone Python
#
# Run from the bundle root:  bash env/setup_hpc.sh
# Override the env location:  PREFIX=/path/to/env bash env/setup_hpc.sh
#
# After this, run env/prestage_models.sh (login node, has internet) to cache the
# MinerU model weights so compute nodes need no network.
set -euo pipefail

BUNDLE="$(cd "$(dirname "$0")/.." && pwd)"
REQ="$BUNDLE/env/requirements.txt"
PREFIX="${PREFIX:-$BUNDLE/.venv-mineru}"
PYVER="${PYVER:-3.12}"

echo "[setup] bundle = $BUNDLE"
echo "[setup] target env = $PREFIX (python $PYVER)"

# --- NOTE on torch/CUDA -----------------------------------------------------
# If `pip install mineru[core]` pulls a torch that does not match the node CUDA,
# install torch first, e.g.:
#   pip install torch --index-url https://download.pytorch.org/whl/cu124
# then re-run this script (the mineru install will keep the existing torch).
# ---------------------------------------------------------------------------

activate_hint() { echo "[setup] to activate later:  $1"; }

if command -v conda >/dev/null 2>&1 || command -v mamba >/dev/null 2>&1; then
    CONDA=$(command -v mamba || command -v conda)
    echo "[setup] using $CONDA"
    "$CONDA" create -y -p "$PREFIX" "python=$PYVER"
    # shellcheck disable=SC1091
    source "$(conda info --base)/etc/profile.d/conda.sh"
    conda activate "$PREFIX"
    pip install --upgrade pip
    pip install -r "$REQ"
    activate_hint "conda activate $PREFIX"
elif command -v uv >/dev/null 2>&1; then
    # This cluster: no conda, and `module` exposes only gcc (no python/cuda) -- uv is the
    # right builder here. It fetches a standalone Python $PYVER; mineru[core] brings its own torch.
    echo "[setup] using uv"
    uv venv "$PREFIX" --python "$PYVER"
    uv pip install --python "$PREFIX" -r "$REQ"
    activate_hint "source $PREFIX/bin/activate"
elif command -v module >/dev/null 2>&1; then
    echo "[setup] using module system (Lmod) -- fallback"
    # EDIT these module names to match your cluster (`module avail python cuda`).
    module load python/3.12 2>/dev/null || module load python 2>/dev/null || true
    module load cuda 2>/dev/null || true
    python3 -m venv "$PREFIX"
    # shellcheck disable=SC1091
    source "$PREFIX/bin/activate"
    pip install --upgrade pip
    pip install -r "$REQ"
    activate_hint "module load python cuda && source $PREFIX/bin/activate"
else
    echo "[setup] ERROR: no conda/mamba, module, or uv found." >&2
    echo "        Install one, or create a Python $PYVER env manually and" >&2
    echo "        run:  pip install -r $REQ" >&2
    exit 1
fi

echo "[setup] verifying mineru CLI..."
"$PREFIX/bin/mineru" --version || "$PREFIX/bin/python" -c "import mineru; print('mineru import OK')"
echo "[setup] done. Env at: $PREFIX"
echo "[setup] next: bash env/prestage_models.sh"
