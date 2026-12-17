#!/usr/bin/env bash
# E-B2-04, YOLO family: DocLayout-YOLO fine-tuned on DocLayNet from the DocSynth300K-pretrained weights,
# with the published command (DocLayout-YOLO assets/script.sh line 17):
#   python train.py --data doclaynet --model m-doclayout --epoch 500 --image-size 1120 --batch-size 64 \
#     --project public_dataset/doclaynet --plot 1 --optimizer SGD --lr0 0.02 --pretrain doclayout_yolo_docsynth300k_imgsz1600.pt
# Differences, all recorded in config.yaml and notes.md: --data (our converted copy), --project (checkpoint dir),
# --device (visible GPUs, as physical ids: see YOLO_DEVICES in common.sh), --epoch (schedule below) and --batch-size (8 per GPU, as in the paper's 8 x 8).
#
# Schedules: SHORT=1 -> 15 epochs (first pass, ~6 GPU-h estimate); default -> 40 epochs;
#            FULL_RECIPE=1 CONFIRM_FULL=1 -> 500 epochs (published; far above the 40 GPU-h budget).
#            YOLO_EPOCHS=N overrides all three.
# GPUs: CUDA_VISIBLE_DEVICES (1-3 GPUs). Evaluation of best.pt on DocLayNet val and test follows training.
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

[ -f "$ENV_YOLO/.e-b2-04-ok" ] || die "run setup.sh first ($ENV_YOLO missing)"
[ -f "$W_DLY_PRETRAIN" ] || die "missing $W_DLY_PRETRAIN; run setup.sh"
[ -f "$SRC_YOLO/doclayout_yolo/cfg/datasets/doclaynet_kb.yaml" ] || die "dataset yaml not registered; run setup.sh"
find_doclaynet
detect_gpus
PY="$ENV_YOLO/bin/python"

if [ -n "${YOLO_EPOCHS:-}" ]; then EPOCHS="$YOLO_EPOCHS"; SCHED="custom"
elif [ "${FULL_RECIPE:-0}" = "1" ]; then
  [ "${CONFIRM_FULL:-0}" = "1" ] || die "FULL_RECIPE=1 (500 epochs) is estimated far above the 40 GPU-hour budget; set CONFIRM_FULL=1 only with the owner's go-ahead"
  EPOCHS=500; SCHED="full"
elif [ "${SHORT:-0}" = "1" ]; then EPOCHS=15; SCHED="short"
else EPOCHS=40; SCHED="budget"; fi

PER_GPU="${YOLO_BATCH_PER_GPU:-8}"           # paper/README: 8 GPUs, 8 images per device
BATCH=$((PER_GPU * N_GPUS))                  # global batch; the trainer splits it across GPUs
WORKERS="${YOLO_WORKERS:-4}"                 # train.py default
METHOD="doclayout-yolo"; [ "$SCHED" = "budget" ] || METHOD="doclayout-yolo-$SCHED"
# SCORE_ONLY_RUN=<run id>: skip training and only predict + score an existing run's best.pt (used when training
# finished but the trainer's own final validation crashed, 2026-12-14: G2L_CRM.dilated_conv reads dcv.bn, which
# model.fuse() deletes; doclayout_yolo/nn/modules/g2l_crm.py line 36). pred_<split>.json files already in the
# checkpoint folder are reused, so val and test can be predicted on two GPUs beforehand.
if [ -n "${SCORE_ONLY_RUN:-}" ]; then
  RUN_ID="$SCORE_ONLY_RUN"; RUN_DIR="$KB_ROOT/runs/$RUN_ID"; CK="$CKPT_ROOT/$RUN_ID"
  [ -d "$RUN_DIR" ] && [ -d "$CK" ] || die "no run $RUN_ID"
  LOG="$CK/full_log.txt"; CMD_TXT="$RUN_DIR/command.txt"
  echo "# score-only $(date -Is): SCORE_ONLY_RUN=$RUN_ID" >> "$CMD_TXT"
else
RUN_ID="$(make_run_id "$METHOD" train)"
RUN_DIR="$KB_ROOT/runs/$RUN_ID"; CK="$CKPT_ROOT/$RUN_ID"
mkdir -p "$RUN_DIR" "$CK"
LOG="$CK/full_log.txt"; CMD_TXT="$RUN_DIR/command.txt"; : > "$CMD_TXT"
fi
export YOLO_CONFIG_DIR="$CK/yolo_config"     # keep Ultralytics settings out of $HOME (doclayout_yolo/utils/__init__.py)

# AMP check file (fix found on the DGX, 2026-12-11). check_amp() (doclayout_yolo/utils/checks.py) calls
# YOLO("yolov8n.pt") relative to the cwd ($SRC_YOLO). The fork's download URL is broken
# (github.com/doclayout_yolo/assets) and only download errors are caught, so without the file training dies with
# FileNotFoundError under DDP. Pinned file (Ultralytics AGPL-3.0, research use):
#   https://github.com/ultralytics/assets/releases/download/v8.1.0/yolov8n.pt  6,534,387 B
#   sha256 31e20dde3def09e2cf938c7be6fe23d9150bbbe503982af13345706515f2ef95 (computed 2026-12-11; GitHub lists no digest)
# The file pickles ultralytics.* classes, which the fork cannot import, so check_amp logs "checks skipped" and keeps
# amp=True (same outcome as upstream offline). YOLO_AUTOINSTALL=false stops the fork from pip-installing
# 'ultralytics' into the environment at that point (doclayout_yolo/nn/tasks.py torch_safe_load).
W_YOLOV8N="$WEIGHTS_DIR/yolov8n.pt"
W_YOLOV8N_SHA=31e20dde3def09e2cf938c7be6fe23d9150bbbe503982af13345706515f2ef95
if [ ! -f "$W_YOLOV8N" ]; then
  curl -fsSL -o "$W_YOLOV8N.part" https://github.com/ultralytics/assets/releases/download/v8.1.0/yolov8n.pt \
    && mv "$W_YOLOV8N.part" "$W_YOLOV8N" || die "download of yolov8n.pt failed"
fi
echo "$W_YOLOV8N_SHA  $W_YOLOV8N" | sha256sum -c --quiet - || die "sha256 mismatch for $W_YOLOV8N"
ln -sfn "$W_YOLOV8N" "$SRC_YOLO/yolov8n.pt"
export YOLO_AUTOINSTALL=false
if [ -z "${SCORE_ONLY_RUN:-}" ]; then
info "run $RUN_ID: $EPOCHS epochs, $N_GPUS GPU(s) [$CUDA_VISIBLE_DEVICES], batch $BATCH; checkpoints in $CK"

"$PY" "$PACK_DIR/runinfo.py" config "$RUN_DIR/config.yaml" \
  experiment="$EXPERIMENT_ID" tier="$TIER" machine="$MACHINE" run_id="$RUN_ID" \
  method="DocLayout-YOLO (YOLOv10m-doclayout)" family=YOLO schedule="$SCHED" \
  code.repo="$DLY_REPO" code.commit="$DLY_COMMIT" code.licence=AGPL-3.0 \
  recipe.source="https://github.com/opendatalab/DocLayout-YOLO/blob/$DLY_COMMIT/assets/script.sh#L17" \
  recipe.published_epochs=500 recipe.published_batch=64 recipe.published_gpus=8 \
  data.name=DocLayNet data.yaml="$DLN_YOLO/doclaynet_kb.yaml" data.train=train data.val=val data.test=test \
  train.model=m-doclayout train.epochs="$EPOCHS" train.imgsz=1120 train.batch="$BATCH" train.batch_per_gpu="$PER_GPU" \
  train.nbs_note="trainer accumulates to nbs=64 (trainer.py: accumulate=round(nbs/batch))" \
  train.optimizer=SGD train.lr0=0.02 train.momentum=0.9 train.warmup_epochs=3.0 train.mosaic=1.0 \
  train.patience=100 train.save_period=10 train.val_period=1 train.workers="$WORKERS" train.amp=true train.seed=0 \
  train.pretrain="$W_DLY_PRETRAIN" train.pretrain_sha256=646d269f90b773d333beea7c7d8979e014fce53193ea50efee69f2ecd02d778f \
  train.amp_check_file="$W_YOLOV8N" train.amp_check_file_sha256="$W_YOLOV8N_SHA" \
  train.amp_check_note="fork cannot unpickle ultralytics yolov8n.pt -> check_amp skipped, amp stays true; YOLO_AUTOINSTALL=false" \
  gpus.n="$N_GPUS" gpus.cuda_visible_devices="$CUDA_VISIBLE_DEVICES" \
  eval.imgsz=1120 eval.conf=0.001 eval.max_det=300 eval.splits='["val","test"]' eval.scorer=experiments/E-B2-02/eval_coco.py \
  checkpoints="$CK"
write_env_txt "$RUN_DIR/env.txt" "$PY" "$SRC_YOLO"

# ---------------------------------------------------------------- train
TRAIN_CMD=( "$PY" train.py --data doclaynet_kb --model m-doclayout --epoch "$EPOCHS" --image-size 1120
  --batch-size "$BATCH" --project "$CK" --plot 1 --optimizer SGD --lr0 0.02 --pretrain "$W_DLY_PRETRAIN"
  --device "$YOLO_DEVICES" --workers "$WORKERS" )
{ echo "cd $SRC_YOLO"; echo "ln -sfn $W_YOLOV8N $SRC_YOLO/yolov8n.pt"; echo "export CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES YOLO_CONFIG_DIR=$YOLO_CONFIG_DIR YOLO_AUTOINSTALL=false";printf '%q ' "${TRAIN_CMD[@]}"; echo; } >> "$CMD_TXT"
T0=$(date +%s)
set +e
( cd "$SRC_YOLO" && "${TRAIN_CMD[@]}" ) 2>&1 | tee "$LOG"
RC=${PIPESTATUS[0]}
set -e
T1=$(date +%s)
WALL=$((T1 - T0))
else
  # training wall time from the failed run's metrics.json; the trainer's results.csv proves all epochs finished
  WALL=$("$PY" -c 'import json,sys; print(json.load(open(sys.argv[1]))["train_wall_seconds"])' "$RUN_DIR/metrics.json")
  RC=0; T1=$(date +%s)
  # GPU count of the training, not of this scoring call (config.yaml gpus.n)
  N_GPUS=$(awk '/^gpus:/{g=1;next} g&&/^[^ ]/{g=0} g&&/^ *n:/{print $2; exit}' "$RUN_DIR/config.yaml")
  [ -n "$N_GPUS" ] || die "gpus.n not found in $RUN_DIR/config.yaml"
  BATCH=$((PER_GPU * N_GPUS))
  info "score-only for $RUN_ID (training wall $WALL s)"
fi

BEST=$(find "$CK" -path '*/weights/best.pt' | head -n 1 || true)
RES_CSV=$(find "$CK" -name results.csv | head -n 1 || true)
[ -n "$RES_CSV" ] && cp "$RES_CSV" "$RUN_DIR/train_results.csv"
if [ "$RC" -ne 0 ] || [ -z "$BEST" ]; then
  trim_log "$LOG" "$RUN_DIR/log.txt"
  "$PY" "$PACK_DIR/runinfo.py" metrics "$RUN_DIR/metrics.json" --set status=failed --set exit_code="$RC" \
    --set train_wall_seconds="$WALL" --set n_gpus="$N_GPUS"
  printf '# %s\n\nTraining FAILED (exit code %s, best.pt %s). See log.txt and %s.\n' "$RUN_ID" "$RC" "${BEST:-missing}" "$LOG" > "$RUN_DIR/notes.md"
  die "training failed (exit $RC); run folder $RUN_DIR"
fi

# ---------------------------------------------------------------- predict + score (val and test)
SCORE_ARGS=()
for s in val test; do
  P_CMD=( "$PY" "$PACK_DIR/predict_yolo.py" --weights "$BEST" --gt "$DLN_COCO/$s.json" --img-dir "$DLN_PNG"
    --out "$CK/pred_$s.json" --imgsz 1120 --device "$YOLO_DEVICE0" )
  if [ -n "${SCORE_ONLY_RUN:-}" ] && [ -s "$CK/pred_$s.json" ]; then
    info "reusing $CK/pred_$s.json"
  else
    printf '%q ' "${P_CMD[@]}" >> "$CMD_TXT"; echo >> "$CMD_TXT"
    "${P_CMD[@]}" 2>&1 | tee -a "$LOG"
  fi
  score_preds "$PY" "$DLN_COCO/$s.json" "$CK/pred_$s.json" "$CK/score_$s.json" "$LOG"
  [ -f "$CK/score_$s.json" ] && cp "$CK/score_$s.json" "$RUN_DIR/score_$s.json"
  SCORE_ARGS+=( --score "$s=$CK/score_$s.json" )
done
T2=$(date +%s)

GPUH=$(awk -v w="$WALL" -v n="$N_GPUS" 'BEGIN{printf "%.3f", w*n/3600}')
GPUH_EP=$(awk -v w="$WALL" -v n="$N_GPUS" -v e="$EPOCHS" 'BEGIN{printf "%.4f", w*n/3600/e}')
"$PY" "$PACK_DIR/runinfo.py" metrics "$RUN_DIR/metrics.json" "${SCORE_ARGS[@]}" \
  --set status=done --set experiment="$EXPERIMENT_ID" --set method=doclayout-yolo --set schedule="$SCHED" \
  --set epochs="$EPOCHS" --set n_gpus="$N_GPUS" --set train_wall_seconds="$WALL" \
  --set train_gpu_hours="$GPUH" --set train_gpu_hours_per_epoch="$GPUH_EP" \
  --set eval_wall_seconds="$((T2 - T1))" --set checkpoint="$BEST"
trim_log "$LOG" "$RUN_DIR/log.txt"

cat > "$RUN_DIR/notes.md" <<EOF
# $RUN_ID

Experiment $EXPERIMENT_ID, DocLayout-YOLO fine-tuned on DocLayNet train, scored on DocLayNet val and test
with COCO mAP@[.5:.95] (experiments/E-B2-02/eval_coco.py). Schedule: $SCHED ($EPOCHS epochs).

## What differs from the published recipe
- Epochs: $EPOCHS instead of 500 (assets/script.sh line 17), to fit the 40 GPU-hour budget. The LR schedule
  (linear decay to lr0*lrf over the run) and close_mosaic=10 are therefore compressed.
- GPUs: $N_GPUS x A100 (sized for 32 GB) instead of 8 x A100; batch $BATCH ($PER_GPU per GPU); the trainer
  accumulates gradients to nbs=64, so the effective batch is near the published 64.
- Data: our own YOLO conversion of the official DocLayNet COCO files (coco_to_yolo.py), not the prepared
  juliozhao/doclayout-yolo-DocLayNet copy. The paper lists 69,103/6,480/4,994 pages; the DocLayNet README lists
  69,375/6,489/4,999. We use all official pages.
- Evaluation split: the paper evaluates on the DocLayNet **validation** set (arXiv 2410.12628, Sec. 5.1); we report
  val (comparable) and test (the experiment's target). Scoring is pycocotools-style via eval_coco.py on
  predictions from predict_yolo.py (imgsz 1120, conf 0.001, max_det 300), not the trainer's built-in val.

## Cost
Training wall time ${WALL} s on $N_GPUS GPU(s) = ${GPUH} GPU-hours (${GPUH_EP} per epoch).

## Reported numbers to compare (fill from read_paper leads, not here)
-

## Surprises / problems
-
EOF
if [ -n "${SCORE_ONLY_RUN:-}" ]; then cat >> "$RUN_DIR/notes.md" <<EOF
- All $EPOCHS epochs trained, but the trainer's final validation crashed (AttributeError: 'Conv' object has no
  attribute 'bn' in G2L_CRM.dilated_conv after model.fuse()). best.pt and last.pt were saved; scoring was then run
  with SCORE_ONLY_RUN (predict_yolo.py does not hit the bug). eval_wall_seconds covers only the scoring call.
EOF
fi
info "done: $RUN_DIR (checkpoints and predictions in $CK)"
