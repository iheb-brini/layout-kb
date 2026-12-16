#!/usr/bin/env bash
# E-B1-02: COCO mAP on DocLayNet val ground truth scored against perturbed copies of itself. CPU only.
#   KB_ROOT, DATA_ROOT  as in experiments/README.md;  PY=python with numpy and pycocotools;  JOBS=8 parallel scorers
# Finished conditions are reused, so it can be restarted.
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
PY="${PY:-python3}"; W="$DATA_ROOT/_work/E-B1-02"; GT="$DATA_ROOT/doclaynet/raw/COCO/val.json"
R="$KB_ROOT/runs/${DAY:-$(date +%Y%m%d)}-experimenter-coco-map-behaviour-doclaynet-val"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p "$W/full" "$W/check" "$R"; cd "$KB_ROOT/experiments/E-B1-02"
T0=$(date +%s)
"$PY" test_perturb.py
"$PY" run_checks.py --gt "$GT" --out "$W/full" --jobs "${JOBS:-8}"
# the shared scorer, reading files, must agree with the in-memory scoring
for c in base jitter-px-3; do
  [ -f "$W/check/pred-$c.json" ] || "$PY" run_checks.py --gt "$GT" --out "$W/check" --jobs 1 --conditions "$c" --dump "$c"
  "$PY" ../E-B2-02/eval_coco.py --gt "$GT" --pred "$W/check/pred-$c.json" --out "$W/check/eval_coco-$c.json" --split val
done
"$PY" summarize.py "$W/full" "$W/check" "$R"
{ echo "experiment: E-B1-02"; echo "tier: T0"; echo "machine: DGX, CPU only"; echo "dataset: doclaynet val, 6489 pages, 99816 boxes"
  echo "gt_sha256: $(sha256sum "$GT" | cut -d' ' -f1)"; echo "perturbations: experiments/E-B1-02/perturb.py"
  echo "scorer: pycocotools COCOeval bbox, default parameters"; } > "$R/config.yaml"
echo "JOBS=${JOBS:-8} bash experiments/E-B1-02/run.sh" > "$R/command.txt"
{ "$PY" -V; "$PY" -m pip list 2>/dev/null | grep -i -E "numpy|pycocotools"; echo "layout-kb commit $(git -C "$KB_ROOT" rev-parse HEAD)"; } > "$R/env.txt"
echo "ALL DONE in $(( $(date +%s) - T0 )) s"
