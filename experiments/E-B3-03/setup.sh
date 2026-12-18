#!/usr/bin/env bash
# E-B3-03 setup: venv with orli 0.0.2 + kraken 7.0.x + torch cu126, Orli base weights
# (md5 checked against Zenodo 20558179), cBAD 2019 test split from the Drive copy, evaluator jar.
# Idempotent. Sources for the pinned values: README.md ("Sources").
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
export PIP_NO_CACHE_DIR=1 TMPDIR="${TMPDIR:-$DATA_ROOT/_tmp}"
ENV="$DATA_ROOT/_envs/e-b3-03"
ORLI_VERSION=0.0.2   # PyPI, uploaded 2026-06-05, the day the weights were published. NOT git head f495aee
                     # (2026-08-29): with head the released weights never emit EOS (768 lines/page, F ~0.01)
ORLI_MD5=a9a6b0caf497203e758dbd4fc624af10                    # Zenodo 20558179 files[] checksum
ORLI_WEIGHTS="${ORLI_WEIGHTS:-$HOME/.local/share/htrmopo/c690cc12-0cf5-59dd-af71-69cdef2392b2/orli_base.safetensors}"
TOOLS="$DATA_ROOT/_envs/e-b3-01/tools"     # evaluator shared with E-B3-01 (same tarball and checks)
JAR="$TOOLS/TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
log() { printf '[setup %(%H:%M:%S)T] %s\n' -1 "$*"; }

# ---- venv (python 3.10: orli needs >=3.10,<3.14; kraken 7.0.x the same)
if [ ! -x "$ENV/bin/python" ]; then python3.10 -m venv "$ENV"; fi
# shellcheck disable=SC1091
source "$ENV/bin/activate"
if [ "$(python -c 'import importlib.metadata as m; print(m.version("orli"))' 2>/dev/null)" != "$ORLI_VERSION" ]; then
  python -m pip install --upgrade pip
  # torch from the cu126 index: PyPI's default CUDA 13 wheels do not start on the DGX driver (CUDA 12.5),
  # see experiments/E-B3-02/setup.sh. kraken 7.0.3 allows torch>=2.4,<=2.12.
  python -m pip install "torch==2.9.1" "torchvision==0.24.1" --index-url https://download.pytorch.org/whl/cu126
  python -m pip install "orli==${ORLI_VERSION}"     # pulls kraken~=7.0.2 (7.0.3), timm, lightning
  python -m pip freeze > "$ENV/requirements.lock"
fi
python -c 'import importlib.metadata as m; print("orli", m.version("orli"), "kraken", m.version("kraken"), "torch", m.version("torch"))'

# ---- weights: Zenodo answers 403 to the DGX network (seen 2026-11-28 and 2026-12-17), so the copy
# kraken's `kraken get 10.5281/zenodo.20558179` left in the htrmopo cache is used after an md5 check.
if [ ! -f "$ORLI_WEIGHTS" ]; then
  log "weights not at $ORLI_WEIGHTS; trying kraken get (needs Zenodo access)"
  kraken get 10.5281/zenodo.20558179 || { log "FAILED: fetch orli_base.safetensors elsewhere and set ORLI_WEIGHTS"; exit 1; }
fi
echo "$ORLI_MD5  $ORLI_WEIGHTS" | md5sum -c -
echo "$ORLI_WEIGHTS" > "$ENV/weights_path.txt"

# ---- evaluator (same as E-B3-01 / E-B3-02)
if [ ! -f "$JAR" ]; then
  mkdir -p "$TOOLS"
  curl -fsSL -o "$TOOLS/ev.tgz" https://raw.githubusercontent.com/Transkribus/TranskribusBaseLineEvaluationScheme/7a2c86abcb413f0c3be364132040eb98240238f4/TranskribusBaseLineEvaluationScheme_v0.1.3.tar.gz
  echo "7b19183cae117e21dbf5cef279cc449a1ffd4da4b68aa260e6753cde217fd153  $TOOLS/ev.tgz" | sha256sum -c -
  tar -xzf "$TOOLS/ev.tgz" -C "$TOOLS"; rm -f "$TOOLS/ev.tgz"
fi
echo "ede5b057efec80d548e280041234b0c5c567f98ab75cdc4215355532b98df440  $JAR" | sha256sum -c -

# ---- cBAD 2019 test split from Drive datasets/cbad-2019/cbad-2019.tar.zst (catalogue ds-cbad-2019).
# Streams the archive and stops as soon as tar has every test member (listing in _archives/contents).
T="$DATA_ROOT/cbad-2019/raw/test"
if [ "$(find "$T" -maxdepth 1 -name '*.jpg' 2>/dev/null | wc -l)" != 1511 ] || [ "$(find "$T/page" -name '*.xml' 2>/dev/null | wc -l)" != 1511 ]; then
  L="$DATA_ROOT/_archives/contents/datasets__cbad-2019__cbad-2019.tar.zst.txt"
  M="$DATA_ROOT/_work/E-B3-03/test_members.txt"; mkdir -p "$(dirname "$M")"
  awk '$1 ~ /^-/ {print $NF}' "$L" | grep '^cbad-2019/raw/test/' > "$M"
  rclone --drive-root-folder-id 1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO cat gdrive:datasets/cbad-2019/cbad-2019.tar.zst \
    | zstd -dc | tar -x -C "$DATA_ROOT" --occurrence=1 -T "$M" || true   # rclone/zstd end with SIGPIPE once tar stops
fi
[ "$(find "$T" -maxdepth 1 -name '*.jpg' | wc -l)" = 1511 ] && [ "$(find "$T/page" -name '*.xml' | wc -l)" = 1511 ] \
  || { log "cBAD 2019 test: expected 1511 images + 1511 PAGE XML"; exit 1; }
log "setup complete"
