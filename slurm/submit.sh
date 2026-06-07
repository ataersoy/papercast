#!/usr/bin/env bash
# submit.sh — submit the MinerU GPU job with YOUR cluster settings.
#
# Reads config.env (copied from config.example.env) and passes the SLURM
# account/partition/gres/limits as `sbatch` CLI flags. Those flags OVERRIDE the
# `#SBATCH` directives baked into slurm/mineru.sbatch, so the tracked sbatch stays
# generic and your per-cluster values live only in the gitignored config.env.
#
# Usage (run from anywhere; the script cd's to the repo root itself):
#   bash slurm/submit.sh <pdf> <out_dir>
# e.g.
#   bash slurm/submit.sh "papers/sample/<paper>.pdf" "out/<slug>/mineru"
#
# <pdf> and <out_dir> are interpreted relative to the repo root.
set -euo pipefail

BUNDLE="$(cd "$(dirname "$0")/.." && pwd)"
CONFIG="${CONFIG:-$BUNDLE/config.env}"

if [ ! -f "$CONFIG" ]; then
    echo "ERROR: $CONFIG not found. Create it first:" >&2
    echo "    cp config.example.env config.env   # then edit for your cluster" >&2
    exit 1
fi
# shellcheck disable=SC1090
source "$CONFIG"

[ $# -ge 2 ] || { echo "usage: bash slurm/submit.sh <pdf> <out_dir>" >&2; exit 2; }
PDF="$1"; OUT="$2"

# cd to the repo root so SLURM_SUBMIT_DIR (which mineru.sbatch uses to locate the
# bundle) is the repo root, and relative <pdf>/<out_dir> resolve consistently.
cd "$BUNDLE"
mkdir -p "$OUT" slurm/logs

FLAGS=(--wait
       --partition "${SLURM_PARTITION:?set SLURM_PARTITION in config.env}"
       --gres "${SLURM_GRES:?set SLURM_GRES in config.env}"
       --time "${SLURM_TIME:-00:30:00}"
       --mem "${SLURM_MEM:-32G}"
       --cpus-per-task "${SLURM_CPUS:-8}")
# Account is optional: include the flag only when set (some clusters reject it).
[ -n "${SLURM_ACCOUNT:-}" ] && FLAGS+=(--account "$SLURM_ACCOUNT")

echo "[submit] (from $BUNDLE) sbatch ${FLAGS[*]} slurm/mineru.sbatch \"$PDF\" \"$OUT\""
exec sbatch "${FLAGS[@]}" slurm/mineru.sbatch "$PDF" "$OUT"
