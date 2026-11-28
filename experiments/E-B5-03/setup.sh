#!/usr/bin/env bash
# E-B5-03 setup: venv $DATA_ROOT/_envs/tatr, Table Transformer + GloSAT code at pinned commits,
# TATR weights (sha256-checked), GloSAT datasets.zip (md5-checked), conversion. Idempotent.
# Every pin, URL and checksum is cited in README.md ("Sources").
#
# Env:
#   KB_ROOT, DATA_ROOT   required
#   PYTHON=python3.10    interpreter for the venv (environment.yml pins python 3.10.9; torch 1.13.1
#                        has cp310 wheels on PyPI)
#   TORCH_INDEX_URL      optional extra index for another CUDA build of torch 1.13.1, e.g.
#                        https://download.pytorch.org/whl/cu116 (then also set TORCH_PINS, e.g.
#                        "torch==1.13.1+cu116 torchvision==0.14.1+cu116"). Default: PyPI wheel (CUDA 11.7).
#   STR_MODELS           structure weights to fetch, default "v1.0 v1.1-all v1.1-pub v1.1-fin"
set -euo pipefail

die() { echo "setup E-B5-03: ERROR: $*" >&2; exit 1; }
info() { echo "[E-B5-03 setup] $*"; }
: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT (outside the repository)}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=common.sh
source "$HERE/common.sh"
PY="${PYTHON:-python3.10}"
STR_MODELS="${STR_MODELS:-v1.0 v1.1-all v1.1-pub v1.1-fin}"
mkdir -p "$DATA_ROOT/_envs" "$DATA_ROOT/_src" "$W_DIR" "$TORCH_HOME" "$GLOSAT_RAW"

command -v git >/dev/null || die "git not found"
command -v nvidia-smi >/dev/null || die "nvidia-smi not found: this pack needs an NVIDIA GPU"
"$PY" -c 'import sys; assert sys.version_info[:2] == (3, 10), sys.version' \
  || die "$PY must be Python 3.10 (table-transformer environment.yml: python==3.10.9). Set PYTHON=..."

# ------------------------------------------------------------------ 1. venv
if [[ ! -f "$ENV/.ok" ]]; then
  info "creating venv $ENV"
  [[ -d "$ENV" ]] || "$PY" -m venv "$ENV" || die "venv"
  "$ENV/bin/pip" install --upgrade pip==24.3.1 || die "pip upgrade"
  read -r -a TP <<< "${TORCH_PINS:-torch==1.13.1 torchvision==0.14.1}"
  EXTRA=(); [[ -n "${TORCH_INDEX_URL:-}" ]] && EXTRA=(--extra-index-url "$TORCH_INDEX_URL")
  "$ENV/bin/pip" install "${EXTRA[@]}" "${TP[@]}" || die "torch install"
  # Versions from table-transformer environment.yml (commit $TATR_COMMIT). Deviations, see README:
  # pycocotools 2.0.7 instead of 2.0.6 (2.0.6 has no wheel, only an sdist); packaging added (detr/util/misc.py imports it).
  "$ENV/bin/pip" install numpy==1.24.2 pandas==1.5.3 scikit-learn==1.2.1 tqdm==4.65.0 Cython==0.29.33 \
    matplotlib==3.7.0 pycocotools==2.0.7 Pillow==9.4.0 editdistance==0.6.2 scikit-image==0.20.0 \
    scipy==1.10.1 PyMuPDF==1.21.1 packaging==23.0 || die "package install"
  date -u +%FT%TZ > "$ENV/.ok"
else
  info "venv ready: $ENV"
fi
"$ENV/bin/python" -c 'import torch; assert torch.cuda.is_available(), "CUDA not available"; print("torch", torch.__version__, "cuda", torch.version.cuda, "gpus", torch.cuda.device_count())' \
  || die "torch cannot see a GPU (driver too old for the CUDA 11.7 build of torch 1.13.1? see README, Environment)"

# ------------------------------------------------------------------ 2. code at pinned commits
clone_pinned() {  # url dir commit
  local url="$1" dir="$2" commit="$3"
  if [[ ! -d "$dir/.git" ]]; then git clone --quiet "$url" "$dir" || die "git clone $url"; fi
  if [[ "$(git -C "$dir" rev-parse HEAD)" != "$commit" ]]; then
    git -C "$dir" fetch --quiet origin || info "git fetch failed; using the local clone"
    git -C "$dir" checkout --quiet "$commit" || die "cannot check out $commit in $dir"
  fi
  [[ -z "$(git -C "$dir" status --porcelain)" ]] || die "$dir has local changes; this pack never edits it"
  info "code $(basename "$dir") @ $commit"
}
clone_pinned https://github.com/microsoft/table-transformer.git "$TATR_SRC" "$TATR_COMMIT"
clone_pinned https://github.com/stuartemiddleton/glosat_table_dataset.git "$GLOSAT_SRC" "$GLOSAT_COMMIT"

# ------------------------------------------------------------------ 3. weights
fetch() {  # url dest sha256
  local url="$1" dest="$2" sha="$3"
  if [[ -f "$dest" ]] && echo "$sha  $dest" | sha256sum -c --status -; then info "ok $(basename "$dest")"; return; fi
  mkdir -p "$(dirname "$dest")"
  info "downloading $url"
  curl -fL --retry 3 -o "$dest.part" "$url" || die "download failed: $url"
  echo "$sha  $dest.part" | sha256sum -c - || die "sha256 mismatch: $url"
  mv "$dest.part" "$dest"
}
HF=https://huggingface.co
fetch "$HF/bsmock/tatr-pubtables1m-v1.0/resolve/$REV_V10/pubtables1m_detection_detr_r18.pth" "$W_DET" \
  531980d15dc9dbe08a286c454e937aeb44e9d2cfec0abedc8bc64b5344e4d208
for m in $STR_MODELS; do
  case "$m" in
    v1.0)     fetch "$HF/bsmock/tatr-pubtables1m-v1.0/resolve/$REV_V10/pubtables1m_structure_detr_r18.pth" "$(str_weights v1.0)" \
                8df69515aa7a05ffde803be8066bedcc175f48bde3b91b6e98f5c91311ba39d5 ;;
    v1.1-all) fetch "$HF/bsmock/TATR-v1.1-All/resolve/$REV_V11_ALL/TATR-v1.1-All-msft.pth" "$(str_weights v1.1-all)" \
                9213f2dc873e5a54beeb4ddd4b5406fc9e492830abe0c44bb97f35b2229cf787 ;;
    v1.1-pub) fetch "$HF/bsmock/TATR-v1.1-Pub/resolve/$REV_V11_PUB/TATR-v1.1-Pub-msft.pth" "$(str_weights v1.1-pub)" \
                8147ced2c4a3045ae90b7dca3a2164208b80de70739275a9592b2c88fddc04ae ;;
    v1.1-fin) fetch "$HF/bsmock/TATR-v1.1-Fin/resolve/$REV_V11_FIN/TATR-v1.1-Fin-msft.pth" "$(str_weights v1.1-fin)" \
                4cf858f8716a9bfa797959777e0d9d6772d1d14d0e7476913b333159e54d20f8 ;;
    *) die "unknown structure model $m (v1.0 v1.1-all v1.1-pub v1.1-fin)" ;;
  esac
done
# ImageNet ResNet-18: detr/models/backbone.py builds the backbone with pretrained=True, so torchvision
# downloads it whenever a model is built. Fetch it once into TORCH_HOME and check it (torchvision 0.14.1
# resnet.py: ResNet18_Weights.IMAGENET1K_V1 url .../resnet18-f37072fd.pth; the suffix is the sha256 prefix).
R18="$TORCH_HOME/hub/checkpoints/resnet18-f37072fd.pth"
if [[ ! -f "$R18" ]]; then
  "$ENV/bin/python" -c 'import torchvision; torchvision.models.resnet18(weights=torchvision.models.ResNet18_Weights.IMAGENET1K_V1)' \
    || die "ResNet-18 ImageNet download"
fi
[[ "$(sha256sum "$R18" | cut -c1-8)" == f37072fd ]] || die "ResNet-18 checksum prefix is not f37072fd: $R18"

# ------------------------------------------------------------------ 4. GloSAT (Zenodo 5363457)
# Licence: BSD-3-Clause with an attribution clause (Zenodo metadata id bsd-3-clause-attribution; the
# LICENSE file of the record). Downloaded by default; see README "Licences". models.zip (3.27 GB,
# the authors' CascadeTabNet checkpoints) is not needed and not downloaded.
zget() {  # name md5 size
  local name="$1" md5="$2" size="$3" dest="$GLOSAT_RAW/$1"
  if [[ -f "$dest" ]] && echo "$md5  $dest" | md5sum -c --status -; then info "ok $name"; return; fi
  info "downloading GloSAT $name ($size bytes)"
  curl -fL --retry 3 -C - -o "$dest.part" "https://zenodo.org/api/records/5363457/files/$name/content" || die "download $name"
  [[ "$(stat -c %s "$dest.part")" == "$size" ]] || die "$name: size $(stat -c %s "$dest.part") != $size"
  echo "$md5  $dest.part" | md5sum -c - || die "md5 mismatch for $name"
  mv "$dest.part" "$dest"
}
zget LICENSE a23038c94120c4eb1f5297ad0fee49d6 2044
zget datasets.zip eaa0fc13767862b752604bb91210e98e 1929000920

if [[ ! -f "$GLOSAT_RAW/.extracted" ]]; then
  info "extracting datasets/Train, datasets/Test, datasets/README.md (the per-source zips are skipped)"
  "$ENV/bin/python" -I - "$GLOSAT_RAW/datasets.zip" "$GLOSAT_RAW" <<'EOF' || die "extraction"
import os, sys, zipfile
zf, dest = sys.argv[1], os.path.realpath(sys.argv[2])
n = 0
with zipfile.ZipFile(zf) as z:
    for m in z.infolist():
        name = m.filename
        if not (name.startswith(("datasets/Train/", "datasets/Test/")) or name == "datasets/README.md"):
            continue
        target = os.path.realpath(os.path.join(dest, name))
        if not target.startswith(dest + os.sep):
            sys.exit(f"unsafe path in zip: {name}")
        z.extract(m, dest)
        n += 1
print("extracted", n, "entries")
EOF
  touch "$GLOSAT_RAW/.extracted"
fi
count() { find "$GLOSAT_RAW/datasets/$1" -maxdepth 1 -type f -name "*.$2" | wc -l; }
for spec in "Train/JPEGImages jpg 371" "Test/JPEGImages jpg 129" "Train/Coarse/ICDAR xml 371" "Train/Fine/ICDAR xml 371" \
            "Test/Coarse/ICDAR xml 129" "Test/Fine/ICDAR xml 128"; do
  read -r d ext n <<< "$spec"
  [[ "$(count "$d" "$ext")" == "$n" ]] || die "$d: expected $n .$ext files, found $(count "$d" "$ext")"
done
info "GloSAT file counts ok (Train 371 pages, Test 129 pages, Test Fine annotations 128)"

# ------------------------------------------------------------------ 5. conversion
if [[ ! -f "$PREP/.ok" ]]; then
  "$ENV/bin/python" -I "$HERE/prepare_glosat.py" --raw "$GLOSAT_RAW" --out "$PREP" --seed 0 --val-frac 0.1 \
    --edge-tol "$EDGE_TOL" --train-pad 40 --test-pad 10 > "$PREP.log" 2>&1 || { tail -n 30 "$PREP.log"; die "prepare_glosat.py"; }
  date -u +%FT%TZ > "$PREP/.ok"
fi
info "prepared data: $PREP (stats.json, splits.json)"

# ------------------------------------------------------------------ 6. strict weight check (CPU)
CHECK=("detection|$W_DET")
for m in $STR_MODELS; do CHECK+=("structure|$(str_weights "$m")"); done
for c in "${CHECK[@]}"; do
  IFS='|' read -r kind w <<< "$c"
  "$ENV/bin/python" -c '
import sys; sys.path.insert(0, sys.argv[1])
from tatr_common import load_model
load_model(sys.argv[2], sys.argv[3], sys.argv[4], "cpu")
print("weights load strictly:", sys.argv[4])' "$HERE" "$TATR_SRC" "$TATR_SRC/src/${kind}_config.json" "$w" \
    || die "$w does not load into the $kind model built from ${kind}_config.json (key or shape mismatch)"
done
info "done. Next: bash run.sh (start with SMOKE=1)"
