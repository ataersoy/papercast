#!/usr/bin/env bash
#SBATCH --job-name=mineru
#SBATCH --partition=gpu       # GENERIC DEFAULT — your account/partition/gres/limits are
#SBATCH --gres=gpu:1          # normally supplied by slurm/submit.sh (CLI flags override these
#SBATCH --cpus-per-task=8     # #SBATCH lines). Edit here only if you call sbatch directly.
#SBATCH --mem=64G       # pages render in parallel; too little RAM -> silent "task failed"
#SBATCH --time=00:30:00
#SBATCH --output=slurm/logs/mineru-%j.out
#SBATCH --error=slurm/logs/mineru-%j.err
#
# Run MinerU on one PDF on a GPU node. The recommended entrypoint is slurm/submit.sh,
# which sources config.env and passes your --account/--partition/--gres as CLI flags:
#
#     bash slurm/submit.sh <pdf> <out_dir>
#
# To call sbatch directly instead, submit BLOCKING and from the repo root (so
# $SLURM_SUBMIT_DIR resolves the bundle), adding your cluster's account/partition:
#
#     sbatch --wait --account <acct> --partition <part> --gres <gres> \
#         slurm/mineru.sbatch "papers/<file>.pdf" "out/<slug>/mineru"
set -euo pipefail

PDF="${1:?usage: sbatch --wait slurm/mineru.sbatch <pdf> <out_dir>}"
OUT="${2:?usage: sbatch --wait slurm/mineru.sbatch <pdf> <out_dir>}"

# Under SLURM, $0 is the spooled copy of this script (…/slurm/var/spool/…), so
# dirname "$0" does NOT point at the bundle. Use the submit dir (we submit from the
# bundle root); fall back to the $0 trick for a manual, non-SLURM `bash` invocation.
if [ -n "${SLURM_SUBMIT_DIR:-}" ]; then
    BUNDLE="$SLURM_SUBMIT_DIR"
else
    BUNDLE="$(cd "$(dirname "$0")/.." && pwd)"
fi
PREFIX="${PREFIX:-$BUNDLE/.venv-mineru}"

# Activate the MinerU env (conda-style prefix or venv both expose bin/activate).
# shellcheck disable=SC1091
if [ -f "$PREFIX/bin/activate" ]; then source "$PREFIX/bin/activate"; fi
# Reuse the prestaged model cache (written by env/prestage_models.sh).
# shellcheck disable=SC1091
if [ -f "$BUNDLE/env/cache.env" ]; then source "$BUNDLE/env/cache.env"; fi

echo "[sbatch] node=$(hostname)  gpu=${CUDA_VISIBLE_DEVICES:-none}"
echo "[sbatch] pdf=$PDF"
echo "[sbatch] out=$OUT"

# run_mineru.py prints a JSON manifest on its LAST stdout line (mineru's own logs
# go to stderr -> the SBATCH .err file). Capture stdout, keep the final line.
python "$BUNDLE/scripts/run_mineru.py" "$PDF" --out-dir "$OUT" --lang en \
    > "$OUT.stdout.log" || true
tail -n 1 "$OUT.stdout.log" > "$OUT.manifest.json" 2>/dev/null || true
echo "[sbatch] manifest -> $OUT.manifest.json"
cat "$OUT.manifest.json" 2>/dev/null || true
