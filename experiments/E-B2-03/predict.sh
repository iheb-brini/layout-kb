#!/usr/bin/env bash
# Run detectors one after another on one GPU over a COCO-described image set.
#   bash predict.sh DATASET GT_JSON IMG_DIR GPU "method1 method2 ..."   [LIMIT=N]
# Writes $DATA_ROOT/E-B2-03/preds/<DATASET>/<method>/pred.json (+ .stats.json), run.json (wall time,
# images, peak GPU memory above the idle baseline) and log.txt. A method with run.json is skipped.
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
DS="$1"; GT="$2"; IMG="$3"; GPU="$4"; METHODS="${5:-$METHODS_ALL}"; LIMIT="${LIMIT:-0}"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 YOLO_AUTOINSTALL=false YOLO_OFFLINE=1
export YOLO_CONFIG_DIR="$WORK/yolo_config"
mkdir -p "$YOLO_CONFIG_DIR"
for m in $METHODS; do
  OUT="$WORK/preds/$DS/$m"; mkdir -p "$OUT"
  [ -f "$OUT/run.json" ] && { echo "[$DS/$m] done, skipped"; continue; }
  gpu_free "$GPU" || die "GPU $GPU is in use ($(nvidia-smi --query-gpu=memory.used --format=csv,noheader -i "$GPU")); not sharing"
  predict_cmd "$m" "$GT" "$IMG" "$OUT/pred.json" "$GPU"
  [ "$LIMIT" != 0 ] && CMD+=(--limit "$LIMIT")
  base=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -i "$GPU")
  ( while true; do nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -i "$GPU"; sleep 1; done ) > "$OUT/gpu_mem.txt" &
  SAMPLER=$!
  printf '%q ' "${CMD[@]}" > "$OUT/command.txt"; echo >> "$OUT/command.txt"
  echo "[$DS/$m] $(date -Is) start on GPU $GPU"
  t0=$(date +%s.%N)
  set +e; "${CMD[@]}" > "$OUT/log.txt" 2>&1; rc=$?; set -e
  t1=$(date +%s.%N)
  kill "$SAMPLER" 2>/dev/null || true; wait "$SAMPLER" 2>/dev/null || true
  [ $rc = 0 ] || { tail -20 "$OUT/log.txt"; die "$m failed on $DS (exit $rc), log $OUT/log.txt"; }
  python3 - "$OUT" "$t0" "$t1" "$base" "$GPU" "$GT" "$LIMIT" <<'EOF'
import json, sys
out, t0, t1, base, gpu, gt, limit = sys.argv[1:]
mem = [int(x) for x in open(f"{out}/gpu_mem.txt").read().split() if x.isdigit()]
n = len(json.load(open(gt))["images"]); n = min(n, int(limit)) if int(limit) else n
wall = float(t1) - float(t0)
import os, re
infer = None  # inference loop only (model load excluded), as reported by the predictor itself
if os.path.exists(f"{out}/pred.json.stats.json"):
    infer = json.load(open(f"{out}/pred.json.stats.json"))["seconds"]
else:
    m = re.findall(r" in ([0-9.]+) s", open(f"{out}/log.txt").read())
    infer = float(m[-1]) if m else None
r = {"images": n, "wall_s": round(wall, 1), "infer_s": infer,
     "s_per_image": round((infer if infer else wall) / max(n, 1), 4), "s_per_image_basis": "infer" if infer else "wall",
     "peak_mem_mb": max(mem) if mem else None, "idle_mem_mb": int(base),
     "peak_above_idle_mb": (max(mem) - int(base)) if mem else None, "gpu": int(gpu),
     "note": "wall time includes model load; memory is whole-GPU nvidia-smi sampled every 1 s"}
json.dump(r, open(f"{out}/run.json", "w"), indent=2)
print("run:", r)
EOF
done
