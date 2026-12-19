#!/usr/bin/env bash
# E-B6-01 add-on (approved 2026-12-19): parser venv and weights for PaddleOCR-VL-1.5 (pipeline_version v1.5).
# Adapted from setup.sh sections 1-2. It does not touch the v1 venv or the v1 weights:
#   venv     $DATA_ROOT/_envs/vlm-parser-paddleocr-vl-1-5
#   weights  $DATA_ROOT/_weights/PaddleOCR-VL-1.5   (VLM, PaddleOCR-VL-1.5-0.9B)
#            $DATA_ROOT/_weights/PP-DocLayoutV3     (layout model of the v1.5 pipeline)
# The OmniDocBench toolkit and data are not set up here: use `SKIP_PADDLE=1 bash setup.sh` (sections 3-4).
#
# Versions: paddleocr 3.7.0 / paddlex 3.7.2 / paddlepaddle-gpu 3.2.1, the same as the v1 venv, so only the
# pipeline version and the weights differ. paddleocr 3.7.0 already supports pipeline_version "v1.5"
# (paddleocr/_pipelines/paddleocr_vl.py: _AVAILABLE_PIPELINE_VERSIONS = ["v1", "v1.5", "v1.6"]; v1.5 ->
# PaddleX pipeline config PaddleOCR-VL-1.5.yaml, layout model PP-DocLayoutV3, VLM PaddleOCR-VL-1.5-0.9B).
# PaddleX downloads these from HF as PaddlePaddle/PaddleOCR-VL-1.5 and PaddlePaddle/PP-DocLayoutV3
# (paddlex/inference/utils/official_models.py, _HuggingFaceModelHoster); we pin revisions and sha256.
set -euo pipefail

die() { echo "ERROR: $*" >&2; exit 1; }
say() { echo "[setup_vl15] $*"; }

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to a directory outside the repository}"

PYTHON_BIN="${PYTHON_BIN:-python3.10}"
PADDLE_VERSION="3.2.1"
PADDLE_CUDA="${PADDLE_CUDA:-cu126}"
PADDLEOCR_VERSION="3.7.0"
PADDLEX_VERSION="3.7.2"
VL_REPO="PaddlePaddle/PaddleOCR-VL-1.5"
VL_REV="c58f4eb0888f3eef2be7a5e9b093476b27f4af51"          # HF main on 2026-12-19
VL_SAFETENSORS_SHA256="d557c9d8997ae57ed3b1b33bdf347be878cc335687f32ca105341c16973f8958"
LAYOUT_REPO="PaddlePaddle/PP-DocLayoutV3"
LAYOUT_REV="241f8bdfc77a7c7bee915a5057aaee58c235a8d3"      # HF main on 2026-12-19
LAYOUT_PDIPARAMS_SHA256="70bd316b0582769ec968829fd1feb1a6a58b7c941b938327e551b6b12b45c137"

ENV_PARSER="$DATA_ROOT/_envs/vlm-parser-paddleocr-vl-1-5"
W_VL="$DATA_ROOT/_weights/PaddleOCR-VL-1.5"
W_LAYOUT="$DATA_ROOT/_weights/PP-DocLayoutV3"

command -v "$PYTHON_BIN" >/dev/null || die "$PYTHON_BIN not found"
mkdir -p "$DATA_ROOT/_envs" "$DATA_ROOT/_weights"

sha_check() {  # file expected_sha256
  local got
  got=$(sha256sum "$1" | cut -d' ' -f1)
  [ "$got" = "$2" ] || die "checksum mismatch for $1: got $got, expected $2"
  say "sha256 ok: $1"
}

# ---------------------------------------------------------------- 1. parser venv (as setup.sh section 1)
if [ ! -x "$ENV_PARSER/bin/python" ]; then
  say "creating $ENV_PARSER"
  "$PYTHON_BIN" -m venv "$ENV_PARSER"
fi
PY_P="$ENV_PARSER/bin/python"
if ! "$PY_P" -c "import paddle, paddleocr" 2>/dev/null; then
  "$PY_P" -m pip install --upgrade pip
  # PADDLE_WHEEL=<path>: a local copy of the same wheel (the CDN dropped the 1.9 GB download 6 times on
  # 2026-12-19; a resumed curl of the same URL worked). pip then finds the requirement already satisfied.
  [ -n "${PADDLE_WHEEL:-}" ] && "$PY_P" -m pip install "$PADDLE_WHEEL"
  "$PY_P" -m pip install "paddlepaddle-gpu==$PADDLE_VERSION" -i "https://www.paddlepaddle.org.cn/packages/stable/$PADDLE_CUDA/"
  "$PY_P" -m pip install "paddleocr[doc-parser]==$PADDLEOCR_VERSION" "paddlex==$PADDLEX_VERSION"
fi
# Same protobuf / sentencepiece fix as setup.sh (sentencepiece 0.2.3 needs protobuf 7). On 2026-12-19 pip
# resolved protobuf 7.37.1 / sentencepiece 0.2.3 / pillow 12.3.0 / safetensors 0.8.0 here; they are set back
# to the versions of the v1 venv (runs/20261219-experimenter-paddleocr-vl-textbite-subset150-zeroshot/env.txt)
# so that only the pipeline version and the weights differ.
"$PY_P" -m pip install "protobuf==6.33.4" "sentencepiece==0.2.2" "pillow==12.1.0" "safetensors==0.7.0"
"$PY_P" -c "import sentencepiece.sentencepiece_model_pb2" || die "sentencepiece/protobuf mismatch"
"$PY_P" -c "import paddleocr, paddlex, paddle; print('paddleocr', paddleocr.__version__, 'paddlex', paddlex.__version__, 'paddle', paddle.__version__)"
"$PY_P" -c "import paddlex, sys; sys.exit(0 if paddlex.__version__ == '$PADDLEX_VERSION' else 1)" \
  || die "paddlex is not $PADDLEX_VERSION"
"$PY_P" -c "from paddleocr._pipelines.paddleocr_vl import _AVAILABLE_PIPELINE_VERSIONS as v; assert 'v1.5' in v, v" \
  || die "this paddleocr has no pipeline_version v1.5"
# paddle.utils.run_check needs a GPU; skip it with SKIP_GPU_CHECK=1 while the GPUs are busy.
if [ "${SKIP_GPU_CHECK:-0}" != "1" ]; then
  "$PY_P" -c "import paddle; paddle.utils.run_check()" || die "PaddlePaddle GPU check failed"
fi

# ---------------------------------------------------------------- 2. weights (Apache-2.0)
dl_model() {  # repo rev dir
  "$PY_P" - "$1" "$2" "$3" <<'EOF'
import sys
from huggingface_hub import snapshot_download
repo, rev, d = sys.argv[1:4]
snapshot_download(repo_id=repo, revision=rev, local_dir=d)
print("downloaded", repo, rev, "->", d)
EOF
}
[ -f "$W_VL/model.safetensors" ] || dl_model "$VL_REPO" "$VL_REV" "$W_VL"
sha_check "$W_VL/model.safetensors" "$VL_SAFETENSORS_SHA256"
[ -f "$W_LAYOUT/inference.pdiparams" ] || dl_model "$LAYOUT_REPO" "$LAYOUT_REV" "$W_LAYOUT"
sha_check "$W_LAYOUT/inference.pdiparams" "$LAYOUT_PDIPARAMS_SHA256"
echo "$VL_REPO@$VL_REV" > "$W_VL/.pinned_revision"
echo "$LAYOUT_REPO@$LAYOUT_REV" > "$W_LAYOUT/.pinned_revision"
say "done"
