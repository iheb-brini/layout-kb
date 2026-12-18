#!/usr/bin/env bash
# E-B3-01: classical text-line / baseline finders (projection profile, Docstrum, RLSA) on the cBAD 2017
# test split, scored with the Transkribus BaseLineEvaluationScheme v0.1.3 (cBAD metric). CPU only.
#   KB_ROOT, DATA_ROOT as in experiments/README.md; JOBS = processes (default 8); PY = python3 with
#   numpy, scipy, opencv-python, Pillow. Steps: fetch data (fetch.sh), evaluator, prepare work folders,
#   parameter grid on train pages, test run, scoring, summary.
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
PY="${PY:-python3}"; JOBS="${JOBS:-8}"
HERE="$KB_ROOT/experiments/E-B3-01"
W="$DATA_ROOT/_work/E-B3-01"; RAW="$DATA_ROOT/cbad-2017/raw"
R="$KB_ROOT/runs/${DAY:-$(date +%Y%m%d)}-experimenter-classical-baselines-cbad2017"
TOOLS="$DATA_ROOT/_envs/e-b3-01/tools"
JAR="$TOOLS/TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
CE="$KB_ROOT/experiments/E-B3-02/cbad_eval.py"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p "$W" "$R"
exec > >(tee -a "$R/log.txt") 2>&1
echo "# commands run by experiments/E-B3-01/run.sh" > "$R/command.txt"
runcmd() { printf '%q ' "$@" >> "$R/command.txt"; echo >> "$R/command.txt"; "$@"; }
log() { printf '[E-B3-01 %(%H:%M:%S)T] %s\n' -1 "$*"; }
T0=$(date +%s)

# 1. data: test + train of cBAD 2017 v4 from the Drive copy (streams two byte ranges, ~4.3 GB on disk)
[ -f "$RAW/.extracted_ok" ] || runcmd bash "$HERE/fetch.sh"

# 2. evaluator: same tarball, commit and checksums as experiments/E-B3-02/setup.sh; self-test F 0.8058
if [ ! -f "$JAR" ]; then
  mkdir -p "$TOOLS"
  runcmd curl -fsSL -o "$TOOLS/ev.tgz" https://raw.githubusercontent.com/Transkribus/TranskribusBaseLineEvaluationScheme/7a2c86abcb413f0c3be364132040eb98240238f4/TranskribusBaseLineEvaluationScheme_v0.1.3.tar.gz
  echo "7b19183cae117e21dbf5cef279cc449a1ffd4da4b68aa260e6753cde217fd153  $TOOLS/ev.tgz" | sha256sum -c -
  tar -xzf "$TOOLS/ev.tgz" -C "$TOOLS"; rm -f "$TOOLS/ev.tgz"
fi
echo "ede5b057efec80d548e280041234b0c5c567f98ab75cdc4215355532b98df440  $JAR" | sha256sum -c -
( cd "$(dirname "$JAR")" && java -Djava.awt.headless=true -jar "$JAR" truth.lst reco.lst -no_s 2>/dev/null | grep -q "Resulting F_1 value: 0.8058" ) \
  && log "evaluator self-test ok (F_1 0.8058)" || { log "evaluator self-test FAILED"; exit 1; }

# 3. work folders (E-B3-02's prepare: GT baselines as txt, manifest). Train folders through a
#    symlink farm that names the Train folders like the Test ones prepare expects.
mkdir -p "$W/train_raw"
ln -sfn "$RAW/Train-Baseline Competition - Simple Documents" "$W/train_raw/Test-Baseline Competition - Simple Documents"
ln -sfn "$RAW/Train-Baseline Competition - Complex Documents" "$W/train_raw/Test-Baseline Competition - Complex Documents"
for t in simple complex; do
  [ -f "$W/test-$t/manifest.tsv" ] || runcmd "$PY" "$CE" prepare --raw "$RAW" --track "$t" --work "$W/test-$t"
  [ -f "$W/train-$t/manifest.tsv" ] || runcmd "$PY" "$CE" prepare --raw "$W/train_raw" --track "$t" --work "$W/train-$t"
done

# 4. parameter grid on train pages (every 3rd page), all 18 variants of tune_grid.json
V=$("$PY" -c "import json; print(' '.join(json.load(open('$HERE/tune_grid.json'))))")
runcmd "$PY" "$HERE/run_cbad.py" --work "$W/train-simple" --out "$W/tune/simple" --settings page regions --variants "$HERE/tune_grid.json" --jobs "$JOBS" --every 3
runcmd "$PY" "$HERE/run_cbad.py" --work "$W/train-complex" --out "$W/tune/complex" --settings page --variants "$HERE/tune_grid.json" --jobs "$JOBS" --every 3
runcmd "$PY" "$HERE/score.py" --work "$W/train-simple" --out "$W/tune/simple" --evaldir "$W/tune/eval" --jar "$JAR" --jobs 6 --prefix simple_ --pairs $(for v in $V; do echo "regions/$v page/$v"; done)
runcmd "$PY" "$HERE/score.py" --work "$W/train-complex" --out "$W/tune/complex" --evaldir "$W/tune/eval" --jar "$JAR" --jobs 6 --prefix complex_ --pairs $(for v in $V; do echo "page/$v"; done)

# 5. test run with the chosen settings (defaults in lines.py; the choice is re-derived in tuning.md)
runcmd "$PY" "$HERE/run_cbad.py" --work "$W/test-simple" --out "$W/test/simple" --settings page regions --jobs "$JOBS"
runcmd "$PY" "$HERE/run_cbad.py" --work "$W/test-complex" --out "$W/test/complex" --settings page --jobs "$JOBS"
runcmd "$PY" "$HERE/score.py" --work "$W/test-simple" --out "$W/test/simple" --evaldir "$W/test/eval" --jar "$JAR" --jobs 6 --prefix simple_ \
  --pairs regions/pp regions/docstrum regions/rlsa page/pp page/docstrum page/rlsa
runcmd "$PY" "$HERE/score.py" --work "$W/test-complex" --out "$W/test/complex" --evaldir "$W/test/eval" --jar "$JAR" --jobs 6 --prefix complex_ \
  --pairs page/pp page/docstrum page/rlsa
# sanity: GT against itself on 20 pages per track must give 1.0
for t in simple complex; do
  head -20 "$W/test/eval/lists/${t}_page__pp.truth.lst" > "$W/test/eval/lists/sanity_$t.lst"
  ( cd "$W/test/eval" && java -Djava.awt.headless=true -jar "$JAR" "lists/sanity_$t.lst" "lists/sanity_$t.lst" -no_s > "sanity_$t.txt" 2>&1 )
  "$PY" "$CE" parse --eval-out "$W/test/eval/sanity_$t.txt" --out "$W/test/eval/sanity_$t.json"
done

# 6. run folder: per-test-run eval output, summary tables, config, env
mkdir -p "$R/eval"
cp "$W"/test/eval/*.json "$R/eval/"
for f in "$W"/test/eval/*.txt; do gzip -c "$f" > "$R/eval/$(basename "$f").gz"; done
for t in simple complex; do cp "$W/test/$t/run_summary.json" "$R/eval/run_summary_$t.json"; done
runcmd "$PY" "$HERE/summarize.py" --run "$R" --work "$W"
{ echo "experiment: E-B3-01"; echo "tier: T2"; echo "machine: DGX $(hostname), CPU only, $JOBS processes"
  echo "dataset: dataset/cbad-2017 (READ-ICDAR2017-cBAD v4, Zenodo 1491441, CC-BY-SA-4.0), Drive datasets/cbad-2017/cbad-2017.zip"
  echo "split: test (Track A simple 539 pages, Track B complex 1010 pages); parameters chosen on every 3rd train page (72 + 90)"
  echo "settings: {simple: [regions, page], complex: [page]}"
  echo "evaluator: TranskribusBaseLineEvaluationScheme v0.1.3 (commit 7a2c86abcb41), txt input, dynamic tolerance, no -r"
  echo "baseline_rule: polygon_lower_quarter_v1 (experiments/shared/arabic_lines/alines.py) on the hull of each line's component boxes"
  "$PY" -c "
import sys; sys.path.insert(0, '$HERE'); import lines as L, run_cbad as RC, docstrum as D, common as C
print('max_side_px:', RC.MAX_SIDE)
print('binarisation: {sauvola_k: %s, sauvola_r: %s, window_share: %s, global_ceiling: %s, drop_frames: true}' % (C.SAUVOLA_K, C.SAUVOLA_R, C.SAUVOLA_WINDOW, C.GLOBAL_CEILING))
print('large_components: {h: %s, w_h: %s}' % (L.LARGE_H, L.LARGE_W_H))
print('min_len_h:', L.MIN_LEN_H); print('max_tilt_deg:', L.MAX_TILT_DEG)
print('pp:', L.PP); print('rlsa:', L.RL); print('docstrum:', {**D.PARAMS, **L.DS})"
} > "$R/config.yaml"
{ echo "## date"; date -Is; echo "## host"; hostname; "$PY" -V
  "$PY" -c "import numpy, scipy, cv2, PIL; print('numpy', numpy.__version__); print('scipy', scipy.__version__); print('opencv', cv2.__version__); print('Pillow', PIL.__version__)"
  echo "## java"; java -version 2>&1; echo "## evaluator jar sha256"; sha256sum "$JAR"
  echo "## layout-kb commit"; git -C "$KB_ROOT" rev-parse HEAD; git -C "$KB_ROOT" status --porcelain -- experiments/E-B3-01 | sed 's/^/dirty: /'
  echo "## GPU: not used"; } > "$R/env.txt" 2>&1
log "ALL DONE in $(( $(date +%s) - T0 )) s; run folder $R"
