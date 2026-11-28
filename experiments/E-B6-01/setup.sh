#!/usr/bin/env bash
# E-B6-01 setup: two venvs, toolkit checkout, PaddleOCR-VL weights, OmniDocBench v1.5 data.
# Idempotent: re-running skips what is already in place and re-verifies it.
# Sources for every command are listed in README.md ("Sources").
set -euo pipefail

die() { echo "ERROR: $*" >&2; exit 1; }
say() { echo "[setup] $*"; }

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to a directory outside the repository}"

# ---------------------------------------------------------------- pinned versions
PYTHON_BIN="${PYTHON_BIN:-python3.10}"   # toolkit README: Python 3.10; PaddleOCR-VL doc: 3.9-3.13
PADDLE_VERSION="3.2.1"                   # PaddleOCR-VL.en.md section 1.2 and HF model card
PADDLE_CUDA="${PADDLE_CUDA:-cu126}"      # wheel index; cu118, cu126 and cu129 all list paddlepaddle_gpu-3.2.1 cp310
# UNVERIFIED: exact minimum driver per wheel; pick a PADDLE_CUDA not above the "CUDA Version" nvidia-smi prints.
PADDLEOCR_VERSION="3.7.0"                # PyPI release 2026-06-11; source of the API used is tag v3.7.0
ODB_REPO="https://github.com/opendatalab/OmniDocBench.git"
ODB_COMMIT="59b103c4b47d3a01fada83491585d6512a40c0bc"   # head of branch v1_5 on 2026-11-28
HF_DATASET="opendatalab/OmniDocBench"
HF_DATASET_REV="91fe284bbfacfa687959ae3eb00846ca852aa907"  # HF branch v1_5 (OmniDocBench v1.5, 1355 pages)
ODB_JSON_SHA256="90a4cf4628321cf53191bd20e0109b5935032feedc8c6e502a3fa46a9181a51c"
ODB_N_IMAGES=1355
VL_REPO="PaddlePaddle/PaddleOCR-VL"
VL_REV="dae2996584399c9fb7eabfeecf8acd2c7cae95b7"
VL_SAFETENSORS_SHA256="3085f1042e184f68f8a412aa0f64f2c4b8562989598bbfba326aaa11fc685de8"
LAYOUT_REPO="PaddlePaddle/PP-DocLayoutV2"
LAYOUT_REV="b73668227b14316a38f8b345d6b474e4f1f0b84d"
LAYOUT_PDIPARAMS_SHA256="45404a84c9fdf91d7bbc94bd47ac4c03649bda84167de04c62bff4726657869a"

ENV_PARSER="$DATA_ROOT/_envs/vlm-parser-paddleocr-vl"
ENV_ODB="$DATA_ROOT/_envs/omnidocbench"
ODB_DIR="$DATA_ROOT/_src/OmniDocBench"
DATA_DIR="$DATA_ROOT/omnidocbench/raw/v1_5"
W_VL="$DATA_ROOT/_weights/PaddleOCR-VL"
W_LAYOUT="$DATA_ROOT/_weights/PP-DocLayoutV2"

command -v "$PYTHON_BIN" >/dev/null || die "$PYTHON_BIN not found; set PYTHON_BIN to a Python 3.10 interpreter"
command -v git >/dev/null || die "git not found"
command -v nvidia-smi >/dev/null || die "nvidia-smi not found; run setup on the GPU machine"
mkdir -p "$DATA_ROOT/_envs" "$DATA_ROOT/_src" "$DATA_ROOT/_weights" "$DATA_ROOT/omnidocbench/raw"

say "nvidia-smi header (check the driver's 'CUDA Version' is >= the PADDLE_CUDA you install, now $PADDLE_CUDA):"
nvidia-smi | head -n 4

sha_check() {  # file expected_sha256
  local got
  got=$(sha256sum "$1" | cut -d' ' -f1)
  [ "$got" = "$2" ] || die "checksum mismatch for $1: got $got, expected $2"
  say "sha256 ok: $1"
}

# ---------------------------------------------------------------- 1. parser venv
if [ ! -x "$ENV_PARSER/bin/python" ]; then
  say "creating $ENV_PARSER"
  "$PYTHON_BIN" -m venv "$ENV_PARSER"
fi
PY_P="$ENV_PARSER/bin/python"
if ! "$PY_P" -c "import paddle, paddleocr" 2>/dev/null; then
  "$PY_P" -m pip install --upgrade pip
  # PaddleOCR-VL.en.md section 1.2 ("Manually Install the Inference Engine and PaddleOCR"):
  "$PY_P" -m pip install "paddlepaddle-gpu==$PADDLE_VERSION" -i "https://www.paddlepaddle.org.cn/packages/stable/$PADDLE_CUDA/"
  "$PY_P" -m pip install "paddleocr[doc-parser]==$PADDLEOCR_VERSION"
fi
say "checking PaddlePaddle GPU build (paddle.utils.run_check, from the Paddle pip install guide)"
"$PY_P" -c "import paddle; paddle.utils.run_check()" \
  || die "PaddlePaddle GPU check failed; try another PADDLE_CUDA (cu118 / cu126 / cu129) matching the driver"
"$PY_P" -c "from paddleocr import PaddleOCRVL; import paddleocr; print('paddleocr', paddleocr.__version__)" \
  || die "paddleocr import failed"

# ---------------------------------------------------------------- 2. weights (Apache-2.0, see README)
# PaddleX itself downloads these two repos from Hugging Face (paddlex/inference/utils/official_models.py,
# _HuggingFaceModelHoster: snapshot_download(repo_id=f"PaddlePaddle/{model_name}")). We pin revisions.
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

# ---------------------------------------------------------------- 3. toolkit checkout + venv
if [ ! -d "$ODB_DIR/.git" ]; then
  git clone "$ODB_REPO" "$ODB_DIR"
fi
git -C "$ODB_DIR" fetch --quiet origin v1_5 || say "WARNING: git fetch failed; using the local checkout"
git -C "$ODB_DIR" checkout --quiet "$ODB_COMMIT" || die "cannot check out OmniDocBench $ODB_COMMIT"
[ -f "$ODB_DIR/task/detection_eval.py" ] || die "toolkit checkout has no task/detection_eval.py (wrong branch?)"

if [ ! -x "$ENV_ODB/bin/python" ]; then
  say "creating $ENV_ODB"
  "$PYTHON_BIN" -m venv "$ENV_ODB"
fi
PY_O="$ENV_ODB/bin/python"
if ! "$PY_O" -c "import mmeval, pycocotools, Levenshtein, apted, yaml, PIL, huggingface_hub" 2>/dev/null; then
  "$PY_O" -m pip install --upgrade pip
  # Toolkit README (v1_5), "Environment Setup and Running": pip install -r requirements.txt
  # UNVERIFIED: not resolved on the DGX yet; the pins are old (numpy 1.24.4, scikit-learn 1.1.2) and need Python 3.10.
  "$PY_O" -m pip install -r "$ODB_DIR/requirements.txt"
fi
say "checking the toolkit imports"
( cd "$ODB_DIR" && "$PY_O" -c "import dataset, task, metrics; from registry.registry import DATASET_REGISTRY; DATASET_REGISTRY.get('detection_dataset'); DATASET_REGISTRY.get('end2end_dataset')" ) \
  || die "toolkit import failed in $ENV_ODB"

# ---------------------------------------------------------------- 4. OmniDocBench v1.5 data
# LICENCE GATE (HANDOVER rule 7.5): the dataset card and the toolkit README state
# "The dataset is for research purposes only and not for commercial use." and no licence file
# or HF licence tag exists. The download stays commented out until the owner confirms.
# After confirming, uncomment the block below (about 1.26 GB: 1355 images + 65.5 MB JSON).
#
# "$PY_O" - "$HF_DATASET" "$HF_DATASET_REV" "$DATA_DIR" <<'EOF'
# import sys
# from huggingface_hub import snapshot_download
# repo, rev, d = sys.argv[1:4]
# snapshot_download(repo_id=repo, repo_type="dataset", revision=rev, local_dir=d,
#                   allow_patterns=["OmniDocBench.json", "images/*", "README.md"])
# print("downloaded", repo, rev, "->", d)
# EOF

if [ ! -f "$DATA_DIR/OmniDocBench.json" ]; then
  die "OmniDocBench v1.5 is not in $DATA_DIR. Its terms are research-only / non-commercial (README.md, 'Licences'). Owner: confirm, then uncomment the download block in setup.sh section 4 and re-run."
fi
sha_check "$DATA_DIR/OmniDocBench.json" "$ODB_JSON_SHA256"
n_img=$(find "$DATA_DIR/images" -maxdepth 1 -type f \( -name '*.jpg' -o -name '*.png' \) | wc -l)
[ "$n_img" -eq "$ODB_N_IMAGES" ] || die "expected $ODB_N_IMAGES images in $DATA_DIR/images, found $n_img"
say "images ok: $n_img"
n_gt=$("$PY_O" -c "import json,sys; print(len(json.load(open(sys.argv[1]))))" "$DATA_DIR/OmniDocBench.json")
[ "$n_gt" -eq "$ODB_N_IMAGES" ] || die "expected $ODB_N_IMAGES pages in OmniDocBench.json, found $n_gt"
say "GT pages ok: $n_gt"

say "done. Next: bash run.sh  (smoke test first: LIMIT=20 bash run.sh)"
