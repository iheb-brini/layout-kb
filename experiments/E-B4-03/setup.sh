#!/usr/bin/env bash
# E-B4-03 setup: two small venvs, LayoutReader (layout-only) weights, checks of the E-B6-01
# PaddleOCR-VL environment, and the datasets with reading-order ground truth.
# Idempotent: re-running skips what is in place and re-verifies it. Sources: README.md ("Sources").
#
# Env:
#   KB_ROOT, DATA_ROOT        required
#   PYTHON=python3            interpreter for the venvs (3.9-3.12; torch 2.5.1 wheels)
#   TORCH_INDEX_URL           optional torch wheel index, e.g. https://download.pytorch.org/whl/cu118
#                             (default: the PyPI wheel, CUDA 12.4 build)
#   DATASETS                  default "textbite ocrd-dta cbad2019" (+ "arams" when ACCEPT_ARAMS=1)
#   ACCEPT_ARAMS=1            owner accepts AraMS-28k, CC BY-NC-SA 4.0 (research, non-commercial)
#   ACCEPT_LAYOUTREADER_NC=1  owner accepts hantian/layoutreader weights + helpers, CC BY-NC-SA 4.0
#   SKIP_PVL=1                do not require the E-B6-01 PaddleOCR-VL environment
#   SKIP_GPU_CHECK=1          allow setup on a machine without nvidia-smi (CPU-only steps)
#   KEEP_ARCHIVES=1           keep the downloaded .zip / .tar.gz after extraction
set -euo pipefail

die() { echo "setup E-B4-03: ERROR: $*" >&2; exit 1; }
say() { echo "[setup E-B4-03] $*"; }

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to a directory outside the repository}"
PY="${PYTHON:-python3}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ACCEPT_ARAMS="${ACCEPT_ARAMS:-0}"
ACCEPT_LAYOUTREADER_NC="${ACCEPT_LAYOUTREADER_NC:-0}"
DEFAULT_DS="textbite ocrd-dta cbad2019"
[[ "$ACCEPT_ARAMS" == 1 ]] && DEFAULT_DS="$DEFAULT_DS arams"
DATASETS="${DATASETS:-$DEFAULT_DS}"
KEEP_ARCHIVES="${KEEP_ARCHIVES:-0}"

ENVS="$DATA_ROOT/_envs"
ENV_EVAL="$ENVS/ro-eval"
ENV_LR="$ENVS/ro-layoutreader"
ENV_PVL="$ENVS/vlm-parser-paddleocr-vl"          # created by experiments/E-B6-01/setup.sh; reused, not reinstalled
W_LR="$DATA_ROOT/_weights/hantian-layoutreader"
W_VL="$DATA_ROOT/_weights/PaddleOCR-VL"
W_LAYOUT="$DATA_ROOT/_weights/PP-DocLayoutV2"
SRC_LR="$DATA_ROOT/_src/layoutreader-3b46ee8"

# ------------------------------------------------------------------ pins (README.md, "Environments")
PIP_PIN="pip==24.3.1"
EVAL_PINS=(pyyaml==6.0.2)
TORCH_PINS=(torch==2.5.1)
LR_PINS=(transformers==4.57.6 huggingface-hub==0.36.2 numpy==1.26.4)
LR_REPO="hantian/layoutreader"
LR_REV="629be376d86fbab624ddc4020804a4e93b5515bc"
LR_SAFETENSORS_SHA256="9df7c046b212c1892a649cbf98f2a521bbb32741e8cbc06f10ffd4247b53c451"
LR_CODE_COMMIT="3b46ee82cd02dcea94ee4064152e5f4de91e205e"
LR_HELPERS_URL="https://raw.githubusercontent.com/FreeOCR-AI/layoutreader/$LR_CODE_COMMIT/v3/helpers.py"
LR_HELPERS_SHA256="21550570d303177fa48a8f812318e9a479d64b77873eabef362848c367db2053"
VL_SAFETENSORS_SHA256="3085f1042e184f68f8a412aa0f64f2c4b8562989598bbfba326aaa11fc685de8"      # E-B6-01
LAYOUT_PDIPARAMS_SHA256="45404a84c9fdf91d7bbc94bd47ac4c03649bda84167de04c62bff4726657869a"   # E-B6-01

# datasets (Zenodo API records / HF API, read 2026-11-28)
TB_URL="https://zenodo.org/api/records/15746283/files/textbite-dataset.zip/content"      # v1.0.2, CC-BY-4.0
TB_DIR="$DATA_ROOT/textbite/raw/v1.0.2"
OCRD_URL="https://zenodo.org/api/records/19348674/files/batches.tar.gz/content"          # v1.0, CC-BY-SA-4.0
OCRD_MD5="416ad39bc0fdb317968abc6eadba99d0"
OCRD_BYTES=4928471444
OCRD_N_XML=4413
OCRD_DIR="$DATA_ROOT/ocrd-layout-gt-dta/raw"
CBAD_URL="https://zenodo.org/api/records/3568023/files/READ-ICDAR2019-cBAD-dataset.zip/content"  # CC-BY-4.0
CBAD_MD5="17f28f57b1239af40a8ef7cd80101059"
CBAD_BYTES=4667928667
CBAD_N_TEST_XML=1511
CBAD_DIR="$DATA_ROOT/cbad-2019/raw"
ARAMS_REV="23ef0913232cec0a0c23bde075e5e5c005acab55"
ARAMS_URL="https://huggingface.co/datasets/Archatext/AraMS-28k/resolve/$ARAMS_REV/AraMS-28k.zip"  # CC-BY-NC-SA-4.0
ARAMS_SHA256="376c1e19bf04d678f1052505e45e805dd2753ea182cb146614a546027925fa55"
ARAMS_BYTES=2042258305
ARAMS_DIR="$DATA_ROOT/arams-28k/raw"

"$PY" -c 'import sys; assert (3,9) <= sys.version_info[:2] <= (3,12), sys.version' \
  || die "$PY must be Python 3.9-3.12 (torch 2.5.1 wheels); set PYTHON"
command -v curl >/dev/null || die "curl not found"
if command -v nvidia-smi >/dev/null; then
  say "nvidia-smi header:"; nvidia-smi | sed -n 1,4p   # sed, not head: head exits early and nvidia-smi gets SIGPIPE (141) under pipefail
elif [[ "${SKIP_GPU_CHECK:-0}" != 1 ]]; then
  die "nvidia-smi not found; run on the GPU machine or set SKIP_GPU_CHECK=1 for CPU-only steps"
fi
mkdir -p "$ENVS" "$DATA_ROOT/_weights" "$DATA_ROOT/_src"

sha_check() {  # file sha256
  local got; got=$(sha256sum "$1" | cut -d' ' -f1)
  [[ "$got" == "$2" ]] || die "sha256 mismatch for $1: got $got, expected $2"
  say "sha256 ok: $(basename "$1")"
}
md5_check() {  # file md5
  local got; got=$(md5sum "$1" | cut -d' ' -f1)
  [[ "$got" == "$2" ]] || die "md5 mismatch for $1: got $got, expected $2 (Zenodo checksum)"
  say "md5 ok: $(basename "$1")"
}
fetch() {  # url dest expected_bytes ; resumable
  local url="$1" dest="$2" bytes="$3"
  if [[ -f "$dest" && "$(stat -c %s "$dest")" == "$bytes" ]]; then say "have $(basename "$dest")"; return; fi
  say "downloading $(basename "$dest") ($bytes bytes) from $url"
  curl -L --fail --retry 5 -C - -o "$dest" "$url" || die "download failed: $url"
  [[ "$(stat -c %s "$dest")" == "$bytes" ]] || die "size mismatch for $dest"
}
make_env() {  # make_env <dir> <pip args...>
  local env="$1"; shift
  if [[ -f "$env/.ok" ]]; then say "env $(basename "$env"): ready"; return; fi
  [[ -d "$env" ]] || "$PY" -m venv "$env" || die "venv $env"
  "$env/bin/python" -m pip install --upgrade "$PIP_PIN" || die "pip upgrade in $env"
  "$env/bin/python" -m pip install "$@" || die "packages in $env"
  date -u +%FT%TZ > "$env/.ok"
}

# ------------------------------------------------------------------ 1. CPU venv (rules, metrics, scoring)
make_env "$ENV_EVAL" "${EVAL_PINS[@]}"
say "unit tests of the metric, rule and loader code"
( cd "$HERE" && "$ENV_EVAL/bin/python" -m unittest test_ro_metrics test_ro_rules_data test_layoutreader_order ) || die "unit tests failed"

# ------------------------------------------------------------------ 2. LayoutReader (layout only), GPU
# Licence gate (HANDOVER rule 7.5): hantian/layoutreader weights and FreeOCR-AI/layoutreader code are
# CC BY-NC-SA 4.0 (model card metadata; repository LICENSE). Non-commercial research use only.
if [[ "$ACCEPT_LAYOUTREADER_NC" == 1 ]]; then
  TORCH_ARGS=(); [[ -n "${TORCH_INDEX_URL:-}" ]] && TORCH_ARGS=(--index-url "$TORCH_INDEX_URL")
  if [[ ! -f "$ENV_LR/.ok" ]]; then
    [[ -d "$ENV_LR" ]] || "$PY" -m venv "$ENV_LR" || die "venv $ENV_LR"
    "$ENV_LR/bin/python" -m pip install --upgrade "$PIP_PIN" || die "pip upgrade"
    "$ENV_LR/bin/python" -m pip install "${TORCH_ARGS[@]}" "${TORCH_PINS[@]}" || die "torch"
    "$ENV_LR/bin/python" -m pip install "${LR_PINS[@]}" || die "transformers"
    date -u +%FT%TZ > "$ENV_LR/.ok"
  fi
  if [[ "${SKIP_GPU_CHECK:-0}" != 1 ]]; then
    "$ENV_LR/bin/python" -c "import torch; assert torch.cuda.is_available(), 'no CUDA'; print('torch', torch.__version__, torch.cuda.get_device_name(0))" \
      || die "torch cannot see the GPU; try TORCH_INDEX_URL=https://download.pytorch.org/whl/cu118 (delete $ENV_LR first)"
  fi
  mkdir -p "$SRC_LR"
  [[ -f "$SRC_LR/helpers.py" ]] || curl -L --fail -o "$SRC_LR/helpers.py" "$LR_HELPERS_URL" || die "helpers.py download"
  sha_check "$SRC_LR/helpers.py" "$LR_HELPERS_SHA256"
  if [[ ! -f "$W_LR/model.safetensors" ]]; then
    "$ENV_LR/bin/python" -I - "$LR_REPO" "$LR_REV" "$W_LR" <<'EOF' || die "weights download"
import sys
from huggingface_hub import snapshot_download
repo, rev, d = sys.argv[1:4]
snapshot_download(repo_id=repo, revision=rev, local_dir=d, allow_patterns=["config.json", "model.safetensors", "README.md"])
print("downloaded", repo, rev, "->", d)
EOF
  fi
  sha_check "$W_LR/model.safetensors" "$LR_SAFETENSORS_SHA256"
  echo "$LR_REPO@$LR_REV" > "$W_LR/.pinned_revision"
else
  say "LayoutReader SKIPPED: its weights are CC BY-NC-SA 4.0. Owner: set ACCEPT_LAYOUTREADER_NC=1 and re-run."
fi

# ------------------------------------------------------------------ 3. PaddleOCR-VL (reuse E-B6-01)
if [[ "${SKIP_PVL:-0}" != 1 ]]; then
  [[ -x "$ENV_PVL/bin/python" ]] || die "PaddleOCR-VL venv $ENV_PVL missing. Run experiments/E-B6-01/setup.sh first (its sections 1-2 build the venv and weights; it then stops at its own OmniDocBench licence gate, which is expected), or set SKIP_PVL=1."
  "$ENV_PVL/bin/python" -c "from paddleocr import PaddleOCRVL; import paddleocr; print('paddleocr', paddleocr.__version__)" \
    || die "paddleocr import failed in $ENV_PVL"
  [[ -f "$W_VL/model.safetensors" && -f "$W_LAYOUT/inference.pdiparams" ]] || die "PaddleOCR-VL weights missing; run experiments/E-B6-01/setup.sh"
  sha_check "$W_VL/model.safetensors" "$VL_SAFETENSORS_SHA256"
  sha_check "$W_LAYOUT/inference.pdiparams" "$LAYOUT_PDIPARAMS_SHA256"
else
  say "PaddleOCR-VL check skipped (SKIP_PVL=1)"
fi

# ------------------------------------------------------------------ 4. datasets
PYE="$ENV_EVAL/bin/python"
extract_zip() {  # zip dest ; Python's zipfile refuses absolute paths and '..' members
  "$PYE" -I -c "import sys, zipfile; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" "$1" "$2" || die "unzip $1"
}
for ds in $DATASETS; do
  case "$ds" in
  textbite)
    # TextBite v1.0.2, CC-BY-4.0. Only coco/test.json and the 964 test images (about 1.19 GB of the
    # 11.7 GB zip) are fetched, with HTTP range requests (textbite_zip.py).
    mkdir -p "$TB_DIR"
    "$PYE" -I "$HERE/textbite_zip.py" extract "$TB_URL" "$TB_DIR" -j 8 || die "TextBite extract"
    "$PYE" -I "$HERE/textbite_zip.py" verify "$TB_DIR" || die "TextBite verify"
    ;;
  ocrd-dta)
    # OCR-D-LAYOUT-GT-DTA v1.0, CC-BY-SA-4.0: batches.tar.gz = 4,413 images + region/reading-order PAGE files.
    mkdir -p "$OCRD_DIR"
    n=$(find "$OCRD_DIR" -path '*batches/*' -name '*.xml' 2>/dev/null | wc -l)
    if [[ "$n" -ne "$OCRD_N_XML" ]]; then
      fetch "$OCRD_URL" "$OCRD_DIR/batches.tar.gz" "$OCRD_BYTES"
      md5_check "$OCRD_DIR/batches.tar.gz" "$OCRD_MD5"
      tar --no-same-owner --no-same-permissions -xzf "$OCRD_DIR/batches.tar.gz" -C "$OCRD_DIR" || die "untar OCR-D"
      n=$(find "$OCRD_DIR" -path '*batches/*' -name '*.xml' | wc -l)
      [[ "$KEEP_ARCHIVES" == 1 ]] || rm -f "$OCRD_DIR/batches.tar.gz"
    fi
    [[ "$n" -eq "$OCRD_N_XML" ]] || die "OCR-D: expected $OCRD_N_XML PAGE files under batches/, found $n"
    say "OCR-D-LAYOUT-GT-DTA ok: $n PAGE files"
    ;;
  cbad2019)
    # cBAD 2019, CC-BY-4.0: train/eval/test with PAGE XML (test/page: 1,511 files, from the zip's central directory).
    mkdir -p "$CBAD_DIR"
    n=$(find "$CBAD_DIR" -path '*test/page/*' -name '*.xml' 2>/dev/null | wc -l)
    if [[ "$n" -ne "$CBAD_N_TEST_XML" ]]; then
      fetch "$CBAD_URL" "$CBAD_DIR/READ-ICDAR2019-cBAD-dataset.zip" "$CBAD_BYTES"
      md5_check "$CBAD_DIR/READ-ICDAR2019-cBAD-dataset.zip" "$CBAD_MD5"
      extract_zip "$CBAD_DIR/READ-ICDAR2019-cBAD-dataset.zip" "$CBAD_DIR"
      n=$(find "$CBAD_DIR" -path '*test/page/*' -name '*.xml' | wc -l)
      [[ "$KEEP_ARCHIVES" == 1 ]] || rm -f "$CBAD_DIR/READ-ICDAR2019-cBAD-dataset.zip"
    fi
    [[ "$n" -eq "$CBAD_N_TEST_XML" ]] || die "cBAD 2019: expected $CBAD_N_TEST_XML test PAGE files, found $n"
    say "cBAD 2019 ok: $n test PAGE files"
    ;;
  arams)
    # LICENCE GATE (HANDOVER rule 7.5): AraMS-28k is CC BY-NC-SA 4.0 (HF cardData.license; DATASHEET.md).
    [[ "$ACCEPT_ARAMS" == 1 ]] || die "AraMS-28k is CC BY-NC-SA 4.0 (research, non-commercial). Owner: set ACCEPT_ARAMS=1 to download it."
    mkdir -p "$ARAMS_DIR"
    if [[ -z "$(find "$ARAMS_DIR" -name '*_unified.json' 2>/dev/null | head -n 1)" ]]; then
      fetch "$ARAMS_URL" "$ARAMS_DIR/AraMS-28k.zip" "$ARAMS_BYTES"
      sha_check "$ARAMS_DIR/AraMS-28k.zip" "$ARAMS_SHA256"
      extract_zip "$ARAMS_DIR/AraMS-28k.zip" "$ARAMS_DIR"
      [[ "$KEEP_ARCHIVES" == 1 ]] || rm -f "$ARAMS_DIR/AraMS-28k.zip"
    fi
    n=$(find "$ARAMS_DIR" -name '*_unified.json' | wc -l)
    # 14 books (README "Dataset Statistics"); UNVERIFIED that the zip holds one *_unified.json per book
    [[ "$n" -ge 1 ]] || die "AraMS-28k: no *_unified.json after extraction"
    say "AraMS-28k ok: $n *_unified.json files (14 books expected)"
    ;;
  *) die "unknown dataset '$ds' (textbite ocrd-dta cbad2019 arams)";;
  esac
done

say "done. Next: LIMIT=20 bash run.sh   (smoke test), then bash run.sh"
