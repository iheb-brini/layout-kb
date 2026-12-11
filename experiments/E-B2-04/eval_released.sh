#!/usr/bin/env bash
# E-B2-04, step 0 (cheap, no training): score the released DocLayout-YOLO DocLayNet checkpoint
# (HF juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained) on DocLayNet val and test with the same
# predict + score path as our own runs. HANDOVER 8.6 step 3: reproduce with released weights first.
# This also checks the prediction/scoring pipeline before any GPU-hours go into training.
# Uses the first visible GPU only.
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

[ -f "$ENV_YOLO/.e-b2-04-ok" ] || die "run setup.sh first"
[ -f "$W_DLY_RELEASED" ] || die "missing $W_DLY_RELEASED; run setup.sh"
find_doclaynet
detect_gpus
PY="$ENV_YOLO/bin/python"
METHOD="doclayout-yolo-released"
RUN_ID="$(make_run_id "$METHOD" eval)"
RUN_DIR="$KB_ROOT/runs/$RUN_ID"; CK="$CKPT_ROOT/$RUN_ID"
mkdir -p "$RUN_DIR" "$CK"
LOG="$CK/full_log.txt"; CMD_TXT="$RUN_DIR/command.txt"; : > "$CMD_TXT"
export YOLO_CONFIG_DIR="$CK/yolo_config"

"$PY" "$PACK_DIR/runinfo.py" config "$RUN_DIR/config.yaml" \
  experiment="$EXPERIMENT_ID" tier="$TIER" machine="$MACHINE" run_id="$RUN_ID" \
  method="DocLayout-YOLO released DocLayNet checkpoint" family=YOLO \
  code.repo="$DLY_REPO" code.commit="$DLY_COMMIT" \
  weights.repo=juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained \
  weights.revision=51b2c54a642013022382c3d2bd76e84b07656b4a \
  weights.sha256=0ddfc7f411ec23aab661091ca8da6b25abe7bdce6afa3a515811c92d7ccfb1db weights.licence_on_card=apache-2.0 \
  eval.imgsz=1120 eval.conf=0.001 eval.max_det=300 eval.splits='["val","test"]' eval.scorer=experiments/E-B2-02/eval_coco.py
write_env_txt "$RUN_DIR/env.txt" "$PY" "$SRC_YOLO"

T0=$(date +%s)
SCORE_ARGS=()
for s in val test; do
  P_CMD=( "$PY" "$PACK_DIR/predict_yolo.py" --weights "$W_DLY_RELEASED" --gt "$DLN_COCO/$s.json" --img-dir "$DLN_PNG"
    --out "$CK/pred_$s.json" --imgsz 1120 --device "$YOLO_DEVICE0" )
  printf '%q ' "${P_CMD[@]}" >> "$CMD_TXT"; echo >> "$CMD_TXT"
  "${P_CMD[@]}" 2>&1 | tee -a "$LOG"
  score_preds "$PY" "$DLN_COCO/$s.json" "$CK/pred_$s.json" "$CK/score_$s.json" "$LOG"
  [ -f "$CK/score_$s.json" ] && cp "$CK/score_$s.json" "$RUN_DIR/score_$s.json"
  SCORE_ARGS+=( --score "$s=$CK/score_$s.json" )
done
WALL=$(( $(date +%s) - T0 ))
"$PY" "$PACK_DIR/runinfo.py" metrics "$RUN_DIR/metrics.json" "${SCORE_ARGS[@]}" \
  --set status=done --set experiment="$EXPERIMENT_ID" --set method=doclayout-yolo-released \
  --set eval_wall_seconds="$WALL" --set gpu_hours="$(awk -v w="$WALL" 'BEGIN{printf "%.3f", w/3600}')"
trim_log "$LOG" "$RUN_DIR/log.txt"
cat > "$RUN_DIR/notes.md" <<EOF
# $RUN_ID

Released DocLayout-YOLO DocLayNet checkpoint, no training. Same prediction (predict_yolo.py, imgsz 1120,
conf 0.001, max_det 300) and scorer (eval_coco.py) as the training runs of $EXPERIMENT_ID.
The DocLayout-YOLO README reports this checkpoint at AP50 93.4 / mAP 79.7 on DocLayNet, and the paper says the
validation set is used for evaluation (arXiv 2410.12628, Sec. 5.1): compare against our **val** score.
Entering the reported number as a result row is a read_paper task, not this run's.

## Surprises / problems
-
EOF
info "done: $RUN_DIR"
