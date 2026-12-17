#!/usr/bin/env bash
# E-B8-02: attribution maps for DocLayout-YOLO (released) and RT-DETRv2 (ours, 12 ep) on the probe set.
#   GPU=1 bash run.sh      (physical GPU index; venv and weights from experiments/E-B2-03/setup_shared_env.sh)
set -euo pipefail
: "${KB_ROOT:?}"; : "${DATA_ROOT:?}"; GPU="${GPU:?set GPU}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$KB_ROOT/experiments/E-B2-03/common.sh"
DAY="${DAY:-$(date +%Y%m%d)}"; RUN="$KB_ROOT/runs/$DAY-experimenter-attribution-maps-probe"; OUT="$DATA_ROOT/E-B8-02"
mkdir -p "$RUN" "$OUT"
gpu_free "$GPU" || die "GPU $GPU busy"
export YOLO_OFFLINE=1 YOLO_CONFIG_DIR="$WORK/yolo_config"
CMD1=(env -u CUDA_VISIBLE_DEVICES "$PY" "$HERE/attribution.py" --model yolo --device "$GPU"
      --weights "$W/doclayout-yolo-doclaynet-docsynth/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt"
      --pages "$KB_ROOT/probe/pages" --out "$OUT/yolo")
CMD2=(env CUDA_VISIBLE_DEVICES="$GPU" "$PY" "$HERE/attribution.py" --model detr --rtdetr-dir "$DATA_ROOT/_src/RT-DETR/rtdetrv2_pytorch"
      --config "$OURS_DETR_DIR/rtdetrv2_r50vd_doclaynet.yml" --ckpt "$OURS_DETR_DIR/best.pth" --pages "$KB_ROOT/probe/pages" --out "$OUT/detr")
{ printf '%q ' "${CMD1[@]}"; echo; printf '%q ' "${CMD2[@]}"; echo; } > "$RUN/command.txt"
{ "${CMD1[@]}"; "${CMD2[@]}"; } 2>&1 | tee "$RUN/log.txt"
python3 "$HERE/report.py" --pages "$KB_ROOT/probe/pages" --yolo "$OUT/yolo" --detr "$OUT/detr" --manifest "$KB_ROOT/probe/manifest.csv" --run "$RUN"
{ echo "## date"; date -Is; hostname; nvidia-smi | sed -n 1,12p; echo "## kb commit"; git -C "$KB_ROOT" rev-parse HEAD
  "$PY" -m pip freeze | grep -iE "^(torch|torchvision|numpy|opencv-python)=="; echo "## RT-DETR"; git -C "$DATA_ROOT/_src/RT-DETR" rev-parse HEAD; } > "$RUN/env.txt" 2>&1
cat > "$RUN/config.yaml" <<EOF
experiment: E-B8-02
machine: DGX A100, GPU $GPU
data: probe set, 60 pages, no ground truth; regions = each model's own kept boxes (score >= 0.3)
cnn: DocLayout-YOLO released DocLayNet checkpoint (juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained @51b2c54a), imgsz 1120, iou 0.7
transformer: our RT-DETRv2-R50 12 epochs on DocLayNet (E-B2-04 best.pth), 640x640
maps:
  eigencam: first right singular vector of the uncentred C x HW activation matrix at the detection-head input (YOLO P3-P5; RT-DETRv2 hybrid-encoder outputs), sign so that the map sums positive, ReLU, per-level max-normalised, averaged over levels, mapped back to page pixels
  decoder_attention: RT-DETRv2 last decoder layer cross-attention sampling locations x softmax weights (all heads, levels, points), splatted and Gaussian-blurred (sigma 1% of the page diagonal), score-weighted sum over kept queries (query kept if its max class sigmoid >= 0.3)
measures: mass_in_boxes, area_in_boxes, lift = mass/area, pointing game, own_box_mass (decoder attention)
method_fixed: 2026-12-17 in experiments/E-B8-02/README.md before the run
EOF
echo "E-B8-02 done: $RUN"
