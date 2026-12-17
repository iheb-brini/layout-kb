#!/usr/bin/env bash
# E-B0-01: five classical page segmentation methods on the 60 probe pages, two settings
# (raw: as specified; noframe: page frames and borders removed first). CPU only.
#   KB_ROOT, DATA_ROOT  as in experiments/README.md;  PY = python with numpy, scipy, opencv;  JOBS = processes
# Finished page x method outputs are reused, so it can be restarted.
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
PY="${PY:-python3}"; W="$DATA_ROOT/_work/E-B0-01/full"
R="$KB_ROOT/runs/${DAY:-$(date +%Y%m%d)}-experimenter-classical-segmentation-probe"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p "$W" "$R"; cd "$KB_ROOT/experiments/E-B0-01"
T0=$(date +%s)
"$PY" "$KB_ROOT/probe/build_probe.py" check
"$PY" test_methods.py
"$PY" run_all.py "$KB_ROOT/probe/pages" "$W/raw" --jobs "${JOBS:-8}" --timeout 900
"$PY" run_all.py "$KB_ROOT/probe/pages" "$W/noframe" --jobs "${JOBS:-8}" --timeout 900 --drop-frames
for v in raw noframe; do "$PY" draw.py "$W/$v" "$KB_ROOT/probe/pages"; done
"$PY" summarize.py "$W" "$KB_ROOT/probe" "$R"
{ echo "experiment: E-B0-01"; echo "tier: T0"; echo "machine: DGX, CPU only"
  echo "pages: probe/ (60 pages, manifest sha256 $(sha256sum "$KB_ROOT/probe/manifest.csv" | cut -d' ' -f1))"
  echo "settings: [raw, noframe]"; echo "methods: [xycut, rlsa, docstrum, voronoi, whitespace]"
  "$PY" -c "import common as C, xycut, rlsa, docstrum, voronoi, whitespace, run_all as A
print('binarisation: {sauvola_k: %s, sauvola_r: %s, window_share: %s, global_ceiling: %s}' % (C.SAUVOLA_K, C.SAUVOLA_R, C.SAUVOLA_WINDOW, C.GLOBAL_CEILING))
print('min_area: %s' % C.MIN_AREA); print('min_region_side_h: %s' % A.MIN_REGION_SIDE_H)
print('frame_filter: {span: %s, fill: %s}' % (C.FRAME_SPAN, C.FRAME_FILL))
for m in (xycut, rlsa, docstrum, voronoi, whitespace): print('%s: %s' % (m.__name__, m.PARAMS))"
} > "$R/config.yaml"
echo "JOBS=${JOBS:-8} bash experiments/E-B0-01/run.sh" > "$R/command.txt"
{ "$PY" -V; "$PY" -c "import numpy, scipy, cv2; print('numpy', numpy.__version__); print('scipy', scipy.__version__); print('opencv', cv2.__version__)"
  echo "nvidia-smi: not used (CPU only)"; echo "layout-kb commit $(git -C "$KB_ROOT" rev-parse HEAD)"; } > "$R/env.txt"
echo "ALL DONE in $(( $(date +%s) - T0 )) s"
