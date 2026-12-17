#!/usr/bin/env bash
# E-B0-03: layout stage of open OCR engines (Tesseract, OCRopus, Gamera) on the 60 probe pages, CPU only,
# next to E-B0-01's classical methods. No ground truth: counts, collapse rate, time per page.
#   KB_ROOT, DATA_ROOT as in experiments/README.md; environments from setup.sh; JOBS = processes (default 7)
# Finished page x engine outputs are reused, so it can be restarted.
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
E="$DATA_ROOT/_envs/e-b0-03"; W="$DATA_ROOT/_work/E-B0-03/full"; P="$KB_ROOT/probe/pages"
R="$KB_ROOT/runs/${DAY:-$(date +%Y%m%d)}-experimenter-ocr-engine-layout-probe"
J="${JOBS:-7}"; PY="$E/venv/bin/python"
export OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR="${TMPDIR:-$DATA_ROOT/_tmp}"
mkdir -p "$W" "$R"; cd "$KB_ROOT/experiments/E-B0-03"
T0=$(date +%s)
"$PY" "$KB_ROOT/probe/build_probe.py" check
for psm in 1 3; do
  "$PY" tess_layout.py "$P" "$W" --psm $psm --tessdata "$E/tessdata" --jobs "$J" | tee -a "$W/log-tesseract.txt"
done
"$E/gamera-venv/bin/python" gamera_layout.py "$P" "$W" --jobs "$J" --timeout 900 | tee -a "$W/log-gamera.txt"
"$E/kraken-venv/bin/python" kraken_layout.py "$P" "$W" --jobs "$J" | tee -a "$W/log-kraken.txt"
"$PY" ocropy_layout.py "$P" "$W" --py27 "$E/py27/bin/python2.7" --ocropy "$E/src/ocropy" --jobs "$J" | tee -a "$W/log-ocropy.txt"
# E-B0-01's code on the six example pages, for the side-by-side sheets only (its counts come from its run folder)
"$PY" "$KB_ROOT/experiments/E-B0-01/run_all.py" "$P" "$W/e-b0-01-raw" --methods xycut,voronoi --jobs 6 \
  --pages-only paper-02,report-07,form-05,print-06,handwriting-03,drawing-07 | tee -a "$W/log-e-b0-01.txt"
ENGINES=tesseract-psm1,tesseract-psm3,ocropy-default,ocropy-nocheck,kraken-legacy,gamera-xycut,gamera-rlsa,gamera-bbox,gamera-kise
"$PY" finish.py "$W" "$P" --methods "$ENGINES"
"$PY" "$KB_ROOT/experiments/E-B0-01/draw.py" "$W" "$P" --methods "$ENGINES"
"$PY" summarize.py "$W" "$KB_ROOT/probe" "$R" "$KB_ROOT/runs/20261217-experimenter-classical-segmentation-probe"
cp "$W/summary.csv" "$R/per-page.csv"
{ echo "experiment: E-B0-03"; echo "tier: T0"; echo "machine: DGX, CPU only, $J processes, one thread each"
  echo "pages: probe/ (60 pages, manifest sha256 $(sha256sum "$KB_ROOT/probe/manifest.csv" | cut -d' ' -f1))"
  echo "engines:"
  echo "  tesseract-psm1: {engine: tesseract 5.5.4 via tesserocr 2.13.0, psm: 1 (auto + OSD), lang: eng, model: tessdata_fast 87416418, layout: AnalyseLayout, also: Recognize + TSV}"
  echo "  tesseract-psm3: {engine: tesseract 5.5.4 via tesserocr 2.13.0, psm: 3 (auto), lang: eng, model: tessdata_fast 87416418, layout: AnalyseLayout, also: Recognize + TSV}"
  echo "  ocropy-default: {engine: ocropy fe78a04 on Python 2.7.18, steps: [ocropus-nlbin defaults, ocropus-gpageseg defaults]}"
  echo "  ocropy-nocheck: {engine: ocropy fe78a04 on Python 2.7.18, steps: [ocropus-nlbin defaults, ocropus-gpageseg -n --minscale 1 --maxlines 100000]}"
  echo "  kraken-legacy: {engine: kraken 7.3, steps: [binarization.nlbin defaults, pageseg.segment defaults]}"
  echo "  gamera-xycut: {engine: gamera 4.1.0, binarisation: to_onebit (otsu), call: projection_cutting(), args: defaults}"
  echo "  gamera-rlsa: {engine: gamera 4.1.0, binarisation: to_onebit (otsu), call: runlength_smearing(), args: defaults}"
  echo "  gamera-bbox: {engine: gamera 4.1.0, binarisation: to_onebit (otsu), call: bbox_merging(), args: defaults}"
  echo "  gamera-kise: {engine: gamera 4.1.0, binarisation: to_onebit (otsu), call: kise_block_extraction(), args: defaults, patch: float slice index fixed}"
  echo "postprocessing: {min_region_side_h: 0.5, h: E-B0-01 common.load_page (raw)}"
  echo "comparison: runs/20261217-experimenter-classical-segmentation-probe (per-page-raw.csv, per-page-noframe.csv)"
} > "$R/config.yaml"
echo "JOBS=$J bash experiments/E-B0-03/run.sh   # after: bash experiments/E-B0-03/setup.sh" > "$R/command.txt"
{ echo "== main venv ($PY)"; "$PY" -V; VIRTUAL_ENV="$E/venv" uv pip freeze
  "$PY" -c "import tesserocr; print(tesserocr.tesseract_version())"
  echo "== gamera venv"; "$E/gamera-venv/bin/python" -V; VIRTUAL_ENV="$E/gamera-venv" uv pip freeze
  echo "== kraken venv"; "$E/kraken-venv/bin/python" -V; VIRTUAL_ENV="$E/kraken-venv" uv pip freeze
  echo "== ocropy"; "$E/py27/bin/python2.7" -V 2>&1; "$E/py27/bin/python2.7" -m pip freeze 2>/dev/null
  echo "ocropy commit $(git -C "$E/src/ocropy" rev-parse HEAD) ($(git -C "$E/src/ocropy" remote get-url origin))"
  echo "tessdata: $(cd "$E/tessdata" && sha256sum *.traineddata | tr '\n' ' ')"
  echo "nvidia-smi: not used (CPU only)"; echo "layout-kb commit $(git -C "$KB_ROOT" rev-parse HEAD)"
  echo "load average at end: $(cut -d' ' -f1-3 /proc/loadavg) on $(nproc) cores"; } > "$R/env.txt"
cat "$W"/log-tesseract.txt "$W"/log-gamera.txt "$W"/log-kraken.txt "$W"/log-ocropy.txt "$W"/log-e-b0-01.txt > "$R/log.txt"
echo "ALL DONE in $(( $(date +%s) - T0 )) s" | tee -a "$R/log.txt"
