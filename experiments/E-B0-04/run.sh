#!/usr/bin/env bash
# E-B0-04: PDF vector text (PyMuPDF, pdfplumber) against image-based layout (the E-B0-01 methods) on the
# 26 born-digital probe pages. CPU only.
#   KB_ROOT, DATA_ROOT  as in experiments/README.md;  JOBS = processes for the classical methods
#   ENV = venv with PyMuPDF and pdfplumber (made here if missing; system site packages give numpy, scipy, opencv)
# Restartable: the classical methods skip finished page x method outputs.
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
JOBS="${JOBS:-8}"; ENV="${ENV:-$DATA_ROOT/_envs/vectortext}"
W="$DATA_ROOT/_work/E-B0-04"
R="$KB_ROOT/runs/${DAY:-$(date +%Y%m%d)}-experimenter-vector-text-probe"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
if [ ! -x "$ENV/bin/python" ]; then
  python3 -m venv --system-site-packages "$ENV"
  PIP_NO_CACHE_DIR=1 TMPDIR="${TMPDIR:-$DATA_ROOT/_tmp}" "$ENV/bin/pip" install -q "pymupdf==1.28.2" "pdfplumber==0.11.10"
fi
PY="$ENV/bin/python"
mkdir -p "$W" "$R"; cd "$KB_ROOT"
T0=$(date +%s)
python3 probe/build_probe.py check
PAGES=$(ls probe/pdf | sed 's/\.pdf$//' | paste -sd,)
# 1. vector layer, in probe image pixels
"$PY" experiments/E-B0-04/extract.py probe "$W/vector"
# 2. the E-B0-01 methods, unchanged, on the same 26 page images, both settings
( cd experiments/E-B0-01
  python3 run_all.py "$KB_ROOT/probe/pages" "$W/classical/raw" --pages-only "$PAGES" --jobs "$JOBS" --timeout 900
  python3 run_all.py "$KB_ROOT/probe/pages" "$W/classical/noframe" --pages-only "$PAGES" --jobs "$JOBS" --timeout 900 --drop-frames )
# 3. alignment, coverage, block agreement, reading order, tables; 4. run folder
"$PY" experiments/E-B0-04/compare.py probe "$W/vector" "$W/classical" "$W/compare"
"$PY" experiments/E-B0-04/summarize.py probe "$W/vector" "$W/classical" "$W/compare" "$R"
{ echo "experiment: E-B0-04"; echo "tier: T0"; echo "machine: DGX, CPU only"
  echo "pages: probe/ born-digital pages with a PDF (26: 10 paper, 10 report, 6 form), images rendered at 200 dpi by build_probe.py"
  echo "manifest_sha256: $(sha256sum probe/manifest.csv | cut -d' ' -f1)"
  echo "vector: {pymupdf: get_text words/dict (sort=False), find_tables() default, get_texttrace(); pdfplumber: extract_words(), extract_text_lines(), find_tables() default}"
  echo "coordinates: PDF points x (image width / page width) = 200/72 px, top-left origin, no rotation on any page"
  echo "image_methods: [xycut, rlsa, docstrum, voronoi, whitespace]   # E-B0-01 code and parameters, settings raw and noframe"
  echo "reference_for_scoring: PyMuPDF text blocks (lines for Docstrum lines); not ground truth"
  "$PY" -c "import sys; sys.path[:0]=['experiments/E-B0-02','experiments/E-B0-04']; import regionscore as S, compare as C
print('word_box_pad_px: %s' % C.PAD); print('alignment_grow_px: %s' % C.GROW)
print('textlike_components: height <= 3 h and width <= 15 h')
print('ignore_share: %s   # region ignored if this share of its ink lies outside every text block' % S.IGNORE_SHARE)
print('significant_overlap: %s' % S.SIG_SHARE); print('iou_match: %s' % S.IOU_MATCH)"
} > "$R/config.yaml"
echo "JOBS=$JOBS bash experiments/E-B0-04/run.sh" > "$R/command.txt"
{ "$PY" -V; "$PY" -c "import pymupdf, pdfplumber, numpy, scipy, cv2; print('pymupdf', pymupdf.__version__, '(MuPDF', pymupdf.mupdf_version + ')'); print('pdfplumber', pdfplumber.__version__); print('numpy', numpy.__version__); print('scipy', scipy.__version__); print('opencv', cv2.__version__)"
  "$ENV/bin/pip" freeze 2>/dev/null | grep -i -E "pymupdf|pdfplumber|pdfminer|pypdfium2|pillow" || true
  echo "nvidia-smi: not used (CPU only)"; echo "layout-kb commit $(git -C "$KB_ROOT" rev-parse HEAD) (E-B0-04 files uncommitted at run time)"; } > "$R/env.txt"
echo "ALL DONE in $(( $(date +%s) - T0 )) s"
