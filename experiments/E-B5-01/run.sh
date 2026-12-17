#!/usr/bin/env bash
# E-B5-01: released Table Transformer (PubTables-1M v1.0 weights) on the PubTables-1M test split, scored
# with the repository's own evaluation (src/main.py --mode eval, through run_eval.py's read-only hooks).
#
# Env: KB_ROOT, DATA_ROOT (required); CUDA_VISIBLE_DEVICES (one GPU; the DGX run used 3)
#      STEPS="det str" (default both)   SMOKE=1 -> --test_max_size 200, run folders end in -smoke
#      SUBSET=N -> --test_max_size N (the repository's seeded random subset: main.py seeds random with 42)
#      TSR_SUBSET=N -> GriTS on a seeded random subset of the structure tables (score_tsr.py, seed 0)
#      DET_WORKERS=6  STR_WORKERS=2  POOL=8 (GriTS processes, CPU phase)   BATCH=2 (config value; loader batch = 2*BATCH)
set -euo pipefail
die() { echo "E-B5-01: ERROR: $*" >&2; exit 1; }
: "${KB_ROOT:?}"; : "${DATA_ROOT:?}"; : "${CUDA_VISIBLE_DEVICES:?set CUDA_VISIBLE_DEVICES to one GPU}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$HERE/common.sh"
STEPS="${STEPS:-det str}"; SMOKE="${SMOKE:-0}"; SUBSET="${SUBSET:-}"
DET_WORKERS="${DET_WORKERS:-6}"; STR_WORKERS="${STR_WORKERS:-2}"; POOL="${POOL:-8}"; BATCH="${BATCH:-2}"
DATE="${RUN_DATE:-20261217}"
PY="$ENV/bin/python"
[[ -f "$ENV/.ok" ]] || die "run setup.sh first"

gpu_check() {
  local used; used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits | tr -d ' ')
  [[ "$used" -lt 1000 ]] || die "GPU $CUDA_VISIBLE_DEVICES has $used MiB in use; not starting"
  echo "GPU $CUDA_VISIBLE_DEVICES before launch: $used MiB used"
}

run_step() {  # det|str
  local step="$1" dt root cfg w workers extra=() name
  case "$step" in
    det) dt=detection; root="$DET_ROOT"; w="$W_DET"; workers="$DET_WORKERS"; name=table-transformer-pubtables-detection ;;
    str) dt=structure; root="$STR_ROOT"; w="$W_STR"; workers="$STR_WORKERS"; name=table-transformer-pubtables-structure
         # GPU phase stores eval_tsr_sample's inputs (tatr_hooks.eval_tsr_sample_defer); GriTS runs afterwards
         # on CPU (score_tsr.py) with the same function, so the GPU is not held during GriTS.
         extra=(--table_words_dir "$STR_ROOT/words" --eval_pool_size 1 --eval_step 2500) ;;
    *) die "unknown step $step" ;;
  esac
  local n=""; [[ "$SMOKE" == 1 ]] && n=200; [[ -n "$SUBSET" ]] && n="$SUBSET"
  [[ -n "$n" ]] && extra+=(--test_max_size "$n")
  local suffix=""; [[ "$SMOKE" == 1 ]] && suffix="-smoke"; [[ -n "$SUBSET" && "$SMOKE" != 1 ]] && suffix="-subset$SUBSET"
  local RUN="$KB_ROOT/runs/$DATE-experimenter-$name$suffix"
  local PRED="$PRED_ROOT/$(basename "$RUN")"
  [[ -e "$PRED" ]] && die "$PRED exists; remove it first (hooks append)"
  mkdir -p "$RUN" "$PRED"
  gpu_check | tee "$RUN/log.txt"
  local MFILE="$PRED/${dt}-per-table-metrics.json"; [[ "$step" == str ]] && MFILE="$PRED/gpu-phase-placeholder-metrics.json"
  local CMD=(env E_B5_01_PRED_DIR="$PRED" E_B5_01_DEFER_TSR=1 "$PY" "$HERE/run_eval.py" --mode eval --data_type "$dt"
    --config_file "${dt}_config.json" --data_root_dir "$root" --model_load_path "$w" --device cuda
    --batch_size "$BATCH" --num_workers "$workers" --metrics_save_filepath "$MFILE" "${extra[@]}")
  printf '(cd %q &&' "$TATR_SRC/src" > "$RUN/command.txt"; printf ' %q' "${CMD[@]}" >> "$RUN/command.txt"; echo ")" >> "$RUN/command.txt"
  { echo "# env: $ENV (torch from $BASE_ENV via _reuse_base_env.pth)"; "$PY" -V; "$PY" -m pip freeze 2>/dev/null
    echo "# base env"; "$BASE_ENV/bin/python" -m pip freeze 2>/dev/null | grep -i -E '^(torch|torchvision|numpy|scipy|pandas|pycocotools|matplotlib|pillow)=='
    echo "# table-transformer $(git -C "$TATR_SRC" rev-parse HEAD)"; echo "# nvidia-smi"; nvidia-smi -i "$CUDA_VISIBLE_DEVICES"; } > "$RUN/env.txt"
  local t0; t0=$(date +%s)
  echo "start $(date -u +%FT%TZ) step=$step n=${n:-all}" | tee -a "$RUN/log.txt"
  (cd "$TATR_SRC/src" && "${CMD[@]}") >> "$RUN/log.txt" 2>&1 || die "$step failed, see $RUN/log.txt"
  local t1; t1=$(date +%s)
  echo "end GPU phase $(date -u +%FT%TZ) wall_s=$((t1-t0))" | tee -a "$RUN/log.txt"
  if [[ "$step" == str ]]; then
    rm -f "$MFILE"
    local SC=("$PY" "$HERE/score_tsr.py" --pred "$PRED" --pool "$POOL" ${TSR_SUBSET:+--subset "$TSR_SUBSET" --seed 0})
    printf '(cd %q &&' "$TATR_SRC/src" >> "$RUN/command.txt"; printf ' %q' env E_B5_01_PRED_DIR="$PRED" "${SC[@]}" >> "$RUN/command.txt"; echo ")" >> "$RUN/command.txt"
    echo "start CPU GriTS phase $(date -u +%FT%TZ) pool=$POOL" | tee -a "$RUN/log.txt"
    (cd "$TATR_SRC/src" && "${SC[@]}") >> "$RUN/log.txt" 2>&1 || die "score_tsr failed, see $RUN/log.txt"
    echo "end CPU GriTS phase $(date -u +%FT%TZ) wall_s=$(( $(date +%s) - t1 ))" | tee -a "$RUN/log.txt"
  fi
  "$PY" -I "$HERE/summarize.py" --step "$step" --run "$RUN" --pred "$PRED" --wall-s $((t1-t0)) \
    --weights "$w" --smoke "$SMOKE" --n "${n:-all}" --tsr-subset "${TSR_SUBSET:-all}" || die "summarize"
}
for s in $STEPS; do run_step "$s"; done
