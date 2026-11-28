#!/usr/bin/env bash
# E-B7-03 runner: zero-shot transfer (4 methods x 2 datasets) and the DocLayout-YOLO data-efficiency
# curve (10 / 50 / all training pages x 2 datasets). One job per GPU at a time; each job writes one
# run folder through job.sh. Jobs are spread over the GPUs longest-first (estimated minutes below).
#
# Env (all optional):
#   SHORT=1           smoke test: every zero-shot method on the first 20 test pages, plus n10/d0
#                     fine-tuning for 3 epochs, per dataset (run folders end in -smoke)
#   STEPS             "zeroshot finetune" (default) or one of them
#   DATASETS          "horae-lsv2 textbite"
#   ZS_METHODS        "doclayout-yolo aryn-deformable-detr docling-heron paddleocr-vl"
#   SIZES             "n10 n50 all";  DRAWS "d0 d1 d2" (draws apply to n10 and n50; "all" has one)
#   INIT              doclaynet (default) | docsynth  -- start weights of the fine-tuning
#   GPUS              GPU indices, default: the first 4 that nvidia-smi lists
#   DRY_RUN=1         print the job plan and stop
# Everything else (EPOCHS, VAL_PERIOD, YOLO_BATCH, LAYOUT_THRESHOLD, ...) is passed to job.sh.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$HERE/common.sh"

STEPS="${STEPS:-zeroshot finetune}"
DATASETS="${DATASETS:-horae-lsv2 textbite}"
ZS_METHODS="${ZS_METHODS:-doclayout-yolo aryn-deformable-detr docling-heron paddleocr-vl}"
SIZES="${SIZES:-n10 n50 all}"
DRAWS="${DRAWS:-d0 d1 d2}"
if [ "${SHORT:-0}" = "1" ]; then SIZES="n10"; DRAWS="d0"; fi
export SHORT="${SHORT:-0}" INIT="${INIT:-doclaynet}"

command -v nvidia-smi >/dev/null || die "nvidia-smi not found: this pack needs GPUs"
if [ -z "${GPUS:-}" ]; then
  n=$(nvidia-smi -L | grep -c '^GPU ' || true)
  [ "$n" -ge 1 ] || die "no GPU listed by nvidia-smi -L"
  [ "$n" -le 4 ] || n=4
  GPUS="$(seq -s ' ' 0 $((n - 1)))"
fi
read -r -a GPU_LIST <<< "$GPUS"

# Estimated minutes per job on one A100 (UNVERIFIED, see README "GPU budget"); used only for ordering.
est() {
  if [ "$SHORT" = "1" ]; then case "$1" in zs:paddleocr-vl:*) echo 5 ;; *) echo 3 ;; esac; return; fi
  case "$1" in
    zs:paddleocr-vl:textbite) echo 120 ;;
    zs:paddleocr-vl:*) echo 15 ;;
    zs:*:textbite) echo 6 ;;
    zs:*) echo 3 ;;
    ft:textbite:all:*) echo 100 ;;
    ft:textbite:*) echo 15 ;;
    ft:horae-lsv2:all:*) echo 25 ;;
    ft:horae-lsv2:n50:*) echo 10 ;;
    ft:*) echo 7 ;;
  esac
}

JOBS=()
for s in $STEPS; do
  case "$s" in
    zeroshot) for d in $DATASETS; do for m in $ZS_METHODS; do JOBS+=("zs:$m:$d"); done; done ;;
    finetune)
      for d in $DATASETS; do for z in $SIZES; do
        if [ "$z" = all ]; then JOBS+=("ft:$d:all:d0"); else for r in $DRAWS; do JOBS+=("ft:$d:$z:$r"); done; fi
      done; done ;;
    *) die "unknown step $s (zeroshot, finetune)" ;;
  esac
done
[ "${#JOBS[@]}" -gt 0 ] || die "no jobs"

# Longest-first onto the least-loaded GPU.
SORTED=$(for j in "${JOBS[@]}"; do echo "$(est "$j") $j"; done | sort -k1,1nr -k2)
declare -a LOAD QUEUE
for i in "${!GPU_LIST[@]}"; do LOAD[$i]=0; QUEUE[$i]=""; done
TOTAL=0
while read -r mins job; do
  best=0
  for i in "${!GPU_LIST[@]}"; do [ "${LOAD[$i]}" -lt "${LOAD[$best]}" ] && best=$i; done
  LOAD[$best]=$(( ${LOAD[$best]} + mins )); QUEUE[$best]="${QUEUE[$best]} $job"; TOTAL=$((TOTAL + mins))
done <<< "$SORTED"

info "SHORT=$SHORT INIT=$INIT; ${#JOBS[@]} jobs, estimated $TOTAL GPU-minutes (UNVERIFIED) on GPUs ${GPU_LIST[*]}"
for i in "${!GPU_LIST[@]}"; do info "GPU ${GPU_LIST[$i]} (~${LOAD[$i]} min):${QUEUE[$i]}"; done
[ "${DRY_RUN:-0}" = "1" ] && exit 0

LOGDIR="$CKPT_ROOT/_dispatch/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$LOGDIR"
: > "$LOGDIR/failed.txt"
pids=()
for i in "${!GPU_LIST[@]}"; do
  [ -n "${QUEUE[$i]}" ] || continue
  gpu="${GPU_LIST[$i]}"
  (
    for job in ${QUEUE[$i]}; do
      echo "== $(date -u +%FT%TZ) start $job on GPU $gpu"
      if CUDA_VISIBLE_DEVICES="$gpu" bash "$HERE/job.sh" "$job"; then
        echo "== $(date -u +%FT%TZ) done $job"
      else
        echo "== $(date -u +%FT%TZ) FAILED $job"; echo "$job" >> "$LOGDIR/failed.txt"
      fi
    done
  ) > "$LOGDIR/gpu$gpu.log" 2>&1 &
  pids+=($!)
  info "GPU $gpu worker started (log $LOGDIR/gpu$gpu.log)"
done
wait "${pids[@]}" || true

"$PY_STD" "$PACK_DIR/summarize.py" --runs "$KB_ROOT/runs" $( [ "$SHORT" = 1 ] && echo --include-smoke ) | tee "$LOGDIR/summary.md"
if [ -s "$LOGDIR/failed.txt" ]; then
  die "failed jobs: $(tr '\n' ' ' < "$LOGDIR/failed.txt") (each wrote a run folder with status failed; logs in $LOGDIR)"
fi
info "all ${#JOBS[@]} jobs done. Table above is also in $LOGDIR/summary.md"
