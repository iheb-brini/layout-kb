#!/usr/bin/env bash
# E-B7-03: one run on one GPU -> one run folder $KB_ROOT/runs/<YYYYMMDD>-experimenter-<name>/.
# run.sh calls this once per job; it can also be called by hand:
#   CUDA_VISIBLE_DEVICES=0 bash job.sh zs:<method>:<dataset>
#   CUDA_VISIBLE_DEVICES=0 bash job.sh ft:<dataset>:<n10|n50|all>:<d0|d1|d2>
# methods: doclayout-yolo aryn-deformable-detr docling-heron paddleocr-vl; datasets: horae-lsv2 textbite
#
# Env (all optional):
#   SHORT=1               smoke test: first SMOKE_LIMIT (20) test pages, SMOKE_EPOCHS (3) epochs; "-smoke" folders
#   INIT=doclaynet        fine-tuning start: released DocLayNet checkpoint (default) or "docsynth"
#                         (DocSynth300K-pretrained, the --pretrain of the published DocLayNet recipe)
#   EPOCHS / VAL_PERIOD   override the schedule table below (both datasets, all sizes)
#   YOLO_BATCH=8          images per step (E-B2-04: 8 per GPU); the fork accumulates gradients to nbs=64
#   YOLO_WORKERS=4        dataloader workers (train.py default)
#   ZS_BATCH=8            batch of E-B2-02 predict.py
#   LAYOUT_THRESHOLD      passed to PaddleOCR-VL (empty = pipeline defaults, as in E-B6-01)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$HERE/common.sh"

SPEC="${1:?usage: job.sh zs:<method>:<dataset> | ft:<dataset>:<n10|n50|all>:<d0|d1|d2>}"
IFS=: read -r KIND A1 A2 A3 <<< "$SPEC"
SHORT="${SHORT:-0}"
LIMIT=0; [ "$SHORT" = "1" ] && LIMIT="${SMOKE_LIMIT:-20}"
LIMIT_ARGS=(); [ "$LIMIT" != 0 ] && LIMIT_ARGS=(--limit "$LIMIT")
SMOKE=false; [ "$SHORT" = "1" ] && SMOKE=true
export CUDA_VISIBLE_DEVICES="${CUDA_VISIBLE_DEVICES:-0}"
case "$CUDA_VISIBLE_DEVICES" in *,*) die "job.sh uses one GPU: set CUDA_VISIBLE_DEVICES to one index" ;; esac
# Device: DocLayout-YOLO's select_device() writes its --device value into CUDA_VISIBLE_DEVICES
# ('cuda:0' -> '0'), so '0' sent every YOLO job to physical GPU 0 whatever the worker's GPU (two jobs OOM'd
# there on the DGX, 2026-11-28). YOLO calls get the physical index; HF and Paddle keep cuda:0 / gpu:0.
YOLO_DEV="$CUDA_VISIBLE_DEVICES"
command -v nvidia-smi >/dev/null || die "nvidia-smi not found: this job needs a GPU"
[ -x "$PY_STD" ] || die "missing $PY_STD; run experiments/E-B2-02/setup.sh"

case "$KIND" in
  zs) METHOD="$A1"; DATASET="$A2"; zs_method_settings "$METHOD"; NAME="$METHOD-$DATASET-zeroshot" ;;
  ft)
    DATASET="$A1"; SIZE="$A2"; DRAW="${A3:-d0}"
    case "$SIZE" in n10|n50) ;; all) DRAW=d0 ;; *) die "size must be n10, n50 or all" ;; esac
    case "$DRAW" in d0|d1|d2) ;; *) die "draw must be d0, d1 or d2" ;; esac
    INIT="${INIT:-doclaynet}"
    case "$INIT" in
      doclaynet) INIT_W="$W_DLY_RELEASED" ;;
      docsynth)  INIT_W="$W_DLY_PRETRAIN" ;;
      *) die "INIT must be doclaynet or docsynth" ;;
    esac
    METHOD="doclayout-yolo-ft-$INIT"; NAME="$METHOD-$DATASET-$SIZE-$DRAW" ;;
  *) die "job spec must start with zs: or ft: (got $SPEC)" ;;
esac
ds_settings "$DATASET"
[ -f "$TEST_GT" ] || die "missing $TEST_GT; run setup.sh"

RUN_ID="$(make_run_id "$NAME")"
RUN="$KB_ROOT/runs/$RUN_ID"; CK="$CKPT_ROOT/$RUN_ID"
mkdir -p "$RUN" "$CK"
LOG="$CK/full_log.txt"; CMD_TXT="$RUN/command.txt"; : > "$CMD_TXT"; : > "$CK/state.env"
cp "$MAPPING" "$RUN/"
info "$SPEC -> $RUN_ID on GPU $CUDA_VISIBLE_DEVICES (large files in $CK)"

# Print a command to command.txt, then run it.
run_cmd() { printf '%q ' "$@" >> "$CMD_TXT"; echo >> "$CMD_TXT"; "$@"; }
state() { echo "$1=$2" >> "$CK/state.env"; }

# ---------------------------------------------------------------- schedule (fine-tuning)
# Epochs are OUR choice (no published small-data recipe), chosen so that small subsets still get enough optimizer steps after the fork's warm-up of
# max(3 epochs, 100 iterations) (doclayout_yolo/engine/trainer.py line 331). Images seen per run:
# n10 4,000; n50 10,000; HORAE all ~37,800; TextBite all ~259,000. The fork validates every
# VAL_PERIOD epochs and in each of the last 10 epochs (trainer.py line 429).
if [ "$KIND" = ft ]; then
  case "$DATASET:$SIZE" in
    *:n10) EP=400; VP=20 ;;
    *:n50) EP=200; VP=10 ;;
    horae-lsv2:all) EP=100; VP=2 ;;
    textbite:all) EP=40; VP=1 ;;
  esac
  EP="${EPOCHS:-$EP}"; VP="${VAL_PERIOD:-$VP}"
  [ "$SHORT" = "1" ] && { EP="${SMOKE_EPOCHS:-3}"; VP=1; }
  if [ "$SIZE" = all ]; then TRAIN_GT="$DS_COCO/train.json"; else TRAIN_GT="$DS_COCO/train_${SIZE}_${DRAW}.json"; fi
  [ -f "$TRAIN_GT" ] || die "missing $TRAIN_GT; run setup.sh"
  N_TRAIN=$("$PY_STD" -c 'import json,sys; print(len(json.load(open(sys.argv[1]))["images"]))' "$TRAIN_GT")
  BATCH="${YOLO_BATCH:-8}"; WORKERS="${YOLO_WORKERS:-4}"
  DATA_NAME="e-b7-03_${RUN_ID//-/_}"
fi

# ---------------------------------------------------------------- config.yaml, env.txt
N_TEST=$("$PY_STD" -c 'import json,sys; print(len(json.load(open(sys.argv[1]))["images"]))' "$TEST_GT")
[ "$LIMIT" != 0 ] && [ "$LIMIT" -lt "$N_TEST" ] && N_TEST="$LIMIT"
CFG=( experiment="$EXPERIMENT_ID" tier="$TIER" machine="$MACHINE" run_id="$RUN_ID" kind="$KIND" method="$METHOD"
      dataset="$DATASET" smoke="$SMOKE" test.gt="$TEST_GT" test.pages="$N_TEST" test.split_file="experiments/E-B7-03/splits/$DATASET.json"
      mapping="experiments/E-B7-03/mapping_$DATASET.json"
      scorer="experiments/E-B2-02/eval_coco.py (pycocotools COCOeval bbox, default params, maxDets 100)"
      views='["mapped","agnostic","agnostic-blocks (HORAE only)","native (fine-tuned only)"]' )
if [ "$KIND" = zs ]; then
  CFG+=( weights="$ZS_REPO" predict_args="${ZS_ARGS[*]:-}" )
  case "$METHOD" in
    paddleocr-vl) CFG+=( predictor=experiments/E-B6-01/paddleocrvl_infer.py pipeline_version=v1
                         layout_threshold="${LAYOUT_THRESHOLD:-pipeline default}" source_labels=pp-doclayoutv2 ) ;;
    *) CFG+=( predictor=experiments/E-B2-02/predict.py batch="${ZS_BATCH:-8}" source_labels=doclaynet ) ;;
  esac
  ENV_PY="$ENVS/E-B2-02-$METHOD/bin/python"; ENV_SRC="$KB_ROOT"
  [ "$METHOD" = paddleocr-vl ] && ENV_PY="$ENV_PADDLE/bin/python"
else
  CFG+=( train.recipe="E-B2-04 train_yolo.sh: DocLayout-YOLO train.py (assets/script.sh line 17 options)"
         train.code="$DLY_REPO@$DLY_COMMIT" train.init="$INIT" train.init_weights="$INIT_W"
         train.gt="$TRAIN_GT" train.pages="$N_TRAIN" train.size="$SIZE" train.draw="$DRAW" val.gt="$DS_COCO/val.json"
         train.epochs="$EP" train.val_period="$VP" train.imgsz=1120 train.batch="$BATCH" train.nbs=64
         train.optimizer=SGD train.lr0=0.02 train.workers="$WORKERS" train.image_copies="longest side 1600 px (prep_data.py yolo-images)"
         eval.predictor=experiments/E-B2-04/predict_yolo.py eval.imgsz=1120 eval.conf=0.001 eval.max_det=300 )
  ENV_PY="$PY_YOLO"; ENV_SRC="$SRC_YOLO"
fi
"$PY_STD" "$RUNINFO" config "$RUN/config.yaml" "${CFG[@]}"
write_env_txt "$RUN/env.txt" "$ENV_PY" "$ENV_SRC"
{ echo; echo "# scorer env ($ENV_SCORER)"; "$PY_STD" -V 2>&1; "$PY_STD" -m pip freeze 2>&1; } >> "$RUN/env.txt"

# ---------------------------------------------------------------- the work (logged)
score_views() {  # score_views <source>
  run_cmd "$PY_STD" "$PACK_DIR/views.py" build --gt "$TEST_GT" --named "$CK/named.json" --mapping "$MAPPING" \
    --source "$1" --out-dir "$CK/views" "${LIMIT_ARGS[@]}"
  cp "$CK/views/view_stats.json" "$RUN/"
  local v
  for v in mapped agnostic agnostic-blocks native; do
    [ -f "$CK/views/gt_$v.json" ] || continue
    if [ "$(head -c 2 "$CK/views/pred_$v.json")" = "[]" ]; then
      echo "view $v: no predictions, not scored (eval_coco.py refuses an empty file)"
      echo "{\"status\": \"no predictions\", \"coco-map\": 0.0, \"coco-map-50\": 0.0}" > "$RUN/score_$v.json"
      continue
    fi
    run_cmd "$PY_STD" "$EVAL_COCO" --gt "$CK/views/gt_$v.json" --pred "$CK/views/pred_$v.json" \
      --out "$RUN/score_$v.json" --method "$METHOD" --split "test-$v"
  done
}

work_zs() {
  local t0 t1
  t0=$(date +%s)
  if [ "$METHOD" = paddleocr-vl ]; then
    export PADDLE_PDX_CACHE_HOME="$W/paddlex_cache"            # as E-B6-01/run.sh
    export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True
    local thr=(); [ -n "${LAYOUT_THRESHOLD:-}" ] && thr=(--layout-threshold "$LAYOUT_THRESHOLD")
    run_cmd "$ENV_PADDLE/bin/python" "$B601/paddleocrvl_infer.py" --gt-json "$DS_COCO/test_pagelist.json" \
      --images-dir "$DS_IMAGES" --out-dir "$CK/paddle" --vl-model-dir "$W_VL" --layout-model-dir "$W_LAYOUT" \
      --pipeline-version v1 --device gpu:0 "${thr[@]}" "${LIMIT_ARGS[@]}"
    t1=$(date +%s)
    cp "$CK/paddle/paddlex_pipeline_config.yaml" "$RUN/" 2>/dev/null || echo "WARNING: no paddlex_pipeline_config.yaml"
    run_cmd "$PY_STD" "$PACK_DIR/views.py" named-from-paddle --gt "$TEST_GT" --pred-dir "$CK/paddle" \
      --out "$CK/named.json" "${LIMIT_ARGS[@]}"
    score_views pp-doclayoutv2
  else
    export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1                # as E-B2-02/run.sh
    run_cmd "$ENVS/E-B2-02-$METHOD/bin/python" "$B202/predict.py" --method "$METHOD" \
      --gt "$DS_COCO/test_doclaynet_space.json" --images "$DS_IMAGES" --weights "$ZS_WEIGHTS" \
      --out "$CK/pred_doclaynet_space.json" --device "$([ "$METHOD" = doclayout-yolo ] && echo "$YOLO_DEV" || echo cuda:0)" --batch "${ZS_BATCH:-8}" "${ZS_ARGS[@]}" "${LIMIT_ARGS[@]}"
    t1=$(date +%s)
    cp "$CK/pred_doclaynet_space.json.stats.json" "$RUN/predict_stats.json"
    run_cmd "$PY_STD" "$PACK_DIR/views.py" named-from-coco --pred "$CK/pred_doclaynet_space.json" \
      --cats "$DS_COCO/test_doclaynet_space.json" --out "$CK/named.json"
    score_views doclaynet
  fi
  state predict_wall_seconds "$((t1 - t0))"
}

work_ft() {
  local t0 t1 t2 best res
  export YOLO_CONFIG_DIR="$CK/yolo_config"                        # as E-B2-04/train_yolo.sh
  run_cmd "$PY_YOLO" "$PACK_DIR/prep_data.py" yolo-set --train-coco "$TRAIN_GT" --val-coco "$DS_COCO/val.json" \
    --images "$DS_DIR/yolo/images" --labels "$DS_DIR/yolo/labels" --out "$CK/data" --yaml "$CK/data/dataset.yaml"
  # Register the dataset by name in the E-B2-04 editable clone, as E-B2-04/setup.sh does for
  # doclaynet_kb (train.py passes data=f'{args.data}.yaml'). Removed again at the end of this job.
  # UNVERIFIED: that the fork's check_file finds it there (E-B2-04 relies on the same lookup).
  cp "$CK/data/dataset.yaml" "$SRC_YOLO/doclayout_yolo/cfg/datasets/$DATA_NAME.yaml"
  cp "$CK/data/dataset.yaml" "$RUN/dataset.yaml"
  echo "cp $CK/data/dataset.yaml $SRC_YOLO/doclayout_yolo/cfg/datasets/$DATA_NAME.yaml" >> "$CMD_TXT"
  # AMP check (doclayout_yolo/utils/checks.py check_amp): the fork's download URL is github.com/doclayout_yolo/
  # assets/... (renamed from ultralytics/assets; does not exist), so the job failed with FileNotFoundError
  # 'yolov8n.pt' on the DGX, 2026-11-28. setup.sh now fetches the real file from ultralytics/assets once; it is
  # copied into cwd here. It pickles 'ultralytics' classes, so loading it raises ModuleNotFoundError, which
  # check_amp catches ("checks skipped", amp stays True). YOLO_AUTOINSTALL=false stops the fork from trying to
  # pip-install ultralytics into the venv on that error.
  [ -f "$W_YOLOV8N" ] || die "missing $W_YOLOV8N (re-run setup.sh)"
  cp "$W_YOLOV8N" "$CK/yolov8n.pt"
  export YOLO_AUTOINSTALL=false
  echo "cp $W_YOLOV8N $CK/yolov8n.pt; export YOLO_AUTOINSTALL=false" >> "$CMD_TXT"
  echo "cd $CK  # cwd of train.py: the AMP check loads yolov8n.pt from here" >> "$CMD_TXT"
  t0=$(date +%s)
  # UNVERIFIED: that the fork transfers the 11-class DocLayNet head into this dataset's nc (standard
  # Ultralytics behaviour when data has another nc); look for the "Transferred" line in log.txt.
  # Options of the published DocLayNet command (DocLayout-YOLO assets/script.sh line 17, as E-B2-04
  # train_yolo.sh) except --data, --epoch, --batch-size, --project, --device, --pretrain, --val-period.
  # --save-period -1: train.py defaults to 10, which kept a 154 MB epochNN.pt every 10 epochs (3 GB for a 200-epoch
  # run) and filled the owner's quota on the DGX, 2026-11-28. Only best.pt is used; best.pt and last.pt are still written.
  # train_nofuse.py runs train.py unchanged but keeps final_eval from fusing G2L_CRM (see that file).
  ( cd "$CK" && run_cmd "$PY_YOLO" "$PACK_DIR/train_nofuse.py" "$SRC_YOLO/train.py" --data "$DATA_NAME" --model m-doclayout --epoch "$EP" \
      --image-size 1120 --batch-size "$BATCH" --project "$CK/train" --plot 1 --optimizer SGD --lr0 0.02 \
      --pretrain "$INIT_W" --device "$YOLO_DEV" --workers "$WORKERS" --val-period "$VP" --save-period -1 )
  t1=$(date +%s)
  rm -f "$SRC_YOLO/doclayout_yolo/cfg/datasets/$DATA_NAME.yaml"
  best=$(find "$CK/train" -path '*/weights/best.pt' | head -n 1 || true)
  res=$(find "$CK/train" -name results.csv | head -n 1 || true)
  [ -n "$res" ] && cp "$res" "$RUN/train_results.csv"
  [ -n "$best" ] || { echo "no best.pt under $CK/train"; return 1; }
  state checkpoint "$best"
  run_cmd "$PY_YOLO" "$B204/predict_yolo.py" --weights "$best" --gt "$TEST_GT" --img-dir "$DS_IMAGES" \
    --out "$CK/pred_native.json" --imgsz 1120 --device "$YOLO_DEV" "${LIMIT_ARGS[@]}"
  t2=$(date +%s)
  run_cmd "$PY_STD" "$PACK_DIR/views.py" named-from-coco --pred "$CK/pred_native.json" --cats "$TEST_GT" --out "$CK/named.json"
  score_views native
  state train_wall_seconds "$((t1 - t0))"
  state predict_wall_seconds "$((t2 - t1))"
}

T_START=$(date +%s)
set +e
( set -e; if [ "$KIND" = zs ]; then work_zs; else work_ft; fi ) 2>&1 | tee "$LOG"
RC=${PIPESTATUS[0]}
set -e
WALL=$(( $(date +%s) - T_START ))
[ "$KIND" = ft ] && rm -f "$SRC_YOLO/doclayout_yolo/cfg/datasets/$DATA_NAME.yaml"
# YOLO progress bars redraw with \r, so one "line" holds a whole epoch; keep only the last redraw
# of each line before trimming, or log.txt reaches ~12 MB on TextBite all.
sed -e 's/.*\r//' "$LOG" > "$CK/log_collapsed.txt"
trim_log "$CK/log_collapsed.txt" "$RUN/log.txt"

# ---------------------------------------------------------------- metrics.json, notes.md
SCORE_ARGS=()
for v in mapped agnostic agnostic-blocks native; do
  [ -f "$RUN/score_$v.json" ] && SCORE_ARGS+=( --score "$v=$RUN/score_$v.json" )
done
SETS=( --set experiment="$EXPERIMENT_ID" --set run_id="$RUN_ID" --set kind="$( [ "$KIND" = zs ] && echo zeroshot || echo finetune )"
       --set method="$METHOD" --set dataset="$DATASET" --set smoke="$SMOKE" --set test_pages="$N_TEST"
       --set wall_seconds="$WALL" --set gpu_hours="$(awk -v w="$WALL" 'BEGIN{printf "%.3f", w/3600}')"
       --set unit=pct --set primary_view=mapped )
while IFS='=' read -r k v; do [ -n "$k" ] && SETS+=( --set "$k=$v" ); done < "$CK/state.env"
if [ "$KIND" = ft ]; then
  SETS+=( --set train_pages="$N_TRAIN" --set train_size="$SIZE" --set draw="$DRAW" --set epochs="$EP" --set init="$INIT" )
else
  SETS+=( --set train_pages=0 )
fi
if [ "$RC" -eq 0 ]; then SETS+=( --set status=done ); else SETS+=( --set status=failed --set exit_code="$RC" ); fi
"$PY_STD" "$RUNINFO" metrics "$RUN/metrics.json" ${SCORE_ARGS[@]+"${SCORE_ARGS[@]}"} "${SETS[@]}"

{
  echo "# $RUN_ID"
  echo
  echo "Experiment $EXPERIMENT_ID ($( [ "$KIND" = zs ] && echo zero-shot transfer || echo "fine-tuning, $SIZE training pages, draw $DRAW" )). Method: $METHOD. Dataset: $DATASET, test split ($N_TEST pages)."
  [ "$RC" -eq 0 ] || echo "**FAILED** with exit code $RC. See log.txt and $LOG."
  echo
  echo "## Protocol (written before the run)"
  echo "- Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters (maxDets 100). Values in percent."
  echo "- Views (experiments/E-B7-03/views.py): mapped = only the dataset classes in mapping_$DATASET.json 'mapped_gt_classes';"
  echo "  agnostic = every GT box and every predicted box as one class 'region'; agnostic-blocks (HORAE) = agnostic without"
  echo "  GT text_line and single_page; native (fine-tuned) = all dataset classes."
  if [ "$KIND" = zs ]; then
    echo "- Class mapping: our own table (mapping_$DATASET.json, copied here), not an official one. A model class mapped to a"
    echo "  list is copied once per target class. Boxes mapped to null count only in the agnostic views."
    case "$METHOD" in
      docling-heron) echo "- heron's 6 classes outside DocLayNet (Document Index, Code, Checkbox-*, Form, Key-Value Region) are dropped by E-B2-02 predict.py before any view, also the agnostic ones." ;;
      paddleocr-vl) echo "- Boxes are the layout stage (PP-DocLayoutV2) of the full PaddleOCR-VL v1 pipeline, after its per-class thresholds and NMS (as in E-B6-01); the VLM stage also runs and costs most of the time." ;;
    esac
  else
    echo "- Recipe: E-B2-04's DocLayout-YOLO fine-tune (train.py, SGD lr0 0.02, imgsz 1120), init $INIT ($INIT_W),"
    echo "  $EP epochs, val every $VP epochs on the val split, best.pt scored. Training images are copies with longest side 1600 px."
  fi
  echo
  echo "## Result vs reported"
  echo "No reported number exists for this setting; compare across the E-B7-03 runs with summarize.py."
  echo
  echo "## Surprises / problems"
  echo "-"
} > "$RUN/notes.md"
[ "$RC" -eq 0 ] || die "$SPEC failed (exit $RC); run folder $RUN"
info "done: $RUN"
