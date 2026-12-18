#!/usr/bin/env bash
# E-B7-04, one run: train (or not) one method on one training subset of one manuscript,
# predict the evaluation splits, score them. Normally called by run.sh; can be run alone:
#   CUDA_VISIBLE_DEVICES=1 bash run_one.sh <method> <manuscript> <pages> <seed>
#     method      kraken   ketos segtrain from kraken's default model, regions + baselines
#                 unet     U-Net (segmentation_models_pytorch), regions only
#                 kraken0  kraken default model, no training (baselines only; pages must be 0)
#     manuscript  CB55 | CSG18 | CSG863
#     pages       3 | 10 | all   (0 for kraken0)
#     seed        0 | 1 | 2      (subset seed; seeds 1 and 2 exist for 3 pages only)
# Knobs: SMOKE=1, OVERWRITE=1, RUN_DATE=YYYYMMDD, EVAL_SPLITS="test public_test",
#        KRAKEN_STEPS=1000, UNET_STEPS=3000, UNET_INIT=auto|random, CPU_JOBS=8
# Writes $KB_ROOT/runs/<RUN_DATE>-experimenter-e-b7-04-<method>-<ms>-n<pages>-s<seed>[-smoke]/.
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory}"
[ $# -eq 4 ] || { sed -n '2,15p' "$0"; exit 2; }
METHOD="$1"; MS="$2"; NPAGES="$3"; SEED="$4"

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KENV="$DATA_ROOT/_envs/kraken"; UENV="$DATA_ROOT/_envs/e-b7-04-unet"
KPY="$KENV/bin/python"; UPY="$UENV/bin/python"
DS="$DATA_ROOT/diva-hisdb"; WORK="$DS/work"; INDEX="$DS/index.json"
TOOLS="$KENV/tools"
CBAD_JAR="$TOOLS/TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
CBAD_PARSE="$KB_ROOT/experiments/E-B3-02/cbad_eval.py"     # E-B3-02's parser of the jar output
WEIGHTS_FILE="$DATA_ROOT/_weights/smp-resnet34-imagenet/model.safetensors"

SMOKE="${SMOKE:-0}"
RUN_DATE="${RUN_DATE:-$(date +%Y%m%d)}"
KRAKEN_STEPS="${KRAKEN_STEPS:-1000}"
UNET_STEPS="${UNET_STEPS:-3000}"
UNET_INIT="${UNET_INIT:-auto}"
CPU_JOBS="${CPU_JOBS:-8}"
if [ "$SMOKE" = 1 ]; then
  EVAL_SPLITS="${EVAL_SPLITS:-test}"; LIMIT=2; VAL_LIMIT=2
else
  EVAL_SPLITS="${EVAL_SPLITS:-test public_test}"; LIMIT=0; VAL_LIMIT=0
fi

[ -f "$DS/.setup_ok" ] || { echo "run setup.sh first"; exit 1; }
case "$MS" in CB55|CSG18|CSG863) ;; *) echo "manuscript must be CB55, CSG18 or CSG863"; exit 2 ;; esac
case "$METHOD" in
  kraken|unet) [ "$NPAGES" != 0 ] || { echo "$METHOD needs pages 3, 10 or all"; exit 2; } ;;
  kraken0) [ "$NPAGES" = 0 ] || { echo "kraken0 takes pages 0"; exit 2; } ;;
  *) echo "method must be kraken, unet or kraken0"; exit 2 ;;
esac
SUBSET="$DS/subsets/${MS}_n${NPAGES}_s${SEED}.txt"
if [ "$METHOD" != kraken0 ]; then [ -f "$SUBSET" ] || { echo "no subset file $SUBSET"; exit 2; }; fi

ms_lc=$(echo "$MS" | tr '[:upper:]' '[:lower:]')
RUN_ID="${RUN_DATE}-experimenter-e-b7-04-${METHOD}-${ms_lc}-n${NPAGES}-s${SEED}"
[ "$SMOKE" = 1 ] && RUN_ID="${RUN_ID}-smoke"
RUN_DIR="$KB_ROOT/runs/$RUN_ID"
W="$WORK/runs/$RUN_ID"                 # predictions and checkpoints stay outside the repository
if [ -e "$RUN_DIR" ] && [ "${OVERWRITE:-0}" != 1 ]; then echo "$RUN_DIR exists; OVERWRITE=1 to replace"; exit 1; fi
rm -rf "$RUN_DIR" "$W"; mkdir -p "$RUN_DIR/eval" "$RUN_DIR/examples" "$W"

exec > >(tee -a "$RUN_DIR/log.txt") 2>&1
log() { printf '[%s %(%H:%M:%S)T] %s\n' "$RUN_ID" -1 "$*"; }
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
echo "# commands run by experiments/E-B7-04/run_one.sh $*, in order" > "$RUN_DIR/command.txt"
JAVA_BIN="$(cat "$KENV/java_path.txt")"
LAE_JAR="$(cat "$TOOLS/diva_lae_jar_path.txt")"
DEVICE="cuda:0"   # the physical GPU is chosen with CUDA_VISIBLE_DEVICES
log "method=$METHOD ms=$MS pages=$NPAGES seed=$SEED smoke=$SMOKE CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}"

# ---------------------------------------------------------------- env.txt
ENVPY="$KPY"; [ "$METHOD" = unet ] && ENVPY="$UPY"
{
  echo "## date"; date -Is
  echo "## host"; hostname
  echo "## python ($ENVPY)"; "$ENVPY" --version
  echo "## torch"; "$ENVPY" -c 'import torch; print(torch.__version__, "cuda", torch.version.cuda, "available", torch.cuda.is_available())'
  if [ "$METHOD" != unet ]; then echo "## kraken"; "$KENV/bin/kraken" --version 2>&1 || true; fi
  echo "## CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}"
  echo "## nvidia-smi"; (nvidia-smi 2>&1 | head -15) || echo "nvidia-smi not available"
  echo "## java"; "$JAVA_BIN" -version 2>&1
  echo "## evaluator jars sha256"; sha256sum "$LAE_JAR" "$CBAD_JAR"
  echo "## dataset index sha256"; sha256sum "$INDEX"
  echo "## code commit (KB_ROOT)"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
  git -C "$KB_ROOT" status --porcelain -- experiments/E-B7-04 2>/dev/null | sed 's/^/dirty: /' || true
  echo "## pip freeze"; "$ENVPY" -m pip freeze
} > "$RUN_DIR/env.txt" 2>&1

# ---------------------------------------------------------------- GPU memory monitor
GPU_LOG="$RUN_DIR/gpu_mem.csv"; MON_PID=""
if command -v nvidia-smi >/dev/null 2>&1; then
  sel=(); [[ "${CUDA_VISIBLE_DEVICES:-}" =~ ^[0-9]+$ ]] && sel=(-i "$CUDA_VISIBLE_DEVICES")
  # One query every 5 s while this script is alive, so the sampler also ends if the script is
  # SIGKILLed (an `nvidia-smi -l` left behind keeps gpu_mem.csv open and the run folder can't be removed).
  : > "$GPU_LOG"
  ( while kill -0 $$ 2>/dev/null; do
      nvidia-smi "${sel[@]}" --query-gpu=index,memory.used --format=csv,noheader,nounits >> "$GPU_LOG" 2>/dev/null || true
      sleep 5
    done ) > /dev/null 2>&1 &
  MON_PID=$!
fi
cleanup() {  # also the EXIT trap: stop the sampler and, after a signal, the step still running
  [ -n "$MON_PID" ] && kill "$MON_PID" 2>/dev/null
  [ -n "${CHILD:-}" ] && kill -TERM "$CHILD" 2>/dev/null
  return 0
}
trap cleanup EXIT

[ -f "$SUBSET" ] && cp "$SUBSET" "$RUN_DIR/train_pages.txt"
n_train=0; [ -f "$SUBSET" ] && n_train=$(grep -c . "$SUBSET")
TRAIN_S=0

# ---------------------------------------------------------------- kraken training
EPOCHS=0; FREQ=0; BEST=""
BLLA="$("$KPY" -c 'from importlib import resources; print(resources.files("kraken").joinpath("blla.mlmodel"))')"
if [ "$METHOD" = kraken ]; then
  XD="$WORK/kraken_xml/$MS"
  sed "s|^|$XD/train/|; s|\$|.xml|" "$SUBSET" > "$W/train.lst"
  mapfile -t VALX < <(find "$XD/val" -name '*.xml' | sort)
  [ "${#VALX[@]}" -gt 0 ] || { log "FAILED: no validation XML in $XD/val"; exit 1; }
  [ "$VAL_LIMIT" -gt 0 ] && VALX=("${VALX[@]:0:$VAL_LIMIT}")
  printf '%s\n' "${VALX[@]}" > "$W/val.lst"
  while read -r f; do [ -f "$f" ] || { log "FAILED: missing training XML $f"; exit 1; }; done < "$W/train.lst"
  if [ "$SMOKE" = 1 ]; then EPOCHS=2; else EPOCHS=$(( (KRAKEN_STEPS + n_train - 1) / n_train )); [ "$EPOCHS" -lt 50 ] && EPOCHS=50; fi
  FREQ=$(( EPOCHS / 25 )); [ "$FREQ" -lt 1 ] && FREQ=1
  # Experiment file keys and values from kraken.re/7.2 user_guide/training_segmentation
  # ("Experiment Files" example). Deviations: epochs/cos_t_max scaled so every subset gets
  # about KRAKEN_STEPS optimizer steps (50 epochs = the documented value is the floor),
  # freq so that about 25 validations run, resize "new" (fine-tuning, "Fine-tuning" section).
  cat > "$RUN_DIR/ketos_segtrain.yml" <<EOF
precision: 32-true
num_workers: 4
segtrain:
  format_type: page
  checkpoint_path: $W/ckpt
  weights_format: safetensors
  topline: false
  augment: true
  resize: new
  line_class_mapping:
    - ['*', 3]
    - ['default', 3]
  region_class_mapping:
    - ['maintext', 4]
    - ['comment', 5]
    - ['decoration', 6]
  quit: fixed
  epochs: $EPOCHS
  freq: $FREQ
  lrate: 0.0002
  weight_decay: 0.00001
  schedule: cosine
  cos_t_max: $EPOCHS
  cos_min_lr: 0.00002
  warmup: 200
EOF
  log "ketos segtrain: $n_train pages, $EPOCHS epochs, validation every $FREQ epoch(s)"
  t0=$(date +%s)
  runcmd "$KENV/bin/ketos" --device "$DEVICE" --seed "$SEED" --config "$RUN_DIR/ketos_segtrain.yml" \
      segtrain --load "$BLLA" -t "$W/train.lst" -e "$W/val.lst" \
    || { log "FAILED: ketos segtrain"; exit 1; }
  TRAIN_S=$(( $(date +%s) - t0 ))
  BEST=$(ls -t "$W/ckpt"/best_*.safetensors 2>/dev/null | head -1 || true)
  [ -n "$BEST" ] || { log "FAILED: no best_*.safetensors in $W/ckpt"; exit 1; }
  log "best model: $BEST (training took $TRAIN_S s)"
  if [ "${KEEP_CKPT:-0}" != 1 ]; then rm -f "$W/ckpt"/checkpoint_*.ckpt; fi
fi

# ---------------------------------------------------------------- kraken inference
if [ "$METHOD" = kraken ] || [ "$METHOD" = kraken0 ]; then
  for sp in $EVAL_SPLITS; do
    PJ="$W/pred_json/$sp"
    runcmd "$KPY" "$HERE/diva_data.py" imgdir --index "$INDEX" --ms "$MS" --split "$sp" --limit "$LIMIT" --out "$PJ"
    model_opt=(); [ -n "$BEST" ] && model_opt=(-i "$BEST")
    # kraken.re/7.2 user_guide/inference: -I glob, -o suffix, -n native JSON, --device, segment -bl [-i model]
    runcmd "$KENV/bin/kraken" -I "$PJ/*.jpg" -o .json -n --device "$DEVICE" segment -bl "${model_opt[@]}" \
      || log "kraken batch exited non-zero on $sp; pages without output are scored as empty"
    runcmd "$KPY" "$HERE/diva_data.py" rasterize --index "$INDEX" --ms "$MS" --split "$sp" --limit "$LIMIT" \
        --pred "$PJ" --out "$W/pred_png/$sp"
  done
fi

# ---------------------------------------------------------------- U-Net
UNET_WEIGHTS=""
if [ "$METHOD" = unet ]; then
  if [ "$UNET_INIT" = auto ] && [ -f "$WEIGHTS_FILE" ]; then UNET_WEIGHTS="$WEIGHTS_FILE"; fi
  steps="$UNET_STEPS"; ve=250; [ "$SMOKE" = 1 ] && { steps=60; ve=30; }
  t0=$(date +%s)
  # shellcheck disable=SC2086
  runcmd "$UPY" "$HERE/unet_train.py" --index "$INDEX" --ms "$MS" --train-keys "$SUBSET" \
      --out-dir "$W/unet" --pred-root "$W/pred_png" --predict-splits $EVAL_SPLITS \
      --encoder-weights "$UNET_WEIGHTS" --steps "$steps" --val-every "$ve" --seed "$SEED" \
      --val-limit "$VAL_LIMIT" --test-limit "$LIMIT" \
    || { log "FAILED: unet_train.py"; exit 1; }
  TRAIN_S=$(( $(date +%s) - t0 ))
  cp "$W/unet/train_log.csv" "$W/unet/unet_summary.json" "$RUN_DIR/"
fi

# ---------------------------------------------------------------- region scoring (official jar)
if [ "$METHOD" != kraken0 ]; then
  for sp in $EVAL_SPLITS; do
    runcmd "$KPY" "$HERE/diva_data.py" score --index "$INDEX" --ms "$MS" --split "$sp" --limit "$LIMIT" \
        --pred "$W/pred_png/$sp" --eval-dir "$RUN_DIR/eval/regions_$sp" --out "$RUN_DIR/eval/regions_$sp.json" \
        --jar "$LAE_JAR" --java "$JAVA_BIN" --jobs "$CPU_JOBS" \
      || log "region scoring failed on $sp"
  done
  # one example page: the tool's own visualisation overlapped with the page (README of the tool)
  first=$(ls "$W/pred_png/test"/*.png 2>/dev/null | head -1 || true)
  if [ -n "$first" ]; then
    k=$(basename "${first%.png}")
    gt=$("$KPY" -c "import json,sys; print([p['pixel_gt'] for p in json.load(open('$INDEX'))['pages'] if p['manuscript']=='$MS' and p['split']=='test' and p['key']=='$k'][0])")
    im=$("$KPY" -c "import json,sys; print([p['image'] for p in json.load(open('$INDEX'))['pages'] if p['manuscript']=='$MS' and p['split']=='test' and p['key']=='$k'][0])")
    mkdir -p "$W/vis"
    runcmd "$JAVA_BIN" -Xmx6g -Djava.awt.headless=true -Duser.language=en -Duser.country=US -jar "$LAE_JAR" -gt "$gt" -p "$first" -o "$im" -out "$W/vis" \
      > "$W/vis/tool.txt" 2>&1 || log "example visualisation failed"
    [ -f "$W/vis/$k.overlap.png" ] && "$KPY" "$HERE/diva_data.py" example --src "$W/vis/$k.overlap.png" --out "$RUN_DIR/examples/${k}_overlap.jpg"
    [ -f "$W/vis/$k.visualization.png" ] && "$KPY" "$HERE/diva_data.py" example --src "$W/vis/$k.visualization.png" --out "$RUN_DIR/examples/${k}_visualization.jpg"
  fi
fi

# ---------------------------------------------------------------- baseline scoring (cBAD jar, E-B3-02)
cbad() {  # name truth reco
  echo "# cwd: $RUN_DIR/eval" >> "$RUN_DIR/command.txt"
  ( cd "$RUN_DIR/eval" && runcmd "$JAVA_BIN" -Xmx8g -Djava.awt.headless=true -jar "$CBAD_JAR" "$2" "$3" -no_s ) \
      > "$RUN_DIR/eval/$1.txt" 2>&1 || log "cBAD evaluator returned non-zero for $1"
  "$KPY" "$CBAD_PARSE" parse --eval-out "$RUN_DIR/eval/$1.txt" --out "$RUN_DIR/eval/$1.json" || log "could not parse $1"
}
if [ "$METHOD" = kraken ] || [ "$METHOD" = kraken0 ]; then
  for sp in $EVAL_SPLITS; do
    LW="$W/lines/$sp"
    if runcmd "$KPY" "$HERE/diva_data.py" lines --index "$INDEX" --ms "$MS" --split "$sp" --limit "$LIMIT" \
         --pred "$W/pred_json/$sp" --work "$LW"; then
      cp "$LW/lines_summary.json" "$RUN_DIR/eval/lines_${sp}_summary.json"
      head -n 20 "$LW/truth.lst" > "$LW/sanity.lst"
      cbad "lines_${sp}_sanity" "$LW/sanity.lst" "$LW/sanity.lst"
      cbad "lines_${sp}_all" "$LW/truth.lst" "$LW/reco.lst"
      cbad "lines_${sp}_region" "$LW/truth.lst" "$LW/reco_region.lst"
    else
      log "no line GT for $MS $sp; baseline scoring skipped"
    fi
  done
  [ -f "$W/pred_png/test/region_types_seen.json" ] && cp "$W/pred_png/test/region_types_seen.json" "$RUN_DIR/eval/"
fi

# ---------------------------------------------------------------- config.yaml
cleanup; MON_PID=""
peak_mib=null
if [ -s "$GPU_LOG" ]; then peak_mib=$(awk -F', *' '{if ($2+0>m) m=$2+0} END{print m+0}' "$GPU_LOG"); fi
cat > "$RUN_DIR/config.yaml" <<EOF
experiment: E-B7-04
tier: T2
machine: DGX
run_id: $RUN_ID
method: $METHOD
manuscript: $MS
train_pages: "$NPAGES"
train_pages_count: $n_train
subset_seed: $SEED
subset_file: $(basename "$SUBSET")
smoke: $SMOKE
eval_splits: [$(echo "$EVAL_SPLITS" | sed 's/ /, /g')]
eval_page_limit: $LIMIT
dataset: DIVA-HisDB, Zenodo 10.5281/zenodo.19127869, DIVAHisDB.tar.gz (md5 23a0e03fa885af887536b7632fe7592d)
splits: "train = 20 'training' pages; val = 10 'validation'; public_test = 10 'public-test'; test = 10 private test (competition test set)"
region_classes: {background: 0x01, comment: 0x02, decoration: 0x04, maintext: 0x08, boundary: 0x800000 (GT only)}
region_evaluator: "DIVA_Layout_Analysis_Evaluator LayoutAnalysisEvaluator.jar, commit 87a11ede, options -gt -p -dv"
region_score: "official Mean IU per page (tool stdout), averaged over pages; numpy port pooled over pages as a cross-check"
line_evaluator: "TranskribusBaseLineEvaluationScheme v0.1.3 (E-B3-02), txt input, dynamic tolerance"
line_variants: {all: "every predicted baseline", region: "predicted baselines whose midpoint lies in a GT TextRegion polygon"}
kraken: {version: "7.2", start_model: "$( [ "$METHOD" = unet ] && echo n/a || echo "blla.mlmodel (shipped default)")", experiment_file: "$( [ "$METHOD" = kraken ] && echo ketos_segtrain.yml || echo n/a)", epochs: $EPOCHS, val_every_epochs: $FREQ, target_steps: $KRAKEN_STEPS, best_weights: "$(basename "${BEST:-n/a}")"}
unet: {steps: $( [ "$SMOKE" = 1 ] && echo 60 || echo "$UNET_STEPS"), init: "$( [ -n "$UNET_WEIGHTS" ] && echo imagenet-smp-hub-resnet34 || echo random)", recipe: "unet_train.py docstring"}
device: "$DEVICE (CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset})"
EOF

# ---------------------------------------------------------------- metrics.json
"$KPY" - "$RUN_DIR" "$METHOD" "$MS" "$NPAGES" "$SEED" "$RUN_ID" "$TRAIN_S" "$peak_mib" "$EVAL_SPLITS" <<'EOF'
import json, sys
from pathlib import Path
rd, method, ms, npages, seed, run_id, train_s, peak, splits = sys.argv[1:]
rd = Path(rd)
def load(p):
    try:
        return json.loads(Path(p).read_text())
    except Exception:
        return None
m = {"kind": "run", "experiment": "E-B7-04", "run_id": run_id, "method": method, "manuscript": ms,
     "train_pages": npages, "seed": int(seed), "regions": {}, "lines": {},
     "timing": {"train_seconds": int(train_s), "train_gpu_hours": int(train_s) / 3600.0},
     "peak_gpu_memory_used_mib": None if peak == "null" else float(peak),
     "metric_slugs_provisional": {"regions": "metric/diva-layout-mean-iu", "lines": "metric/cbad-baseline-f"}}
for sp in splits.split():
    r = load(rd / "eval" / f"regions_{sp}.json")
    if r:
        s = r["summary"]
        pp = s.get("port_pooled") or {}
        m["regions"][sp] = {
            "official_mean_iu_avg_over_pages": s["official_mean_iu_avg_over_pages"],
            "official_per_class_iu_avg_over_pages_2dp": s["official_per_class_iu_avg_over_pages_2dp"],
            "pages_total": s["pages_total"], "pages_scored_by_tool": s["pages_scored_by_tool"],
            "port_pooled_mean_iu": pp.get("mean_iu"), "port_pooled_mean_f1": pp.get("mean_f1"),
            "port_pooled_per_class": pp.get("per_class"), "port_mismatch_pages": s["port_mismatches"],
            "errors": s["errors"]}
    lines = {}
    for v, name in (("all", "all"), ("region", "region_filtered"), ("sanity", "sanity_gt_vs_gt")):
        x = load(rd / "eval" / f"lines_{sp}_{v}.json")
        if x:
            lines[name] = x
    if lines:
        lines["counts"] = load(rd / "eval" / f"lines_{sp}_summary.json")
        m["lines"][sp] = lines
u = load(rd / "unet_summary.json")
if u:
    m["unet"] = {k: u[k] for k in ("best_val_mean_iu_port_lowres", "best_step", "train_seconds", "predict_seconds", "peak_torch_memory_mib")}
(rd / "metrics.json").write_text(json.dumps(m, indent=1))
print(json.dumps({"regions": {k: v["official_mean_iu_avg_over_pages"] for k, v in m["regions"].items()},
                  "lines": {k: (v.get("region_filtered") or {}).get("F") for k, v in m["lines"].items()}}))
EOF

# ---------------------------------------------------------------- notes.md
cat > "$RUN_DIR/notes.md" <<EOF
# E-B7-04 — $METHOD on $MS, $NPAGES training page(s), subset seed $SEED$( [ "$SMOKE" = 1 ] && echo " (SMOKE TEST: not a result)")

## What was run
- Training pages: train_pages.txt ($n_train pages; subset file $(basename "$SUBSET")). Model selection on the
  10 validation pages$( [ "$VAL_LIMIT" -gt 0 ] && echo " (limited to $VAL_LIMIT)").
- Method: see config.yaml$( [ "$METHOD" = kraken ] && echo "; kraken experiment file ketos_segtrain.yml").
- Regions scored with the official DIVA LayoutAnalysisEvaluator jar per page (eval/regions_<split>/*.txt);
  metrics.json gives the average over pages of the tool's "Mean IU" and a pooled numpy-port score.
- Baselines (kraken methods) scored with the Transkribus evaluator from E-B3-02 (eval/lines_*.txt).

## Deviations and things to check
- The kraken training XML is generated by diva_data.py: region polygons traced from the pixel GT
  (full resolution, holes dropped, components < 400 px dropped;
  ceiling 0.971 mean IU on the evaluator's test page, README), baselines from the line GT. It is not the DIVA PAGE XML.
- Line GT covers the main text body only (competition Task 3: "textlines of the main text body");
  predicted comment-line baselines count as false positives in the "all" variant.
- port_mismatch_pages must be empty; if not, the official tool numbers stand and the port is wrong.
- lines sanity (GT vs GT) must read F = 1.0.
- Seeds: subset seed = training seed; kraken (--seed) and the U-Net are not bitwise deterministic on GPU.

## Comparison with reported numbers (fill in later, from read_paper leads)
| split | our mean IU | reported | source (url#where) | comment |
| --- | --- | --- | --- | --- |
| test (private) | | | | |
EOF

log "done: $RUN_DIR ($(du -sh "$RUN_DIR" | cut -f1))"
