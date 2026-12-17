#!/usr/bin/env bash
# Shared settings for E-B2-01 (probe set) and E-B2-03 (same-protocol comparison).
# The six detectors and their released inference settings.
# One venv for all six (home disk quota): experiments/E-B2-04/setup.sh SKIP_DOCLAYNET=1 SKIP_DETR=1 builds
# e-b2-04-doclayout-yolo (torch 2.4.1+cu121, DocLayout-YOLO @32a8ec27 editable), then setup_shared_env.sh adds
# transformers 4.57.6, timm 1.0.19, ultralytics 8.4.212 and the RT-DETRv2 requirements to it. The released
# methods ran on torch 2.5.1 in E-B2-02; torch differs here, which is part of the same-software protocol.
set -euo pipefail
die() { echo "E-B2-03 ERROR: $*" >&2; exit 1; }
: "${KB_ROOT:?set KB_ROOT}"; : "${DATA_ROOT:?set DATA_ROOT}"
ENVS="$DATA_ROOT/_envs"; W="$DATA_ROOT/_weights"
WORK="$DATA_ROOT/E-B2-03"
DL="$WORK/dl"
B202="$KB_ROOT/experiments/E-B2-02"; B204="$KB_ROOT/experiments/E-B2-04"
SCORER="$ENVS/E-B2-02-scorer/bin/python"
PY="$ENVS/e-b2-04-doclayout-yolo/bin/python"
# Our checkpoints, restored from Drive (catalogue ids exp-E-B2-04-doclayout-yolo, exp-E-B2-04-rtdetrv2)
OURS_YOLO_DIR="$DL/exp-E-B2-04-doclayout-yolo/_checkpoints/E-B2-04/20261213-experimenter-doclayout-yolo-short-doclaynet-train"
OURS_YOLO_PT="$OURS_YOLO_DIR/yolov10m-doclayout_doclaynet_kb_epoch15_imgsz1120_bs24_pretrain_unknown/weights/best.pt"
OURS_DETR_DIR="$DL/exp-E-B2-04-rtdetrv2/_checkpoints/E-B2-04/20261213-experimenter-rtdetrv2-r50-short-doclaynet-train"

METHODS_ALL="doclayout-yolo yolo-doclaynet aryn-deformable-detr docling-heron ours-doclayout-yolo-15ep ours-rtdetrv2-r50-12ep"

# predict_cmd METHOD GT IMG_DIR OUT GPU -> fills the array CMD. GPU is the PHYSICAL index.
# The DocLayout-YOLO fork (old Ultralytics select_device) overwrites CUDA_VISIBLE_DEVICES with its device string,
# so with CUDA_VISIBLE_DEVICES=2 and device "0" it lands on physical GPU 0 (seen on 2026-12-17). Its two methods
# therefore run with CUDA_VISIBLE_DEVICES unset and device = physical index; the others get CUDA_VISIBLE_DEVICES=GPU, cuda:0.
# Input sizes and thresholds are those of each release (E-B2-02 README "Methods"; E-B2-04 run commands).
predict_cmd() {
  local m="$1" gt="$2" img="$3" out="$4" gpu="$5" dev=cuda:0
  local FORK=(env -u CUDA_VISIBLE_DEVICES "$PY") STD=(env CUDA_VISIBLE_DEVICES="$gpu" "$PY")
  case "$m" in
    doclayout-yolo)
      CMD=("${FORK[@]}" "$B202/predict.py" --method doclayout-yolo --gt "$gt" --images "$img"
           --weights "$W/doclayout-yolo-doclaynet-docsynth/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt"
           --out "$out" --device "$gpu" --imgsz 1120 --conf 0.001 --iou 0.7 --max-det 300) ;;
    yolo-doclaynet)
      CMD=("${STD[@]}" "$B202/predict.py" --method yolo-doclaynet --gt "$gt" --images "$img"
           --weights "$W/hantian-yolo-doclaynet/yolo26l-doclaynet.pt"
           --out "$out" --device "$dev" --imgsz 1024 --conf 0.001 --iou 0.7 --max-det 300) ;;
    aryn-deformable-detr)
      CMD=("${STD[@]}" "$B202/predict.py" --method aryn-deformable-detr --gt "$gt" --images "$img"
           --weights "$W/aryn-deformable-detr-doclaynet" --out "$out" --device "$dev" --conf 0.0 --max-det 100) ;;
    docling-heron)
      CMD=("${STD[@]}" "$B202/predict.py" --method docling-heron --gt "$gt" --images "$img"
           --weights "$W/docling-layout-heron" --out "$out" --device "$dev" --conf 0.0 --max-det 300) ;;
    ours-doclayout-yolo-15ep)
      CMD=("${FORK[@]}" "$B204/predict_yolo.py" --weights "$OURS_YOLO_PT" --gt "$gt" --img-dir "$img"
           --out "$out" --imgsz 1120 --conf 0.001 --max-det 300 --device "$gpu") ;;
    ours-rtdetrv2-r50-12ep)
      CMD=("${STD[@]}" "$B204/predict_detr.py" --rtdetr-dir "$DATA_ROOT/_src/RT-DETR/rtdetrv2_pytorch"
           --config "$OURS_DETR_DIR/rtdetrv2_r50vd_doclaynet.yml" --ckpt "$OURS_DETR_DIR/best.pth" --gt "$gt" --img-dir "$img"
           --out "$out" --device "$dev" --size 640) ;;
    *) die "unknown method $m" ;;
  esac
}

# Existing DocLayNet test predictions (E-B2-02 and E-B2-04 runs), restored from Drive, for the rescoring step.
doclaynet_pred() {
  case "$1" in
    doclayout-yolo)       echo "$DL/exp-shared-predictions/_preds/E-B2-02/20261128-experimenter-doclayout-yolo-doclaynet/pred_test.json" ;;
    aryn-deformable-detr) echo "$DL/exp-shared-predictions/_preds/E-B2-02/20261128-experimenter-aryn-deformable-detr-doclaynet/pred_test.json" ;;
    docling-heron)        echo "$DL/exp-shared-predictions/_preds/E-B2-02/20261128-experimenter-docling-heron-doclaynet/pred_test.json" ;;
    yolo-doclaynet)       find "$DL/exp-E-B2-02-yolo-doclaynet" -path '*20261201-experimenter-yolo-doclaynet-doclaynet/pred_test.json' | head -1 ;;
    ours-doclayout-yolo-15ep) echo "$OURS_YOLO_DIR/pred_test.json" ;;
    ours-rtdetrv2-r50-12ep)   echo "$OURS_DETR_DIR/pred_test.json" ;;
  esac
}

# gpu_free ID: true if no process other than idle tiny contexts (<1 GB) uses the GPU.
gpu_free() {
  local used; used=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -i "$1")
  [ "$used" -lt 1024 ]
}
