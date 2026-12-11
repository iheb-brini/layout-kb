# Shared settings and helpers for E-B2-04. Sourced by the other scripts; not run directly.
# Paths come only from KB_ROOT and DATA_ROOT (experiments/README.md).

die() { echo "E-B2-04 ERROR: $*" >&2; exit 1; }
info() { echo "[E-B2-04] $*"; }

[ -n "${KB_ROOT:-}" ] || die "KB_ROOT is not set (export KB_ROOT=/path/to/layout-kb)"
[ -n "${DATA_ROOT:-}" ] || die "DATA_ROOT is not set (export DATA_ROOT=/path/with/space)"
[ -d "$KB_ROOT/experiments/E-B2-04" ] || die "KB_ROOT=$KB_ROOT does not contain experiments/E-B2-04"

PACK_DIR="$KB_ROOT/experiments/E-B2-04"
EXPERIMENT_ID="E-B2-04"
TIER="T2"
MACHINE="DGX"

# Pinned code (commit read with `gh api repos/<repo>/commits/main` on 2026-11-28).
DLY_REPO="https://github.com/opendatalab/DocLayout-YOLO.git"
DLY_COMMIT="32a8ec276b3d79bf40561c4bc4b8e21ef32ac6fd"
RTD_REPO="https://github.com/lyuwenyu/RT-DETR.git"
RTD_COMMIT="df2a96c8c3a098567a1149bf0248da6efe6d495d"

ENV_YOLO="$DATA_ROOT/_envs/e-b2-04-doclayout-yolo"
ENV_DETR="$DATA_ROOT/_envs/e-b2-04-rtdetrv2"
SRC_YOLO="$DATA_ROOT/_src/DocLayout-YOLO"
SRC_DETR="$DATA_ROOT/_src/RT-DETR"
WEIGHTS_DIR="$DATA_ROOT/_weights/E-B2-04"
CKPT_ROOT="$DATA_ROOT/_checkpoints/E-B2-04"
DLN_RAW="$DATA_ROOT/doclaynet/raw"
DLN_YOLO="$DATA_ROOT/doclaynet/yolo"

# Weights (file names and sha256 from the Hugging Face API, ?blobs=true, 2026-11-28).
W_DLY_PRETRAIN="$WEIGHTS_DIR/doclayout_yolo_docsynth300k_imgsz1600.pt"
W_DLY_RELEASED="$WEIGHTS_DIR/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt"
W_RTD_COCO="$WEIGHTS_DIR/rtdetrv2_r50vd_6x_coco_ema.pth"

# Scorer written by the E-B2-02 pack.
EVAL_COCO="$KB_ROOT/experiments/E-B2-02/eval_coco.py"

# Locate the DocLayNet core layout (COCO/{train,val,test}.json and PNG/) under $DLN_RAW.
# The DocLayNet README (github.com/DS4SD/DocLayNet, "Download") documents COCO/ and PNG/ side by side;
# where exactly get_doclaynet.sh unpacks them is not known yet, so search a few levels.
find_doclaynet() {
  local j
  if [ -f "$DLN_RAW/COCO/train.json" ]; then
    DLN_COCO="$DLN_RAW/COCO"
  else
    j=$(find "$DLN_RAW" -maxdepth 4 -path '*/COCO/train.json' 2>/dev/null | head -n 1 || true)
    [ -n "$j" ] || die "DocLayNet COCO/train.json not found under $DLN_RAW. Run setup.sh (it calls experiments/shared/get_doclaynet.sh)."
    DLN_COCO="$(dirname "$j")"
  fi
  DLN_PNG="$(dirname "$DLN_COCO")/PNG"
  [ -d "$DLN_PNG" ] || die "PNG directory not found next to $DLN_COCO"
  for s in train val test; do [ -f "$DLN_COCO/$s.json" ] || die "missing $DLN_COCO/$s.json"; done
}

# GPUs: honour CUDA_VISIBLE_DEVICES; otherwise use what nvidia-smi lists, at most 3.
# Sets N_GPUS and LOCAL_DEVICES ("0,1,..." indices inside the visible set).
detect_gpus() {
  if [ -n "${CUDA_VISIBLE_DEVICES:-}" ]; then
    N_GPUS=$(echo "$CUDA_VISIBLE_DEVICES" | tr ',' '\n' | grep -c .)
  else
    command -v nvidia-smi >/dev/null || die "nvidia-smi not found and CUDA_VISIBLE_DEVICES unset"
    N_GPUS=$(nvidia-smi -L | grep -c '^GPU ')
    [ "$N_GPUS" -le 3 ] || N_GPUS=3
    CUDA_VISIBLE_DEVICES=$(seq -s, 0 $((N_GPUS - 1)))
    export CUDA_VISIBLE_DEVICES
  fi
  [ "$N_GPUS" -ge 1 ] || die "no GPU visible"
  LOCAL_DEVICES=$(seq -s, 0 $((N_GPUS - 1)))
  # Ultralytics/DocLayout-YOLO device ids are PHYSICAL ids: select_device() (doclayout_yolo/utils/torch_utils.py)
  # overwrites CUDA_VISIBLE_DEVICES with the --device string. Passing LOCAL_DEVICES (0,1,2) therefore ran on
  # physical GPUs 0,1,2 although CUDA_VISIBLE_DEVICES=3,4,5 (found on the DGX, 2026-12-11). YOLO steps use these.
  YOLO_DEVICES="$CUDA_VISIBLE_DEVICES"
  YOLO_DEVICE0="${CUDA_VISIBLE_DEVICES%%,*}"
}

# Run folder: $KB_ROOT/runs/<YYYYMMDD>-experimenter-<method>-doclaynet-<kind>/ (HANDOVER 6.6).
# Adds -2, -3 ... if the name is taken the same day.
make_run_id() {
  local method="$1" kind="$2" base id i=2
  base="$(date +%Y%m%d)-experimenter-${method}-doclaynet-${kind}"
  id="$base"
  while [ -e "$KB_ROOT/runs/$id" ] || [ -e "$CKPT_ROOT/$id" ]; do id="${base}-$i"; i=$((i + 1)); done
  echo "$id"
}

# env.txt: pip freeze, python version, nvidia-smi header, code commits (HANDOVER 6.6).
write_env_txt() {
  local out="$1" py="$2" src="$3"
  {
    echo "# python"; "$py" -V 2>&1
    echo; echo "# torch / cuda"
    "$py" -c 'import torch; print("torch", torch.__version__, "cuda", torch.version.cuda, "cudnn", torch.backends.cudnn.version(), "gpus", torch.cuda.device_count())' 2>&1 || true
    echo; echo "# nvidia-smi (header)"; nvidia-smi 2>&1 | head -n 15 || true
    echo; echo "# CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-}"
    echo; echo "# layout-kb commit"; git -C "$KB_ROOT" rev-parse HEAD 2>&1 || true
    git -C "$KB_ROOT" status --porcelain 2>/dev/null | head -n 20 || true
    echo; echo "# method code commit ($src)"; git -C "$src" rev-parse HEAD 2>&1 || true
    git -C "$src" status --porcelain 2>/dev/null | head -n 20 || true
    echo; echo "# host"; hostname; uname -a
    echo; echo "# pip freeze"; "$py" -m pip freeze 2>&1
  } > "$out"
}

# log.txt: keep head and tail if the log is huge (HANDOVER 6.6).
trim_log() {
  local src="$1" dst="$2" n
  n=$(wc -l < "$src")
  if [ "$n" -le 6000 ]; then
    cp "$src" "$dst"
  else
    { head -n 3000 "$src"; echo; echo "... [$((n - 6000)) lines cut; full log: $src] ..."; echo; tail -n 3000 "$src"; } > "$dst"
  fi
}

# Score one predictions file with the E-B2-02 scorer. Never fails the run: training is the
# expensive part, so a scorer problem is recorded and can be re-run by hand.
# CLI checked against ../E-B2-02/eval_coco.py on 2026-12-11: --gt --pred --out [--method] [--split].
# eval_coco.py also takes --method (default "") and --split (default "test") and copies them into its output, so
# both are passed here (fixed 2026-12-11: val scores were labelled "split": "test" and "method": "").
# The split is the GT file name (val.json -> val); the method is the caller's $METHOD run slug.
score_preds() {
  local py="$1" gt="$2" pred="$3" out="$4" log="$5" split method
  split="$(basename "$gt" .json)"; method="${METHOD:-}"
  if [ ! -f "$EVAL_COCO" ]; then
    echo "scorer missing: $EVAL_COCO" | tee -a "$log"; return 0
  fi
  echo "\"$py\" \"$EVAL_COCO\" --gt \"$gt\" --pred \"$pred\" --out \"$out\" --method \"$method\" --split \"$split\"" >> "${CMD_TXT:-/dev/null}"
  if ! "$py" "$EVAL_COCO" --gt "$gt" --pred "$pred" --out "$out" --method "$method" --split "$split" >> "$log" 2>&1; then
    echo "scorer failed for $pred (see log); re-run it by hand" | tee -a "$log"
  fi
  return 0
}
