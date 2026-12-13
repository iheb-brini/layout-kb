#!/usr/bin/env bash
# E-B3-02 setup: kraken venv, cBAD 2017 (Zenodo 1491441, v4), cBAD evaluator, Java.
# Idempotent: every step checks what is already there and skips it.
# Sources for every pinned value are in README.md ("Sources").
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory (outside the repository)}"

ENV_DIR="$DATA_ROOT/_envs/kraken"
TOOLS_DIR="$ENV_DIR/tools"
DATA_DIR="$DATA_ROOT/cbad-2017/raw"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

KRAKEN_VERSION="7.2"                       # PyPI, uploaded 2026-11-20
# md5 of the default model as listed on its model card, Zenodo record 22879549
BLLA_MD5="f3d933d00dba8b47bbc2f11804cd32f0"

ZIP_NAME="READ-ICDAR2017-cBAD-dataset-v4.zip"
ZIP_URL="https://zenodo.org/api/records/1491441/files/${ZIP_NAME}/content"
ZIP_SIZE=4192982772                        # bytes, Zenodo API files[].size
ZIP_MD5="5004e86616187cae3f2d177baaabbfe4" # Zenodo API files[].checksum

EVAL_COMMIT="7a2c86abcb413f0c3be364132040eb98240238f4"   # master on 2026-11-28 (tag 0.1.5 commit)
EVAL_TGZ="TranskribusBaseLineEvaluationScheme_v0.1.3.tar.gz"
EVAL_URL="https://raw.githubusercontent.com/Transkribus/TranskribusBaseLineEvaluationScheme/${EVAL_COMMIT}/${EVAL_TGZ}"
EVAL_TGZ_SHA256="7b19183cae117e21dbf5cef279cc449a1ffd4da4b68aa260e6753cde217fd153"
EVAL_JAR="TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
EVAL_JAR_SHA256="ede5b057efec80d548e280041234b0c5c567f98ab75cdc4215355532b98df440"

# Fallback JRE (only used if no java >= 8 is on PATH). Adoptium API, 2026-11-28.
JRE_URL="https://github.com/adoptium/temurin17-binaries/releases/download/jdk-17.0.21.1%2B2/OpenJDK17U-jre_x64_linux_hotspot_17.0.21.1_2.tar.gz"
JRE_SHA256="5a092a0bc21de4c3d855480edd7945be9cfe157b38cdb84dac280511893bb009"
JRE_SIZE=46737725

NEED_FREE_GB=25   # zip 4.2 + extracted 4.3 + env (torch/CUDA, estimate) + outputs

log()  { printf '[setup %(%H:%M:%S)T] %s\n' -1 "$*"; }
fail() { printf '[setup] FAILED: %s\n' "$*" >&2; exit 1; }

mkdir -p "$ENV_DIR" "$TOOLS_DIR"; [ "${SKIP_CBAD_DATA:-0}" = 1 ] || mkdir -p "$DATA_DIR"

# ---------------------------------------------------------------- disk space
free_gb=$(df -Pk "$DATA_ROOT" | awk 'NR==2{printf "%d", $4/1024/1024}')
if [ "${SKIP_CBAD_DATA:-0}" != 1 ] && [ ! -f "$DATA_DIR/.extracted_ok" ] && [ "$free_gb" -lt "$NEED_FREE_GB" ]; then
  fail "only ${free_gb} GB free under $DATA_ROOT; need about ${NEED_FREE_GB} GB"
fi
log "free space under DATA_ROOT: ${free_gb} GB"

# ---------------------------------------------------------------- python venv
# kraken 7.2 docs (getting_started): "any python interpreter between 3.10 and 3.13".
# PyPI metadata for 7.2 says requires_python >=3.10,<3.15. We stay inside the docs range.
if [ ! -x "$ENV_DIR/bin/python" ]; then
  PY=""
  for cand in python3.12 python3.13 python3.11 python3.10; do
    if command -v "$cand" >/dev/null 2>&1; then PY="$cand"; break; fi
  done
  [ -n "$PY" ] || fail "no python3.10-3.13 on PATH (kraken 7.2 docs support 3.10-3.13)"
  log "creating venv with $PY at $ENV_DIR"
  "$PY" -m venv "$ENV_DIR" || fail "venv creation failed (on Debian/Ubuntu: apt install ${PY}-venv)"
fi
# shellcheck disable=SC1091
source "$ENV_DIR/bin/activate"
python -c 'import sys; assert (3,10) <= sys.version_info[:2] <= (3,13), sys.version' \
  || fail "venv python is outside 3.10-3.13; delete $ENV_DIR and re-run"

have_kraken=$(python -c 'import importlib.metadata as m; print(m.version("kraken"))' 2>/dev/null || true)
if [ "$have_kraken" != "$KRAKEN_VERSION" ]; then
  log "installing kraken==$KRAKEN_VERSION (pulls torch>=2.9,<=2.14 from PyPI)"
  python -m pip install --upgrade pip
  # KRAKEN_TORCH_CU=cu126: torch from the PyTorch index first. PyPI's torch 2.14 is cu130 and does not
  # start on a CUDA 12.5 driver (DGX 2026-12-11: "driver too old"); 2.9.1+cu126 runs there.
  if [ -n "${KRAKEN_TORCH_CU:-}" ]; then
    python -m pip install "torch==2.9.1" "torchvision==0.24.1" --index-url "https://download.pytorch.org/whl/$KRAKEN_TORCH_CU" \
      || fail "torch 2.9.1+$KRAKEN_TORCH_CU install failed"
  fi
  python -m pip install "kraken==${KRAKEN_VERSION}" || fail "pip install kraken==${KRAKEN_VERSION} failed"
  python -m pip freeze > "$ENV_DIR/requirements.lock"
  log "wrote $ENV_DIR/requirements.lock (exact versions installed)"
else
  log "kraken $have_kraken already installed"
fi
kraken --version || fail "kraken CLI does not start"

# GPU visible to torch?
# UNVERIFIED: that the PyPI torch wheel pip selects runs with the DGX driver. Check the
# printed torch.version.cuda against `nvidia-smi` (driver must support that CUDA version).
python - <<'EOF' || { [ "${ALLOW_CPU:-0}" = 1 ] || fail "torch sees no CUDA GPU (set ALLOW_CPU=1 to continue anyway)"; }
import torch
print("torch", torch.__version__, "cuda", torch.version.cuda, "available", torch.cuda.is_available())
if torch.cuda.is_available():
    for i in range(torch.cuda.device_count()):
        p = torch.cuda.get_device_properties(i)
        print(f"  cuda:{i} {p.name} {p.total_memory/2**30:.1f} GiB")
raise SystemExit(0 if torch.cuda.is_available() else 1)
EOF

# Default segmentation model ships inside the wheel (kraken/blla.mlmodel,
# SEGMENTATION_DEFAULT_MODEL in kraken/kraken.py). Check it is the model on the card.
BLLA=$(python -c 'from importlib import resources; print(resources.files("kraken").joinpath("blla.mlmodel"))')
[ -f "$BLLA" ] || fail "default model not found at $BLLA"
got_md5=$(md5sum "$BLLA" | cut -d' ' -f1)
if [ "$got_md5" != "$BLLA_MD5" ]; then
  log "WARNING: blla.mlmodel md5 $got_md5 differs from the model card ($BLLA_MD5); record this in notes.md"
else
  log "default model blla.mlmodel md5 matches Zenodo 22879549"
fi

# ---------------------------------------------------------------- Java
# The prebuilt evaluator jar contains class files up to major version 52, so it needs Java >= 8
# (the repository README says ">= 7", which applies to building from source).
java_ok() {  # $1 = java binary; true if version >= 8
  local v
  v=$("$1" -version 2>&1 | awk -F'"' '/version/{print $2; exit}') || return 1
  [ -n "$v" ] || return 1
  case "$v" in 1.[0-7]*) return 1 ;; *) return 0 ;; esac
}
JAVA_BIN=""
if command -v java >/dev/null 2>&1 && java_ok "$(command -v java)"; then
  JAVA_BIN="$(command -v java)"
elif [ -x "$ENV_DIR/jre/bin/java" ] && java_ok "$ENV_DIR/jre/bin/java"; then
  JAVA_BIN="$ENV_DIR/jre/bin/java"
else
  # UNVERIFIED: Temurin licence (not stated on adoptium.net/temurin/ when checked); read
  # https://adoptium.net/docs/faq/ before relying on it. Prefer a system Java if the DGX has one.
  log "no java >= 8 found; fetching Temurin 17 JRE to $ENV_DIR/jre"
  tmp="$ENV_DIR/jre.tar.gz"
  curl -fL --retry 3 -o "$tmp" "$JRE_URL" || fail "JRE download failed"
  [ "$(stat -c %s "$tmp")" = "$JRE_SIZE" ] || fail "JRE size mismatch"
  echo "$JRE_SHA256  $tmp" | sha256sum -c - || fail "JRE checksum mismatch"
  mkdir -p "$ENV_DIR/jre"
  tar -xzf "$tmp" -C "$ENV_DIR/jre" --strip-components=1
  rm -f "$tmp"
  JAVA_BIN="$ENV_DIR/jre/bin/java"
  java_ok "$JAVA_BIN" || fail "downloaded JRE does not run"
fi
echo "$JAVA_BIN" > "$ENV_DIR/java_path.txt"
log "java: $JAVA_BIN ($("$JAVA_BIN" -version 2>&1 | head -1))"

# ---------------------------------------------------------------- evaluator
# Licence: LGPL-3.0 (GitHub licence field and LICENSE file of the repository).
if [ ! -f "$TOOLS_DIR/$EVAL_JAR" ]; then
  log "fetching cBAD evaluator ($EVAL_TGZ, commit ${EVAL_COMMIT:0:10})"
  curl -fL --retry 3 -o "$TOOLS_DIR/$EVAL_TGZ" "$EVAL_URL" || fail "evaluator download failed"
  echo "$EVAL_TGZ_SHA256  $TOOLS_DIR/$EVAL_TGZ" | sha256sum -c - || fail "evaluator tarball checksum mismatch"
  tar -xzf "$TOOLS_DIR/$EVAL_TGZ" -C "$TOOLS_DIR"
fi
echo "$EVAL_JAR_SHA256  $TOOLS_DIR/$EVAL_JAR" | sha256sum -c - || fail "evaluator jar checksum mismatch"
# Self-test on the tool's own example (HowTo.txt: "java -jar ... truth.lst reco.lst").
# The shipped evaluation_2017_06_07_at_09_38_14.txt says F_1 0.8058 for this example.
( cd "$TOOLS_DIR/TranskribusBaseLineEvaluationScheme_v0.1.3" && \
  "$JAVA_BIN" -Djava.awt.headless=true -jar "TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar" \
     truth.lst reco.lst -no_s > "$TOOLS_DIR/selftest.txt" 2>&1 ) || fail "evaluator self-test did not run; see $TOOLS_DIR/selftest.txt"
if grep -q "Resulting F_1 value: 0.8058" "$TOOLS_DIR/selftest.txt"; then
  log "evaluator self-test reproduces the shipped example (F_1 0.8058)"
else
  log "WARNING: evaluator self-test output differs from the shipped example; see $TOOLS_DIR/selftest.txt"
fi

# ---------------------------------------------------------------- dataset
# SKIP_CBAD_DATA=1: stop here (venv, Java and evaluator only; E-B3-06/E-B3-07 need no cBAD 2017 data).
if [ "${SKIP_CBAD_DATA:-0}" = 1 ]; then
  log "SKIP_CBAD_DATA=1: cBAD 2017 download skipped; venv, java and evaluator are ready"
  exit 0
fi
# Licence: CC-BY-SA-4.0 (Zenodo record 1491441, metadata.license.id = cc-by-sa-4.0).
ZIP="$DATA_DIR/$ZIP_NAME"
if [ ! -f "$DATA_DIR/.extracted_ok" ]; then
  if [ ! -f "$ZIP" ] || [ "$(stat -c %s "$ZIP")" != "$ZIP_SIZE" ]; then
    log "downloading $ZIP_NAME (4.19 GB) from Zenodo; resumes if interrupted"
    curl -fL --retry 5 -C - -o "$ZIP" "$ZIP_URL" || fail "dataset download failed (re-run to resume)"
  fi
  [ "$(stat -c %s "$ZIP")" = "$ZIP_SIZE" ] || fail "zip size $(stat -c %s "$ZIP") != $ZIP_SIZE"
  log "checking md5 (takes a minute)"
  echo "$ZIP_MD5  $ZIP" | md5sum -c - || fail "zip md5 mismatch; delete $ZIP and re-run"
  log "extracting into $DATA_DIR"
  python -m zipfile -e "$ZIP" "$DATA_DIR" || fail "extraction failed"
fi

# File counts read from the archive's central directory on 2026-11-28.
count() { find "$DATA_DIR/$1" -mindepth 2 -maxdepth 2 -type f \( -iname '*.jpg' \) | wc -l; }
countx() { find "$DATA_DIR/$1" -path '*/page/*' -type f -name '*.xml' | wc -l; }
check() {  # dir, images, xmls
  local i x; i=$(count "$1"); x=$(countx "$1")
  [ "$i" = "$2" ] && [ "$x" = "$3" ] || fail "'$1': $i images / $x xml, expected $2 / $3"
  log "ok: '$1' $i images, $x PAGE XML"
}
check "Test-Baseline Competition - Simple Documents"  539  539
check "Test-Baseline Competition - Complex Documents" 1010 1010
check "Train-Baseline Competition - Simple Documents" 216  216
check "Train-Baseline Competition - Complex Documents" 270 270
touch "$DATA_DIR/.extracted_ok"

if [ "${KEEP_ZIP:-1}" = 0 ] && [ -f "$ZIP" ]; then
  rm -f "$ZIP"; log "removed zip (KEEP_ZIP=0)"
fi

log "setup complete. Next: bash $HERE/run.sh"
