#!/usr/bin/env bash
# E-B8-01 follow-up (2026-12-19): combined degradations, two extra noise seeds, page-bootstrap CIs.
# Same 500 pages, same three detectors and weights as run.sh (2026-12-16).
#   KB_ROOT, DATA_ROOT  as in experiments/README.md
#   EXT_ROOT            folder holding _envs/, _src/, _weights/, _checkpoints/ and doclaynet/raw (default DATA_ROOT)
#   OLD                 the 2026-12-16 work folder: gt/, <model>/pred-*.json, score-*.json (default DATA_ROOT/_work/E-B8-01)
#   GPUS="4 5"          two physical ids: YOLO released + RT-DETRv2 part 1 on the first, YOLO ours + RT-DETRv2 part 2 on the second
# Per model: sanity reruns (clean, blur-2, noise-3 at seed 0) + 12 combined conditions + 9 random conditions x 2 seeds.
# Finished prediction and score files are reused, so it can be restarted.
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
ROOT="${EXT_ROOT:-$DATA_ROOT}"; OLD="${OLD:-$DATA_ROOT/_work/E-B8-01}"
PACK="$KB_ROOT/experiments/E-B8-01"; E24="$ROOT/_checkpoints/E-B2-04"
read -r -a G <<< "${GPUS:-4 5}"; [ "${#G[@]}" -eq 2 ] || { echo "GPUS needs 2 ids"; exit 1; }
PY_Y="$ROOT/_envs/e-b2-04-doclayout-yolo/bin/python"; PY_D="$ROOT/_envs/e-b2-04-rtdetrv2/bin/python"
W_REL="$ROOT/_weights/E-B2-04/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt"
W_OURS="$(ls "$E24"/20261213-experimenter-doclayout-yolo-short-doclaynet-train/*/weights/best.pt)"
CK_D="$E24/20261213-experimenter-rtdetrv2-r50-short-doclaynet-train"
RAW="$ROOT/doclaynet/raw"; W="$DATA_ROOT/_work/E-B8-01-ext"; DAY="${DAY:-$(date +%Y%m%d)}"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_DEVICE_ORDER=PCI_BUS_ID
export YOLO_CONFIG_DIR="$W/yolo_config" YOLO_AUTOINSTALL=false
mkdir -p "$W/logs" "$YOLO_CONFIG_DIR"
cd "$PACK"
"$PY_D" test_degrade.py
GT="$OLD/gt"; [ -f "$GT/gt-skew-3.json" ] || { echo "no $GT (restore exp-E-B8-01 or run run.sh first)"; exit 1; }
A=(--gt "$GT/gt-clean.json" --img-dir "$RAW/PNG" --workers "${WORKERS:-6}")
S0=(clean blur-2 noise-3 $("$PY_D" -c 'import degrade; print(*degrade.COMBO_CONDITIONS)'))
RND=($("$PY_D" -c 'import degrade; print(*[c for c in degrade.CONDITIONS + degrade.COMBO_CONDITIONS if degrade.is_random(c)])'))
# The training config names its base yml by absolute path (the E-B2-04 machine's DATA_ROOT): point it at $ROOT/_src.
CFG_D="$W/rtdetrv2_r50vd_doclaynet.yml"
sed "s#/[^ ']*/_src/RT-DETR/#$ROOT/_src/RT-DETR/#" "$CK_D/rtdetrv2_r50vd_doclaynet.yml" > "$CFG_D"
DETR=(--family detr --weights "$CK_D/best.pth" --config "$CFG_D" --rtdetr-dir "$ROOT/_src/RT-DETR/rtdetrv2_pytorch")
yolo_all() { # weights out-dir device
  "$PY_Y" predict_sweep.py --family yolo --weights "$1" "${A[@]}" --out-dir "$2" --device "$3" --conditions "${S0[@]}"
  for k in 1 2; do "$PY_Y" predict_sweep.py --family yolo --weights "$1" "${A[@]}" --out-dir "$2" --device "$3" --conditions "${RND[@]}" --seed-offset $k; done
}
detr_part2() {
  for k in 1 2; do "$PY_D" predict_sweep.py "${DETR[@]}" "${A[@]}" --out-dir "$W/rtdetrv2-r50-ours" --device "${G[1]}" --conditions "${RND[@]}" --seed-offset $k; done
}
T0=$(date +%s); pids=()
yolo_all "$W_REL"  "$W/doclayout-yolo-released" "${G[0]}" > "$W/logs/released.log" 2>&1 & pids+=($!)
yolo_all "$W_OURS" "$W/doclayout-yolo-ours"     "${G[1]}" > "$W/logs/ours.log" 2>&1 & pids+=($!)
"$PY_D" predict_sweep.py "${DETR[@]}" "${A[@]}" --out-dir "$W/rtdetrv2-r50-ours" --device "${G[0]}" --conditions "${S0[@]}" > "$W/logs/detr-1.log" 2>&1 & pids+=($!)
detr_part2 > "$W/logs/detr-2.log" 2>&1 & pids+=($!)
echo "prediction pids: ${pids[*]}"
for p in "${pids[@]}"; do wait "$p" || { echo "a prediction job failed; see $W/logs"; exit 1; }; done
T1=$(date +%s); echo "predictions done in $(( T1 - T0 )) s on GPUs ${G[*]}" | tee "$W/logs/gpu_time.txt"

score() { # model key
  local base="${2%.s*}" gt="$GT/gt-clean.json" o="$W/$1/score-$2.json"
  case "$base" in skew*) gt="$GT/gt-skew-${base##*-}.json";; esac
  [ -f "$o" ] || "$PY_D" "$KB_ROOT/experiments/E-B2-02/eval_coco.py" --gt "$gt" --pred "$W/$1/pred-$2.json" --out "$o" --method "$1" --split "test-500/$2" > "$W/logs/score-$1-$2.log" 2>&1
}
export -f score; export W GT PY_D KB_ROOT
MODELS=(doclayout-yolo-released doclayout-yolo-ours rtdetrv2-r50-ours)
for m in "${MODELS[@]}"; do
  for c in "${S0[@]}"; do echo "$m $c"; done
  for k in 1 2; do for c in "${RND[@]}"; do echo "$m $c.s$k"; done; done
done | xargs -P "${SCORE_JOBS:-8}" -n 2 bash -c 'score "$0" "$1"'

L3=(skew-3 blur-3 noise-3 jpeg-3 lowres-3)   # level 3 of the single kinds: 2026-12-16 predictions (noise-3 rerun is identical)
for m in "${MODELS[@]}"; do
  args=(--run clean "$GT/gt-clean.json" "$W/$m/pred-clean.json")
  for c in "${L3[@]}"; do g="$GT/gt-clean.json"; [ "$c" = skew-3 ] && g="$GT/gt-skew-3.json"; args+=(--run "$c" "$g" "$OLD/$m/pred-$c.json"); done
  for k in $("$PY_D" -c 'import degrade; print(*degrade.COMBOS)'); do
    g="$GT/gt-clean.json"; case "$k" in skew*) g="$GT/gt-skew-3.json";; esac; args+=(--run "$k-3" "$g" "$W/$m/pred-$k-3.json")
  done
  [ -f "$W/$m/ci.json" ] || "$PY_D" bootstrap_ci.py "${args[@]}" --n "${NBOOT:-1000}" --seed 0 --out "$W/$m/ci.json" > "$W/logs/ci-$m.log" 2>&1 &
done
wait

for m in "${MODELS[@]}"; do
  R="$KB_ROOT/runs/$DAY-experimenter-$m-doclaynet-degraded-ext"; mkdir -p "$R"
  echo "== $m"; "$PY_D" score_ext.py "$W/$m" "$OLD/$m" "$W/$m/ci.json" "$m" "$R/metrics.json" "$R/table.md"
  cp "$GT/subset.json" "$R/"
  echo "GPUS=\"${G[*]}\" EXT_ROOT=\$DATA_ROOT/_work/E-B8-01-ext/root OLD=\$DATA_ROOT/_work/E-B8-01-ext/restore-E-B8-01/_work/E-B8-01 bash experiments/E-B8-01/run_ext.sh" > "$R/command.txt"
  case $m in
    doclayout-yolo-released) py="$PY_Y"; w="$W_REL"; cat "$W/logs/released.log" > "$R/log.txt";;
    doclayout-yolo-ours) py="$PY_Y"; w="$W_OURS"; cat "$W/logs/ours.log" > "$R/log.txt";;
    *) py="$PY_D"; w="$CK_D/best.pth"; cat "$W/logs/detr-1.log" "$W/logs/detr-2.log" > "$R/log.txt";;
  esac
  cat "$W/logs/ci-$m.log" >> "$R/log.txt"
  { echo "experiment: E-B8-01"; echo "part: follow-up 2026-12-19 (combined degradations, seed repeats, bootstrap CIs)"; echo "method: $m"
    echo "tier: T2"; echo "machine: DGX"; echo "gpus: \"${G[*]}\""; echo "dataset: doclaynet test, 500 random pages, seed 801 (same subset.json as 2026-12-16)"
    echo "weights: \"$w\""; echo "weights_sha256: $(sha256sum "$w" | cut -d' ' -f1)"
    echo "degradations: experiments/E-B8-01/degrade.py COMBOS (parts applied left to right, each at level k)"
    echo "seed_offsets: [0, 1, 2] for $(echo "${RND[*]}" | tr ' ' ',')"
    echo "bootstrap: experiments/E-B8-01/bootstrap_ci.py, ${NBOOT:-1000} page resamples, seed 0, CPU"
    echo "scorer: experiments/E-B2-02/eval_coco.py"; } > "$R/config.yaml"
  { "$py" -V; nvidia-smi | sed -n 1,4p || true; echo "layout-kb commit $(git -C "$KB_ROOT" rev-parse HEAD) (plus uncommitted E-B8-01 follow-up code)"; "$py" -m pip freeze; } > "$R/env.txt" 2>&1
done
echo "ALL DONE in $(( $(date +%s) - T0 )) s"
