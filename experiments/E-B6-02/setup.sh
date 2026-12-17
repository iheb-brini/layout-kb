#!/usr/bin/env bash
# E-B6-02 setup. With little disk, run it for ONE model at a time (install, run, delete, next):
#   MODEL=qwen bash setup.sh        # venv + Qwen2.5-VL-7B-Instruct weights
#   MODEL=internvl bash setup.sh    # venv + InternVL3-8B weights
#   PART=odb bash setup.sh          # OmniDocBench v1.5 (from our Drive archive) + toolkit checkout and venv
#                                   # (SKIP_TOOLKIT=1: data only; the toolkit is needed only for scoring)
# Paths: $DATA_ROOT/_envs/e-b6-02, $DATA_ROOT/_weights/<repo name>, $DATA_ROOT/_work/E-B6-02/odb.
set -euo pipefail
die() { echo "ERROR: $*" >&2; exit 1; }
say() { echo "[setup] $*"; }
: "${KB_ROOT:?set KB_ROOT}"; : "${DATA_ROOT:?set DATA_ROOT}"
export PIP_NO_CACHE_DIR=1 HF_HOME="$DATA_ROOT/_hf_home" TMPDIR="$DATA_ROOT/_tmp"
mkdir -p "$TMPDIR" "$DATA_ROOT/_envs" "$DATA_ROOT/_weights"

QWEN_REPO="Qwen/Qwen2.5-VL-7B-Instruct";  QWEN_REV="cc594898137f460bfe9f0759e9844b3ce807cfb5"
IVL_REPO="OpenGVLab/InternVL3-8B";        IVL_REV="853e3a797a661694b1b8ece0cb72dc2b23e3dac9"
QWEN_VL_UTILS="0.0.14"
BASE_ENV="$DATA_ROOT/_envs/e-b2-04-doclayout-yolo"   # Python 3.10, torch 2.4.1+cu121, transformers 4.57.6
ENV="$DATA_ROOT/_envs/e-b6-02"
ODB_REPO="https://github.com/opendatalab/OmniDocBench.git"
ODB_COMMIT="59b103c4b47d3a01fada83491585d6512a40c0bc"
ODB_SRC="$DATA_ROOT/_src/OmniDocBench"; ODB_ENV="$DATA_ROOT/_envs/omnidocbench"
ODB_WORK="$DATA_ROOT/_work/E-B6-02/odb"

if [ "${PART:-model}" = "odb" ]; then
  # --- OmniDocBench v1.5 from our Drive archive (catalogue id ds-omnidocbench; streams, no local archive copy)
  if [ ! -f "$ODB_WORK/omnidocbench/raw/v1_5/OmniDocBench.json" ]; then
    ( cd "$KB_ROOT" && python3 scripts/drive_catalog.py get ds-omnidocbench --dest "$ODB_WORK" )
    rm -rf "$ODB_WORK/omnidocbench/preds" "$ODB_WORK/omnidocbench/shards"   # E-B6-01 outputs, not needed here
  fi
  D="$ODB_WORK/omnidocbench/raw/v1_5"
  echo "90a4cf4628321cf53191bd20e0109b5935032feedc8c6e502a3fa46a9181a51c  $D/OmniDocBench.json" | sha256sum -c - \
    || die "OmniDocBench.json checksum mismatch"
  n=$(find "$D/images" -maxdepth 1 -type f \( -name '*.jpg' -o -name '*.png' \) | wc -l)
  [ "$n" -eq 1355 ] || die "expected 1355 images, found $n"
  say "OmniDocBench v1.5 ok: $n images in $D"
  [ "${SKIP_TOOLKIT:-0}" = "1" ] && { say "SKIP_TOOLKIT=1: no toolkit checkout / venv"; exit 0; }
  # --- toolkit checkout + venv (same as experiments/E-B6-01/setup.sh section 3)
  [ -d "$ODB_SRC/.git" ] || git clone "$ODB_REPO" "$ODB_SRC"
  git -C "$ODB_SRC" fetch --quiet origin v1_5 || say "WARNING: git fetch failed; using the local checkout"
  git -C "$ODB_SRC" checkout --quiet "$ODB_COMMIT"
  [ -x "$ODB_ENV/bin/python" ] || python3.10 -m venv "$ODB_ENV"
  "$ODB_ENV/bin/python" -c "import mmeval, pycocotools, Levenshtein, apted, yaml, PIL" 2>/dev/null \
    || "$ODB_ENV/bin/python" -m pip install -r "$ODB_SRC/requirements.txt"
  ( cd "$ODB_SRC" && "$ODB_ENV/bin/python" -c "import dataset, task, metrics; from registry.registry import DATASET_REGISTRY; DATASET_REGISTRY.get('detection_dataset')" ) \
    || die "toolkit import failed"
  say "toolkit ok at $(git -C "$ODB_SRC" rev-parse HEAD)"
  exit 0
fi

: "${MODEL:?set MODEL=qwen|internvl (or PART=odb)}"
# --- venv layered on the E-B2-04 venv: a .pth file adds its site-packages after our own, so packages
# installed here win and the base venv's torch / transformers are reused without a second copy.
# (--system-site-packages alone would expose /usr/lib/python3 packages, not the base venv's.)
[ -x "$BASE_ENV/bin/python" ] || die "base venv $BASE_ENV missing"
if [ ! -x "$ENV/bin/python" ]; then
  /usr/bin/python3.10 -m venv --system-site-packages "$ENV"
  BASE_SP=$("$BASE_ENV/bin/python" -c "import sysconfig; print(sysconfig.get_paths()['purelib'])")
  SP=$("$ENV/bin/python" -c "import sysconfig; print(sysconfig.get_paths()['purelib'])")
  echo "$BASE_SP" > "$SP/_e_b2_04_base.pth"
fi
PY="$ENV/bin/python"
"$PY" -c "import qwen_vl_utils" 2>/dev/null || "$PY" -m pip install "qwen-vl-utils==$QWEN_VL_UTILS"
"$PY" -c "import accelerate" 2>/dev/null || "$PY" -m pip install "accelerate==1.10.1"
"$PY" -c "import einops" 2>/dev/null || "$PY" -m pip install "einops==0.8.1"
"$PY" -c "import torch, transformers, qwen_vl_utils, accelerate; print('torch', torch.__version__, 'cuda', torch.version.cuda, 'transformers', transformers.__version__); assert transformers.__version__ >= '4.49'" \
  || die "venv check failed"
"$PY" -m pip check || say "WARNING: pip check reports conflicts (see above)"

case "$MODEL" in
  qwen) REPO=$QWEN_REPO; REV=$QWEN_REV ;;
  internvl) REPO=$IVL_REPO; REV=$IVL_REV ;;
  *) die "unknown MODEL $MODEL" ;;
esac
W="$DATA_ROOT/_weights/${REPO#*/}"
if [ ! -f "$W/.pinned_revision" ]; then
  "$PY" - "$REPO" "$REV" "$W" <<'EOF'
import sys
from huggingface_hub import snapshot_download
repo, rev, d = sys.argv[1:4]
snapshot_download(repo_id=repo, revision=rev, local_dir=d, allow_patterns=["*.json", "*.safetensors", "*.py", "*.txt",
                  "*.model", "*.tiktoken", "*.jinja", "LICENSE*", "README.md"])
print("downloaded", repo, rev, "->", d)
EOF
  echo "$REPO@$REV" > "$W/.pinned_revision"
fi
rm -rf "$W/.cache"
du -sh "$W"
say "done: $MODEL weights in $W, venv $ENV"
