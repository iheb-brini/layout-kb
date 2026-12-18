#!/usr/bin/env bash
# E-B3-03: the scoring steps of run.sh from (a2) on, for a run whose inference is done.
# run.sh's single-process orli_metric.py was stopped after 8 h on 2026-12-18 (pure-Python pair loop,
# machine load ~81); here (a2) runs as NSHARD single-threaded shards, while (b) the jar runs beside it.
#   usage: DAY=20261217 NSHARD=16 bash finish.sh
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
NSHARD="${NSHARD:-16}"
HERE="$KB_ROOT/experiments/E-B3-03"; CE="$KB_ROOT/experiments/E-B3-02/cbad_eval.py"
ENV="$DATA_ROOT/_envs/e-b3-03"
JAR="$DATA_ROOT/_envs/e-b3-01/tools/TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
RUN_ID="${DAY:?}-experimenter-orli-cbad2019"
R="$KB_ROOT/runs/$RUN_ID"; W="$DATA_ROOT/_work/E-B3-03/$RUN_ID"; PRED="$W/pred"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR="${TMPDIR:-$DATA_ROOT/_tmp}"
# shellcheck disable=SC1091
source "$ENV/bin/activate"
exec > >(tee -a "$R/log.txt") 2>&1
echo "# finish.sh (scoring from (a2) on)" >> "$R/command.txt"
runcmd() { printf '%q ' "$@" >> "$R/command.txt"; echo >> "$R/command.txt"; "$@"; }
log() { printf '[E-B3-03 %(%H:%M:%S)T] %s\n' -1 "$*"; }
NPAGES=$(( $(wc -l < "$W/manifest.tsv") - 1 ))
log "finish $RUN_ID pages=$NPAGES shards=$NSHARD"

# ---- (b) jar, in the background
(
  t0=$(date +%s)
  runcmd python "$CE" convert --work "$W" --pred "$PRED"
  cp "$W/convert_summary.json" "$R/eval/convert.json"
  ( cd "$R/eval" && runcmd java -Xmx8g -Djava.awt.headless=true -jar "$JAR" "$W/truth.lst" "$W/reco.lst" -no_s ) > "$R/eval/cbad_jar.txt" 2>&1 || true
  python "$CE" parse --eval-out "$R/eval/cbad_jar.txt" --out "$R/eval/cbad_jar.json"
  head -20 "$W/truth.lst" > "$W/sanity.lst"
  ( cd "$R/eval" && java -Djava.awt.headless=true -jar "$JAR" "$W/sanity.lst" "$W/sanity.lst" -no_s ) > "$R/eval/sanity.txt" 2>&1 || true
  python "$CE" parse --eval-out "$R/eval/sanity.txt" --out "$R/eval/sanity.json"
  gzip -f "$R/eval/cbad_jar.txt"
  echo "jar_seconds=$(( $(date +%s) - t0 ))" >> "$R/eval/timing.txt"
  log "jar done"
) &
JAR_PID=$!

# ---- (a2) orli/metrics.py on the saved predictions, sharded
SH="$W/metric_shards"; mkdir -p "$SH"
t0=$(date +%s); pids=()
for i in $(seq 0 $((NSHARD - 1))); do
  runcmd python "$HERE/orli_metric.py" --manifest "$W/manifest.tsv" --pred "$PRED" --shard "$i/$NSHARD" --out "$SH/$i.json" &
  pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
runcmd python "$HERE/orli_metric.py" --manifest "$W/manifest.tsv" --pred "$PRED" --merge "$SH"/*.json \
  --out "$R/eval/orli_metric.json" --per-page "$R/eval/orli_metric_pages.tsv"
echo "orli_metric_seconds=$(( $(date +%s) - t0 )) shards=$NSHARD" >> "$R/eval/timing.txt"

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

wait "$JAR_PID"
runcmd python "$HERE/summarize.py" --run "$R" --pages "$NPAGES"
log "done: $R"
