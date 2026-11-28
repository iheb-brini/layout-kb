#!/usr/bin/env bash
# E-B2-04 runner: released-checkpoint check, then the YOLO-family run, then the DETR-family run.
#   SHORT=1                 first pass: YOLO 15 epochs, DETR 12 epochs (about 6 GPU-hours each, estimate)
#   (default)               budget schedule: YOLO 40 epochs, DETR 30 epochs
#   FULL_RECIPE=1 CONFIRM_FULL=1   published schedules (500 / 72 epochs); above budget, owner go-ahead needed
#   YOLO_EPOCHS=N / DETR_EPOCHS=N  explicit epochs (e.g. after the SHORT pass measured GPU-hours per epoch)
#   STEPS="released yolo detr"     which steps to run (default all three)
#   CUDA_VISIBLE_DEVICES=0,1,2     GPUs to use (1-3). The DETR step uses 1, 2 or 4 GPUs (batch 16 must divide).
# To run both trainings at once on different GPUs, call the scripts directly in two shells, e.g.
#   CUDA_VISIBLE_DEVICES=0 bash train_yolo.sh   and   CUDA_VISIBLE_DEVICES=1,2 bash train_detr.sh
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$HERE/common.sh"

STEPS="${STEPS:-released yolo detr}"
if [ "${SHORT:-0}" = "1" ]; then info "schedule: SHORT (YOLO 15 epochs, DETR 12 epochs)"
elif [ "${FULL_RECIPE:-0}" = "1" ]; then info "schedule: FULL_RECIPE (YOLO 500 epochs, DETR 72 epochs)"
else info "schedule: budget (YOLO 40 epochs, DETR 30 epochs)"; fi
info "steps: $STEPS; CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<all, max 3>}"

failed=()
for step in $STEPS; do
  case "$step" in
    released) bash "$HERE/eval_released.sh" || failed+=(released) ;;
    yolo)     bash "$HERE/train_yolo.sh"    || failed+=(yolo) ;;
    detr)     bash "$HERE/train_detr.sh"    || failed+=(detr) ;;
    *) die "unknown step '$step' (use released, yolo, detr)" ;;
  esac
done
[ "${#failed[@]}" -eq 0 ] || die "steps failed: ${failed[*]} (each wrote its run folder under \$KB_ROOT/runs/)"
info "all steps done. Run folders: ls -d \$KB_ROOT/runs/*-experimenter-*-doclaynet-*"
