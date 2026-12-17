#!/usr/bin/env bash
# E-B0-02: the five E-B0-01 classical methods on PRImA (478 pages), two settings, scored against the
# PAGE XML ground truth. CPU only. Numbers only: no page image, crop or overlay leaves $DATA_ROOT.
#   KB_ROOT, DATA_ROOT  as in experiments/README.md;  PY = python with numpy, scipy, opencv;  JOBS = processes
#   PRIMA = the extracted dataset folder (Images/, XML/); default $DATA_ROOT/prima/PRImA Layout Analysis Dataset
#   (python scripts/drive_catalog.py get ds-prima-layout --dest $DATA_ROOT/prima)
# Restartable: finished page x method outputs are reused.
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
PY="${PY:-python3}"; JOBS="${JOBS:-8}"
PRIMA="${PRIMA:-$DATA_ROOT/prima/PRImA Layout Analysis Dataset}"
W="$DATA_ROOT/_work/E-B0-02"
R="$KB_ROOT/runs/${DAY:-$(date +%Y%m%d)}-experimenter-classical-segmentation-prima"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
[ -d "$PRIMA/Images" ] && [ -d "$PRIMA/XML" ] || { echo "PRImA not found at $PRIMA"; exit 1; }
mkdir -p "$W" "$R"; cd "$KB_ROOT/experiments/E-B0-02"
T0=$(date +%s)
"$PY" test_score.py
# TIFF (11 GB) -> identical grayscale PNG (1.2 GB), checked page by page; the home quota is tight
[ -z "$(ls "$PRIMA/Images" | grep '\.tif$' || true)" ] || "$PY" to_png.py "$PRIMA/Images" --jobs "$JOBS"
n=$(ls "$PRIMA/Images" | grep -c '\.png$'); [ "$n" = 478 ] || { echo "expected 478 pages, found $n"; exit 1; }
"$PY" run_methods.py "$PRIMA/Images" "$W/raw" --glob '*.png' --jobs "$JOBS" --timeout 900
"$PY" run_methods.py "$PRIMA/Images" "$W/noframe" --glob '*.png' --jobs "$JOBS" --timeout 900 --drop-frames
"$PY" score_prima.py "$PRIMA" "$W" "$W/per-page.csv" --jobs "$JOBS" --gt-stats "$W/gt-stats.json"
"$PY" summarize.py "$W" "$R"
{ echo "experiment: E-B0-02"; echo "tier: T0"; echo "machine: DGX, CPU only"
  echo "data: PRImA Layout Analysis Dataset, 478 TIFF pages + PAGE XML (Drive datasets/prima/prima-layout-analysis-dataset.zip, catalogue ds-prima-layout); TIFF converted by to_png.py to identical grayscale PNG"
  echo "settings: [raw, noframe]"; echo "methods: [xycut, rlsa, docstrum, voronoi, whitespace]   # E-B0-01 code, unchanged"
  echo "views: {text: TextRegion of any type, others don't-care; all: every region but Separator/Noise/Frame}"
  "$PY" -c "import regionscore as S
print('foreground: E-B0-01 Sauvola ink, raw setting, same mask for all methods')
print('ignore_share: %s   # prediction ignored if this share of its ink is in the don\'t-care zone and it overlaps no reference significantly' % S.IGNORE_SHARE)
print('significant_overlap: %s   # x min(|P|,|G|) fg pixels, for split / merge / miss' % S.SIG_SHARE)
print('iou_match: %s   # object view, fg IoU and area IoU' % S.IOU_MATCH)"
  ( cd "$KB_ROOT/experiments/E-B0-01" && "$PY" -c "import common as C, xycut, rlsa, docstrum, voronoi, whitespace, run_all as A
print('binarisation: {sauvola_k: %s, sauvola_r: %s, window_share: %s, global_ceiling: %s}' % (C.SAUVOLA_K, C.SAUVOLA_R, C.SAUVOLA_WINDOW, C.GLOBAL_CEILING))
print('min_area: %s' % C.MIN_AREA); print('min_region_side_h: %s' % A.MIN_REGION_SIDE_H)
print('frame_filter: {span: %s, fill: %s}' % (C.FRAME_SPAN, C.FRAME_FILL))
for m in (xycut, rlsa, docstrum, voronoi, whitespace): print('%s: %s' % (m.__name__, m.PARAMS))" )
} > "$R/config.yaml"
echo "JOBS=$JOBS bash experiments/E-B0-02/run.sh" > "$R/command.txt"
{ "$PY" -V; "$PY" -c "import numpy, scipy, cv2; print('numpy', numpy.__version__); print('scipy', scipy.__version__); print('opencv', cv2.__version__)"
  echo "nvidia-smi: not used (CPU only)"; echo "layout-kb commit $(git -C "$KB_ROOT" rev-parse HEAD) (E-B0-02 files uncommitted at run time)"; } > "$R/env.txt"
echo "ALL DONE in $(( $(date +%s) - T0 )) s"
