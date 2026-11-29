#!/usr/bin/env bash
# E-B7-04 setup: DIVA-HisDB (Zenodo 19127869), DIVA layout evaluator, U-Net venv,
# training subsets and kraken training XML. Reuses the kraken 7.2 venv, Java and the cBAD
# evaluator that experiments/E-B3-02/setup.sh installed; installs nothing into that venv.
# Idempotent: every step checks what is already there. Sources: README.md ("Sources").
#
# Knobs: ACCEPT_IMAGENET_WEIGHTS=1  also fetch the ImageNet ResNet-34 encoder (licence unclear, README)
#        ALLOW_CPU=1               continue if torch sees no GPU
#        KEEP_TAR=0                delete the 1.3 GB tarball after extraction
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory (outside the repository)}"

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KENV="$DATA_ROOT/_envs/kraken"                       # from E-B3-02
UENV="$DATA_ROOT/_envs/e-b7-04-unet"
TOOLS="$KENV/tools"
DS="$DATA_ROOT/diva-hisdb"
RAW="$DS/raw"
EXTRACT="$RAW/extracted"
WORK="$DS/work"
WEIGHTS="$DATA_ROOT/_weights/smp-resnet34-imagenet"

# Dataset: Zenodo API https://zenodo.org/api/records/19127869 (files[], metadata.license.id = cc-by-4.0)
TAR_NAME="DIVAHisDB.tar.gz"
TAR_URL="https://zenodo.org/api/records/19127869/files/DIVAHisDB.tar.gz/content"
TAR_SIZE=1295308933
TAR_MD5="23a0e03fa885af887536b7632fe7592d"

# Official Task-1 evaluator: github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator (LGPL-3.0),
# prebuilt jar out/artifacts/LayoutAnalysisEvaluator.jar at master commit 87a11ede (2019-05-17).
LAE_COMMIT="87a11ede232f8fb490401a382b8764697b65ea8d"
LAE_RAW="https://raw.githubusercontent.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator/${LAE_COMMIT}"
LAE_DIR="$TOOLS/DIVA_Layout_Analysis_Evaluator-${LAE_COMMIT:0:8}"
LAE_JAR_SHA256="a4d807e05ce8f9ee809d01cb089e1d2e50d978e263705b1e445d568634a9d39d"
LAE_TEST_GT="e-codices_csg-0863_004_max_gt.png"              # test/ICDAR2017/ in that repository
LAE_TEST_IMG="e-codices_csg-0863_004_max.jpg"

# cBAD evaluator installed by E-B3-02 (sha256 from its setup.sh).
CBAD_JAR="$TOOLS/TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
CBAD_JAR_SHA256="ede5b057efec80d548e280041234b0c5c567f98ab75cdc4215355532b98df440"

# U-Net venv pins (PyPI JSON, 2026-11-28). torchvision 0.29.1 requires torch>=2.14.0;
# smp 0.5.0 (2025-04-17) requires torch>=1.8, timm>=0.9, safetensors>=0.3.1, huggingface-hub>=0.24.
U_PINS=(torch==2.14.1 torchvision==0.29.1 segmentation-models-pytorch==0.5.0 timm==1.0.30
        safetensors==0.8.0 numpy==2.5.4 pillow==12.3.0)
# Run fix 2026-11-29 (DGX): U_TORCH_INDEX installs torch/torchvision from a PyTorch wheel index
# first (e.g. https://download.pytorch.org/whl/cu126; PyPI's default CUDA build needs a newer
# driver than 555 = CUDA 12.5). numpy 2.5.4 requires Python >= 3.12 (PyPI requires_python);
# on an older venv python the pin falls back to numpy==2.2.6 (last release for Python 3.10).
U_TORCH_INDEX="${U_TORCH_INDEX:-}"

# Encoder weights named by smp 0.5.0 (encoders/resnet.py: smp-hub/resnet34.imagenet at this
# revision); size and sha256 from the Hugging Face API (?blobs=true). Model card licence: "other".
W_URL="https://huggingface.co/smp-hub/resnet34.imagenet/resolve/7a57b34f723329ff020b3f8bc41771163c519d0c/model.safetensors"
W_SIZE=87275112
W_SHA256="6549ccd46a2d20a0a74fca866cfc5c6f9b3672d468b0a92aa94a58545a61103e"

NEED_FREE_GB=15   # tarball 1.3 + extracted (UNVERIFIED, assume <= 3) + venv ~6 + predictions/checkpoints

log()  { printf '[setup %(%H:%M:%S)T] %s\n' -1 "$*"; }
fail() { printf '[setup] FAILED: %s\n' "$*" >&2; exit 1; }

mkdir -p "$RAW" "$WORK"

# ---------------------------------------------------------------- disk
free_gb=$(df -Pk "$DATA_ROOT" | awk 'NR==2{printf "%d", $4/1024/1024}')
if [ ! -f "$DS/.setup_ok" ] && [ "$free_gb" -lt "$NEED_FREE_GB" ]; then
  fail "only ${free_gb} GB free under $DATA_ROOT; need about ${NEED_FREE_GB} GB"
fi
log "free space under DATA_ROOT: ${free_gb} GB"

# ---------------------------------------------------------------- kraken venv (E-B3-02)
[ -x "$KENV/bin/python" ] || fail "no kraken venv at $KENV; run experiments/E-B3-02/setup.sh first (this pack reuses it)"
kver=$("$KENV/bin/python" -c 'import importlib.metadata as m; print(m.version("kraken"))' 2>/dev/null || true)
[ "$kver" = "7.2" ] || fail "kraken in $KENV is '$kver', expected 7.2; run experiments/E-B3-02/setup.sh"
"$KENV/bin/python" -c 'import numpy, PIL, skimage, shapely, lxml' \
  || fail "kraken venv lacks numpy/Pillow/scikit-image/shapely/lxml (all kraken 7.2 dependencies)"
[ -f "$KENV/java_path.txt" ] || fail "no $KENV/java_path.txt; run experiments/E-B3-02/setup.sh"
JAVA_BIN="$(cat "$KENV/java_path.txt")"
"$JAVA_BIN" -version >/dev/null 2>&1 || fail "java at $JAVA_BIN does not run"
[ -f "$CBAD_JAR" ] || fail "cBAD evaluator jar missing ($CBAD_JAR); run experiments/E-B3-02/setup.sh"
echo "$CBAD_JAR_SHA256  $CBAD_JAR" | sha256sum -c - >/dev/null || fail "cBAD jar checksum mismatch"
log "kraken $kver, java $JAVA_BIN, cBAD evaluator: ok (from E-B3-02)"
KPY="$KENV/bin/python"

# ---------------------------------------------------------------- DIVA layout evaluator
mkdir -p "$LAE_DIR"
for f in "out/artifacts/LayoutAnalysisEvaluator.jar" "LICENSE.md" "README.md" \
         "test/ICDAR2017/$LAE_TEST_GT" "test/ICDAR2017/$LAE_TEST_IMG"; do
  dst="$LAE_DIR/$(basename "$f")"
  [ -s "$dst" ] || curl -fL --retry 3 -o "$dst" "$LAE_RAW/$f" || fail "download of $f failed"
done
LAE_JAR="$LAE_DIR/LayoutAnalysisEvaluator.jar"
echo "$LAE_JAR_SHA256  $LAE_JAR" | sha256sum -c - || fail "LayoutAnalysisEvaluator.jar checksum mismatch"
grep -q "GNU LESSER GENERAL PUBLIC LICENSE" "$LAE_DIR/LICENSE.md" || fail "unexpected evaluator licence file"
# Self-test 1: GT against itself must give Mean IU 1.
"$JAVA_BIN" -Xmx6g -Djava.awt.headless=true -Duser.language=en -Duser.country=US -jar "$LAE_JAR" -gt "$LAE_DIR/$LAE_TEST_GT" \
    -p "$LAE_DIR/$LAE_TEST_GT" -dv > "$LAE_DIR/selftest_gt_gt.txt" 2>&1 \
  || fail "evaluator did not run; see $LAE_DIR/selftest_gt_gt.txt"
grep -q "Mean IU (Jaccard index) = 1[.,]00000" "$LAE_DIR/selftest_gt_gt.txt" \
  || fail "evaluator GT-vs-GT is not 1.0; see $LAE_DIR/selftest_gt_gt.txt"
# Self-test 2: all-background prediction; the numpy port (diva_metric.py) must agree to 1e-4.
"$KPY" "$HERE/diva_data.py" makebg --gt "$LAE_DIR/$LAE_TEST_GT" --out "$LAE_DIR/selftest_bg.png"
"$JAVA_BIN" -Xmx6g -Djava.awt.headless=true -Duser.language=en -Duser.country=US -jar "$LAE_JAR" -gt "$LAE_DIR/$LAE_TEST_GT" \
    -p "$LAE_DIR/selftest_bg.png" -dv > "$LAE_DIR/selftest_gt_bg.txt" 2>&1 || fail "evaluator self-test 2 failed"
"$KPY" "$HERE/diva_data.py" portcheck --gt "$LAE_DIR/$LAE_TEST_GT" --pred "$LAE_DIR/selftest_bg.png" \
    > "$LAE_DIR/selftest_port_bg.txt"
tool=$(sed -n 's/.*Mean IU (Jaccard index) = \([0-9.,]*\).*/\1/p' "$LAE_DIR/selftest_gt_bg.txt" | tr , .)
port=$(sed -n 's/^port Mean IU = \([0-9.]*\).*/\1/p' "$LAE_DIR/selftest_port_bg.txt")
"$KPY" -c "import sys; t,p=float('$tool'),float('$port'); sys.exit(0 if abs(t-p)<=1e-4 else 1)" \
  || fail "numpy port ($port) and evaluator ($tool) disagree on the all-background self-test"
log "DIVA evaluator self-tests ok (GT vs GT = 1.0; all-background: tool $tool, port $port)"
echo "$LAE_JAR" > "$TOOLS/diva_lae_jar_path.txt"

# ---------------------------------------------------------------- U-Net venv
if [ ! -x "$UENV/bin/python" ]; then
  PY=""
  for cand in python3.12 python3.13 python3.11 python3.10; do
    if command -v "$cand" >/dev/null 2>&1; then PY="$cand"; break; fi
  done
  [ -n "$PY" ] || fail "no python3.10-3.13 on PATH (torch 2.14.1 wheels: cp310-cp314)"
  log "creating venv with $PY at $UENV"
  "$PY" -m venv "$UENV" || fail "venv creation failed (Debian/Ubuntu: apt install ${PY}-venv)"
fi
UPY="$UENV/bin/python"
have=$("$UPY" -c 'import importlib.metadata as m; print(m.version("segmentation-models-pytorch"), m.version("torch").split("+")[0])' 2>/dev/null || true)
if [ "$have" != "0.5.0 2.14.1" ]; then
  if ! "$UPY" -c 'import sys; raise SystemExit(0 if sys.version_info[:2] >= (3, 12) else 1)'; then
    U_PINS=("${U_PINS[@]/numpy==2.5.4/numpy==2.2.6}")
    log "venv python < 3.12: numpy pin lowered to 2.2.6 (numpy 2.5.4 requires Python >= 3.12)"
  fi
  log "installing ${U_PINS[*]}"
  "$UPY" -m pip install --upgrade pip
  if [ -n "$U_TORCH_INDEX" ]; then
    # exact local version (e.g. 2.14.1+cu126) so no later pip call can swap in PyPI's CUDA build
    lt="+${U_TORCH_INDEX%/}"; lt="${lt##*/}"; lt="+${lt#+}"
    U_PINS=("${U_PINS[@]/torch==2.14.1/torch==2.14.1$lt}")
    U_PINS=("${U_PINS[@]/torchvision==0.29.1/torchvision==0.29.1$lt}")
    log "installing torch==2.14.1$lt torchvision==0.29.1$lt from $U_TORCH_INDEX"
    "$UPY" -m pip install --index-url "$U_TORCH_INDEX" "torch==2.14.1$lt" "torchvision==0.29.1$lt" \
      || fail "pip install of torch/torchvision from $U_TORCH_INDEX failed"
  fi
  # UNVERIFIED: that the default PyPI torch 2.14.1 wheel (CUDA build chosen by pip) suits the
  # DGX driver. If not, add --index-url https://download.pytorch.org/whl/<cuXYZ> for torch/torchvision.
  "$UPY" -m pip install ${U_TORCH_INDEX:+--extra-index-url "$U_TORCH_INDEX"} "${U_PINS[@]}" || fail "pip install of the U-Net pins failed"
  "$UPY" -m pip freeze > "$UENV/requirements.lock"
  log "wrote $UENV/requirements.lock"
fi
"$UPY" -c 'import segmentation_models_pytorch as smp, safetensors, torch; m = smp.Unet("resnet34", encoder_weights=None, classes=3); print("smp", smp.__version__, "ok")' \
  || fail "segmentation_models_pytorch does not import/build a Unet"
"$UPY" - <<'EOF' || { [ "${ALLOW_CPU:-0}" = 1 ] || fail "torch (U-Net venv) sees no CUDA GPU (ALLOW_CPU=1 to continue)"; }
import torch
print("torch", torch.__version__, "cuda", torch.version.cuda, "available", torch.cuda.is_available())
for i in range(torch.cuda.device_count()):
    p = torch.cuda.get_device_properties(i); print(f"  cuda:{i} {p.name} {p.total_memory/2**30:.1f} GiB")
raise SystemExit(0 if torch.cuda.is_available() else 1)
EOF
"$KPY" -c 'import torch; raise SystemExit(0 if torch.cuda.is_available() else 1)' \
  || { [ "${ALLOW_CPU:-0}" = 1 ] || fail "torch (kraken venv) sees no CUDA GPU"; }

# ---------------------------------------------------------------- encoder weights (gated)
if [ "${ACCEPT_IMAGENET_WEIGHTS:-0}" = 1 ]; then
  mkdir -p "$WEIGHTS"
  wf="$WEIGHTS/model.safetensors"
  if [ ! -f "$wf" ] || [ "$(stat -c %s "$wf")" != "$W_SIZE" ]; then
    log "fetching ResNet-34 ImageNet encoder weights (87 MB) from smp-hub (licence: 'other', see README)"
    curl -fL --retry 3 -o "$wf" "$W_URL" || fail "weights download failed"
  fi
  echo "$W_SHA256  $wf" | sha256sum -c - || fail "encoder weights checksum mismatch"
  "$UPY" -c "import segmentation_models_pytorch as smp; from safetensors.torch import load_file; m=smp.Unet('resnet34', encoder_weights=None, classes=3); m.encoder.load_state_dict(load_file('$wf')); print('encoder weights load ok')" \
    || fail "encoder weights do not load into smp.Unet(resnet34)"
else
  log "ImageNet encoder weights NOT fetched (set ACCEPT_IMAGENET_WEIGHTS=1 after reading README 'Weights'); U-Net will start from random init"
fi

# ---------------------------------------------------------------- dataset
# Licence: CC-BY-4.0 on Zenodo; the lab page says "freely available for non-commercial
# research purposes" (README, "Licence conflict"). Never copy pages into probe/.
TAR="$RAW/$TAR_NAME"
if [ ! -f "$RAW/.extracted_ok" ]; then
  if [ ! -f "$TAR" ] || [ "$(stat -c %s "$TAR")" != "$TAR_SIZE" ]; then
    log "downloading $TAR_NAME (1.30 GB) from Zenodo; resumes if interrupted"
    curl -fL --retry 5 -C - -o "$TAR" "$TAR_URL" || fail "dataset download failed (re-run to resume)"
  fi
  [ "$(stat -c %s "$TAR")" = "$TAR_SIZE" ] || fail "tarball size $(stat -c %s "$TAR") != $TAR_SIZE"
  log "checking md5"
  echo "$TAR_MD5  $TAR" | md5sum -c - || fail "tarball md5 mismatch; delete $TAR and re-run"
  # refuse absolute paths or '..' members before extracting
  tar -tzf "$TAR" > "$RAW/members.txt" || fail "cannot list $TAR"
  if grep -qE '(^/|(^|/)\.\.(/|$))' "$RAW/members.txt"; then fail "unsafe member names in $TAR"; fi
  log "$(wc -l < "$RAW/members.txt") members listed in $RAW/members.txt"
  rm -rf "$EXTRACT"; mkdir -p "$EXTRACT"
  log "extracting into $EXTRACT"
  tar -xzf "$TAR" -C "$EXTRACT" --no-same-owner --no-same-permissions || fail "extraction failed"
  "$KPY" "$HERE/diva_data.py" unzip --root "$EXTRACT"
  touch "$RAW/.extracted_ok"
fi
if [ "${KEEP_TAR:-1}" = 0 ] && [ -f "$TAR" ]; then rm -f "$TAR"; log "removed tarball (KEEP_TAR=0)"; fi

# UNVERIFIED: the layout inside the Zenodo tarball (not listed on the record; this pack did
# not download it). The indexer reads manuscript and split from file and folder names as on
# the lab site (img-/pixel-level-gt-/PAGE-gt-<MS>, training/validation/public-test, privateTest)
# and stops if the train/val counts are not 20/10 per manuscript. Then read $DS/inventory.txt.
"$KPY" "$HERE/diva_data.py" index --root "$EXTRACT" --out "$DS/index.json" --inventory "$DS/inventory.txt"

# ---------------------------------------------------------------- subsets, kraken XML, image links
"$KPY" "$HERE/diva_data.py" subsets --index "$DS/index.json" --out-dir "$DS/subsets" --seeds 0 1 2 --sizes 3 10
"$KPY" "$HERE/diva_data.py" kraken-xml --index "$DS/index.json" --out-dir "$WORK/kraken_xml"
for ms in CB55 CSG18 CSG863; do
  for sp in train val public_test test; do
    "$KPY" "$HERE/diva_data.py" imgdir --index "$DS/index.json" --ms "$ms" --split "$sp" --out "$WORK/img/$ms/$sp" >/dev/null
  done
done
touch "$DS/.setup_ok"
log "setup complete. Subsets: $DS/subsets/. Next: CUDA_VISIBLE_DEVICES=0 SMOKE=1 bash $HERE/run.sh"
