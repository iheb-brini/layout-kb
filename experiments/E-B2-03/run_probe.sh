#!/usr/bin/env bash
# E-B2-01: the six detectors on the 60-page probe set (no ground truth; predictions, overlays, timing, memory).
#   GPUS="2 3" bash run_probe.sh        (methods are split over the GPUs, one after another on each)
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
read -r -a G <<< "${GPUS:-2 3}"
DAY="${DAY:-$(date +%Y%m%d)}"
RUN="$KB_ROOT/runs/$DAY-experimenter-detectors-probe"; mkdir -p "$RUN"
DLN_GT="$DL/doclaynet-test-gt/doclaynet/raw/COCO/test.json"
[ -f "$DLN_GT" ] || die "DocLayNet test.json missing (categories source)"
PROBE_JSON="$WORK/probe_dln.json"
python3 "$HERE/make_image_coco.py" --images "$KB_ROOT/probe/pages" --categories-from "$DLN_GT" --out "$PROBE_JSON"

# split the six methods over the GPUs, slow transformer models first
A="doclayout-yolo yolo-doclaynet ours-doclayout-yolo-15ep"; B="aryn-deformable-detr docling-heron ours-rtdetrv2-r50-12ep"
if [ "${#G[@]}" -ge 2 ]; then
  bash "$HERE/predict.sh" probe "$PROBE_JSON" "$KB_ROOT/probe/pages" "${G[0]}" "$A" & P1=$!
  bash "$HERE/predict.sh" probe "$PROBE_JSON" "$KB_ROOT/probe/pages" "${G[1]}" "$B" & P2=$!
  wait $P1; wait $P2
else
  bash "$HERE/predict.sh" probe "$PROBE_JSON" "$KB_ROOT/probe/pages" "${G[0]}" "$A $B"
fi

python3 "$HERE/probe_report.py" --coco "$PROBE_JSON" --images "$KB_ROOT/probe/pages" --preds "$WORK/preds/probe" \
  --manifest "$KB_ROOT/probe/manifest.csv" --run "$RUN" --conf 0.3
for m in $METHODS_ALL; do echo "## $m"; cat "$WORK/preds/probe/$m/command.txt"; done > "$RUN/command.txt"
{ echo "## date"; date -Is; echo "## host"; hostname; nvidia-smi | sed -n 1,12p
  echo "## kb commit"; git -C "$KB_ROOT" rev-parse HEAD
  echo "## shared detector venv"; "$PY" -m pip freeze | grep -iE "^(torch|torchvision|transformers|ultralytics|doclayout|timm|numpy)=="
  echo "## RT-DETR commit"; git -C "$DATA_ROOT/_src/RT-DETR" rev-parse HEAD; } > "$RUN/env.txt" 2>&1
cat > "$RUN/config.yaml" <<EOF
experiment: E-B2-01
machine: DGX (A100 40GB), GPUs ${G[*]}
data: probe set, 60 pages (probe/pages, probe/manifest.csv); no ground truth
methods:
  doclayout-yolo: released DocLayNet checkpoint (juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained @51b2c54a), imgsz 1120, conf 0.001, iou 0.7, max_det 300
  yolo-doclaynet: hantian/yolo-doclaynet YOLO26-L @49b97586, imgsz 1024, conf 0.001, iou 0.7, max_det 300
  aryn-deformable-detr: Aryn/deformable-detr-DocLayNet @d5503a90, shortest edge 800 / longest 1333, threshold 0, top 100
  docling-heron: docling-project/docling-layout-heron @8f39ad3c, 640x640, threshold 0, max 300
  ours-doclayout-yolo-15ep: E-B2-04 DocLayout-YOLO fine-tuned 15 epochs on DocLayNet (best.pt), imgsz 1120, conf 0.001, max_det 300
  ours-rtdetrv2-r50-12ep: E-B2-04 RT-DETRv2-R50 fine-tuned 12 epochs on DocLayNet (best.pth), 640x640
code: experiments/E-B2-03 (predict.sh, probe_report.py) calling experiments/E-B2-02/predict.py and experiments/E-B2-04/predict_{yolo,detr}.py
counting_threshold: 0.3 (counts and drawings only; prediction files keep all boxes)
timing: wall time per method over 60 pages including model load; whole-GPU memory sampled every 1 s, peak minus idle
EOF
echo "E-B2-01 done: $RUN"
