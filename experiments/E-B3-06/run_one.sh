#!/usr/bin/env bash
# E-B3-06: one method on one dataset's test split, zero-shot, then score.py.
#   CUDA_VISIBLE_DEVICES=<gpu> bash run_one.sh <method> <dataset>
# Called by run.sh (one job per GPU at a time). Knobs: LIMIT (0 = all test pages), OVERWRITE, CHUNK.
# Writes $KB_ROOT/runs/<YYYYMMDD>-experimenter-<method>-<dataset>-zeroshot[-limN]/.
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT}"; : "${DATA_ROOT:?set DATA_ROOT}"
METHOD="$1"; DS="$2"
LIMIT="${LIMIT:-0}"; CHUNK="${CHUNK:-50}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHARED="$KB_ROOT/experiments/shared/arabic_lines"
D="$DATA_ROOT/arabic-lines/$DS"
W="$DATA_ROOT/_weights"
ENV_K="$DATA_ROOT/_envs/kraken"
KPY="$ENV_K/bin/python"
[ -f "$D/splits.json" ] || { echo "dataset $DS not prepared ($D); run $SHARED/get_data.sh"; exit 1; }

case "$METHOD" in
  kraken|oracle) PY="$KPY" ;;
  surya)       PY="$DATA_ROOT/_envs/surya-0.17.1/bin/python" ;;
  paddle|paddle-quad) PY="$(cat "$W/paddle_python.txt" 2>/dev/null || echo missing)" ;;
  docufcn)     PY="$DATA_ROOT/_envs/doc-ufcn-0.1.9/bin/python" ;;
  *) echo "unknown method $METHOD (kraken surya paddle paddle-quad docufcn oracle)"; exit 1 ;;
esac
[ -x "$PY" ] || { echo "no python for $METHOD ($PY); run setup.sh with METHODS including it"; exit 1; }

SUF=""; [ "$LIMIT" != 0 ] && SUF="-lim$LIMIT"
RUN_ID="$(date +%Y%m%d)-experimenter-$METHOD-$DS-zeroshot$SUF"
RUN_DIR="$KB_ROOT/runs/$RUN_ID"
WORK="$DATA_ROOT/_preds/E-B3-06/$METHOD/$DS$SUF"
if [ -e "$RUN_DIR" ] && [ "${OVERWRITE:-0}" != 1 ]; then echo "$RUN_DIR exists; OVERWRITE=1 to replace"; exit 1; fi
rm -rf "$RUN_DIR"; mkdir -p "$RUN_DIR" "$WORK/page" "$WORK/raw"
LOG="$WORK/log.txt"; : > "$LOG"

finish() {  # stop the GPU sampler, then copy the log, truncating the middle when over 200 KB (HANDOVER 6.6)
  local sz
  set +e  # a failing step here (full disk on 2026-12-17) must not skip the rest of the cleanup
  [ -n "${MON_PID:-}" ] && kill "$MON_PID" 2>/dev/null
  # Stopped by a signal while a step was running: stop that step too, or it keeps its GPU.
  [ -n "${CHILD:-}" ] && kill -TERM "$CHILD" 2>/dev/null
  sz=$(stat -c %s "$LOG" 2>/dev/null || echo 0)
  if [ "$sz" -gt 204800 ]; then
    { head -c 102400 "$LOG"; printf '\n\n[... %s bytes cut; full log: %s ...]\n\n' "$((sz - 204800))" "$LOG"; tail -c 102400 "$LOG"; } > "$RUN_DIR/log.txt"
  else cp "$LOG" "$RUN_DIR/log.txt"; fi
  return 0
}
trap finish EXIT
trap 'exit 129' HUP; trap 'exit 130' INT; trap 'exit 143' TERM  # so finish runs and sees CHILD
exec > >(tee -a "$LOG") 2>&1
log() { printf '[run_one %(%H:%M:%S)T] %s\n' -1 "$*"; }
# Steps run in the background and are waited for: a trapped signal interrupts `wait` at once
# (a foreground step would delay the trap until it ends), and finish can stop $CHILD.
# setpriv --pdeathsig also stops the step if this script is SIGKILLed (no trap runs then).
CHILD=""
PDEATH=(); setpriv --pdeathsig TERM -- true 2>/dev/null && PDEATH=(setpriv --pdeathsig TERM --)
runcmd() {
  printf '%q ' "$@" >> "$RUN_DIR/command.txt"; echo >> "$RUN_DIR/command.txt"
  local rc=0; "${PDEATH[@]}" "$@" & CHILD=$!; wait "$CHILD" || rc=$?; CHILD=""; return "$rc"
}
echo "# commands run by experiments/E-B3-06/run_one.sh $METHOD $DS (CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset})" > "$RUN_DIR/command.txt"
log "$RUN_ID  gpu=${CUDA_VISIBLE_DEVICES:-unset}  limit=$LIMIT  work=$WORK"

# ---------------------------------------------------------------- page ids (sorted test ids, first LIMIT)
"$KPY" -I - "$D/splits.json" "$LIMIT" > "$WORK/ids.txt" <<'EOF'
import json, sys
ids = sorted(json.load(open(sys.argv[1]))["test"])
n = int(sys.argv[2])
print("\n".join(ids[:n] if n else ids))
EOF
NIDS=$(grep -c . "$WORK/ids.txt" || true)
log "$NIDS test pages"

# ---------------------------------------------------------------- env.txt, config.yaml
{
  echo "## date"; date -Is; echo "## host"; hostname
  echo "## method python"; "$PY" --version
  echo "## CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}"
  echo "## nvidia-smi"; (nvidia-smi 2>&1 | sed -n 1,15p) || echo "nvidia-smi not available"
  echo "## code commit (KB_ROOT)"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
  git -C "$KB_ROOT" status --porcelain -- experiments/E-B3-06 experiments/shared/arabic_lines 2>/dev/null | sed 's/^/dirty: /' || true
  echo "## dataset prep_summary.json"; cat "$D/prep_summary.json"
  echo "## pip freeze ($PY)"; "$PY" -m pip freeze 2>&1
  echo "## pip freeze (scorer, $KPY)"; "$KPY" -m pip freeze 2>&1 | grep -iE '^(numpy|pillow|kraken)=' || true
  echo "## java"; "$(cat "$ENV_K/java_path.txt")" -version 2>&1 || true
} > "$RUN_DIR/env.txt" 2>&1

case "$METHOD" in
  kraken)      MDESC="kraken 7.2 segment -bl, stock blla.mlmodel (Zenodo 22879549, Apache-2.0)"; WEIGHTS="kraken/blla.mlmodel in the kraken 7.2 wheel" ;;
  surya)       MDESC="surya-ocr 0.17.1 DetectionPredictor (code GPL-3.0; weights modified AI Pubs Open RAIL-M)"; WEIGHTS="s3://text_detection/2025_05_07 (models.datalab.to)" ;;
  paddle)      MDESC="PaddleOCR 3.7.0 TextDetection PP-OCRv5_server_det, PostProcess box_type poly"; WEIGHTS="HF PaddlePaddle/PP-OCRv5_server_det@ca867c897ecb" ;;
  paddle-quad) MDESC="PaddleOCR 3.7.0 TextDetection PP-OCRv5_server_det, shipped config (quad)"; WEIGHTS="HF PaddlePaddle/PP-OCRv5_server_det@ca867c897ecb" ;;
  oracle)      MDESC="no model: GT polygons without baselines (ceiling of the derived-baseline rule)"; WEIGHTS="none" ;;
  docufcn)     MDESC="doc-ufcn 0.1.9, generic-historical-line, min_cc 50"; WEIGHTS="HF Teklia/doc-ufcn-generic-historical-line@3338539ef366 (MIT)" ;;
esac
cat > "$RUN_DIR/config.yaml" <<EOF
experiment: E-B3-06
tier: T2
machine: DGX
setting: zeroshot
method: $METHOD
method_description: "$MDESC"
weights: "$WEIGHTS"
dataset: $DS
dataset_dir: $D
split: test
limit: $LIMIT
pages: $NIDS
device: "cuda:0 (CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset})"
paddle_limit_side_len: ${PADDLE_LIMIT_SIDE_LEN:-2048}
surya_detector_batch_size: ${DETECTOR_BATCH_SIZE:-36}
docufcn_min_cc: 50
kraken_chunk: $CHUNK
scorer: experiments/shared/arabic_lines/score.py (cBAD jar v0.1.3, LIU/DR/RA/FM at 0.75, pixel IU, merges/splits at 0.5)
baseline_rule_for_polygon_only_methods: polygon_lower_quarter_v1 (flagged in metrics.json flags)
EOF

# ---------------------------------------------------------------- GPU memory monitor
GPU_LOG="$RUN_DIR/gpu_mem.csv"; MON_PID=""
if command -v nvidia-smi >/dev/null 2>&1; then
  # One query every 2 s while this script is alive, so the sampler also ends if the script is SIGKILLed
  # (an `nvidia-smi -l` left behind held gpu_mem.csv open and blocked removing the run folder).
  : > "$GPU_LOG"
  ( while kill -0 $$ 2>/dev/null; do
      nvidia-smi ${CUDA_VISIBLE_DEVICES:+-i "$CUDA_VISIBLE_DEVICES"} --query-gpu=index,memory.used \
        --format=csv,noheader,nounits >> "$GPU_LOG" 2>/dev/null || true
      sleep 2
    done ) > /dev/null 2>&1 &
  MON_PID=$!
fi

# ---------------------------------------------------------------- inference
t0=$(date +%s)
case "$METHOD" in
  kraken)
    # shellcheck disable=SC1091
    source "$ENV_K/bin/activate"
    mapfile -t PEND < <(while read -r p; do [ -s "$WORK/raw/$p.json" ] || echo "$p"; done < "$WORK/ids.txt")
    log "kraken: ${#PEND[@]} pages to segment"
    i=0
    while [ "$i" -lt "${#PEND[@]}" ]; do
      CH="$WORK/chunk"; rm -rf "$CH"; mkdir -p "$CH"
      for p in "${PEND[@]:$i:$CHUNK}"; do
        src=$(find "$D/images" -maxdepth 1 -name "$p.*" | sed -n 1p)
        ln -s "$(readlink -f "$src")" "$CH/$(basename "$src")"
      done
      # E-B3-02/E-B3-05: kraken -I <glob> -o .json -n --device cuda:0 segment -bl (kraken 7.2 docs,
      # user_guide/inference); outputs land next to the inputs with the suffix replaced.
      runcmd kraken -I "$CH/*" -o .json -n --device cuda:0 segment -bl \
        || log "kraken batch exited non-zero; retrying the chunk page by page"
      for img in "$CH"/*; do
        case "$img" in *.json) continue ;; esac
        out="${img%.*}.json"
        if [ ! -s "$out" ]; then
          runcmd kraken -i "$img" "$out" -n --device cuda:0 segment -bl || { log "page failed: $(basename "$img")"; echo "$(basename "$img")" >> "$RUN_DIR/failed_pages.txt"; }
        fi
        [ -s "$out" ] && mv "$out" "$WORK/raw/"
      done
      i=$((i + CHUNK)); log "kraken: $(( i < ${#PEND[@]} ? i : ${#PEND[@]} ))/${#PEND[@]}"
    done
    rm -rf "$WORK/chunk"
    runcmd "$KPY" "$HERE/infer.py" kraken-json --images-dir "$D/images" --ids-file "$WORK/ids.txt" \
      --raw-dir "$WORK/raw" --out-dir "$WORK/page" ;;
  surya)
    echo "# env: MODEL_CACHE_DIR=$W/surya TORCH_DEVICE=cuda DETECTOR_BATCH_SIZE=${DETECTOR_BATCH_SIZE:-36}" >> "$RUN_DIR/command.txt"
    MODEL_CACHE_DIR="$W/surya" TORCH_DEVICE=cuda DETECTOR_BATCH_SIZE="${DETECTOR_BATCH_SIZE:-36}" \
      runcmd "$PY" "$HERE/infer.py" surya --images-dir "$D/images" --ids-file "$WORK/ids.txt" --out-dir "$WORK/page" ;;
  paddle)
    runcmd "$PY" "$HERE/infer.py" paddle --images-dir "$D/images" --ids-file "$WORK/ids.txt" --out-dir "$WORK/page" \
      --model-dir "$W/PP-OCRv5_server_det-poly" --device cuda:0 ;;
  paddle-quad)
    runcmd "$PY" "$HERE/infer.py" paddle-quad --images-dir "$D/images" --ids-file "$WORK/ids.txt" --out-dir "$WORK/page" \
      --model-dir "$W/PP-OCRv5_server_det" --device cuda:0 ;;
  oracle)
    runcmd "$PY" "$HERE/infer.py" oracle --images-dir "$D/images" --ids-file "$WORK/ids.txt" --out-dir "$WORK/page" \
      --gt-dir "$D/gt" ;;
  docufcn)
    runcmd "$PY" "$HERE/infer.py" docufcn --images-dir "$D/images" --ids-file "$WORK/ids.txt" --out-dir "$WORK/page" \
      --model-dir "$W/doc-ufcn-generic-historical-line" --device cuda:0 ;;
esac
SECS=$(( $(date +%s) - t0 ))
[ -n "$MON_PID" ] && kill "$MON_PID" 2>/dev/null || true; MON_PID=""
log "inference took $SECS s"

# ---------------------------------------------------------------- score
runcmd "$KPY" "$SHARED/score.py" --gt-dir "$D/gt" --pred-dir "$WORK/page" --split-file "$D/splits.json" \
  --out "$RUN_DIR/metrics.json" --pages test --limit "$LIMIT" --data-root "$DATA_ROOT" \
  --work "$WORK/cbad" --label "$METHOD $DS zeroshot"
cp "$WORK/cbad/eval.txt" "$RUN_DIR/cbad_eval.txt" 2>/dev/null || true

"$KPY" -I - "$RUN_DIR/metrics.json" "$GPU_LOG" "$WORK" "$METHOD" "$SECS" "$NIDS" <<'EOF'
import json, sys
from pathlib import Path
m = json.load(open(sys.argv[1]))
peak = None
try:
    vals = [float(l.split(",")[1]) for l in open(sys.argv[2]) if "," in l]
    peak = max(vals) if vals else None
except OSError:
    pass
t = Path(sys.argv[3]) / f"timing_{'kraken-json' if sys.argv[4] == 'kraken' else sys.argv[4]}.json"
m.update({"experiment": "E-B3-06", "method": sys.argv[4], "setting": "zeroshot",
          "timing": {"inference_wall_seconds": int(sys.argv[5]), "pages": int(sys.argv[6]),
                     "adapter": json.loads(t.read_text()) if t.is_file() else None},
          "peak_gpu_memory_used_mib_all_processes": peak})
json.dump(m, open(sys.argv[1], "w"), indent=1)
EOF

# ---------------------------------------------------------------- examples (redistributable datasets only)
ALLOW=$("$KPY" -I -c 'import json,sys; print(int(bool(json.load(open(sys.argv[1])).get("redistributable_examples"))))' "$D/prep_summary.json")
if [ "$ALLOW" = 1 ] && [ "$METHOD" != surya ] && [ "$METHOD" != oracle ]; then
  mkdir -p "$RUN_DIR/examples"
  runcmd "$KPY" "$HERE/overlay.py" --dataset-dir "$D" --pred-dir "$WORK/page" --ids-file "$WORK/ids.txt" \
    --out-dir "$RUN_DIR/examples" --n 3 || log "overlay failed"
else
  log "no example overlays (non-commercial dataset, Surya output licence, or the oracle reference; README)"
fi

# ---------------------------------------------------------------- notes.md
"$KPY" -I - "$RUN_DIR/metrics.json" "$RUN_DIR/notes.md" "$METHOD" "$DS" <<'EOF'
import json, sys
m = json.load(open(sys.argv[1])); meth, ds = sys.argv[3], sys.argv[4]
S = lambda v: "n/a" if v is None else f"{v:.4f}"  # noqa: E731
rows = []
for name, g in [("overall", m["aggregate"]["overall"]), ("blla_trained false", m["aggregate"]["blla_trained_false"])]:
    rows.append(f"| {name} | {g['pages']} | {S(g.get('metric/cbad-baseline-f'))} | {S(g.get('metric/line-iou'))} | "
                f"{S(g.get('metric/line-f-measure'))} | {S(g.get('metric/pixel-iou'))} | "
                f"{S(g.get('merges_per_100_gt_lines'))} | {S(g.get('splits_per_100_gt_lines'))} |")
f = m["flags"]
txt = f"""# E-B3-06 — {meth} on {ds} (zero-shot, test split)

## What was run
- Method: see config.yaml; inference adapter experiments/E-B3-06/infer.py; commands in command.txt.
- Data: $DATA_ROOT/arabic-lines/{ds} (experiments/shared/arabic_lines/prepare.py); split `test`, {m['page_ids']} pages.
- Scoring: experiments/shared/arabic_lines/score.py; definitions in metrics.json `definitions`.

| group | pages | cBAD F | line IoU | line FM | pixel IU | merges/100 GT | splits/100 GT |
| --- | --- | --- | --- | --- | --- | --- | --- |
""" + "\n".join(rows) + f"""

Per difficulty bucket: metrics.json `by_bucket`; all runs side by side: the summary table (summarize.py).

## Flags
- Predicted baselines derived from polygons: {f['pred_baselines_derived']} of {f['pred_lines']} lines
  (rule {f['baseline_rule']}). cBAD numbers with derived baselines measure the rule as much as the method.
- GT baselines derived from polygons: {f['gt_baselines_derived']} of {f['gt_lines']} lines (dataset has none).
- GT pages with derived polygons (polygon metrics skipped): {f['gt_pages_polygons_derived']}.
- Pages without a prediction file: {f['pred_missing_pages']}. cBAD evaluator: {m['cbad_evaluator'].get('status')}.

## Deviations and things to check
- Zero-shot: no tuning of thresholds on these datasets; every method runs with its shipped or stated defaults
  (README "Methods").
- `blla_trained false` excludes pages the kraken default model saw in training (only Muharaf has such pages).

## Comparison with reported numbers (fill in later from read_paper leads)
| metric | ours | reported | source (url#where) | comment |
| --- | --- | --- | --- | --- |
"""
open(sys.argv[2], "w").write(txt)
EOF
log "done: $RUN_DIR"
