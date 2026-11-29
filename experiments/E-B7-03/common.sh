# Shared settings for E-B7-03. Sourced by setup.sh, run.sh and job.sh; not run directly.
# Paths come only from KB_ROOT and DATA_ROOT (experiments/README.md).
#
# Reuse by path (nothing below is copied from the other packs):
#   E-B2-04/common.sh  -> ENV_YOLO, SRC_YOLO, DLY_COMMIT, W_DLY_PRETRAIN, W_DLY_RELEASED, EVAL_COCO,
#                         write_env_txt, trim_log
#   E-B2-04/runinfo.py -> config.yaml and metrics.json of every run folder
#   E-B2-04/predict_yolo.py, E-B2-02/predict.py, E-B2-02/eval_coco.py, E-B6-01/paddleocrvl_infer.py,
#   E-B4-03/textbite_zip.py (TextBite range download)

[ -n "${KB_ROOT:-}" ] || { echo "E-B7-03 ERROR: KB_ROOT is not set (export KB_ROOT=/path/to/layout-kb)" >&2; exit 1; }
[ -n "${DATA_ROOT:-}" ] || { echo "E-B7-03 ERROR: DATA_ROOT is not set (export DATA_ROOT=/path/with/space)" >&2; exit 1; }
[ -f "$KB_ROOT/experiments/E-B2-04/common.sh" ] || { echo "E-B7-03 ERROR: $KB_ROOT/experiments/E-B2-04/common.sh not found (pull the E-B2-04 pack)" >&2; exit 1; }

# shellcheck source=../E-B2-04/common.sh
source "$KB_ROOT/experiments/E-B2-04/common.sh"
# Our own names after E-B2-04's (which sets the same generic variables for itself).
die() { echo "E-B7-03 ERROR: $*" >&2; exit 1; }
info() { echo "[E-B7-03] $*"; }
PACK_DIR="$KB_ROOT/experiments/E-B7-03"
EXPERIMENT_ID="E-B7-03"
TIER="T2"
MACHINE="DGX"
CKPT_ROOT="$DATA_ROOT/_checkpoints/E-B7-03"
B202="$KB_ROOT/experiments/E-B2-02"
B204="$KB_ROOT/experiments/E-B2-04"
B601="$KB_ROOT/experiments/E-B6-01"
RUNINFO="$B204/runinfo.py"
B403_ZIP="$KB_ROOT/experiments/E-B4-03/textbite_zip.py"

# ---------------------------------------------------------------- environments of the earlier packs
ENVS="$DATA_ROOT/_envs"
W="$DATA_ROOT/_weights"
# yolov8n.pt for the fork's AMP check (job.sh copies it into each fine-tune cwd; setup.sh fetches it).
# Ultralytics assets v8.1.0, AGPL-3.0 like the fork. sha256 recorded on the DGX, 2026-11-28.
W_YOLOV8N="$W/E-B7-03/yolov8n.pt"
YOLOV8N_URL="https://github.com/ultralytics/assets/releases/download/v8.1.0/yolov8n.pt"
YOLOV8N_SHA256="31e20dde3def09e2cf938c7be6fe23d9150bbbe503982af13345706515f2ef95"
# E-B2-02 (setup.sh: make_env writes $ENVS/<name>/.ok, hf_get writes <weights dir>/.ok)
ENV_SCORER="$ENVS/E-B2-02-scorer"
PY_STD="$ENV_SCORER/bin/python"          # also runs our standard-library helpers
E_B2_02_METHODS="doclayout-yolo aryn-deformable-detr docling-heron"
# E-B6-01 (setup.sh section 1-2)
ENV_PADDLE="$ENVS/vlm-parser-paddleocr-vl"
W_VL="$W/PaddleOCR-VL"
W_LAYOUT="$W/PP-DocLayoutV2"
# E-B2-04 YOLO venv also runs data preparation (it has Pillow)
PY_YOLO="$ENV_YOLO/bin/python"

# Per-method zero-shot settings, exactly as E-B2-02/run.sh method_settings() (sources in E-B2-02/README.md).
zs_method_settings() {
  case "$1" in
    doclayout-yolo)
      ZS_WEIGHTS="$W/doclayout-yolo-doclaynet-docsynth/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt"
      ZS_REPO="juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained@51b2c54a642013022382c3d2bd76e84b07656b4a"
      ZS_ARGS=(--imgsz 1120 --conf 0.001 --iou 0.7 --max-det 300) ;;
    aryn-deformable-detr)
      ZS_WEIGHTS="$W/aryn-deformable-detr-doclaynet"
      ZS_REPO="Aryn/deformable-detr-DocLayNet@d5503a90ae08dd43565de6984a5dd7924cad2400"
      ZS_ARGS=(--conf 0.0 --max-det 100) ;;
    docling-heron)
      ZS_WEIGHTS="$W/docling-layout-heron"
      ZS_REPO="docling-project/docling-layout-heron@8f39ad3c0b4c58e9c2d2c84a38465abf757272d8"
      ZS_ARGS=(--conf 0.0 --max-det 300) ;;
    paddleocr-vl)
      ZS_WEIGHTS="$W_VL"
      ZS_REPO="PaddlePaddle/PaddleOCR-VL + PaddlePaddle/PP-DocLayoutV2 (revisions in E-B6-01/setup.sh)"
      ZS_ARGS=() ;;
    *) die "unknown zero-shot method $1" ;;
  esac
}

# ---------------------------------------------------------------- datasets
HORAE_DIR="$DATA_ROOT/horae-lsv2"
TEXTBITE_DIR="$DATA_ROOT/textbite"
# TextBite v1.0.2 (Zenodo 15746283), the record the dataset's GitHub README links. Same folder as
# E-B4-03/setup.sh (TB_DIR), so both packs read one copy of coco/ and images/.
TEXTBITE_RAW="$TEXTBITE_DIR/raw/v1.0.2"
TEXTBITE_URL="https://zenodo.org/api/records/15746283/files/textbite-dataset.zip/content"
TEXTBITE_ZIP_SIZE=11699948641
ds_settings() {  # sets DS_DIR DS_IMAGES DS_COCO TEST_GT MAPPING SPLIT_FILE
  case "$1" in
    horae-lsv2) DS_DIR="$HORAE_DIR"; DS_IMAGES="$HORAE_DIR/raw/images" ;;
    textbite)   DS_DIR="$TEXTBITE_DIR"; DS_IMAGES="$TEXTBITE_RAW/images" ;;
    *) die "unknown dataset $1 (horae-lsv2 or textbite)" ;;
  esac
  DS_COCO="$DS_DIR/coco"
  TEST_GT="$DS_COCO/test.json"
  MAPPING="$PACK_DIR/mapping_$1.json"
  SPLIT_FILE="$PACK_DIR/splits/$1.json"
}

# ---------------------------------------------------------------- checks of the earlier packs
# Prints one line per missing piece and returns non-zero if anything is missing.
check_e_b2_02() {
  local bad=0 m
  for f in "$B202/predict.py" "$B202/eval_coco.py"; do [ -f "$f" ] || { echo "missing $f (pull the E-B2-02 pack)"; bad=1; }; done
  [ -f "$ENV_SCORER/.ok" ] || { echo "missing venv $ENV_SCORER -> run experiments/E-B2-02/setup.sh"; bad=1; }
  for m in $E_B2_02_METHODS; do
    [ -f "$ENVS/E-B2-02-$m/.ok" ] || { echo "missing venv $ENVS/E-B2-02-$m -> run experiments/E-B2-02/setup.sh"; bad=1; }
    zs_method_settings "$m"
    if [ -d "$ZS_WEIGHTS" ]; then [ -f "$ZS_WEIGHTS/.ok" ] || { echo "weights $ZS_WEIGHTS not verified -> run experiments/E-B2-02/setup.sh"; bad=1; }
    else [ -f "$(dirname "$ZS_WEIGHTS")/.ok" ] || { echo "missing weights $ZS_WEIGHTS -> run experiments/E-B2-02/setup.sh"; bad=1; }; fi
  done
  return $bad
}
check_e_b2_04() {
  local bad=0
  for f in "$B204/predict_yolo.py" "$B204/runinfo.py"; do [ -f "$f" ] || { echo "missing $f (pull the E-B2-04 pack)"; bad=1; }; done
  [ -f "$ENV_YOLO/.e-b2-04-ok" ] || { echo "missing venv $ENV_YOLO -> run experiments/E-B2-04/setup.sh"; bad=1; }
  if [ -d "$SRC_YOLO/.git" ]; then
    [ "$(git -C "$SRC_YOLO" rev-parse HEAD 2>/dev/null)" = "$DLY_COMMIT" ] || { echo "$SRC_YOLO is not at $DLY_COMMIT -> run experiments/E-B2-04/setup.sh"; bad=1; }
  else echo "missing DocLayout-YOLO clone $SRC_YOLO -> run experiments/E-B2-04/setup.sh"; bad=1; fi
  # sha256 values: E-B2-04/setup.sh section 5 (HF API ?blobs=true)
  [ -f "$W_DLY_PRETRAIN" ] && echo "646d269f90b773d333beea7c7d8979e014fce53193ea50efee69f2ecd02d778f  $W_DLY_PRETRAIN" | sha256sum -c --quiet - 2>/dev/null \
    || { echo "missing or bad $W_DLY_PRETRAIN -> run experiments/E-B2-04/setup.sh"; bad=1; }
  [ -f "$W_DLY_RELEASED" ] && echo "0ddfc7f411ec23aab661091ca8da6b25abe7bdce6afa3a515811c92d7ccfb1db  $W_DLY_RELEASED" | sha256sum -c --quiet - 2>/dev/null \
    || { echo "missing or bad $W_DLY_RELEASED -> run experiments/E-B2-04/setup.sh"; bad=1; }
  return $bad
}
check_e_b6_01() {
  local bad=0
  for f in "$B601/paddleocrvl_infer.py" "$B601/convert_to_omnidocbench.py"; do [ -f "$f" ] || { echo "missing $f (pull the E-B6-01 pack)"; bad=1; }; done
  if [ -x "$ENV_PADDLE/bin/python" ]; then
    "$ENV_PADDLE/bin/python" -c "import paddle, paddleocr" 2>/dev/null || { echo "venv $ENV_PADDLE cannot import paddle/paddleocr -> run experiments/E-B6-01/setup.sh"; bad=1; }
  else echo "missing venv $ENV_PADDLE -> run experiments/E-B6-01/setup.sh"; bad=1; fi
  # E-B6-01/setup.sh writes .pinned_revision only after the sha256 check of each model
  for d in "$W_VL" "$W_LAYOUT"; do
    [ -f "$d/.pinned_revision" ] || { echo "missing or unverified weights $d -> run experiments/E-B6-01/setup.sh (sections 1-3 run before its OmniDocBench licence gate)"; bad=1; }
  done
  return $bad
}

# Run folder name: $KB_ROOT/runs/<YYYYMMDD>-experimenter-<name>[-smoke][-2...] (HANDOVER 6.6)
make_run_id() {
  local base id i=2
  base="$(date +%Y%m%d)-experimenter-$1"
  [ "${SHORT:-0}" = "1" ] && base="$base-smoke"
  id="$base"
  while [ -e "$KB_ROOT/runs/$id" ] || [ -e "$CKPT_ROOT/$id" ]; do id="$base-$i"; i=$((i + 1)); done
  echo "$id"
}
