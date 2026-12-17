#!/usr/bin/env bash
# E-B8-01, small version: three detectors x 16 conditions on 500 DocLayNet test pages.
#   KB_ROOT, DATA_ROOT  as in experiments/README.md
#   GPUS="1 2 3 4"      physical ids, one job each: released YOLO, our YOLO, RT-DETRv2 (first half), RT-DETRv2 (rest)
#   N=500 SEED=801      subset; SCORE_JOBS=4 parallel scorers
# Needs experiments/E-B2-04/setup.sh (both environments, released YOLO weights) and our two E-B2-04 checkpoints.
# Finished prediction and score files are reused, so it can be restarted.
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
PACK="$KB_ROOT/experiments/E-B8-01"; E24="$DATA_ROOT/_checkpoints/E-B2-04"
read -r -a G <<< "${GPUS:-1 2 3 4}"; [ "${#G[@]}" -eq 4 ] || { echo "GPUS needs 4 ids"; exit 1; }
PY_Y="$DATA_ROOT/_envs/e-b2-04-doclayout-yolo/bin/python"; PY_D="$DATA_ROOT/_envs/e-b2-04-rtdetrv2/bin/python"
W_REL="$DATA_ROOT/_weights/E-B2-04/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt"
W_OURS="$(ls "$E24"/20261213-experimenter-doclayout-yolo-short-doclaynet-train/*/weights/best.pt)"
CK_D="$E24/20261213-experimenter-rtdetrv2-r50-short-doclaynet-train"
RAW="$DATA_ROOT/doclaynet/raw"; W="$DATA_ROOT/_work/E-B8-01"; DAY="${DAY:-$(date +%Y%m%d)}"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_DEVICE_ORDER=PCI_BUS_ID
export YOLO_CONFIG_DIR="$W/yolo_config" YOLO_AUTOINSTALL=false
mkdir -p "$W/logs" "$YOLO_CONFIG_DIR"
cd "$PACK"
"$PY_D" test_degrade.py
[ -f "$W/gt/gt-skew-3.json" ] || "$PY_D" make_subset.py --gt "$RAW/COCO/test.json" --out "$W/gt" --n "${N:-500}" --seed "${SEED:-801}"
A=(--gt "$W/gt/gt-clean.json" --img-dir "$RAW/PNG" --workers "${WORKERS:-4}")
H1=(clean blur-1 blur-2 blur-3 noise-1 noise-2 noise-3 jpeg-1)
H2=(jpeg-2 jpeg-3 lowres-1 lowres-2 lowres-3 skew-1 skew-2 skew-3)
DETR=(--family detr --weights "$CK_D/best.pth" --config "$CK_D/rtdetrv2_r50vd_doclaynet.yml" --rtdetr-dir "$DATA_ROOT/_src/RT-DETR/rtdetrv2_pytorch")
T0=$(date +%s); pids=()
"$PY_Y" predict_sweep.py --family yolo --weights "$W_REL"  "${A[@]}" --out-dir "$W/doclayout-yolo-released" --device "${G[0]}" > "$W/logs/released.log" 2>&1 & pids+=($!)
"$PY_Y" predict_sweep.py --family yolo --weights "$W_OURS" "${A[@]}" --out-dir "$W/doclayout-yolo-ours"     --device "${G[1]}" > "$W/logs/ours.log" 2>&1 & pids+=($!)
"$PY_D" predict_sweep.py "${DETR[@]}" "${A[@]}" --out-dir "$W/rtdetrv2-r50-ours" --conditions "${H1[@]}" --device "${G[2]}" > "$W/logs/detr-1.log" 2>&1 & pids+=($!)
"$PY_D" predict_sweep.py "${DETR[@]}" "${A[@]}" --out-dir "$W/rtdetrv2-r50-ours" --conditions "${H2[@]}" --device "${G[3]}" > "$W/logs/detr-2.log" 2>&1 & pids+=($!)
for p in "${pids[@]}"; do wait "$p" || { echo "a prediction job failed; see $W/logs"; exit 1; }; done
echo "predictions done in $(( $(date +%s) - T0 )) s"

score() { # model condition
  local gt="$W/gt/gt-clean.json" o="$W/$1/score-$2.json"
  case "$2" in skew-*) gt="$W/gt/gt-$2.json";; esac
  [ -f "$o" ] || "$PY_D" "$KB_ROOT/experiments/E-B2-02/eval_coco.py" --gt "$gt" --pred "$W/$1/pred-$2.json" --out "$o" --method "$1" --split "test-500/$2" > "$W/logs/score-$1-$2.log" 2>&1
}
export -f score; export W PY_D KB_ROOT
MODELS=(doclayout-yolo-released doclayout-yolo-ours rtdetrv2-r50-ours)
for m in "${MODELS[@]}"; do for c in "${H1[@]}" "${H2[@]}"; do echo "$m $c"; done; done | xargs -P "${SCORE_JOBS:-4}" -n 2 bash -c 'score "$0" "$1"'

for m in "${MODELS[@]}"; do
  R="$KB_ROOT/runs/$DAY-experimenter-$m-doclaynet-degraded"; mkdir -p "$R"
  echo "== $m"; "$PY_D" score_sweep.py "$W/$m" "$m" "$R/metrics.json" "$R/table.md"
  cp "$W/gt/subset.json" "$R/"
  echo "GPUS=\"${G[*]}\" bash experiments/E-B8-01/run.sh" > "$R/command.txt"
  case $m in
    doclayout-yolo-released) py="$PY_Y"; w="$W_REL"; cat "$W/logs/released.log" > "$R/log.txt";;
    doclayout-yolo-ours) py="$PY_Y"; w="$W_OURS"; cat "$W/logs/ours.log" > "$R/log.txt";;
    *) py="$PY_D"; w="$CK_D/best.pth"; cat "$W/logs/detr-1.log" "$W/logs/detr-2.log" > "$R/log.txt";;
  esac
  { echo "experiment: E-B8-01"; echo "method: $m"; echo "tier: T2"; echo "machine: DGX"; echo "dataset: doclaynet test, ${N:-500} random pages, seed ${SEED:-801}"
    echo "weights: \"$w\""; echo "weights_sha256: $(sha256sum "$w" | cut -d' ' -f1)"
    echo "degradations: see experiments/E-B8-01/degrade.py"; echo "scorer: experiments/E-B2-02/eval_coco.py"; } > "$R/config.yaml"
  { "$py" -V; nvidia-smi | sed -n 1,4p; echo "layout-kb commit $(git -C "$KB_ROOT" rev-parse HEAD)"; "$py" -m pip freeze; } > "$R/env.txt" 2>&1
done
echo "ALL DONE in $(( $(date +%s) - T0 )) s"
