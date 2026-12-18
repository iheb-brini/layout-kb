#!/usr/bin/env bash
# E-B3-07, one job: adapt one method to the k few-shot pages of one seeded draw of one dataset,
# predict the test split, write PAGE XML, score with the shared score.py, write the run folder.
# Normally called by run.sh (one job per GPU); by hand:
#   CUDA_VISIBLE_DEVICES=3 bash run_one.sh <method> <dataset> <k> <seed>
#     method   kraken-ft | unetpp-cc | unet
#     dataset  a name from experiments/shared/arabic_lines/datasets.json (prepared under
#              $DATA_ROOT/arabic-lines/<dataset>/)
#     k        1 | 3 | 5            seed  s0 | s1 | s2   (keys of splits.json "fewshot")
# Writes $KB_ROOT/runs/<RUN_DATE>-experimenter-<method>-<dataset>-k<k>-<seed>[-smoke]/.
# Resume: a finished run folder (metrics.json with "status": "complete") is skipped; an
# unfinished one is continued (trained model and predicted pages are reused from the work
# folder $DATA_ROOT/arabic-lines/_work/e-b3-07/<job>/). OVERWRITE=1 starts the job afresh.
# Knobs: see run.sh header (they are exported from there) and README "Knobs".
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory}"
[ $# -eq 4 ] || { sed -n '2,16p' "$0"; exit 2; }
METHOD="$1"; DS="$2"; K="$3"; SEED="$4"

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHARED="$KB_ROOT/experiments/shared/arabic_lines"
KENV="$DATA_ROOT/_envs/kraken"; KPY="$KENV/bin/python"
UENV="$DATA_ROOT/_envs/e-b7-04-unet"; UPY="$UENV/bin/python"
EB305="$KB_ROOT/experiments/E-B3-05/eb305.py"
WEIGHTS="$DATA_ROOT/_weights/smp-resnet34-imagenet/model.safetensors"
DSD="$DATA_ROOT/arabic-lines/$DS"
SCORE_PY="${SCORE_PY:-$KPY}"

SMOKE="${SMOKE:-0}"
RUN_DATE="${RUN_DATE:-$(date +%Y%m%d)}"
OVERWRITE="${OVERWRITE:-0}"
if [ "$SMOKE" = 1 ]; then
  VAL_LIMIT="${VAL_LIMIT:-2}"; TEST_LIMIT="${TEST_LIMIT:-3}"
  KRAKEN_STEPS="${KRAKEN_STEPS:-40}"; KRAKEN_QUIT=fixed
  UNET_STEPS="${UNET_STEPS:-60}"; UNET_VAL_EVERY="${UNET_VAL_EVERY:-30}"
  UNETPP_EPOCHS1="${UNETPP_EPOCHS1:-2}"; UNETPP_EPOCHS2="${UNETPP_EPOCHS2:-2}"; UNETPP_EPOCH_PATCHES="${UNETPP_EPOCH_PATCHES:-32}"
else
  VAL_LIMIT="${VAL_LIMIT:-5}"; TEST_LIMIT="${TEST_LIMIT:-0}"
  KRAKEN_STEPS="${KRAKEN_STEPS:-1000}"; KRAKEN_QUIT="${KRAKEN_QUIT:-fixed}"
  UNET_STEPS="${UNET_STEPS:-3000}"; UNET_VAL_EVERY="${UNET_VAL_EVERY:-250}"
  UNETPP_EPOCHS1="${UNETPP_EPOCHS1:-100}"; UNETPP_EPOCHS2="${UNETPP_EPOCHS2:-100}"; UNETPP_EPOCH_PATCHES="${UNETPP_EPOCH_PATCHES:-256}"
fi
KRAKEN_EPOCH_PAGES="${KRAKEN_EPOCH_PAGES:-20}"; KRAKEN_MIN_STEPS="${KRAKEN_MIN_STEPS:-300}"
KRAKEN_LAG="${KRAKEN_LAG:-10}"; KRAKEN_WORKERS="${KRAKEN_WORKERS:-4}"; CHUNK="${CHUNK:-50}"
UNETPP_PATIENCE1="${UNETPP_PATIENCE1:-10}"; UNETPP_PATIENCE2="${UNETPP_PATIENCE2:-30}"; CC_WORKERS="${CC_WORKERS:-4}"
MAX_SIDE="${MAX_SIDE:-2048}"; EDGE_PX="${EDGE_PX:-1}"; PP_EXTRA="${PP_EXTRA:-}"; EXAMPLES="${EXAMPLES:-1}"
DEVICE="cuda:0"   # the physical GPU is chosen with CUDA_VISIBLE_DEVICES

case "$METHOD" in kraken-ft|unetpp-cc|unet) ;; *) echo "method must be kraken-ft, unetpp-cc or unet"; exit 2 ;; esac
case "$K" in 1|3|5) ;; *) echo "k must be 1, 3 or 5"; exit 2 ;; esac
case "$SEED" in s0|s1|s2) ;; *) echo "seed must be s0, s1 or s2"; exit 2 ;; esac
[ -f "$DSD/splits.json" ] || { echo "$DSD/splits.json missing: run experiments/E-B3-06/setup.sh (shared data layer)"; exit 1; }
[ -f "$SHARED/score.py" ] || { echo "$SHARED/score.py missing: pull the shared layer / run experiments/E-B3-06/setup.sh"; exit 1; }

dsl=$(echo "$DS" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]\+/-/g; s/^-//; s/-$//')
JOB="$METHOD-$dsl-k$K-$SEED"; SUF=""; [ "$SMOKE" = 1 ] && SUF="-smoke"
W="$DATA_ROOT/arabic-lines/_work/e-b3-07/$JOB$SUF"
EXISTING=$(ls -d "$KB_ROOT"/runs/[0-9]*-experimenter-"$JOB$SUF" 2>/dev/null | sort | tail -1 || true)
done_run() { [ -f "$1/metrics.json" ] && grep -q '"status": "complete"' "$1/metrics.json"; }
if [ -n "$EXISTING" ] && [ "$OVERWRITE" != 1 ] && done_run "$EXISTING"; then
  echo "[$JOB$SUF] finished already: $EXISTING (OVERWRITE=1 to redo)"; exit 0
fi
if [ "$OVERWRITE" = 1 ]; then
  [ -n "$EXISTING" ] && rm -rf "$EXISTING"
  rm -rf "$W"; EXISTING=""
fi
RUN_DIR="${EXISTING:-$KB_ROOT/runs/$RUN_DATE-experimenter-$JOB$SUF}"
RUN_ID="$(basename "$RUN_DIR")"
mkdir -p "$RUN_DIR" "$W"

# Knob fingerprint: a resumed job must use the settings its model was trained with.
KNOBS="method=$METHOD dataset=$DS k=$K seed=$SEED smoke=$SMOKE val_limit=$VAL_LIMIT test_limit=$TEST_LIMIT \
kraken_steps=$KRAKEN_STEPS kraken_quit=$KRAKEN_QUIT kraken_epoch_pages=$KRAKEN_EPOCH_PAGES kraken_min_steps=$KRAKEN_MIN_STEPS \
kraken_lag=$KRAKEN_LAG unet_steps=$UNET_STEPS unet_val_every=$UNET_VAL_EVERY unetpp_epochs=$UNETPP_EPOCHS1/$UNETPP_EPOCHS2 \
unetpp_patience=$UNETPP_PATIENCE1/$UNETPP_PATIENCE2 unetpp_epoch_patches=$UNETPP_EPOCH_PATCHES max_side=$MAX_SIDE edge_px=$EDGE_PX"
if [ -f "$W/knobs.txt" ] && [ "$(cat "$W/knobs.txt")" != "$KNOBS" ]; then
  echo "[$JOB$SUF] $W was made with other settings:"; cat "$W/knobs.txt"; echo "now: $KNOBS"
  echo "use the same settings to resume, or OVERWRITE=1 to start again"; exit 1
fi
echo "$KNOBS" > "$W/knobs.txt"

exec > >(tee -a "$W/log_full.txt") 2>&1
log() { printf '[%s %(%H:%M:%S)T] %s\n' "$JOB$SUF" -1 "$*"; }
# Steps run in the background and are waited for: a trapped signal interrupts `wait` at once
# (a foreground step would delay the trap until it ends), and the EXIT trap can stop $CHILD.
# setpriv --pdeathsig also stops the step if this script is SIGKILLed (no trap runs then).
CHILD=""
PDEATH=(); setpriv --pdeathsig TERM -- true 2>/dev/null && PDEATH=(setpriv --pdeathsig TERM --)
runcmd() {
  printf '%q ' "$@" >> "$RUN_DIR/command.txt"; echo >> "$RUN_DIR/command.txt"
  local rc=0; "${PDEATH[@]}" "$@" & CHILD=$!; wait "$CHILD" || rc=$?; CHILD=""; return "$rc"
}
trap 'exit 129' HUP; trap 'exit 130' INT; trap 'exit 143' TERM  # so the EXIT trap runs and sees CHILD
MON_PID=""
finish_log() {
  set +e  # a failing step here (e.g. a full disk) must not skip the rest of the cleanup
  [ -n "$MON_PID" ] && kill "$MON_PID" 2>/dev/null
  # Stopped by a signal while a step was running: stop that step too, or it keeps its GPU.
  [ -n "${CHILD:-}" ] && kill -TERM "$CHILD" 2>/dev/null
  "$KPY" "$HERE/eb307.py" truncate-log --src "$W/log_full.txt" --dst "$RUN_DIR/log.txt" --max-bytes 204800 || true
}
trap finish_log EXIT
[ -f "$RUN_DIR/command.txt" ] || echo "# commands run by experiments/E-B3-07/run_one.sh $*, in order (appended on resume)" > "$RUN_DIR/command.txt"
echo "# --- $(date -Is) start/resume" >> "$RUN_DIR/command.txt"
log "run $RUN_ID  CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}  work $W"

# ---------------------------------------------------------------- page lists
H307() { "$KPY" "$HERE/eb307.py" "$@"; }
H307 ids --data-root "$DATA_ROOT" --dataset "$DS" --which fewshot --k "$K" --seed "$SEED" --out "$W/train.txt" >/dev/null
H307 ids --data-root "$DATA_ROOT" --dataset "$DS" --which val --limit "$VAL_LIMIT" --out "$W/val.txt" >/dev/null
H307 ids --data-root "$DATA_ROOT" --dataset "$DS" --which test --limit "$TEST_LIMIT" --out "$W/test.txt" >/dev/null
H307 split-file --src "$DSD/splits.json" --out "$W/splits_run.json" --test-limit "$TEST_LIMIT"
NTR=$(wc -l < "$W/train.txt"); NVA=$(wc -l < "$W/val.txt"); NTE=$(wc -l < "$W/test.txt")
[ "$NVA" -gt 0 ] || { log "FAILED: no validation pages in $DSD/splits.json (\"val\")"; exit 1; }
cp "$W/train.txt" "$RUN_DIR/train_pages.txt"
log "train pages ($NTR): $(tr '\n' ' ' < "$W/train.txt"); val $NVA; test $NTE"

# ---------------------------------------------------------------- env.txt
ENVPY="$KPY"; [ "$METHOD" != kraken-ft ] && ENVPY="$UPY"
(
  set +e   # a failing probe must not stop the run
  echo "## date"; date -Is; echo "## host"; hostname
  echo "## python ($ENVPY)"; "$ENVPY" --version
  echo "## torch"; "$ENVPY" -c 'import torch; print(torch.__version__, "cuda", torch.version.cuda, "available", torch.cuda.is_available())'
  if [ "$METHOD" = kraken-ft ]; then echo "## kraken"; "$KENV/bin/kraken" --version 2>&1 || true
  else echo "## segmentation_models_pytorch"; "$UPY" -c 'import segmentation_models_pytorch as s; print(s.__version__)'
       echo "## encoder weights sha256"; sha256sum "$WEIGHTS"; fi
  echo "## scorer"; echo "$SCORE_PY $SHARED/score.py"; sha256sum "$SHARED/score.py" "$SHARED/prepare.py" 2>/dev/null || true
  echo "## splits.json sha256"; sha256sum "$DSD/splits.json"
  echo "## CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}"
  echo "## nvidia-smi"; (nvidia-smi 2>&1 | head -15) || echo "nvidia-smi not available"
  echo "## code commit (KB_ROOT)"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
  git -C "$KB_ROOT" status --porcelain -- experiments/E-B3-07 experiments/shared 2>/dev/null | sed 's/^/dirty: /' || true
  echo "## pip freeze ($ENVPY)"; "$ENVPY" -m pip freeze
) > "$RUN_DIR/env.txt" 2>&1 || true

GPU_SEL=(); [[ "${CUDA_VISIBLE_DEVICES:-}" =~ ^[0-9]+$ ]] && GPU_SEL=(-i "$CUDA_VISIBLE_DEVICES")
if command -v nvidia-smi >/dev/null 2>&1; then
  # One query every 2 s while this script is alive, so the sampler also ends if the script is
  # SIGKILLed (an `nvidia-smi -l` left behind keeps the csv open and its folder can't be removed).
  ( while kill -0 $$ 2>/dev/null; do
      nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits "${GPU_SEL[@]}" \
        >> "$W/gpu_mem.csv" 2>/dev/null || true
      sleep 2
    done ) > /dev/null 2>&1 &
  MON_PID=$!
fi

T0=$(date +%s); TRAIN_S=null; PRED_S=null; JSONS=()
PRED_XML="$W/pred_xml"; mkdir -p "$PRED_XML"

# ---------------------------------------------------------------- kraken: ketos segtrain from blla
if [ "$METHOD" = kraken-ft ]; then
  # shellcheck disable=SC1091
  source "$KENV/bin/activate"
  BLLA="$("$KPY" -c 'from importlib import resources; print(resources.files("kraken").joinpath("blla.mlmodel"))')"
  REP=$(( (KRAKEN_EPOCH_PAGES + K - 1) / K )); SPE=$(( K * REP ))
  EPOCHS=$(( (KRAKEN_STEPS + SPE - 1) / SPE )); MINEP=$(( (KRAKEN_MIN_STEPS + SPE - 1) / SPE ))
  [ "$MINEP" -gt "$EPOCHS" ] && MINEP=$EPOCHS
  CK="$W/ckpt"
  if [ ! -f "$W/train_done.json" ]; then
    rm -rf "$CK" "$W/pred_json" "$PRED_XML"; mkdir -p "$CK" "$PRED_XML"
    log "== kraken: $K page(s) x $REP copies per epoch, up to $EPOCHS epochs (quit=$KRAKEN_QUIT, min $MINEP, lag $KRAKEN_LAG)"
    runcmd "$KPY" "$HERE/pagexml.py" fix-image --ids "$W/train.txt" --gt-dir "$DSD/gt" --images-dir "$DSD/images" \
      --out-dir "$W/kraken_xml/train" --manifest "$W/train.lst" --repeat "$REP"
    runcmd "$KPY" "$HERE/pagexml.py" fix-image --ids "$W/val.txt" --gt-dir "$DSD/gt" --images-dir "$DSD/images" \
      --out-dir "$W/kraken_xml/val" --manifest "$W/val.lst" --repeat 1
    # class mapping and documented hyperparameters: E-B3-05's expfile (reused by path)
    runcmd "$KPY" "$EB305" expfile --model "$BLLA" --out "$W/exp_base.json" --epochs "$EPOCHS" \
      --checkpoint-path "$CK" > "$W/model_class_mapping.json"
    runcmd "$KPY" "$HERE/eb307.py" kraken-exp --src "$W/exp_base.json" --out "$W/ketos_experiment.yml" \
      --quit "$KRAKEN_QUIT" --epochs "$EPOCHS" --min-epochs "$MINEP" --lag "$KRAKEN_LAG" --freq 1
    t0=$(date +%s)
    runcmd ketos -v --config "$W/ketos_experiment.yml" -d "$DEVICE" --workers "$KRAKEN_WORKERS" -s "${SEED#s}" \
      segtrain -i "$BLLA" -f xml -o "$CK" -t "$W/train.lst" -e "$W/val.lst" \
      || { log "FAILED: ketos segtrain"; exit 1; }
    BEST=$("$KPY" - "$CK" <<'EOF'
import re, sys
from pathlib import Path
c = [(float(m.group(1)), p) for p in Path(sys.argv[1]).glob("best_*.safetensors")
     if (m := re.match(r"best_([0-9.]+)\.safetensors$", p.name))]
print(max(c)[1] if c else "")
EOF
)
    [ -n "$BEST" ] || { log "FAILED: no best_*.safetensors in $CK"; exit 1; }
    printf '{"best": "%s", "train_seconds": %s, "epochs_max": %s, "min_epochs": %s, "copies_per_page": %s}\n' \
      "$BEST" "$(( $(date +%s) - t0 ))" "$EPOCHS" "$MINEP" "$REP" > "$W/train_done.json"
  fi
  BEST=$("$KPY" -c "import json;print(json.load(open('$W/train_done.json'))['best'])")
  TRAIN_S=$("$KPY" -c "import json;print(json.load(open('$W/train_done.json'))['train_seconds'])")
  "$KPY" "$EB305" ckpts --dir "$CK" > "$W/checkpoints.json" || true
  sha256sum "$BEST" > "$RUN_DIR/model_sha256.txt"
  cp "$W/ketos_experiment.yml" "$W/model_class_mapping.json" "$RUN_DIR/" 2>/dev/null || true
  # inference: kraken 7.2 `segment -bl` with the fine-tuned weights (as E-B3-05), native JSON
  PJ="$W/pred_json"; mkdir -p "$PJ"
  mapfile -t PENDING < <(while read -r p; do [ -s "$PJ/$p.json" ] || echo "$p"; done < "$W/test.txt")
  log "== kraken segment: ${#PENDING[@]} of $NTE test pages to do"
  t0=$(date +%s); i=0
  while [ "$i" -lt "${#PENDING[@]}" ]; do
    CH="$W/chunk"; rm -rf "$CH"; mkdir -p "$CH"
    for p in "${PENDING[@]:$i:$CHUNK}"; do
      src=$(find "$DSD/images" -maxdepth 1 -name "$p.*" | head -1)
      [ -n "$src" ] && ln -s "$(readlink -f "$src")" "$CH/$(basename "$src")"
    done
    runcmd kraken -I "$CH/*" -o .json -n --device "$DEVICE" segment -bl -i "$BEST" \
      || log "kraken batch exited non-zero; retrying the chunk page by page"
    for img in "$CH"/*; do
      case "$img" in *.json) continue ;; esac
      out="${img%.*}.json"
      if [ ! -s "$out" ]; then
        runcmd kraken -i "$img" "$out" -n --device "$DEVICE" segment -bl -i "$BEST" \
          || { log "page failed: $(basename "$img")"; basename "$img" >> "$RUN_DIR/failed_pages.txt"; }
      fi
      [ -s "$out" ] && mv "$out" "$PJ/"
    done
    i=$((i + CHUNK))
  done
  rm -rf "$W/chunk"; PRED_S=$(( $(date +%s) - t0 ))
  runcmd "$KPY" "$HERE/pagexml.py" kraken2page --ids "$W/test.txt" --json-dir "$PJ" --images-dir "$DSD/images" \
    --out-dir "$PRED_XML" || log "some test pages have no kraken output (scored as empty by score.py, UNVERIFIED)"
  JSONS+=("kraken_train=$W/train_done.json" "checkpoints=$W/checkpoints.json")
fi

# ---------------------------------------------------------------- pixel methods
if [ "$METHOD" != kraken-ft ]; then
  ARCH=unet; [ "$METHOD" = unetpp-cc ] && ARCH=unetpp
  runcmd "$UPY" "$HERE/postprocess.py" calibrate --gt-dir "$DSD/gt" --ids "$W/train.txt" --out "$W/calib.json"
  cp "$W/calib.json" "$RUN_DIR/calib.json"
  runcmd "$UPY" "$HERE/pixel_train.py" --arch "$ARCH" --images-dir "$DSD/images" --gt-dir "$DSD/gt" \
    --train-ids "$W/train.txt" --val-ids "$W/val.txt" --test-ids "$W/test.txt" \
    --work-dir "$W/model" --prob-dir "$W/prob" --encoder-weights "$WEIGHTS" \
    --max-side "$MAX_SIDE" --edge-px "$EDGE_PX" --seed "${SEED#s}" \
    --unet-steps "$UNET_STEPS" --unet-val-every "$UNET_VAL_EVERY" \
    --epochs1 "$UNETPP_EPOCHS1" --epochs2 "$UNETPP_EPOCHS2" --patience1 "$UNETPP_PATIENCE1" \
    --patience2 "$UNETPP_PATIENCE2" --epoch-patches "$UNETPP_EPOCH_PATCHES" --cc-workers "$CC_WORKERS" \
    || { log "FAILED: pixel_train.py"; exit 1; }
  TRAIN_S=$("$UPY" -c "import json;print(round(json.load(open('$W/model/train_summary.json'))['train_seconds']))")
  # identical post-processing for both pixel methods (postprocess.py defaults + calibrated frac)
  # shellcheck disable=SC2086
  runcmd "$UPY" "$HERE/postprocess.py" lines --prob-dir "$W/prob" --ids "$W/test.txt" --out-dir "$PRED_XML" \
    --calib "$W/calib.json" $PP_EXTRA || log "post-processing reported missing pages"
  PRED_S=$("$UPY" -c "import json;print(round(json.load(open('$W/model/predict_summary.json'))['predict_seconds_now']))")
  cp "$PRED_XML/_postprocess_summary.json" "$RUN_DIR/postprocess_summary.json" 2>/dev/null || true
  JSONS+=("train=$W/model/train_summary.json" "predict=$W/model/predict_summary.json"
          "postprocess=$PRED_XML/_postprocess_summary.json" "calibration=$W/calib.json")
fi

# ---------------------------------------------------------------- score (shared scorer)
log "== score.py"
mkdir -p "$W/pred_for_score"
find "$W/pred_for_score" -maxdepth 1 -name '*.xml' -delete
while read -r p; do [ -f "$PRED_XML/$p.xml" ] && ln -sf "$PRED_XML/$p.xml" "$W/pred_for_score/$p.xml"; done < "$W/test.txt"
# UNVERIFIED: score.py interface as specified to this pack (README "Shared interface").
runcmd "$SCORE_PY" "$SHARED/score.py" --gt-dir "$DSD/gt" --pred-dir "$W/pred_for_score" \
  --split-file "$W/splits_run.json" --out "$W/score.json" || { log "FAILED: score.py"; exit 1; }
mkdir -p "$RUN_DIR/eval"; cp "$W/score.json" "$RUN_DIR/eval/score.json"

# ---------------------------------------------------------------- examples (licence permitting)
LIC=$(H307 datasets --file "$SHARED/datasets.json" --data-root "$DATA_ROOT" | awk -F'\t' -v d="$DS" '$1==d{print $3"\t"$4}')
EX_OK=$(printf '%s' "$LIC" | cut -f2); LIC=$(printf '%s' "$LIC" | cut -f1)
if [ "$EXAMPLES" = 1 ] && [ "$EX_OK" = 1 ]; then
  for p in $(head -3 "$W/test.txt"); do
    "$KPY" "$HERE/pagexml.py" overlay --page-id "$p" --images-dir "$DSD/images" --gt-dir "$DSD/gt" \
      --pred-dir "$PRED_XML" --out "$RUN_DIR/examples/$p.jpg" || log "overlay failed for $p"
  done
else
  log "no example images (licence '${LIC:-unknown}' is non-commercial, unclear or EXAMPLES=0)"
fi

# ---------------------------------------------------------------- config.yaml, notes.md, metrics.json
[ -n "$MON_PID" ] && kill "$MON_PID" 2>/dev/null || true; MON_PID=""
PEAK=null; [ -s "$W/gpu_mem.csv" ] && PEAK=$(awk -F', *' '{if ($2+0>m) m=$2+0} END{print m+0}' "$W/gpu_mem.csv")
cp "$W/gpu_mem.csv" "$RUN_DIR/gpu_mem.csv" 2>/dev/null || true
case "$METHOD" in
  kraken-ft) MDESC="kraken 7.2 ketos segtrain fine-tuned from the default blla.mlmodel (E-B3-05 recipe, few-shot schedule)" ;;
  unetpp-cc) MDESC="UNet++ ResNet-34 with connectivity-aware loss (Sterzinger et al. 2025), reimplemented from the paper" ;;
  unet) MDESC="U-Net ResNet-34 (E-B7-04 recipe), one line-mask channel" ;;
esac
cat > "$RUN_DIR/config.yaml" <<EOF
experiment: E-B3-07
tier: T2
machine: DGX
method: $METHOD
method_description: "$MDESC"
dataset: $DS
dataset_licence: "${LIC:-unknown}"
k: $K
seed: $SEED
smoke: $SMOKE
fewshot_pages: "$(tr '\n' ' ' < "$W/train.txt" | sed 's/ $//')"
val_pages: $NVA
val_limit: $VAL_LIMIT
test_pages: $NTE
test_limit: $TEST_LIMIT
data_dir: "$DSD"
splits_sha256: "$(sha256sum "$DSD/splits.json" | cut -d' ' -f1)"
scorer: "$SHARED/score.py"
kraken: {steps: $KRAKEN_STEPS, quit: $KRAKEN_QUIT, epoch_pages: $KRAKEN_EPOCH_PAGES, min_steps: $KRAKEN_MIN_STEPS, lag: $KRAKEN_LAG, workers: $KRAKEN_WORKERS, experiment_file: ketos_experiment.yml}
unet: {steps: $UNET_STEPS, val_every: $UNET_VAL_EVERY, crop: 768, batch: 8, lr: 3.0e-4, weight_decay: 1.0e-4, loss: "BCE + Dice"}
unetpp: {epochs1: $UNETPP_EPOCHS1, patience1: $UNETPP_PATIENCE1, epochs2: $UNETPP_EPOCHS2, patience2: $UNETPP_PATIENCE2, epoch_patches: $UNETPP_EPOCH_PATCHES, patch: 448, batch: 8, lr: 3.0e-4, weight_decay: 0.01, cc_weight: 10, cc_alpha: 1, cc_beta: 0, val_stride: 224, test_stride: 112}
pixel_common: {max_side: $MAX_SIDE, edge_px: $EDGE_PX, encoder: resnet34, encoder_weights: "$WEIGHTS", selection: "pooled foreground IoU on val pages"}
postprocess: {defaults: "postprocess.py DEFAULTS", calibration: calib.json, extra_args: "$PP_EXTRA"}
EOF

{
  echo "# E-B3-07 — $METHOD, $DS, k=$K, draw $SEED$( [ "$SMOKE" = 1 ] && echo " (SMOKE TEST: numbers are meaningless)")"
  echo
  echo "## What was run"
  echo "- $MDESC."
  echo "- Few-shot pages ($K): $(tr '\n' ' ' < "$W/train.txt") (splits.json fewshot[$K][$SEED], drawn by the shared data layer)."
  echo "- Model selection on $NVA validation pages (first $VAL_LIMIT of splits.json \"val\"). Test: $NTE pages$( [ "$TEST_LIMIT" != 0 ] && echo " (cut to TEST_LIMIT=$TEST_LIMIT: not comparable with zero-shot)")."
  echo "- Predictions: PAGE XML per test page (pagexml.py writer); scored by experiments/shared/arabic_lines/score.py, output in eval/score.json and metrics.json \"score\"."
  [ "$METHOD" != kraken-ft ] && echo "- Post-processing: postprocess.py (same options for both pixel methods); baseline position frac from calib.json (k training pages)."
  echo
  echo "## Differences from the source recipes"
  case "$METHOD" in
    kraken-ft) echo "- E-B3-05 used quit=fixed, 50 epochs on 288-1100 pages. Here each page is listed $( [ -f "$W/train_done.json" ] && "$KPY" -c "import json;print(json.load(open('$W/train_done.json'))['copies_per_page'])") times per epoch (copies of its PAGE file), about $KRAKEN_STEPS optimiser steps in total, quit=$KRAKEN_QUIT; the checkpoint with the best val_metric on the validation pages is used (README Method 1)." ;;
    unetpp-cc) echo "- Reimplemented from the paper (the authors' repository has no licence); deviations listed in README Method 2 (8-connected components, validation stride 224, affine on a local window, working scale, selection by pooled IoU)." ;;
    unet) echo "- E-B7-04 recipe with one output channel (line mask) instead of three region classes, working scale max side $MAX_SIDE instead of 0.5, selection by pooled line IoU." ;;
  esac
  echo
  echo "## Checks"
  echo "- metrics.json timing, peak GPU memory (nvidia-smi every 2 s): $PEAK MiB."
  echo "- failed_pages.txt lists kraken pages without output (if any)."
  echo
  echo "## Comparison with reported numbers (fill in later, from read_paper leads)"
} > "$RUN_DIR/notes.md"

TIMING="{\"train_seconds\": $TRAIN_S, \"predict_seconds_this_session\": $PRED_S, \"wall_seconds_this_session\": $(( $(date +%s) - T0 )), \"test_pages\": $NTE, \"val_pages\": $NVA, \"train_pages\": $NTR}"
runcmd "$KPY" "$HERE/eb307.py" metrics --out "$RUN_DIR/metrics.json" --method "$METHOD" --dataset "$DS" \
  --k "$K" --seed "$SEED" --smoke "$SMOKE" --score "$W/score.json" --json "${JSONS[@]}" \
  --extra "timing=$TIMING" "peak_gpu_memory_used_mib=$PEAK" "run_id=\"$RUN_ID\""
log "done: $RUN_DIR"
