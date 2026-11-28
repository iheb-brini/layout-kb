#!/usr/bin/env bash
# E-B3-02 run: kraken 7.2 default baseline segmenter (segment -bl, stock blla.mlmodel)
# on the cBAD 2017 test split (Zenodo 1491441 v4), scored with the Transkribus
# BaseLineEvaluationScheme v0.1.3. Writes $KB_ROOT/runs/<YYYYMMDD>-experimenter-kraken-cbad2017/.
#
# Knobs (environment variables):
#   DEVICE=cuda:0     kraken --device value; pick the physical GPU with CUDA_VISIBLE_DEVICES
#   TRACKS="simple complex"
#   LIMIT=0           pages per track (0 = all; e.g. LIMIT=20 for a dry run)
#   CHUNK=100         pages per kraken invocation
#   OVERWRITE=0       1 = replace an existing run folder of the same name
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory}"

DEVICE="${DEVICE:-cuda:0}"
TRACKS="${TRACKS:-simple complex}"
LIMIT="${LIMIT:-0}"
CHUNK="${CHUNK:-100}"

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_DIR="$DATA_ROOT/_envs/kraken"
RAW="$DATA_ROOT/cbad-2017/raw"
EVAL_DIR="$ENV_DIR/tools/TranskribusBaseLineEvaluationScheme_v0.1.3"
EVAL_JAR="$EVAL_DIR/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
HELPER="$HERE/cbad_eval.py"

[ -f "$RAW/.extracted_ok" ] || { echo "run setup.sh first (dataset not ready)"; exit 1; }
[ -f "$EVAL_JAR" ] && [ -f "$ENV_DIR/java_path.txt" ] || { echo "run setup.sh first (evaluator/java missing)"; exit 1; }
# shellcheck disable=SC1091
source "$ENV_DIR/bin/activate"
JAVA_BIN="$(cat "$ENV_DIR/java_path.txt")"
KRAKEN_VER="$(python -c 'import importlib.metadata as m; print(m.version("kraken"))')"

RUN_ID="$(date +%Y%m%d)-experimenter-kraken-cbad2017"
RUN_DIR="$KB_ROOT/runs/$RUN_ID"
if [ -e "$RUN_DIR" ] && [ "${OVERWRITE:-0}" != 1 ]; then
  echo "$RUN_DIR exists; set OVERWRITE=1 to replace it"; exit 1
fi
rm -rf "$RUN_DIR"; mkdir -p "$RUN_DIR/examples" "$RUN_DIR/eval"
# Predictions are large-ish and stay outside the repository; they are reused on re-runs.
WORK="$DATA_ROOT/cbad-2017/work/kraken-$KRAKEN_VER"
mkdir -p "$WORK"

exec > >(tee -a "$RUN_DIR/log.txt") 2>&1
log() { printf '[run %(%H:%M:%S)T] %s\n' -1 "$*"; }
# Every command that produces a result goes through runcmd so command.txt is exact.
runcmd() { printf '%q ' "$@" >> "$RUN_DIR/command.txt"; echo >> "$RUN_DIR/command.txt"; "$@"; }
echo "# commands run by experiments/E-B3-02/run.sh, in order (cwd noted where it matters)" > "$RUN_DIR/command.txt"

log "run $RUN_ID  device=$DEVICE  tracks=[$TRACKS]  limit=$LIMIT  kraken=$KRAKEN_VER"

# ---------------------------------------------------------------- env.txt
{
  echo "## date";            date -Is
  echo "## host";            hostname
  echo "## python";          python --version
  echo "## kraken";          kraken --version 2>&1 || true
  echo "## blla.mlmodel md5"; md5sum "$(python -c 'from importlib import resources; print(resources.files("kraken").joinpath("blla.mlmodel"))')"
  echo "## torch";           python -c 'import torch; print(torch.__version__, "cuda", torch.version.cuda, "available", torch.cuda.is_available())'
  echo "## CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}"
  echo "## nvidia-smi";      (nvidia-smi 2>&1 | head -15) || echo "nvidia-smi not available"
  echo "## java";            "$JAVA_BIN" -version 2>&1
  echo "## evaluator jar sha256"; sha256sum "$EVAL_JAR"
  echo "## code commit (KB_ROOT)"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
  git -C "$KB_ROOT" status --porcelain -- experiments/E-B3-02 2>/dev/null | sed 's/^/dirty: /' || true
  echo "## pip freeze";      python -m pip freeze
} > "$RUN_DIR/env.txt" 2>&1

# ---------------------------------------------------------------- config.yaml
cat > "$RUN_DIR/config.yaml" <<EOF
experiment: E-B3-02
tier: T2            # experiments.csv row says T1; the owner approved it for the DGX (T2 in machines.csv)
machine: DGX
gpu_class: S
method: kraken default baseline segmenter (blla.mlmodel shipped in kraken $KRAKEN_VER)
kraken_version: "$KRAKEN_VER"
kraken_command: "kraken -I <glob> -o .json --device $DEVICE segment -bl"
segment_options: {baseline: true, model: "stock (SEGMENTATION_DEFAULT_MODEL)", text_direction: "default", precision: "default (32)"}
device: "$DEVICE"
dataset: dataset/cbad-2017
dataset_source: https://zenodo.org/records/1491441
dataset_file: READ-ICDAR2017-cBAD-dataset-v4.zip
split: test
tracks: [$(echo "$TRACKS" | sed 's/ /, /g')]
limit_pages_per_track: $LIMIT
evaluator: TranskribusBaseLineEvaluationScheme v0.1.3 (prebuilt jar, repo commit 7a2c86abcb41)
evaluator_options: {tolerance: "dynamic (minT=-1, maxT=-1, tool default)", region_filter: "off for main numbers; -r variant reported separately for track simple"}
evaluator_input_format: "txt, one baseline per line x1,y1;x2,y2;... (converted by cbad_eval.py)"
score_definition: "P and R averaged over pages; F_1 computed from the averaged P and R (tool output)"
EOF

# ---------------------------------------------------------------- GPU memory monitor
GPU_LOG="$RUN_DIR/gpu_mem.csv"
MON_PID=""
if command -v nvidia-smi >/dev/null 2>&1; then
  nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits -l 2 > "$GPU_LOG" 2>/dev/null &
  MON_PID=$!
fi
cleanup() { [ -n "$MON_PID" ] && kill "$MON_PID" 2>/dev/null || true; }
trap cleanup EXIT

# ---------------------------------------------------------------- smoke test
# kraken CLI per docs (kraken.re/7.2 user_guide/inference): -i <src> <dest>, -n native JSON,
# --device, then the segment subcommand with -bl. Default model is used when -i/--model is absent.
OUT_FLAG="-n"; OUT_EXT=".json"
first_img=$(find "$RAW/Test-Baseline Competition - Simple Documents" -mindepth 2 -maxdepth 2 -type f -iname '*.jpg' | sort | sed -n 1p)  # not head: under pipefail, head closing the pipe gives SIGPIPE (exit 141) once the list exceeds the 64 KB pipe buffer
mkdir -p "$WORK/smoke"
if runcmd kraken -i "$first_img" "$WORK/smoke/page.json" -n --device "$DEVICE" segment -bl \
   && python -c 'import json,sys; d=json.load(open(sys.argv[1])); assert "lines" in d' "$WORK/smoke/page.json"; then
  log "smoke test ok (native JSON)"
else
  log "DEVIATION: native JSON output failed on the smoke page; falling back to PAGE XML (-x)."
  log "Note: kraken's pagexml template writes a TextLine only when the line has a boundary polygon."
  OUT_FLAG="-x"; OUT_EXT=".xml"
  runcmd kraken -i "$first_img" "$WORK/smoke/page.xml" -x --device "$DEVICE" segment -bl \
    || { log "FAILED: kraken segment -bl does not run on $first_img"; exit 1; }
fi
echo "output_format: \"$OUT_FLAG ($OUT_EXT)\"" >> "$RUN_DIR/config.yaml"

evaluate() {  # name truth.lst reco.lst [extra flags]
  local name="$1" truth="$2" reco="$3"; shift 3
  echo "# cwd: $RUN_DIR/eval" >> "$RUN_DIR/command.txt"
  ( cd "$RUN_DIR/eval" && runcmd "$JAVA_BIN" -Xmx8g -Djava.awt.headless=true -jar "$EVAL_JAR" \
        "$truth" "$reco" -no_s "$@" ) > "$RUN_DIR/eval/$name.txt" 2>&1 \
    || log "evaluator returned non-zero for $name (see eval/$name.txt)"
  python "$HELPER" parse --eval-out "$RUN_DIR/eval/$name.txt" --out "$RUN_DIR/eval/$name.json" \
    || log "could not parse evaluator output for $name"
}

declare -A SECS PAGES
for track in $TRACKS; do
  TW="$WORK/$track"; PRED="$TW/pred"; mkdir -p "$PRED"
  log "== track $track: prepare"
  runcmd python "$HELPER" prepare --raw "$RAW" --track "$track" --work "$TW" --limit "$LIMIT"

  # pending = pages without a prediction yet (re-runs resume)
  mapfile -t KEYS < <(tail -n +2 "$TW/manifest.tsv" | cut -f1)
  PAGES[$track]=${#KEYS[@]}
  pending=()
  for k in "${KEYS[@]}"; do [ -s "$PRED/$k$OUT_EXT" ] || pending+=("$k"); done
  log "track $track: ${#KEYS[@]} pages, ${#pending[@]} to segment"

  t0=$(date +%s)
  i=0
  while [ "$i" -lt "${#pending[@]}" ]; do
    CH="$TW/chunk"; rm -rf "$CH"; mkdir -p "$CH"
    for k in "${pending[@]:$i:$CHUNK}"; do
      src=$(find "$TW/img" -maxdepth 1 -name "$k.*" | head -1)
      ln -s "$(readlink -f "$src")" "$CH/$(basename "$src")"
    done
    # -I glob, -o suffix: kraken replaces the image suffix (Path.with_suffix in kraken/kraken.py)
    runcmd kraken -I "$CH/*.[jJ][pP][gG]" -o "$OUT_EXT" "$OUT_FLAG" --device "$DEVICE" segment -bl \
      || log "kraken batch exited non-zero (a page failed); retrying the rest of the chunk page by page"
    for img in "$CH"/*.[jJ][pP][gG]; do
      out="${img%.*}$OUT_EXT"
      if [ ! -s "$out" ]; then
        runcmd kraken -i "$img" "$out" "$OUT_FLAG" --device "$DEVICE" segment -bl \
          || { log "page failed: $(basename "$img")"; echo "$(basename "$img")" >> "$RUN_DIR/failed_pages_$track.txt"; }
      fi
      if [ -s "$out" ]; then mv "$out" "$PRED/"; fi
    done
    i=$((i + CHUNK))
    log "track $track: $(( i < ${#pending[@]} ? i : ${#pending[@]} ))/${#pending[@]} segmented"
  done
  rm -rf "$TW/chunk"
  SECS[$track]=$(( $(date +%s) - t0 ))
  log "track $track: segmentation took ${SECS[$track]} s for ${#pending[@]} new pages"

  log "== track $track: convert and evaluate"
  runcmd python "$HELPER" convert --work "$TW" --pred "$PRED"
  cp "$TW/convert_summary.json" "$RUN_DIR/eval/convert_$track.json"

  # Sanity: GT against itself must give P = R = F = 1 (checks converter + tool).
  head -20 "$TW/truth.lst" > "$TW/sanity.lst"
  evaluate "sanity_$track" "$TW/sanity.lst" "$TW/sanity.lst"
  # Main number: GT txt vs prediction txt, no region filter.
  evaluate "$track" "$TW/truth.lst" "$TW/reco.lst"
  if [ "$track" = simple ]; then
    # UNVERIFIED variant: truth read from PAGE XML (namespace rewritten to http://) with -r,
    # which drops hypotheses outside the GT text regions (Metric_BL_run.java option help).
    # Whether the 2017 competition scored track A this way is not confirmed; check the
    # cBAD 2017 paper before comparing with reported numbers. If eval/simple_region.txt
    # shows "Error loading" for most pages, the XML was not readable and the variant is void.
    evaluate "simple_region" "$TW/truth_xml.lst" "$TW/reco.lst" -r
  fi

  # Examples: first 3 pages of the track -> PAGE XML + overlay (GT blue, prediction red)
  for k in "${KEYS[@]:0:3}"; do
    src=$(find "$TW/img" -maxdepth 1 -name "$k.*" | head -1)
    runcmd kraken -i "$src" "$RUN_DIR/examples/${track}__$k.xml" -x --device "$DEVICE" segment -bl \
      || log "example PAGE XML failed for $k"
    python "$HELPER" overlay --image "$src" --gt "$TW/gt_txt/$k.txt" \
      --pred "$TW/reco_txt/$k.txt" --out "$RUN_DIR/examples/${track}__$k.jpg" \
      || log "overlay failed for $k"
  done
done

# ---------------------------------------------------------------- probe set (if present)
PROBE="$KB_ROOT/probe/pages"
nprobe=0
if [ -d "$PROBE" ]; then
  mkdir -p "$RUN_DIR/examples/probe"
  while IFS= read -r -d '' p; do
    b=$(basename "${p%.*}")
    runcmd kraken -i "$p" "$RUN_DIR/examples/probe/$b.xml" -x --device "$DEVICE" segment -bl \
      && python "$HELPER" overlay --image "$p" --pred "$RUN_DIR/examples/probe/$b.xml" \
           --out "$RUN_DIR/examples/probe/$b.jpg" || log "probe page failed: $b"
    nprobe=$((nprobe + 1))
  done < <(find "$PROBE" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' -o -iname '*.tif' -o -iname '*.tiff' \) -print0 | sort -z)
fi
log "probe pages segmented: $nprobe (probe/pages was empty when the pack was written)"

# ---------------------------------------------------------------- metrics.json
cleanup; MON_PID=""
peak_mib=null
if [ -s "$GPU_LOG" ]; then peak_mib=$(awk -F', *' '{if ($2+0>m) m=$2+0} END{print m+0}' "$GPU_LOG"); fi
evals=(); timing="{"
for track in $TRACKS; do
  evals+=("$track=$RUN_DIR/eval/$track.json" "sanity_$track=$RUN_DIR/eval/sanity_$track.json")
  if [ "$track" = simple ]; then evals+=("simple_region_UNVERIFIED=$RUN_DIR/eval/simple_region.json"); fi
  timing+="\"$track\": {\"pages\": ${PAGES[$track]}, \"segmentation_seconds\": ${SECS[$track]}},"
done
timing="${timing%,}}"
python "$HELPER" metrics --out "$RUN_DIR/metrics.json" --eval "${evals[@]}" \
  --extra "kraken_version=\"$KRAKEN_VER\"" "device=\"$DEVICE\"" "timing=$timing" \
          "peak_gpu_memory_used_mib_all_processes=$peak_mib" "output_format=\"$OUT_FLAG\""

# ---------------------------------------------------------------- notes.md
cat > "$RUN_DIR/notes.md" <<EOF
# E-B3-02 — kraken default baseline segmentation on cBAD 2017 test

## What was run
- kraken $KRAKEN_VER, \`segment -bl\` with the stock model (kraken/blla.mlmodel, model card
  https://zenodo.org/records/22879549), device $DEVICE, output $OUT_FLAG, default precision.
- Data: READ-ICDAR2017-cBAD-dataset-v4.zip (Zenodo 1491441), test split, tracks: $TRACKS,
  limit per track: $LIMIT (0 = all).
- Scoring: TranskribusBaseLineEvaluationScheme v0.1.3 prebuilt jar, txt input, dynamic tolerance.
  Main numbers have no region filter. \`simple_region_UNVERIFIED\` uses \`-r\` (see README).
- Numbers: metrics.json. Full tool output with per-page P/R/F: eval/*.txt.
- Examples: examples/ (PAGE XML from kraken, overlays: GT blue, prediction red).

## Deviations and things to check
- Dataset is v4 of the record (adds page regions and page-split separators). The competition
  itself used v3 (Zenodo 1208366, per the record description). Scores may not be comparable 1:1.
- The stock model was trained on cBAD 2019 among others (model card). Whether cBAD 2019 reuses
  any cBAD 2017 test page is not known; treat the score as possibly optimistic until checked.
- Sanity rows (GT vs GT on 20 pages) must read 1.0; if not, the converter or tool is wrong.
- Pages the evaluator could not load are excluded by the tool from the averages: compare
  pages_loaded with pages_total in metrics.json.
- Failed pages (if any): failed_pages_*.txt. They are scored as empty predictions.
- peak GPU memory is nvidia-smi memory.used over all processes on visible GPUs, sampled every 2 s.

## Comparison with reported numbers (fill in later)
Reported numbers come from read_paper leads, not from this pack (experiments/README.md).

| track | our P | our R | our F | reported F | source (url#where) | comment |
| --- | --- | --- | --- | --- | --- | --- |
| simple (A) | | | | | | |
| complex (B) | | | | | | |
EOF

log "done. Run folder: $RUN_DIR"
du -sh "$RUN_DIR" || true
