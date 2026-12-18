#!/usr/bin/env bash
# E-B3-03: reproduce Orli's reported cBAD 2019 test score (r-0084: F 0.9340, base model, no cBAD
# fine-tuning) from the released weights. Inference only.
#   (a) the paper's protocol: `orli compile -r 1920 1440` + `orli test` (bf16-mixed), README command;
#   (b) predictions saved by infer.py (orli's API path, precision bf16-true: the kraken CLI with
#       bf16-mixed runs in float32 and never stops, README "Deviations"), scored with
#       (a2) orli/metrics.py as `orli test` applies it (orli_metric.py) and
#       (b) the Transkribus BaseLineEvaluationScheme v0.1.3 jar, as every other cBAD row of this KB.
#   Knobs: DEVICE (cuda:0 | cpu), LIMIT (pages, 0 = all), SMOKE=1 (run folder suffix -smoke), THREADS.
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
DEVICE="${DEVICE:-cuda:0}"; LIMIT="${LIMIT:-0}"; THREADS="${THREADS:-8}"
HERE="$KB_ROOT/experiments/E-B3-03"; CE="$KB_ROOT/experiments/E-B3-02/cbad_eval.py"
ENV="$DATA_ROOT/_envs/e-b3-03"; WEIGHTS="$(cat "$ENV/weights_path.txt")"
JAR="$DATA_ROOT/_envs/e-b3-01/tools/TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
SUF=""; [ "${SMOKE:-0}" = 1 ] && SUF="-smoke"
RUN_ID="${DAY:-$(date +%Y%m%d)}-experimenter-orli-cbad2019${SUF}"
R="$KB_ROOT/runs/$RUN_ID"; W="$DATA_ROOT/_work/E-B3-03/$RUN_ID"
export OMP_NUM_THREADS="$THREADS" MKL_NUM_THREADS="$THREADS" TMPDIR="${TMPDIR:-$DATA_ROOT/_tmp}"
# shellcheck disable=SC1091
source "$ENV/bin/activate"
mkdir -p "$R/eval" "$W"
exec > >(tee -a "$R/log.txt") 2>&1
echo "# commands run by experiments/E-B3-03/run.sh" > "$R/command.txt"
runcmd() { printf '%q ' "$@" >> "$R/command.txt"; echo >> "$R/command.txt"; "$@"; }
log() { printf '[E-B3-03 %(%H:%M:%S)T] %s\n' -1 "$*"; }
log "run $RUN_ID device=$DEVICE limit=$LIMIT weights=$WEIGHTS"

GPU_LOG="$R/gpu_mem.csv"; MON=""
if [[ "$DEVICE" == cuda* ]] && command -v nvidia-smi >/dev/null; then
  nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader,nounits -l 5 > "$GPU_LOG" 2>/dev/null & MON=$!
fi
trap '[ -n "$MON" ] && kill "$MON" 2>/dev/null || true' EXIT

# ---- env.txt, config.yaml
{ echo "## date"; date -Is; echo "## host"; hostname; python -V
  python -c 'import importlib.metadata as m; [print(p, m.version(p)) for p in ("orli","kraken","torch","torchvision","lightning","timm")]'
  python -c 'import torch; print("cuda", torch.version.cuda, "available", torch.cuda.is_available())'
  echo "## CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}"; (nvidia-smi 2>&1 | head -15) || true
  echo "## weights md5"; md5sum "$WEIGHTS"; echo "## java"; java -version 2>&1; echo "## jar sha256"; sha256sum "$JAR"
  echo "## lscpu"; lscpu | grep -E "Model name|^CPU\(s\)"
  echo "## layout-kb commit"; git -C "$KB_ROOT" rev-parse HEAD; git -C "$KB_ROOT" status --porcelain -- experiments/E-B3-03 | sed 's/^/dirty: /'
  echo "## pip freeze"; python -m pip freeze; } > "$R/env.txt" 2>&1
cat > "$R/config.yaml" <<EOF
experiment: E-B3-03
machine: DGX $(hostname)
device: "$DEVICE"
cpu_threads: $THREADS
method: method/orli (Orli base model, orli_base.safetensors, Zenodo 10.5281/zenodo.20558179, md5 a9a6b0caf497203e758dbd4fc624af10)
code: orli 0.0.2 (PyPI, 2026-06-05; git head f495aee does not work with the released weights), kraken 7.0.3 as pulled by orli (kraken~=7.0.2)
precision: {orli_test: bf16-mixed, infer: bf16-true}   # README: "The base model *only* works in bfloat16 precision!"
dataset: dataset/cbad-2019 (Zenodo 3568023, CC-BY-4.0), Drive datasets/cbad-2019/cbad-2019.tar.zst
split: test (1511 pages)
limit_pages: $LIMIT
reported: "r-0084 F 0.9340 (P 0.9378, R 0.9302), arXiv 2606.04166v1 Table 3 row high-res base"
scoring_paper: "orli compile -o test.arrow --allow-textless -r 1920 1440; orli -d DEVICE --precision bf16-mixed test --no-compile --load W test.arrow (defaults tolerance 10, match_threshold 0.5, batch 8)"
inference: "infer.py: kraken SegmentationTaskModel + OrliSegmentationInferenceConfig(precision=bf16-true, max_predicted_lines=768) (= orli.pred.segment)"
scoring_a2: "orli_metric.py: orli.metrics.evaluate_page in the 1440x1920 input frame, 16-point polylines, tolerance 10, match_threshold 0.5; aggregate_metrics (page macro-average)"
scoring_b: "Transkribus BaseLineEvaluationScheme v0.1.3, txt input, dynamic tolerance, no -r"
EOF

# ---- work folder
runcmd python "$HERE/prep.py" --raw "$DATA_ROOT/cbad-2019/raw" --work "$W" --limit "$LIMIT"
NPAGES=$(( $(wc -l < "$W/manifest.tsv") - 1 ))

# ---- (a) the paper's protocol, exactly as the README gives it: orli compile + orli test
#     (orli 0.0.2; --no-compile skips torch.compile max-autotune, the only change to the README command)
[ -f "$W/test.arrow" ] || runcmd orli compile -o "$W/test.arrow" --allow-textless -r 1920 1440 -F "$W/xml.lst"
t0=$(date +%s)
runcmd orli -d "$DEVICE" --precision bf16-mixed --threads "$THREADS" --workers 4 test --no-compile --load "$WEIGHTS" "$W/test.arrow" \
  > "$R/eval/orli_test.txt" 2>&1 || log "orli test exited non-zero (see eval/orli_test.txt)"
grep -E "^│ " "$R/eval/orli_test.txt" || true
echo "orli_test_seconds=$(( $(date +%s) - t0 ))" >> "$R/eval/timing.txt"

# ---- inference: orli's API path (infer.py), precision bf16-true, one model load
PRED="$W/pred"; mkdir -p "$PRED"
t0=$(date +%s)
runcmd python "$HERE/infer.py" --manifest "$W/manifest.tsv" --out "$PRED" --weights "$WEIGHTS" --device "$DEVICE" --precision bf16-true
echo "infer_seconds=$(( $(date +%s) - t0 )) pages=$NPAGES" >> "$R/eval/timing.txt"

# ---- (a2) the same metric (orli/metrics.py) on the saved infer.py predictions, as a cross-check
runcmd python "$HERE/orli_metric.py" --manifest "$W/manifest.tsv" --pred "$PRED" --out "$R/eval/orli_metric.json" --per-page "$R/eval/orli_metric_pages.tsv"
# sanity: GT scored against itself must give 1.0
mkdir -p "$W/gt_as_pred"
python - "$W" "$CE" <<'PY'
import json, sys, importlib.util
from pathlib import Path
W = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("ce", sys.argv[2]); ce = importlib.util.module_from_spec(spec); spec.loader.exec_module(ce)
for line in list(open(W / "manifest.tsv"))[1:21]:
    k, img, gt, _ = line.rstrip("\n").split("\t")
    rec = json.loads((W / "pred" / f"{k}.json").read_text())
    (W / "gt_as_pred" / f"{k}.json").write_text(json.dumps({"width": rec["width"], "height": rec["height"], "eos": True,
        "lines": [{"baseline": b} for b in ce.page_baselines(gt)]}))
PY
head -21 "$W/manifest.tsv" > "$W/manifest20.tsv"
python "$HERE/orli_metric.py" --manifest "$W/manifest20.tsv" --pred "$W/gt_as_pred" --out "$R/eval/orli_metric_sanity.json"

# ---- (b) Transkribus BaseLineEvaluationScheme v0.1.3 (KB protocol, as E-B3-02/E-B3-05)
runcmd python "$CE" convert --work "$W" --pred "$PRED"
cp "$W/convert_summary.json" "$R/eval/convert.json"
( cd "$R/eval" && runcmd java -Xmx8g -Djava.awt.headless=true -jar "$JAR" "$W/truth.lst" "$W/reco.lst" -no_s ) > "$R/eval/cbad_jar.txt" 2>&1 || true
python "$CE" parse --eval-out "$R/eval/cbad_jar.txt" --out "$R/eval/cbad_jar.json"
head -20 "$W/truth.lst" > "$W/sanity.lst"
( cd "$R/eval" && java -Djava.awt.headless=true -jar "$JAR" "$W/sanity.lst" "$W/sanity.lst" -no_s ) > "$R/eval/sanity.txt" 2>&1 || true
python "$CE" parse --eval-out "$R/eval/sanity.txt" --out "$R/eval/sanity.json"
gzip -f "$R/eval/cbad_jar.txt"

runcmd python "$HERE/summarize.py" --run "$R" --pages "$NPAGES"
log "done: $R"
