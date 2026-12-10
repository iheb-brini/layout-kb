#!/usr/bin/env bash
# E-B3-06 run: every method x every prepared dataset, zero-shot, on the test split.
# One job per GPU at a time; each job writes its own run folder (run_one.sh), then summarize.py
# writes one table across methods x datasets x difficulty buckets.
#
#   GPUS="0 1 2" bash run.sh                    # full run on three GPUs
#   GPUS=0 LIMIT=5 bash run.sh                  # smoke test: 5 test pages per dataset
#   METHODS="kraken docufcn" DATASETS="vml-ahte rasm" GPUS="0 1" bash run.sh
#
# Knobs: METHODS (default "oracle kraken surya paddle paddle-quad docufcn"; oracle = CPU reference), DATASETS (default: every
# $DATA_ROOT/arabic-lines/<ds>/splits.json), GPUS (default "${CUDA_VISIBLE_DEVICES:-0}", space or comma
# separated physical ids), LIMIT (0 = all), OVERWRITE (0), CHUNK (kraken pages per call, 50),
# PADDLE_LIMIT_SIDE_LEN (2048), DETECTOR_BATCH_SIZE (surya, 36 = about 16 GB per the surya README).
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
METHODS="${METHODS:-oracle kraken surya paddle paddle-quad docufcn}"
GPUS="${GPUS:-${CUDA_VISIBLE_DEVICES:-0}}"; GPUS="${GPUS//,/ }"
LIMIT="${LIMIT:-0}"
export LIMIT OVERWRITE="${OVERWRITE:-0}" CHUNK="${CHUNK:-50}" KB_ROOT DATA_ROOT
[ -n "${PADDLE_LIMIT_SIDE_LEN:-}" ] && export PADDLE_LIMIT_SIDE_LEN
[ -n "${DETECTOR_BATCH_SIZE:-}" ] && export DETECTOR_BATCH_SIZE

if [ -z "${DATASETS:-}" ]; then
  DATASETS=""
  for f in "$DATA_ROOT"/arabic-lines/*/splits.json; do
    [ -f "$f" ] && DATASETS="$DATASETS $(basename "$(dirname "$f")")"
  done
fi
[ -n "${DATASETS// /}" ] || { echo "no prepared datasets; run experiments/shared/arabic_lines/get_data.sh"; exit 1; }

JOBS=()
for ds in $DATASETS; do for m in $METHODS; do JOBS+=("$m $ds"); done; done
read -r -a GPU_ARR <<<"$GPUS"
NG=${#GPU_ARR[@]}
LOGD="$DATA_ROOT/_preds/E-B3-06/_logs"; mkdir -p "$LOGD"
echo "[run] ${#JOBS[@]} jobs (methods: $METHODS; datasets:$DATASETS) on GPUs: ${GPU_ARR[*]}; LIMIT=$LIMIT"
echo "[run] per-job console logs: $LOGD/"

worker() {  # gpu index into GPU_ARR
  local g="$1" i fails=0
  for ((i = g; i < ${#JOBS[@]}; i += NG)); do
    read -r m ds <<<"${JOBS[$i]}"
    echo "[run] gpu ${GPU_ARR[$g]}: $m $ds"
    if ! CUDA_VISIBLE_DEVICES="${GPU_ARR[$g]}" bash "$HERE/run_one.sh" "$m" "$ds" > "$LOGD/$m-$ds.out" 2>&1; then
      echo "[run] FAILED: $m $ds (see $LOGD/$m-$ds.out)"; fails=$((fails + 1))
    fi
  done
  return "$fails"
}

pids=()
for ((g = 0; g < NG; g++)); do worker "$g" & pids+=($!); done
nfail=0
for p in "${pids[@]}"; do wait "$p" || nfail=$((nfail + $?)); done

SUF=""; [ "$LIMIT" != 0 ] && SUF="-lim$LIMIT"
SUM="$KB_ROOT/runs/$(date +%Y%m%d)-experimenter-arabic-lines-zeroshot-summary$SUF"
"$DATA_ROOT/_envs/kraken/bin/python" "$HERE/summarize.py" --runs-dir "$KB_ROOT/runs" --limit "$LIMIT" --out-dir "$SUM"
echo "[run] done; $nfail job(s) failed. Summary: $SUM/summary.md"
[ "$nfail" = 0 ]
