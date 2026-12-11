#!/usr/bin/env bash
# E-B2-04 setup: two venvs, pinned code, DocLayNet (via the shared downloader), YOLO labels, weights.
# Safe to re-run: every step checks what is already there.
#   ACCEPT_RTDETR_WEIGHTS=1  also download the RT-DETRv2 COCO checkpoint (no explicit licence; see README)
#   PYTHON=python3.10        interpreter for the venvs (DocLayout-YOLO README uses python=3.10)
#   TORCH_INDEX_URL=...      PyTorch wheel index (default cu121, from pytorch.org/get-started/previous-versions)
#   SKIP_DOCLAYNET=1         skip sections 3-4 (full DocLayNet, 30 GB, and its YOLO labels). For packs that
#                            only reuse this pack's venv, clone and weights (E-B7-03). train_*.sh needs them.
#   SKIP_DETR=1              do not build the RT-DETRv2 venv (only E-B2-04's own train_detr.sh uses it)
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

PYTHON="${PYTHON:-python3.10}"
TORCH_INDEX_URL="${TORCH_INDEX_URL:-https://download.pytorch.org/whl/cu121}"
command -v "$PYTHON" >/dev/null || die "$PYTHON not found. Install Python 3.10 or set PYTHON=/path/to/python3.x"
command -v git >/dev/null || die "git not found"
command -v curl >/dev/null || die "curl not found"
command -v sha256sum >/dev/null || die "sha256sum not found"
mkdir -p "$DATA_ROOT/_envs" "$DATA_ROOT/_src" "$WEIGHTS_DIR" "$CKPT_ROOT"

# ---------------------------------------------------------------- 1. code at pinned commits
clone_pinned() {
  local url="$1" dir="$2" commit="$3"
  if [ ! -d "$dir/.git" ]; then
    info "cloning $url -> $dir"
    git clone "$url" "$dir" || die "git clone $url failed"
  fi
  git -C "$dir" fetch --quiet origin || info "git fetch failed; using the local clone"
  git -C "$dir" checkout --quiet "$commit" || die "cannot check out $commit in $dir"
  [ "$(git -C "$dir" rev-parse HEAD)" = "$commit" ] || die "$dir is not at $commit"
}
clone_pinned "$DLY_REPO" "$SRC_YOLO" "$DLY_COMMIT"
clone_pinned "$RTD_REPO" "$SRC_DETR" "$RTD_COMMIT"

# ---------------------------------------------------------------- 2. venvs (no Docker, HANDOVER 10)
# torch 2.4.1 / torchvision 0.19.1: the newest pair in the RT-DETRv2 README version table
# (rtdetrv2_pytorch/README.md, "Setup"); DocLayout-YOLO's pyproject.toml asks torch>=2.0.1.
# Install line from https://pytorch.org/get-started/previous-versions/ (v2.4.1, CUDA 12.1).
CONSTRAINTS="$DATA_ROOT/_envs/e-b2-04-constraints.txt"
cat > "$CONSTRAINTS" <<'EOF'
torch==2.4.1
torchvision==0.19.1
# UNVERIFIED: numpy<2 is our choice, not a documented requirement. The DocLayout-YOLO fork is
# based on an older Ultralytics release; drop this line if numpy 2 is confirmed to work.
numpy<2
# faster-coco-eval 1.8.x breaks RT-DETRv2 validation at df2a96c8: its COCOeval calls cocoGt.getAnns(), but
# rtdetrv2's CocoDetection skips FasterCocoDetection.__init__ (init_as_pycocotools), so cocoGt is a pycocotools
# COCO -> AttributeError after epoch 0 (DGX, 2026-12-11). 1.7.2, 1.6.8 and 1.6.7 were tested and work.
faster-coco-eval==1.7.2
EOF

make_venv() {
  local env="$1"
  if [ ! -x "$env/bin/python" ]; then
    info "creating venv $env"
    "$PYTHON" -m venv "$env" || die "venv creation failed for $env"
  fi
  "$env/bin/python" -m pip install --quiet --upgrade pip
  "$env/bin/python" -m pip install --quiet torch==2.4.1 torchvision==0.19.1 --index-url "$TORCH_INDEX_URL" \
    || die "torch install failed in $env (index $TORCH_INDEX_URL)"
}

if [ ! -f "$ENV_YOLO/.e-b2-04-ok" ]; then
  make_venv "$ENV_YOLO"
  # DocLayout-YOLO README, "1. Environment Setup": pip install -e .   (editable, so the dataset yaml
  # we place in doclayout_yolo/cfg/datasets/ is found by name)
  "$ENV_YOLO/bin/python" -m pip install --quiet -c "$CONSTRAINTS" -e "$SRC_YOLO" || die "pip install -e DocLayout-YOLO failed"
  # huggingface_hub: doclayout_yolo/models/yolov10/model.py imports PyTorchModelHubMixin, but the clone's
  # pyproject.toml at 32a8ec27 does not list it (import failed on the DGX, 2026-11-28). Version as in E-B2-02.
  "$ENV_YOLO/bin/python" -m pip install --quiet -c "$CONSTRAINTS" pycocotools pyyaml huggingface-hub==0.36.2 || die "pycocotools install failed"
  "$ENV_YOLO/bin/python" -c "import doclayout_yolo, torch; from doclayout_yolo import YOLOv10; print('doclayout_yolo', doclayout_yolo.__version__, 'torch', torch.__version__)" \
    || die "doclayout_yolo import failed (opencv-python needs libGL.so.1 on headless hosts; see README risks)"
  touch "$ENV_YOLO/.e-b2-04-ok"
fi

if [ "${SKIP_DETR:-0}" = "1" ]; then
  info "SKIP_DETR=1: RT-DETRv2 venv not built"
elif [ ! -f "$ENV_DETR/.e-b2-04-ok" ]; then
  make_venv "$ENV_DETR"
  # rtdetrv2_pytorch/README.md, "Setup": pip install -r requirements.txt
  "$ENV_DETR/bin/python" -m pip install --quiet -c "$CONSTRAINTS" -r "$SRC_DETR/rtdetrv2_pytorch/requirements.txt" \
    || die "RT-DETRv2 requirements install failed"
  ( cd "$SRC_DETR/rtdetrv2_pytorch" && "$ENV_DETR/bin/python" -c "import sys; sys.path.insert(0, '.'); from src.core import YAMLConfig; import torch; print('rtdetrv2 ok, torch', torch.__version__)" ) \
    || die "RT-DETRv2 import check failed"
  touch "$ENV_DETR/.e-b2-04-ok"
fi

# ---------------------------------------------------------------- 3. DocLayNet (shared downloader)
if [ "${SKIP_DOCLAYNET:-0}" = "1" ]; then
  info "SKIP_DOCLAYNET=1: DocLayNet and YOLO labels skipped (sections 3-4); train_yolo.sh / train_detr.sh will not run"
else
GET_DLN="$KB_ROOT/experiments/shared/get_doclaynet.sh"
[ -f "$GET_DLN" ] || die "$GET_DLN not found. It is written by another pack; pull it first."
bash "$KB_ROOT/experiments/shared/get_doclaynet.sh"
find_doclaynet
# Split sizes from github.com/DS4SD/DocLayNet README (load_dataset output): 69375 / 6489 / 4999 = 80863.
"$ENV_YOLO/bin/python" - "$DLN_COCO" <<'EOF' || die "DocLayNet image counts do not match the README"
import json, sys
want = {"train": 69375, "val": 6489, "test": 4999}
for s, n in want.items():
    got = len(json.load(open(f"{sys.argv[1]}/{s}.json"))["images"])
    print(f"DocLayNet {s}: {got} images (README: {n})")
    assert got == n, s
EOF
n_png=$(find "$DLN_PNG" -maxdepth 1 -name '*.png' | wc -l)
info "PNG files: $n_png (README: 80863)"
[ "$n_png" -ge 80863 ] || die "expected 80863 PNG files in $DLN_PNG, found $n_png"

# ---------------------------------------------------------------- 4. YOLO-format labels
if [ ! -f "$DLN_YOLO/stats.json" ]; then
  "$ENV_YOLO/bin/python" "$PACK_DIR/coco_to_yolo.py" --coco-dir "$DLN_COCO" --png-dir "$DLN_PNG" --out "$DLN_YOLO" \
    || die "coco_to_yolo.py failed"
fi
for s in train val test; do
  n=$(grep -c . "$DLN_YOLO/$s.txt"); info "YOLO $s list: $n images"
done
# Register the dataset by name inside the editable install (train.py passes data=f'{args.data}.yaml').
cp "$DLN_YOLO/doclaynet_kb.yaml" "$SRC_YOLO/doclayout_yolo/cfg/datasets/doclaynet_kb.yaml"
fi  # SKIP_DOCLAYNET

# ---------------------------------------------------------------- 5. weights
fetch() {  # url dest sha256|"" size
  local url="$1" dest="$2" sha="$3" size="$4"
  if [ -f "$dest" ] && { [ -z "$sha" ] || echo "$sha  $dest" | sha256sum -c --quiet - 2>/dev/null; }; then
    info "ok: $dest"; return 0
  fi
  info "downloading $url"
  curl -fL --retry 3 -o "$dest.part" "$url" || die "download failed: $url"
  [ "$(stat -c %s "$dest.part")" = "$size" ] || die "size mismatch for $dest (want $size bytes)"
  if [ -n "$sha" ]; then echo "$sha  $dest.part" | sha256sum -c --quiet - || die "sha256 mismatch for $dest"; fi
  mv "$dest.part" "$dest"
  sha256sum "$dest" > "$dest.sha256"
}
# DocSynth300K-pretrained DocLayout-YOLO: the --pretrain file of the DocLayNet fine-tune command
# (DocLayout-YOLO assets/script.sh line 17). HF repo juliozhao/DocLayout-YOLO-DocSynth300K-pretrain, revision pinned.
fetch "https://huggingface.co/juliozhao/DocLayout-YOLO-DocSynth300K-pretrain/resolve/0280732b8c1a9d96d46b8c38e2fe0bffd4cda0fc/doclayout_yolo_docsynth300k_imgsz1600.pt" \
  "$W_DLY_PRETRAIN" 646d269f90b773d333beea7c7d8979e014fce53193ea50efee69f2ecd02d778f 162006486
# Released DocLayNet fine-tuned checkpoint (README table, DocLayNet row with DocSynth300K pretraining), for eval_released.sh.
fetch "https://huggingface.co/juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained/resolve/51b2c54a642013022382c3d2bd76e84b07656b4a/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt" \
  "$W_DLY_RELEASED" 0ddfc7f411ec23aab661091ca8da6b25abe7bdce6afa3a515811c92d7ccfb1db 40720310

# RT-DETRv2-L COCO checkpoint (rtdetrv2_pytorch/README.md, Model Zoo row RT-DETRv2-L). Hosted in
# github.com/lyuwenyu/storage, which states no licence (GitHub API: license null). Per the pack rule
# for unclear licences, it is only downloaded after the owner confirms: ACCEPT_RTDETR_WEIGHTS=1.
# No checksum is published; size from the GitHub releases API. The sha256 is recorded after download.
if [ "${ACCEPT_RTDETR_WEIGHTS:-0}" = "1" ]; then
  fetch "https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r50vd_6x_coco_ema.pth" \
    "$W_RTD_COCO" "" 172519423
elif [ ! -f "$W_RTD_COCO" ]; then
  info "RT-DETRv2 COCO weights NOT downloaded (licence unclear). train_detr.sh will stop until you set ACCEPT_RTDETR_WEIGHTS=1 and re-run setup.sh."
fi

info "setup done. Next: bash run.sh   (or SHORT=1 bash run.sh for the ~6 GPU-hour first pass)"
