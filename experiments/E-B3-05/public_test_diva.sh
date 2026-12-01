#!/usr/bin/env bash
# Score the two DIVA-HisDB runs of E-B3-05 on the ICDAR 2017 *public* test split as well.
#
# Why: the private-test PAGE GT (run.sh's `test`) has main-text lines only, while the train / val /
# public-test PAGE GT also has the glosses. The public test follows the training convention, so it is
# the fair check of zero-shot against fine-tuned. Results go into each run folder: eval/public_test*.{txt,json},
# eval/convert_public_test.json, command.txt (appended) and metrics.json (results.public_test*).
#
#   CUDA_VISIBLE_DEVICES=3 bash experiments/E-B3-05/public_test_diva.sh
#
# Env: DATA_ROOT (default /home/ihebri/data/layout-kb), DEVICE (default cuda:0),
#      ZS_RUN / FT_RUN (run folder names), FT_MODEL (fine-tuned weights; default: the best checkpoint
#      named in the fine-tune run's metrics.json).
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KB_ROOT="$(cd "$HERE/../.." && pwd)"
DATA_ROOT="${DATA_ROOT:-/home/ihebri/data/layout-kb}"
DEVICE="${DEVICE:-cuda:0}"
ZS_RUN="${ZS_RUN:-20261129-experimenter-kraken-diva-zeroshot}"
FT_RUN="${FT_RUN:-20261129-experimenter-kraken-diva-finetune}"
ENV_DIR="$DATA_ROOT/_envs/kraken"
CE="$KB_ROOT/experiments/E-B3-02/cbad_eval.py"
H="$HERE/eb305.py"
EVAL_JAR="$ENV_DIR/tools/TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
source "$ENV_DIR/bin/activate"
JAVA_BIN="$(cat "$ENV_DIR/java_path.txt")"
W="$DATA_ROOT/diva-hisdb/work/e-b3-05"
T="$W/public_test"
FT_MODEL="${FT_MODEL:-$(python -c "import json,sys;print(json.load(open(sys.argv[1]))['model'].split(': ',1)[1])" "$KB_ROOT/runs/$FT_RUN/metrics.json")}"

log() { echo "[public_test $(date +%H:%M:%S)] $*"; }


one() {  # run_name pred_dir [model args...]
  local run="$1" pred="$2"; shift 2
  local R="$KB_ROOT/runs/$run" conv="$W/conv/$run-public_test"
  local cmd="$R/command.txt"
  rc() { printf '%q ' "$@" >> "$cmd"; echo >> "$cmd"; "$@"; }
  echo "# --- added later: public-test scoring (experiments/E-B3-05/public_test_diva.sh, $(date +%F))" >> "$cmd"
  rc python "$H" split-testset --raw "$DATA_ROOT/diva-hisdb/raw" --split public_test --out "$T" > /dev/null
  mkdir -p "$pred"; rm -rf "$pred.chunk"; mkdir -p "$pred.chunk"
  for img in "$T"/img/*; do
    k=$(basename "${img%.*}")
    [ -s "$pred/$k.json" ] || ln -s "$(readlink -f "$img")" "$pred.chunk/$(basename "$img")"
  done
  log "$run: $(ls "$pred.chunk" | wc -l) pages to segment -> $pred"
  if [ -n "$(ls "$pred.chunk")" ]; then
    rc kraken -I "$pred.chunk/*" -o .json -n --device "$DEVICE" segment -bl "$@"
    mv "$pred.chunk"/*.json "$pred/"
  fi
  rm -rf "$pred.chunk"
  rm -rf "$conv"; mkdir -p "$conv"
  rc python "$H" convert --test-dir "$T" --pred "$pred" --out "$conv"
  cp "$conv/convert_summary.json" "$R/eval/convert_public_test.json"
  local evs=()
  for spec in "public_test:$conv/truth_test.lst:" "public_test_region_UNVERIFIED:$conv/truth_xml_test.lst:-r"; do
    IFS=: read -r name truth flag <<< "$spec"
    echo "# cwd: $R/eval" >> "$cmd"
    ( cd "$R/eval" && rc "$JAVA_BIN" -Xmx8g -Djava.awt.headless=true -jar "$EVAL_JAR" \
        "$truth" "$conv/reco_test.lst" -no_s $flag ) > "$R/eval/$name.txt" 2>&1
    python "$CE" parse --eval-out "$R/eval/$name.txt" --out "$R/eval/$name.json"
    evs+=("$name=$R/eval/$name.json")
  done
  # merge into metrics.json (keeps every existing key)
  python - "$R/metrics.json" "${evs[@]}" <<'EOF'
import json, sys
from pathlib import Path
m = json.loads(Path(sys.argv[1]).read_text())
for item in sys.argv[2:]:
    name, path = item.split("=", 1)
    d = json.loads(Path(path).read_text())
    m["results"][name] = {"metric/cbad-baseline-p": d["P"], "metric/cbad-baseline-r": d["R"],
                          "metric/cbad-baseline-f": d["F"], "pages_total": d["pages_total"],
                          "pages_loaded": d["pages_loaded"], "load_errors": d["load_errors"],
                          "gt_lines": d["gt_lines"], "hypo_lines": d["hypo_lines"]}
    print(name, m["results"][name])
m["public_test_note"] = ("public_test*: ICDAR 2017 public test (30 pages), PAGE GT with glosses like the "
                         "training data; added later by experiments/E-B3-05/public_test_diva.sh.")
Path(sys.argv[1]).write_text(json.dumps(m, indent=2))
EOF
}

one "$ZS_RUN" "$W/pred/blla-7.2-public_test"
one "$FT_RUN" "$W/pred/ft-ep50-lim0-val0-seed42-public_test" -i "$FT_MODEL"
log done
