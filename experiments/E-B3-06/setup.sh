#!/usr/bin/env bash
# E-B3-06 setup: checks the E-B3-02 kraken venv + cBAD evaluator, builds one venv per extra
# method (Surya, PaddleOCR detection, Doc-UFCN), fetches pinned weights, and checks that the
# shared Arabic line datasets are prepared. Idempotent. Sources for every pin: README.md.
#
# Knobs: METHODS="kraken surya paddle docufcn" (subset allowed; paddle covers paddle and paddle-quad),
#        PYTHON_BIN=python3.10, ALLOW_CPU=0, TORCH_CU_SURYA=cu118, TORCH_CU_UFCN=cu121, PADDLE_CUDA=cu118
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory (outside the repository)}"

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHARED="$KB_ROOT/experiments/shared/arabic_lines"
METHODS="${METHODS:-kraken surya paddle docufcn}"
PYTHON_BIN="${PYTHON_BIN:-python3.10}"
W="$DATA_ROOT/_weights"

# ---- pins (README "Methods and weights")
KRAKEN_VERSION="7.2"
EVAL_JAR="$DATA_ROOT/_envs/kraken/tools/TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
EVAL_JAR_SHA256="ede5b057efec80d548e280041234b0c5c567f98ab75cdc4215355532b98df440"   # E-B3-02
SURYA_VERSION="0.17.1"                 # last torch-only release with surya_detect (0.24.0 dropped the detector)
SURYA_TORCH="torch==2.7.1 torchvision==0.22.1"
TORCH_CU_SURYA="${TORCH_CU_SURYA:-cu118}"   # torch 2.7.1+cu118 cp310 wheel exists; driver CUDA 12.5 < 12.6
SURYA_ENV="$DATA_ROOT/_envs/surya-$SURYA_VERSION"
SURYA_CACHE="$W/surya"                 # MODEL_CACHE_DIR; detector checkpoint s3://text_detection/2025_05_07
SURYA_DET_DIR="$SURYA_CACHE/text_detection/2025_05_07"
SURYA_DET_SIZE=76930732                # model.safetensors, HEAD on models.datalab.to 2026-12-02
PADDLE_VERSION="3.2.1"; PADDLEOCR_VERSION="3.7.0"
PADDLE_CUDA="${PADDLE_CUDA:-cu118}"
PADDLE_REUSE_ENV="$DATA_ROOT/_envs/vlm-parser-paddleocr-vl"   # E-B6-01 (paddlepaddle-gpu 3.2.1, paddleocr 3.7.0)
PADDLE_OWN_ENV="$DATA_ROOT/_envs/paddleocr-det"
PPOCR_REPO="PaddlePaddle/PP-OCRv5_server_det"; PPOCR_REV="ca867c897ecbca8873081573a802ad70d499cb94"
PPOCR_PARAMS_SHA256="183146fe9d9910352f68482f623bcbbb9fa7b9e8fa1463b9ad288cef00524d2d"; PPOCR_PARAMS_SIZE=87932887
UFCN_VERSION="0.1.9"
TORCH_CU_UFCN="${TORCH_CU_UFCN:-cu121}"     # doc-ufcn pins torch==2.1.0; cu121 and cu118 wheels exist
UFCN_ENV="$DATA_ROOT/_envs/doc-ufcn-$UFCN_VERSION"
UFCN_REPO="Teklia/doc-ufcn-generic-historical-line"; UFCN_REV="3338539ef366fa0d963e87de675bc431183a7c80"
UFCN_SHA256="b5d0659a29638446f573bec8928f3380f8643f4bee5c9ea7b8e64ae813dcc6f5"; UFCN_SIZE=49198561
UFCN_DIR="$W/doc-ufcn-generic-historical-line"

log()  { printf '[setup %(%H:%M:%S)T] %s\n' -1 "$*"; }
fail() { printf '[setup] FAILED: %s\n' "$*" >&2; exit 1; }
want() { [[ " $METHODS " == *" $1 "* ]]; }
mkdir -p "$W" "$DATA_ROOT/_envs"

# fetch URL DEST SIZE [sha256]: accepts a file placed by hand at DEST
fetch() {
  local url="$1" dest="$2" size="$3" sha="${4:-}"
  mkdir -p "$(dirname "$dest")"
  if [ ! -f "$dest" ] || { [ -n "$size" ] && [ "$(stat -c %s "$dest")" != "$size" ]; }; then
    log "downloading $(basename "$dest") from $url"
    curl -fL --retry 5 -C - -o "$dest" "$url" || fail "download failed: $url
  Save the file by hand as $dest${size:+ ($size bytes)} and re-run."
  fi
  [ -z "$size" ] || [ "$(stat -c %s "$dest")" = "$size" ] || fail "$dest: size $(stat -c %s "$dest") != $size"
  [ -z "$sha" ] || echo "$sha  $dest" | sha256sum -c --quiet - || fail "$dest: sha256 mismatch"
}
gpu_check() {  # python
  "$1" - <<'EOF' || { [ "${ALLOW_CPU:-0}" = 1 ] || fail "$1: torch sees no CUDA GPU (ALLOW_CPU=1 to continue)"; }
import torch
print("torch", torch.__version__, "cuda", torch.version.cuda, "available", torch.cuda.is_available())
raise SystemExit(0 if torch.cuda.is_available() else 1)
EOF
}
new_venv() {
  [ -x "$1/bin/python" ] && return 0
  command -v "$PYTHON_BIN" >/dev/null || fail "$PYTHON_BIN not found (set PYTHON_BIN)"
  "$PYTHON_BIN" -m venv "$1" || fail "venv creation failed at $1"
  "$1/bin/python" -m pip install --upgrade pip
}

log "nvidia-smi header (driver CUDA version must be >= the wheel CUDA version):"
nvidia-smi | sed -n 1,4p || log "WARNING: nvidia-smi not available"

# ---------------------------------------------------------------- kraken (E-B3-02) + scorer
ENV_K="$DATA_ROOT/_envs/kraken"
[ -x "$ENV_K/bin/python" ] || fail "no kraken venv at $ENV_K: run experiments/E-B3-02/setup.sh first"
have=$("$ENV_K/bin/python" -c 'import importlib.metadata as m; print(m.version("kraken"))' 2>/dev/null || true)
[ "$have" = "$KRAKEN_VERSION" ] || fail "kraken in $ENV_K is '${have:-absent}', expected $KRAKEN_VERSION (E-B3-02 setup.sh)"
[ -f "$EVAL_JAR" ] || fail "cBAD evaluator jar missing ($EVAL_JAR): run experiments/E-B3-02/setup.sh"
echo "$EVAL_JAR_SHA256  $EVAL_JAR" | sha256sum -c --quiet - || fail "evaluator jar checksum mismatch"
[ -f "$ENV_K/java_path.txt" ] && "$(cat "$ENV_K/java_path.txt")" -version >/dev/null 2>&1 || fail "java from E-B3-02 not usable"
"$ENV_K/bin/python" -c 'import numpy, PIL' || fail "kraken venv lacks numpy/Pillow (needed by score.py)"
log "kraken $have, cBAD evaluator and java ok (E-B3-02)"
log "unit tests of the shared scorer:"
( cd "$SHARED" && "$ENV_K/bin/python" -m unittest discover -s tests ) || fail "shared arabic_lines unit tests failed"
if want kraken; then gpu_check "$ENV_K/bin/python"; fi

# ---------------------------------------------------------------- Surya 0.17.1
# Code GPL-3.0-or-later (PyPI license; LICENSE at tag v0.17.1). Weights: modified AI Pubs Open
# RAIL-M (MODEL_LICENSE at v0.17.1): research and personal use allowed; Output carries the licence (§8).
if want surya; then
  new_venv "$SURYA_ENV"
  if ! "$SURYA_ENV/bin/python" -c 'import surya' 2>/dev/null; then
    # torch first from the PyTorch index for the driver (PyPI's default torch 2.7.1 wheel is cu126)
    # shellcheck disable=SC2086
    "$SURYA_ENV/bin/python" -m pip install $SURYA_TORCH --index-url "https://download.pytorch.org/whl/$TORCH_CU_SURYA" \
      || fail "torch install for surya failed"
    # UNVERIFIED: transformers upper bound. surya 0.17.1 asks transformers>=4.56.1 with no cap;
    # surya 0.23.0 moved to transformers>=5.12.1, so a 5.x transformers may break 0.17.1.
    "$SURYA_ENV/bin/python" -m pip install "surya-ocr==$SURYA_VERSION" "transformers>=4.56.1,<5" \
      || fail "pip install surya-ocr==$SURYA_VERSION failed"
    "$SURYA_ENV/bin/python" -m pip freeze > "$SURYA_ENV/requirements.lock"
  fi
  gpu_check "$SURYA_ENV/bin/python"
  # Weights download on first use from https://models.datalab.to (surya/common/s3.py); hand placement:
  # put manifest.json + the files it lists into $SURYA_DET_DIR (check_manifest() then skips the download).
  if [ ! -f "$SURYA_DET_DIR/manifest.json" ]; then
    log "prefetching the Surya detector into $SURYA_CACHE"
    MODEL_CACHE_DIR="$SURYA_CACHE" TORCH_DEVICE=cpu "$SURYA_ENV/bin/python" -c \
      'from surya.detection import DetectionPredictor; DetectionPredictor()' \
      || fail "Surya weights download failed. By hand: fetch https://models.datalab.to/text_detection/2025_05_07/manifest.json
  and every file it lists into $SURYA_DET_DIR/, then re-run."
  fi
  [ "$(stat -c %s "$SURYA_DET_DIR/model.safetensors" 2>/dev/null || echo 0)" = "$SURYA_DET_SIZE" ] \
    || log "WARNING: $SURYA_DET_DIR/model.safetensors is not $SURYA_DET_SIZE bytes (size read 2026-12-02)"
  log "surya $SURYA_VERSION ready ($SURYA_ENV)"
fi

# ---------------------------------------------------------------- PaddleOCR text detection
# PaddleOCR Apache-2.0; PP-OCRv5_server_det card licence apache-2.0 (HF, revision pinned).
if want paddle; then
  PPY=""
  if [ -x "$PADDLE_REUSE_ENV/bin/python" ] && "$PADDLE_REUSE_ENV/bin/python" -c 'from paddleocr import TextDetection' 2>/dev/null; then
    PPY="$PADDLE_REUSE_ENV/bin/python"; log "reusing E-B6-01 Paddle env $PADDLE_REUSE_ENV"
  else
    new_venv "$PADDLE_OWN_ENV"
    if ! "$PADDLE_OWN_ENV/bin/python" -c 'from paddleocr import TextDetection' 2>/dev/null; then
      # Same index pattern as E-B6-01 setup.sh (paddlepaddle_gpu-3.2.1 cp310 on cu118/cu126/cu129)
      "$PADDLE_OWN_ENV/bin/python" -m pip install "paddlepaddle-gpu==$PADDLE_VERSION" \
        -i "https://www.paddlepaddle.org.cn/packages/stable/$PADDLE_CUDA/" || fail "paddlepaddle-gpu install failed"
      "$PADDLE_OWN_ENV/bin/python" -m pip install "paddleocr==$PADDLEOCR_VERSION" || fail "paddleocr install failed"
      "$PADDLE_OWN_ENV/bin/python" -m pip freeze > "$PADDLE_OWN_ENV/requirements.lock"
    fi
    PPY="$PADDLE_OWN_ENV/bin/python"
  fi
  "$PPY" -c 'import paddle; paddle.utils.run_check()' \
    || { [ "${ALLOW_CPU:-0}" = 1 ] || fail "PaddlePaddle GPU check failed (try PADDLE_CUDA=cu118/cu126)"; }
  "$PPY" -c 'import numpy, PIL' || fail "$PPY lacks numpy/Pillow"
  echo "$PPY" > "$W/paddle_python.txt"
  D="$W/PP-OCRv5_server_det"
  for f in inference.json inference.yml config.json; do
    fetch "https://huggingface.co/$PPOCR_REPO/resolve/$PPOCR_REV/$f" "$D/$f" ""
  done
  fetch "https://huggingface.co/$PPOCR_REPO/resolve/$PPOCR_REV/inference.pdiparams" "$D/inference.pdiparams" \
        "$PPOCR_PARAMS_SIZE" "$PPOCR_PARAMS_SHA256"
  # Polygon variant: PaddleX builds DBPostProcess(box_type=kwargs.get("box_type", "quad")) from the
  # model's inference.yml PostProcess section (paddlex/inference/models/text_detection/predictor.py);
  # DBPostProcess supports 'quad' and 'poly' (processors.py). UNVERIFIED by running.
  P="$W/PP-OCRv5_server_det-poly"
  if [ ! -f "$P/inference.yml" ] || ! grep -q "box_type: poly" "$P/inference.yml"; then
    mkdir -p "$P"; cp -f "$D"/inference.json "$D"/config.json "$P"/
    ln -sf "$D/inference.pdiparams" "$P/inference.pdiparams"
    sed 's/^  name: DBPostProcess$/  name: DBPostProcess\n  box_type: poly/' "$D/inference.yml" > "$P/inference.yml"
    grep -q "^  box_type: poly$" "$P/inference.yml" || fail "could not add box_type: poly to $P/inference.yml"
  fi
  log "PaddleOCR detection ready ($PPY; models $D and $P)"
fi

# ---------------------------------------------------------------- Doc-UFCN
# doc-ufcn library BSD-3-Clause (GitLab teklia dla/doc-ufcn); weights MIT (HF card, revision pinned).
if want docufcn; then
  new_venv "$UFCN_ENV"
  if ! "$UFCN_ENV/bin/python" -c 'import doc_ufcn, PIL' 2>/dev/null; then
    "$UFCN_ENV/bin/python" -m pip install "torch==2.1.0" --index-url "https://download.pytorch.org/whl/$TORCH_CU_UFCN" \
      || fail "torch 2.1.0 install failed"
    # doc-ufcn 0.1.9 requires_python >=3.10,<3.11; Pillow is not one of its dependencies (needed by infer.py)
    "$UFCN_ENV/bin/python" -m pip install "doc-ufcn==$UFCN_VERSION" pillow || fail "pip install doc-ufcn failed"
    "$UFCN_ENV/bin/python" -m pip freeze > "$UFCN_ENV/requirements.lock"
  fi
  gpu_check "$UFCN_ENV/bin/python"
  fetch "https://huggingface.co/$UFCN_REPO/resolve/$UFCN_REV/parameters.yml" "$UFCN_DIR/parameters.yml" 151
  fetch "https://huggingface.co/$UFCN_REPO/resolve/$UFCN_REV/model.pth" "$UFCN_DIR/model.pth" "$UFCN_SIZE" "$UFCN_SHA256"
  log "doc-ufcn $UFCN_VERSION ready ($UFCN_ENV, weights $UFCN_DIR)"
fi

# ---------------------------------------------------------------- datasets
n=0
for f in "$DATA_ROOT"/arabic-lines/*/splits.json; do
  [ -f "$f" ] || continue
  d=$(basename "$(dirname "$f")"); n=$((n + 1))
  log "dataset ready: $d ($("$ENV_K/bin/python" -c 'import json,sys; s=json.load(open(sys.argv[1])); print(len(s["test"]), "test pages")' "$f"))"
done
[ "$n" -gt 0 ] || log "WARNING: no prepared dataset under $DATA_ROOT/arabic-lines/. Run:
    bash $SHARED/get_data.sh            # add ACCEPT_ARAMS=1 (approved) and, if you decide so, ACCEPT_MAKHZAN=1"
log "setup complete for: $METHODS. Next: GPUS=0 LIMIT=5 bash $HERE/run.sh"
