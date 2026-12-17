#!/usr/bin/env bash
# E-B2-02 setup: one venv per method + one scorer venv, weights, DocLayNet test (+val) split.
# Idempotent: re-running skips what is already in place. Sources for every pin: README.md.
#
# Env:
#   KB_ROOT, DATA_ROOT     required
#   PYTHON=python3         interpreter for the venvs (3.10 or 3.11 recommended; torch 2.5.1
#                          has wheels for 3.9-3.12, https://pypi.org/project/torch/2.5.1/#files)
#   TORCH_INDEX_URL        optional extra index for torch wheels, e.g.
#                          https://download.pytorch.org/whl/cu118 if the DGX driver is older
#                          than CUDA 12 needs. Default: plain PyPI wheel (CUDA 12.4 build).
#   METHODS                space list, default "doclayout-yolo aryn-deformable-detr docling-heron"
#   DOCLAYNET_SPLITS       passed to the shared downloader, default "val,test"
#                          (val is needed to compare DocLayout-YOLO with its reported number)
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT (outside the repository)}"
PY="${PYTHON:-python3}"
METHODS="${METHODS:-doclayout-yolo aryn-deformable-detr docling-heron}"
export DOCLAYNET_SPLITS="${DOCLAYNET_SPLITS:-val,test}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENVS="$DATA_ROOT/_envs"
W="$DATA_ROOT/_weights"
die() { echo "setup E-B2-02: ERROR: $*" >&2; exit 1; }
mkdir -p "$ENVS" "$W"

"$PY" -c 'import sys; assert (3,9) <= sys.version_info[:2] <= (3,12), sys.version' \
  || die "$PY must be Python 3.9-3.12 (torch 2.5.1 wheels)"

TORCH_PINS=(torch==2.5.1 torchvision==0.20.1)
TORCH_ARGS=()
[[ -n "${TORCH_INDEX_URL:-}" ]] && TORCH_ARGS=(--index-url "$TORCH_INDEX_URL")

make_env() {  # make_env <name> <pip args...>
  local name="$1"; shift
  local env="$ENVS/$name"
  if [[ -f "$env/.ok" ]]; then echo "env $name: ready"; return; fi
  echo "env $name: creating"
  [[ -d "$env" ]] || "$PY" -m venv "$env" || die "venv $name"
  "$env/bin/pip" install --upgrade pip==24.3.1 || die "pip upgrade in $name"
  if [[ "${NEEDS_TORCH:-1}" == 1 ]]; then
    "$env/bin/pip" install "${TORCH_ARGS[@]}" "${TORCH_PINS[@]}" || die "torch in $name"
  fi
  "$env/bin/pip" install "$@" || die "packages in $name"
  date -u +%FT%TZ > "$env/.ok"
}

# HF download with pinned revision and sha256 check of the weight file.
hf_get() {  # hf_get <env> <repo> <revision> <dest_dir> <weight_file> <sha256> [extra files...]
  local env="$1" repo="$2" rev="$3" dest="$4" wfile="$5" sha="$6"; shift 6
  if [[ -f "$dest/.ok" ]]; then echo "weights $repo: ready"; return; fi
  mkdir -p "$dest"
  "$ENVS/$env/bin/python" -I - "$repo" "$rev" "$dest" "$wfile" "$@" <<'EOF' || die "download $repo"
import sys
from huggingface_hub import hf_hub_download
repo, rev, dest, *files = sys.argv[1:]
for f in files:
    p = hf_hub_download(repo_id=repo, filename=f, revision=rev, local_dir=dest)
    print("  got", p)
EOF
  echo "$sha  $dest/$wfile" | sha256sum -c - || die "sha256 mismatch for $repo/$wfile"
  echo "$repo@$rev" > "$dest/.ok"
}

# ---------------------------------------------------------------- scorer env
NEEDS_TORCH=0 make_env E-B2-02-scorer pycocotools==2.0.11 numpy==1.26.4

# ---------------------------------------------------------------- methods
for m in $METHODS; do
  case "$m" in
    doclayout-yolo)
      # PyPI package named in opendatalab/DocLayout-YOLO README ("pip install doclayout-yolo").
      # numpy<2: UNVERIFIED that the Ultralytics-8.1-based fork works with numpy 2; pinned 1.26.4 to be safe.
      make_env E-B2-02-doclayout-yolo doclayout-yolo==0.0.4 numpy==1.26.4 huggingface-hub==0.36.2
      hf_get E-B2-02-doclayout-yolo juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained \
        51b2c54a642013022382c3d2bd76e84b07656b4a "$W/doclayout-yolo-doclaynet-docsynth" \
        doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt \
        0ddfc7f411ec23aab661091ca8da6b25abe7bdce6afa3a515811c92d7ccfb1db
      ;;
    yolo-doclaynet)
      # 4th method, added 2026-12-01: hantian/yolo-doclaynet (AGPL-3.0 weights; owner: research use, no licence gate).
      # YOLO26-L = best released size by the repo's reported test mAP50-95 (0.82; the X model is paid).
      # YOLO26 needs Ultralytics 8.4.x; 8.4.212 (PyPI 2026-11-13) pinned.
      make_env E-B2-02-yolo-doclaynet ultralytics==8.4.212 numpy==1.26.4 huggingface-hub==0.36.2
      hf_get E-B2-02-yolo-doclaynet hantian/yolo-doclaynet \
        49b97586dbd3bdae169e8f5e165710d0facf5f1e "$W/hantian-yolo-doclaynet" \
        yolo26l-doclaynet.pt 073e36227b23d9125636a68babbdf5ae0326581f5464cdbb160c0a15cc2ce95b README.md
      ;;
    aryn-deformable-detr)
      # config.json has use_timm_backbone, so timm is needed. transformers 4.57.6 requires timm<=1.0.19, !=1.0.18.
      make_env E-B2-02-aryn-deformable-detr transformers==4.57.6 timm==1.0.19 huggingface-hub==0.36.2 \
        pillow==11.3.0 numpy==1.26.4
      hf_get E-B2-02-aryn-deformable-detr Aryn/deformable-detr-DocLayNet \
        d5503a90ae08dd43565de6984a5dd7924cad2400 "$W/aryn-deformable-detr-doclaynet" \
        model.safetensors e3861d34685d3b36e5f38370597daf98fb2f98a852cfa5c125035057ded06809 \
        config.json preprocessor_config.json README.md
      ;;
    docling-heron)
      # RTDetrV2 classes are in transformers >= 4.53 (config.json was written by 4.53.0.dev0).
      make_env E-B2-02-docling-heron transformers==4.57.6 huggingface-hub==0.36.2 pillow==11.3.0 numpy==1.26.4
      hf_get E-B2-02-docling-heron docling-project/docling-layout-heron \
        8f39ad3c0b4c58e9c2d2c84a38465abf757272d8 "$W/docling-layout-heron" \
        model.safetensors 00333a43451945aaf89db8ca9c0a17e75d1537c17db60fdb91aa95f4c7929e0c \
        config.json preprocessor_config.json README.md
      ;;
    *) die "unknown method $m" ;;
  esac
done

# ---------------------------------------------------------------- data
# SKIP_DATA=1: envs and weights only (E-B2-01/E-B2-03 reuse these envs on other data).
if [[ "${SKIP_DATA:-0}" != 1 ]]; then
  bash "$KB_ROOT/experiments/shared/get_doclaynet.sh" || die "DocLayNet download"
fi

# ---------------------------------------------------------------- import check (CPU, no GPU needed)
for m in $METHODS; do
  "$ENVS/E-B2-02-$m/bin/python" -c 'import torch; print("torch", torch.__version__, "cuda build", torch.version.cuda, "cuda available", torch.cuda.is_available())' \
    || die "torch import in $m"
done
"$ENVS/E-B2-02-scorer/bin/python" -c 'import pycocotools, numpy; print("scorer ok")' || die "scorer env"
echo "setup E-B2-02: done. Next: bash run.sh"
