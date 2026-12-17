#!/usr/bin/env bash
# E-B8-03: DocLayout-YOLO trained on a 9% DocLayNet subset under injected label noise (see README.md).
#   bash run.sh fetch                      stream DocLayNet from Drive, keep subset-train, val-1000, test
#   bash run.sh prepare                    noisy label sets (p = 0, .1, .2, .4) -> YOLO txt, dataset yamls
#   GPU=1 P=00 bash run.sh train           train one run on physical GPU $GPU, predict and score test
#   bash run.sh summary                    table.md + plot over the four runs
# Env: EPOCHS (default 15), BATCH (default 16), RESUME=1, DAY (run-folder date, default today).
set -euo pipefail
: "${KB_ROOT:?}"; : "${DATA_ROOT:?}"
source "$KB_ROOT/experiments/E-B2-04/common.sh"   # paths, pins, write_env_txt, trim_log (E-B2-04)
die() { echo "E-B8-03 ERROR: $*" >&2; exit 1; }
info() { echo "[E-B8-03] $(date -Is) $*"; }
HERE="$KB_ROOT/experiments/E-B8-03"
EXPERIMENT_ID="E-B8-03"
PY="$ENV_YOLO/bin/python"
W="$DATA_ROOT/_work/E-B8-03"; DLN="$W/doclaynet9"
CK_ROOT="$DATA_ROOT/_checkpoints/E-B8-03"
export PIP_NO_CACHE_DIR=1 TMPDIR="$DATA_ROOT/_tmp" YOLO_AUTOINSTALL=false
LEVELS="00 10 20 40"
DRIVE="rclone --drive-root-folder-id 1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO"
STREAM_MD5=d179c5feb68744a77ea9d9e9d172d06f
EPOCHS="${EPOCHS:-15}"; WORKERS=4
BATCH="${BATCH:-16}"   # 24 (the E-B2-04 global batch) and 20 do not fit one A100-40GB; see README
DAY="${DAY:-$(date +%Y%m%d)}"
run_id() { echo "$DAY-experimenter-doclayout-yolo-noise-p$1-doclaynet9pct"; }
pval() { awk -v s="$1" 'BEGIN{printf "%.2f", s/100}'; }

cmd_fetch() {
  mkdir -p "$DLN" "$TMPDIR"
  set +e
  for i in 00 01 02 03 04 05 06 07; do
    $DRIVE --low-level-retries 50 cat "gdrive:datasets/doclaynet/E-B2-04-doclaynet-raw.tar.zst.part-$i" || exit 11
  done | tee >(md5sum > "$W/stream.md5") | zstd -d -T4 | "$PY" -I "$HERE/fetch_subset.py" --out "$DLN" --lists "$HERE"
  local rc=("${PIPESTATUS[@]}"); set -e
  [ "${rc[*]}" = "0 0 0 0" ] || die "stream failed: ${rc[*]}"
  sleep 2; grep -q "^$STREAM_MD5 " "$W/stream.md5" || die "stream md5 $(cat "$W/stream.md5") != $STREAM_MD5"
  info "fetch done, stream md5 ok"
}

cmd_prepare() {
  [ -f "$DLN/fetch_stats.json" ] || die "run fetch first"
  for P in $LEVELS; do
    local C="$W/coco_p$P"; mkdir -p "$C"
    "$PY" "$HERE/noise.py" --in "$DLN/COCO/train.json" --out "$C/train.json" --p "$(pval "$P")" --counts "$C/noise_counts.json"
    ln -sfn "$DLN/COCO/val.json" "$C/val.json"
    "$PY" "$PACK_DIR/coco_to_yolo.py" --coco-dir "$C" --png-dir "$DLN/PNG" --out "$W/yolo_p$P" --splits train val
    # train.py takes --data <name> and resolves <name>.yaml inside the package (checks.py check_file glob)
    cp "$W/yolo_p$P/doclaynet_kb.yaml" "$SRC_YOLO/doclayout_yolo/cfg/datasets/e-b8-03-p$P.yaml"
  done
  info "prepare done"
}

gpu_idle() {  # only idle contexts (below 1 GB in total, utilisation 0) on GPU $1
  local used util; IFS=, read -r used util < <(nvidia-smi -i "$1" --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits | tr -d ' ')
  [ "$used" -lt 1000 ] && [ "$util" -eq 0 ]
}

cmd_train() {
  : "${GPU:?set GPU (physical index)}"; : "${P:?set P (00 10 20 40)}"
  # Owner, 2026-12-17: GPUs 1, 3, 4; GPU 2 only once E-B6-02 has left it. Never 0, 5, 6, 7.
  case " 1 2 3 4 " in *" $GPU "*) ;; *) die "GPU $GPU not allowed (1, 3, 4; 2 after E-B6-02)";; esac
  [ -f "$SRC_YOLO/doclayout_yolo/cfg/datasets/e-b8-03-p$P.yaml" ] || die "run prepare first"
  [ -f "$W_DLY_PRETRAIN" ] || die "missing $W_DLY_PRETRAIN"
  local RUN_ID RUN_DIR CK LOG CMD_TXT
  RUN_ID="$(run_id "$P")"; RUN_DIR="$KB_ROOT/runs/$RUN_ID"; CK="$CK_ROOT/$RUN_ID"
  LOG="$CK/full_log.txt"; CMD_TXT="$RUN_DIR/command.txt"
  [ "${RESUME:-0}" = "1" ] || [ ! -e "$CK" ] || die "$CK exists; use RESUME=1 or another DAY"
  gpu_idle "$GPU" || die "GPU $GPU is not idle"
  mkdir -p "$RUN_DIR" "$CK"
  export YOLO_CONFIG_DIR="$CK/yolo_config"
  ln -sfn "$WEIGHTS_DIR/yolov8n.pt" "$SRC_YOLO/yolov8n.pt"   # AMP check file, see E-B2-04 train_yolo.sh
  unset CUDA_VISIBLE_DEVICES   # select_device() sets it from --device (physical index)
  # Hide the 'ultralytics' package from this run. E-B2-03's setup_shared_env.sh (2026-12-17) pip-installed
  # ultralytics 8.4.212 into the shared e-b2-04 venv. With it, check_amp() can unpickle yolov8n.pt and then crashes
  # (TypeError: BaseModel.predict() got an unexpected keyword argument 'visualize'). In E-B2-04 the package was absent:
  # the load raised ModuleNotFoundError, check_amp logged "checks skipped" and kept amp=True. A stub package first on
  # PYTHONPATH that raises ModuleNotFoundError restores exactly that path, without changing the shared venv.
  mkdir -p "$W/hide_ultralytics/ultralytics"
  echo 'raise ModuleNotFoundError("ultralytics hidden for E-B8-03 (see run.sh)", name="ultralytics")' \
    > "$W/hide_ultralytics/ultralytics/__init__.py"
  export PYTHONPATH="$W/hide_ultralytics${PYTHONPATH:+:$PYTHONPATH}"

  local MODEL="$W_DLY_PRETRAIN" EXTRA=()
  if [ "${RESUME:-0}" = "1" ]; then
    MODEL=$(find "$CK" -path '*/weights/last.pt' | head -n 1); [ -n "$MODEL" ] || die "no last.pt to resume"
    EXTRA=(--resume); echo "# resume $(date -Is)" >> "$CMD_TXT"
  else
    : > "$CMD_TXT"
    "$PY" "$PACK_DIR/runinfo.py" config "$RUN_DIR/config.yaml" \
      experiment="$EXPERIMENT_ID" machine=DGX run_id="$RUN_ID" \
      method="DocLayout-YOLO (YOLOv10m-doclayout)" code.repo="$DLY_REPO" code.commit="$DLY_COMMIT" code.licence=AGPL-3.0 \
      recipe.source="E-B2-04 short recipe (experiments/E-B2-04/train_yolo.sh, runs/20261213-experimenter-doclayout-yolo-short-doclaynet-train), data changed only" \
      noise.p="$(pval "$P")" noise.seed=0 noise.types='["jitter","drop","relabel"]' noise.jitter_frac=0.25 \
      noise.script=experiments/E-B8-03/noise.py noise.applied_to=train noise.counts=noise_counts.json \
      data.name=DocLayNet data.train="9% subset, seed 0, experiments/E-B8-03/subset_train_9pct_seed0.txt" \
      data.val="1000 val pages, seed 0, experiments/E-B8-03/subset_val_1000_seed0.txt (checkpoint selection only)" \
      data.test="full DocLayNet test, 4999 pages" data.yaml="$SRC_YOLO/doclayout_yolo/cfg/datasets/e-b8-03-p$P.yaml" \
      train.model=m-doclayout train.epochs="$EPOCHS" train.imgsz=1120 train.batch="$BATCH" \
      train.nbs_note="trainer accumulates to nbs=64 (accumulate=round(64/batch))" \
      train.optimizer=SGD train.lr0=0.02 train.momentum=0.9 train.warmup_epochs=3.0 train.mosaic=1.0 train.close_mosaic=10 \
      train.patience=100 train.save_period=10 train.val_period=1 train.workers="$WORKERS" train.amp=true train.seed=0 \
      train.pretrain="$W_DLY_PRETRAIN" train.pretrain_sha256=646d269f90b773d333beea7c7d8979e014fce53193ea50efee69f2ecd02d778f \
      train.amp_check_note="ultralytics hidden via PYTHONPATH stub -> check_amp skipped, amp stays true (as E-B2-04)" \
      gpus.n=1 gpus.physical="$GPU" gpus.note="CUDA_VISIBLE_DEVICES unset; --device is the physical index" \
      eval.imgsz=1120 eval.conf=0.001 eval.max_det=300 eval.split=test eval.scorer=experiments/E-B2-02/eval_coco.py \
      checkpoints="$CK"
    cp "$W/coco_p$P/noise_counts.json" "$RUN_DIR/noise_counts.json"
    cp "$W/yolo_p$P/stats.json" "$RUN_DIR/yolo_label_stats.json"
    write_env_txt "$RUN_DIR/env.txt" "$PY" "$SRC_YOLO"
  fi

  local TRAIN_CMD=( "$PY" train.py --data "e-b8-03-p$P" --model m-doclayout --epoch "$EPOCHS" --image-size 1120
    --batch-size "$BATCH" --project "$CK" --plot 1 --optimizer SGD --lr0 0.02 --pretrain "$MODEL"
    --device "$GPU" --workers "$WORKERS" "${EXTRA[@]}" )
  { echo "cd $SRC_YOLO; unset CUDA_VISIBLE_DEVICES; export YOLO_CONFIG_DIR=$YOLO_CONFIG_DIR YOLO_AUTOINSTALL=false TMPDIR=$TMPDIR PYTHONPATH=$PYTHONPATH"
    printf '%q ' "${TRAIN_CMD[@]}"; echo; } >> "$CMD_TXT"
  info "train $RUN_ID on GPU $GPU: $EPOCHS epochs, batch $BATCH"
  local T0 T1 RC; T0=$(date +%s)
  set +e; ( cd "$SRC_YOLO" && "${TRAIN_CMD[@]}" ) >> "$LOG" 2>&1; RC=$?; set -e
  T1=$(date +%s)
  echo $((T1 - T0)) >> "$CK/train_wall_seconds.txt"   # one line per launch (resumes add lines)

  local BEST RES N_EP WALL
  BEST=$(find "$CK" -path '*/weights/best.pt' | head -n 1 || true)
  RES=$(find "$CK" -name results.csv | head -n 1 || true)
  [ -n "$RES" ] && cp "$RES" "$RUN_DIR/train_results.csv"
  N_EP=0; [ -n "$RES" ] && N_EP=$(( $(wc -l < "$RES") - 1 ))
  WALL=$(awk '{s+=$1} END{print s+0}' "$CK/train_wall_seconds.txt")
  # The trainer's own final validation crashes after model.fuse() (G2L_CRM, see E-B2-04 notes); training is done when
  # results.csv has all epochs and best.pt exists.
  if [ -z "$BEST" ] || [ "$N_EP" -lt "$EPOCHS" ]; then
    trim_log "$LOG" "$RUN_DIR/log.txt"
    "$PY" "$PACK_DIR/runinfo.py" metrics "$RUN_DIR/metrics.json" --set status=failed --set exit_code="$RC" \
      --set epochs_done="$N_EP" --set train_wall_seconds="$WALL"
    die "training incomplete (exit $RC, $N_EP/$EPOCHS epochs, best.pt ${BEST:-missing}); RESUME=1 to continue"
  fi

  local P_CMD=( "$PY" "$PACK_DIR/predict_yolo.py" --weights "$BEST" --gt "$DLN/COCO/test.json" --img-dir "$DLN/PNG"
    --out "$CK/pred_test.json" --imgsz 1120 --device "$GPU" )
  printf '%q ' "${P_CMD[@]}" >> "$CMD_TXT"; echo >> "$CMD_TXT"
  local T2 T3; T2=$(date +%s)
  "${P_CMD[@]}" >> "$LOG" 2>&1 || die "prediction failed"
  local S_CMD=( "$PY" "$EVAL_COCO" --gt "$DLN/COCO/test.json" --pred "$CK/pred_test.json" --out "$CK/score_test.json"
    --method "doclayout-yolo-noise-p$P-9pct" --split test )
  printf '%q ' "${S_CMD[@]}" >> "$CMD_TXT"; echo >> "$CMD_TXT"
  "${S_CMD[@]}" >> "$LOG" 2>&1 || die "scoring failed"
  cp "$CK/score_test.json" "$RUN_DIR/score_test.json"
  T3=$(date +%s)
  local GPUH; GPUH=$(awk -v w="$WALL" 'BEGIN{printf "%.3f", w/3600}')
  "$PY" "$PACK_DIR/runinfo.py" metrics "$RUN_DIR/metrics.json" --score "test=$CK/score_test.json" \
    --set status=done --set experiment="$EXPERIMENT_ID" --set method=doclayout-yolo --set noise_p="$(pval "$P")" \
    --set epochs="$EPOCHS" --set batch="$BATCH" --set n_gpus=1 --set gpu="$GPU" --set train_exit_code="$RC" \
    --set train_wall_seconds="$WALL" --set train_gpu_hours="$GPUH" \
    --set train_gpu_hours_per_epoch="$(awk -v w="$WALL" -v e="$EPOCHS" 'BEGIN{printf "%.4f", w/3600/e}')" \
    --set eval_wall_seconds="$((T3 - T2))" --set checkpoint="$BEST"
  trim_log "$LOG" "$RUN_DIR/log.txt"
  info "done $RUN_ID: $(grep -o '"coco-map": [0-9.]*' "$RUN_DIR/score_test.json" | head -n 1)"
}

cmd_summary() {
  local OUT="$KB_ROOT/runs/$DAY-experimenter-label-noise-summary"; mkdir -p "$OUT"
  local args=(); for P in $LEVELS; do args+=( "$KB_ROOT/runs/$(run_id "$P")" ); done
  "$PY" "$HERE/summary.py" --runs "${args[@]}" \
    --full "$KB_ROOT/runs/20261213-experimenter-doclayout-yolo-short-doclaynet-train/metrics.json" --out "$OUT"
}

case "${1:-}" in
  fetch) cmd_fetch;; prepare) cmd_prepare;; train) cmd_train;; summary) cmd_summary;;
  *) die "usage: bash run.sh fetch|prepare|train|summary";;
esac
