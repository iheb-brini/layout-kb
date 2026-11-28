#!/usr/bin/env bash
# E-B3-05 run: kraken 7.2 baseline detection on cBAD 2019, BADAM, Muharaf and DIVA-HisDB.
#   zeroshot  stock default model (kraken/blla.mlmodel, `segment -bl`) on each test split
#   finetune  `ketos segtrain --load blla.mlmodel` on each training split, then the same scoring
# Scoring: Transkribus BaseLineEvaluationScheme v0.1.3 (installed by E-B3-02), P/R/F.
# One run folder per dataset and setting: $KB_ROOT/runs/<YYYYMMDD>-experimenter-kraken-<ds>-<setting>[-<smoke tag>]/
#
# Knobs (environment variables):
#   DATASETS="cbad2019 badam muharaf diva"   any subset
#   SETTINGS="zeroshot finetune"             any subset, run in this order
#   DEVICE=cuda:0        kraken/ketos device; pick the physical GPU with CUDA_VISIBLE_DEVICES
#   LIMIT=0              pages per split (train, val, test) for a smoke test; 0 = all
#   EPOCHS=50            segtrain epochs (kraken docs example); cos_t_max follows it
#   VAL_LIMIT=0          cap validation pages (seeded sample); 0 = whole validation split
#   WORKERS=8            ketos data-loading workers
#   SEED=42              ketos --seed, BADAM validation split, VAL_LIMIT sample
#   CHUNK=50             pages per kraken inference call
#   APPROVE_OVER_6H=0    1 = allow fine-tuning runs estimated above 6 GPU-hours (HANDOVER section 9)
#   SEC_PER_TRAIN_PAGE=1.0 SEC_PER_VAL_PAGE=0.5   UNVERIFIED speed assumptions for that estimate;
#                        replace them with the smoke test's measured values (metrics.json, timing)
#   REUSE_MODEL=1        reuse a finished fine-tuned model with the same settings
#   OVERWRITE=0          1 = replace an existing run folder of the same name
# Parallel: one process per dataset, each on its own GPU, e.g.
#   CUDA_VISIBLE_DEVICES=0 DATASETS=cbad2019 bash run.sh &  CUDA_VISIBLE_DEVICES=1 DATASETS=badam bash run.sh &
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory}"

DATASETS="${DATASETS:-cbad2019 badam muharaf diva}"
SETTINGS="${SETTINGS:-zeroshot finetune}"
DEVICE="${DEVICE:-cuda:0}"
LIMIT="${LIMIT:-0}"
EPOCHS="${EPOCHS:-50}"
VAL_LIMIT="${VAL_LIMIT:-0}"
WORKERS="${WORKERS:-8}"
SEED="${SEED:-42}"
CHUNK="${CHUNK:-50}"
SEC_PER_TRAIN_PAGE="${SEC_PER_TRAIN_PAGE:-1.0}"
SEC_PER_VAL_PAGE="${SEC_PER_VAL_PAGE:-0.5}"

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_DIR="$DATA_ROOT/_envs/kraken"
E302="$KB_ROOT/experiments/E-B3-02"
CE="$E302/cbad_eval.py"                 # reused: parse + overlay subcommands
H="$HERE/eb305.py"
EVAL_JAR="$ENV_DIR/tools/TranskribusBaseLineEvaluationScheme_v0.1.3/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
BL_DIR="$DATA_ROOT/_weights/kraken-7.2-blla-lists"
MUH_SPLIT="$DATA_ROOT/muharaf-pagexml/split"

for f in "$CE" "$EVAL_JAR" "$ENV_DIR/java_path.txt" "$ENV_DIR/bin/activate"; do
  [ -e "$f" ] || { echo "missing $f: run experiments/E-B3-02/setup.sh, then this pack's setup.sh"; exit 1; }
done
# shellcheck disable=SC1091
source "$ENV_DIR/bin/activate"
JAVA_BIN="$(cat "$ENV_DIR/java_path.txt")"
KRAKEN_VER="$(python -c 'import importlib.metadata as m; print(m.version("kraken"))')"
BLLA="$(python -c 'from importlib import resources; print(resources.files("kraken").joinpath("blla.mlmodel"))')"
DAY="$(date +%Y%m%d)"

slug_of() { case "$1" in cbad2019) echo cbad-2019 ;; badam) echo badam ;; muharaf) echo muharaf-pagexml ;;
                         diva) echo diva-hisdb ;; *) echo "unknown dataset $1" >&2; return 1 ;; esac; }
raw_of() { echo "$DATA_ROOT/$(slug_of "$1")/raw"; }
ready_flag() { if [ "$1" = diva ]; then echo "$(raw_of diva)/unpacked/.ok"; else echo "$(raw_of "$1")/.extracted_ok"; fi; }
log() { printf '[run %(%H:%M:%S)T] %s\n' -1 "$*"; }

PREP_TAG="lim${LIMIT}-val${VAL_LIMIT}-seed${SEED}"
prep_dir() { echo "$DATA_ROOT/$(slug_of "$1")/work/e-b3-05/prep-$PREP_TAG"; }

# ---------------------------------------------------------------- 1. prepare every dataset
for ds in $DATASETS; do
  [ -f "$(ready_flag "$ds")" ] || { echo "$ds is not ready: run setup.sh (DATASETS=$ds)"; exit 1; }
  P="$(prep_dir "$ds")"; mkdir -p "$P"
  extra=()
  if [ "$ds" = muharaf ]; then extra=(--muharaf-split "$MUH_SPLIT"); fi
  if [ "$ds" = cbad2019 ] || [ "$ds" = muharaf ]; then extra+=(--blla-lists "$BL_DIR"); fi
  log "prepare $ds -> $P"
  (
    flock 9   # two processes on the same dataset must not rebuild the folder at once
    python "$H" prepare --dataset "$ds" --raw "$(raw_of "$ds")" --work "$P" --limit "$LIMIT" \
      --val-limit "$VAL_LIMIT" --seed "$SEED" "${extra[@]}" > "$P/prepare.log" 2>&1 \
      || { cat "$P/prepare.log"; exit 1; }
  ) 9>"$P/.lock" || { echo "prepare failed for $ds"; exit 1; }
  tail -1 "$P/prepare.log"
done

# ---------------------------------------------------------------- 2. budget gate (before any GPU work)
if [[ " $SETTINGS " == *" finetune "* ]]; then
  blocked=""
  for ds in $DATASETS; do
    est=$(python - "$(prep_dir "$ds")/prepare_summary.json" "$EPOCHS" "$SEC_PER_TRAIN_PAGE" "$SEC_PER_VAL_PAGE" <<'EOF'
import json, sys
s = json.load(open(sys.argv[1])); e = int(sys.argv[2])
print(f"{(s['used']['train'] * e * float(sys.argv[3]) + s['used']['val'] * e * float(sys.argv[4])) / 3600:.1f}")
EOF
)
    log "finetune $ds: estimated ${est} GPU-hours (UNVERIFIED: $SEC_PER_TRAIN_PAGE s/train page, $SEC_PER_VAL_PAGE s/val page, $EPOCHS epochs)"
    if python -c "import sys; sys.exit(0 if float('$est') > 6 else 1)"; then blocked+=" $ds(${est}h)"; fi
  done
  if [ -n "$blocked" ] && [ "${APPROVE_OVER_6H:-0}" != 1 ]; then
    echo "Fine-tuning estimated above 6 GPU-hours for:$blocked."
    echo "HANDOVER section 9 needs the owner's explicit go-ahead: set APPROVE_OVER_6H=1, or lower EPOCHS / VAL_LIMIT,"
    echo "or run SETTINGS=zeroshot first. Measure real speed with LIMIT=10 EPOCHS=1 and set SEC_PER_TRAIN_PAGE."
    exit 1
  fi
fi

# ---------------------------------------------------------------- per-run helpers
GPU_SEL=()
if [[ "${CUDA_VISIBLE_DEVICES:-}" =~ ^[0-9]+$ ]]; then GPU_SEL=(-i "$CUDA_VISIBLE_DEVICES"); fi

runcmd() { printf '%q ' "$@" >> "$RUN_DIR/command.txt"; echo >> "$RUN_DIR/command.txt"; "$@"; }

segment_dir() {  # test_dir pred_dir [model args...]; segments pages without a prediction yet
  local tdir="$1" pred="$2"; shift 2
  local -a margs=("$@") keys pending
  mkdir -p "$pred"
  mapfile -t keys < <(tail -n +2 "$tdir/manifest.tsv" | cut -f1)
  pending=()
  for k in "${keys[@]}"; do [ -s "$pred/$k.json" ] || pending+=("$k"); done
  log "segment: ${#keys[@]} pages, ${#pending[@]} to do -> $pred"
  local i=0 CH="$pred/../chunk-$$" t0; t0=$(date +%s)
  while [ "$i" -lt "${#pending[@]}" ]; do
    rm -rf "$CH"; mkdir -p "$CH"
    for k in "${pending[@]:$i:$CHUNK}"; do
      src=$(find "$tdir/img" -maxdepth 1 -name "$k.*" | head -1)
      ln -s "$(readlink -f "$src")" "$CH/$(basename "$src")"
    done
    # kraken writes Path(input).with_suffix('.json') next to each input (kraken/kraken.py)
    runcmd kraken -I "$CH/*" -o .json -n --device "$DEVICE" segment -bl "${margs[@]}" \
      || log "kraken batch exited non-zero; retrying the chunk page by page"
    for img in "$CH"/*; do
      case "$img" in *.json) continue ;; esac
      out="${img%.*}.json"
      if [ ! -s "$out" ]; then
        runcmd kraken -i "$img" "$out" -n --device "$DEVICE" segment -bl "${margs[@]}" \
          || { log "page failed: $(basename "$img")"; basename "$img" >> "$RUN_DIR/failed_pages.txt"; }
      fi
      if [ -s "$out" ]; then mv "$out" "$pred/"; fi
    done
    i=$((i + CHUNK))
  done
  rm -rf "$CH"
  SEG_SECONDS=$(( $(date +%s) - t0 )); SEG_PAGES=${#pending[@]}
}

evaluate() {  # name truth.lst reco.lst [extra evaluator flags]
  local name="$1" truth="$2" reco="$3"; shift 3
  if [ ! -s "$truth" ]; then log "skip $name: empty list"; return 0; fi
  echo "# cwd: $RUN_DIR/eval" >> "$RUN_DIR/command.txt"
  ( cd "$RUN_DIR/eval" && runcmd "$JAVA_BIN" -Xmx8g -Djava.awt.headless=true -jar "$EVAL_JAR" \
        "$truth" "$reco" -no_s "$@" ) > "$RUN_DIR/eval/$name.txt" 2>&1 \
    || log "evaluator returned non-zero for $name (see eval/$name.txt)"
  python "$CE" parse --eval-out "$RUN_DIR/eval/$name.txt" --out "$RUN_DIR/eval/$name.json" \
    || log "could not parse evaluator output for $name"
  EVALS+=("$name=$RUN_DIR/eval/$name.json")
}

score() {  # test_dir pred_dir conv_dir prefix [subsets_dir]
  local tdir="$1" pred="$2" conv="$3" pre="$4" subs="${5:-}"
  rm -rf "$conv"; mkdir -p "$conv"
  runcmd python "$H" convert --test-dir "$tdir" --pred "$pred" --out "$conv" ${subs:+--subsets "$subs"}
  cp "$conv/convert_summary.json" "$RUN_DIR/eval/convert_${pre}.json"
  evaluate "sanity_${pre}" "$conv/truth_sanity.lst" "$conv/reco_sanity.lst"
  for t in "$conv"/truth_*.lst; do
    local n; n=$(basename "$t" .lst); n=${n#truth_}
    case "$n" in sanity|xml_*) continue ;; test) evaluate "$pre" "$t" "$conv/reco_test.lst" ;;
      *) evaluate "${pre}_$n" "$t" "$conv/reco_$n.lst" ;; esac
  done
  if [ "$DS" = diva ]; then
    # UNVERIFIED variant (as in E-B3-02): truth read from PAGE XML with -r, which keeps only
    # hypotheses (partly) inside the GT text region. DIVA-HisDB GT has one main-text region per
    # page; lines in glosses/margins are not annotated as TextLine in the files checked.
    evaluate "${pre}_region_UNVERIFIED" "$conv/truth_xml_test.lst" "$conv/reco_test.lst" -r
  fi
}

examples() {  # test_dir conv_dir dest
  local tdir="$1" conv="$2" dest="$3" k src
  mkdir -p "$dest"
  for k in $(tail -n +2 "$tdir/manifest.tsv" | cut -f1 | head -3); do
    src=$(find "$tdir/img" -maxdepth 1 -name "$k.*" | head -1)
    python "$CE" overlay --image "$src" --gt "$tdir/gt_txt/$k.txt" --pred "$conv/reco_txt/$k.txt" \
      --out "$dest/$k.jpg" || log "overlay failed for $k"
  done
}

# ---------------------------------------------------------------- 3. runs
STATUS=0
for DS in $DATASETS; do
  P="$(prep_dir "$DS")"
  W="$DATA_ROOT/$(slug_of "$DS")/work/e-b3-05"
  for SETTING in $SETTINGS; do
    case "$SETTING" in zeroshot|finetune) ;; *) echo "unknown setting $SETTING"; exit 1 ;; esac
    tag=""
    if [ "$SETTING" = finetune ]; then
      if [ "$LIMIT" != 0 ] || [ "$EPOCHS" != 50 ] || [ "$VAL_LIMIT" != 0 ]; then tag="-lim${LIMIT}-ep${EPOCHS}-val${VAL_LIMIT}"; fi
    elif [ "$LIMIT" != 0 ]; then
      tag="-lim${LIMIT}"
    fi
    RUN_ID="$DAY-experimenter-kraken-$DS-$SETTING$tag"
    RUN_DIR="$KB_ROOT/runs/$RUN_ID"
    if [ -e "$RUN_DIR" ] && [ "${OVERWRITE:-0}" != 1 ]; then
      log "$RUN_DIR exists; set OVERWRITE=1 to replace it (skipping)"; STATUS=1; continue
    fi
    rm -rf "$RUN_DIR"; mkdir -p "$RUN_DIR/eval"
    (
    exec > >(tee -a "$RUN_DIR/log.txt") 2>&1
    EVALS=()
    echo "# commands run by experiments/E-B3-05/run.sh for $DS / $SETTING, in order" > "$RUN_DIR/command.txt"
    log "run $RUN_ID  device=$DEVICE  CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}  limit=$LIMIT"
    cp "$P/prepare_summary.json" "$RUN_DIR/prepare_summary.json"
    mkdir -p "$RUN_DIR/splits"; cp "$P"/splits/*.txt "$RUN_DIR/splits/"
    [ -d "$P/subsets" ] && cp -r "$P/subsets" "$RUN_DIR/subsets"

    {
      echo "## date"; date -Is; echo "## host"; hostname; echo "## python"; python --version
      echo "## kraken"; kraken --version 2>&1 || true
      echo "## blla.mlmodel md5"; md5sum "$BLLA"
      echo "## torch"; python -c 'import torch; print(torch.__version__, "cuda", torch.version.cuda, "available", torch.cuda.is_available())'
      echo "## CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}"
      echo "## nvidia-smi"; (nvidia-smi 2>&1 | head -15) || echo "nvidia-smi not available"
      echo "## java"; "$JAVA_BIN" -version 2>&1
      echo "## evaluator jar sha256"; sha256sum "$EVAL_JAR"
      echo "## code commit (KB_ROOT)"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
      git -C "$KB_ROOT" status --porcelain -- experiments/E-B3-05 experiments/E-B3-02 2>/dev/null | sed 's/^/dirty: /' || true
      echo "## pip freeze"; python -m pip freeze
    } > "$RUN_DIR/env.txt" 2>&1

    GPU_LOG="$RUN_DIR/gpu_mem.csv"; MON_PID=""
    if command -v nvidia-smi >/dev/null 2>&1; then
      nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits -l 2 "${GPU_SEL[@]}" > "$GPU_LOG" 2>/dev/null &
      MON_PID=$!
    fi
    trap '[ -n "$MON_PID" ] && kill "$MON_PID" 2>/dev/null || true' EXIT

    MODEL_ARGS=(); MODEL_DESC="stock default model (kraken/blla.mlmodel, kraken $KRAKEN_VER)"
    TRAIN_SECONDS=null; BEST=""; CKPT=""
    if [ "$SETTING" = finetune ]; then
      MTAG="ft-ep${EPOCHS}-${PREP_TAG}"
      CKPT="$W/models/$MTAG"
      BEST=$(find "$CKPT" -maxdepth 1 -name 'best_*.safetensors' 2>/dev/null | sort | tail -1 || true)
      if [ -n "$BEST" ] && [ "${REUSE_MODEL:-1}" = 1 ]; then
        log "reusing fine-tuned model $BEST (REUSE_MODEL=1)"
        cp "$CKPT/ketos_experiment.yml" "$RUN_DIR/ketos_experiment.yml" 2>/dev/null || true
      else
        rm -rf "$CKPT" "$W/pred/$MTAG"; mkdir -p "$CKPT"   # a new model invalidates cached predictions
        runcmd python "$H" expfile --model "$BLLA" --out "$CKPT/ketos_experiment.yml" \
          --epochs "$EPOCHS" --checkpoint-path "$CKPT" > "$RUN_DIR/model_class_mapping.json"
        cp "$CKPT/ketos_experiment.yml" "$RUN_DIR/ketos_experiment.yml"
        log "== fine-tune: ketos segtrain from the default model, $EPOCHS epochs"
        t0=$(date +%s)
        # ketos global options (-v disables the progress bar, -d, --workers, -s) precede the
        # subcommand; segtrain -i/--load starts from the given weights (kraken 7.2 docs, "Fine-tuning").
        # UNVERIFIED: that --load accepts the shipped CoreML blla.mlmodel (load_models tries every loader).
        runcmd ketos -v --config "$CKPT/ketos_experiment.yml" -d "$DEVICE" --workers "$WORKERS" -s "$SEED" \
          segtrain -i "$BLLA" -f xml -o "$CKPT" -t "$P/train.lst" -e "$P/val.lst" \
          || { log "FAILED: ketos segtrain (see log.txt; $CKPT/checkpoint_abort.ckpt may allow --resume)"; exit 1; }
        TRAIN_SECONDS=$(( $(date +%s) - t0 ))
        BEST=$(find "$CKPT" -maxdepth 1 -name 'best_*.safetensors' | sort | tail -1)
        [ -n "$BEST" ] || { log "FAILED: no best_*.safetensors in $CKPT"; exit 1; }
        echo "$TRAIN_SECONDS" > "$CKPT/train_seconds.txt"
      fi
      [ -f "$CKPT/train_seconds.txt" ] && TRAIN_SECONDS=$(cat "$CKPT/train_seconds.txt")
      python "$H" ckpts --dir "$CKPT" > "$RUN_DIR/checkpoints.json"
      sha256sum "$BEST" > "$RUN_DIR/model_sha256.txt"
      MODEL_ARGS=(-i "$BEST"); MODEL_DESC="fine-tuned from blla.mlmodel: $BEST"
      PRED="$W/pred/$MTAG"
    else
      PRED="$W/pred/blla-$KRAKEN_VER"
    fi

    cat > "$RUN_DIR/config.yaml" <<EOF
experiment: E-B3-05
tier: T2
machine: DGX
dataset: $DS
setting: $SETTING
method: "kraken $KRAKEN_VER segment -bl; $MODEL_DESC"
kraken_version: "$KRAKEN_VER"
device: "$DEVICE"
limit_pages_per_split: $LIMIT
val_limit: $VAL_LIMIT
seed: $SEED
segtrain: $( [ "$SETTING" = finetune ] && echo "{epochs: $EPOCHS, from: blla.mlmodel, experiment_file: ketos_experiment.yml, workers: $WORKERS}" || echo "none")
splits: splits/ (keys used), prepare_summary.json (counts)
evaluator: TranskribusBaseLineEvaluationScheme v0.1.3 (prebuilt jar from E-B3-02 setup)
evaluator_options: {tolerance: "dynamic (tool default)", region_filter: "off for main numbers"}
evaluator_input_format: "txt, one baseline per line x1,y1;x2,y2;... (eb305.py convert, E-B3-02 reader)"
score_definition: "P and R averaged over pages; F_1 from the averaged P and R (tool output)"
EOF

    log "== $DS / $SETTING: segment test split"
    segment_dir "$P/test" "$PRED" "${MODEL_ARGS[@]}"
    SEG_T=$SEG_SECONDS; SEG_N=$SEG_PAGES
    score "$P/test" "$PRED" "$W/conv/$RUN_ID" "test" "$P/subsets"
    if [ "$DS" = muharaf ] && [ "$SETTING" = zeroshot ]; then
      # zero-shot only: all Muharaf pages in the default model's own test split (never trained on)
      python "$H" extra-testset --raw "$(raw_of muharaf)" --work "$P" --keys "$P/splits/blla_test_all.txt" \
        --out "$P/test_blla" --muharaf-split "$MUH_SPLIT" --limit "$LIMIT"
      segment_dir "$P/test_blla" "$PRED" "${MODEL_ARGS[@]}"
      score "$P/test_blla" "$PRED" "$W/conv/$RUN_ID-blla" "blla_test_all"
    fi

    # Examples: Muharaf is CC-BY-NC-SA (research use only), so its overlays stay under DATA_ROOT.
    if [ "$DS" = muharaf ]; then EX="$W/examples/$RUN_ID"; else EX="$RUN_DIR/examples"; fi
    examples "$P/test" "$W/conv/$RUN_ID" "$EX"

    [ -n "$MON_PID" ] && kill "$MON_PID" 2>/dev/null || true; MON_PID=""
    peak=null
    [ -s "$GPU_LOG" ] && peak=$(awk -F', *' '{if ($2+0>m) m=$2+0} END{print m+0}' "$GPU_LOG")
    ntr=$(python -c "import json;print(json.load(open('$P/prepare_summary.json'))['used']['train'])")
    nva=$(python -c "import json;print(json.load(open('$P/prepare_summary.json'))['used']['val'])")
    nte=$(python -c "import json;print(json.load(open('$P/prepare_summary.json'))['used']['test'])")
    timing="{\"test_pages\": $nte, \"segment_seconds_new_pages\": $SEG_T, \"segmented_new_pages\": $SEG_N"
    if [ "$SETTING" = finetune ] && [ "$TRAIN_SECONDS" != null ]; then
      timing+=", \"train_seconds\": $TRAIN_SECONDS, \"train_pages\": $ntr, \"val_pages\": $nva, \"epochs\": $EPOCHS"
      timing+=", \"train_gpu_hours\": $(python -c "print(round($TRAIN_SECONDS/3600, 3))")"
      timing+=", \"seconds_per_page_step_incl_val\": $(python -c "print(round($TRAIN_SECONDS/($EPOCHS*($ntr+$nva)), 4))")"
    fi
    timing+="}"
    runcmd python "$H" metrics --dataset "$DS" --setting "$SETTING" --out "$RUN_DIR/metrics.json" \
      --eval "${EVALS[@]}" --extra "kraken_version=\"$KRAKEN_VER\"" "device=\"$DEVICE\"" "timing=$timing" \
      "peak_gpu_memory_used_mib=$peak" "model=\"$MODEL_DESC\"" > /dev/null

    case "$DS" in
      cbad2019) dnote="- **Contamination:** kraken 7.2's default model was trained on 2,582 cBAD 2019 pages, including
  $(python -c "import json;print(json.load(open('$P/prepare_summary.json')).get('test_pages_in_blla_train','?'))") of the $nte test pages used here (default model card, Zenodo 22879549, train.lst). The
  zero-shot \`test\` number is therefore optimistic. Clean numbers: \`test_blla_heldout_test\` (test pages in the
  model's own test.lst) and \`test_blla_not_trained\` (test pages not in its train.lst; val pages were used for
  model selection only)." ;;
      muharaf) dnote="- **Licence:** CC-BY-NC-SA-4.0, research use only (owner approval 2026-11-28). Overlays are kept in
  $EX, not in this folder; nothing goes to probe/.
- **Contamination:** the default model was trained on 1,011 Muharaf pages (model card), including
  $(python -c "import json;print(json.load(open('$P/prepare_summary.json')).get('test_pages_in_blla_train','?'))") of the $nte set0 test pages. Clean zero-shot numbers: \`blla_test_all\` (all Muharaf pages
  in the model's own test split) and the \`blla_*\` subsets of set0 test (small)." ;;
      badam) dnote="- BADAM GT PAGE files are repaired before use: the Metadata block in the release is not well-formed
  XML and imageFilename points to the .path file. Validation split: seeded (SEED=$SEED) 10% of train,
  listed in splits/val.txt. BADAM is not in the default model's training lists (checked by file name)." ;;
      diva) dnote="- DIVA-HisDB baselines are the release's own two-point Baseline elements (private-test PAGE GT).
  Test = the ICDAR 2017 private test; public test is not used. \`*_region_UNVERIFIED\` restricts
  hypotheses to the GT text region (-r), see README. DIVA-HisDB is not in the default model's lists." ;;
    esac
    cat > "$RUN_DIR/notes.md" <<EOF
# E-B3-05 — kraken baselines, $DS, $SETTING

## What was run
- kraken $KRAKEN_VER, \`segment -bl\`, $MODEL_DESC, device $DEVICE, native JSON output.
- Test pages: $nte (LIMIT=$LIMIT). Splits used: splits/*.txt; counts: prepare_summary.json.
$( [ "$SETTING" = finetune ] && echo "- Fine-tuning: ketos segtrain --load blla.mlmodel, $EPOCHS epochs, $ntr train / $nva val pages, settings in ketos_experiment.yml; kept checkpoints in checkpoints.json.")
- Scoring: TranskribusBaseLineEvaluationScheme v0.1.3, txt input, dynamic tolerance, no region filter
  (except \`*_region_UNVERIFIED\`). Numbers: metrics.json; per-page values: eval/*.txt.

## Dataset notes
$dnote

## Checks
- \`sanity_*\` rows (GT against itself) must read 1.0.
- Compare \`pages_loaded\` with \`pages_total\` in metrics.json; failed pages (if any): failed_pages.txt.
- peak GPU memory: nvidia-smi memory.used on the visible GPU, sampled every 2 s.

## Comparison with reported numbers (fill in later, from read_paper leads)
| subset | our P | our R | our F | reported F | source (url#where) | comment |
| --- | --- | --- | --- | --- | --- | --- |
| test | | | | | | |
EOF
    if [ "$DS" != muharaf ]; then du -sh "$RUN_DIR" || true; fi
    log "done: $RUN_DIR"
    ) || { log "run $RUN_ID failed (see $RUN_DIR/log.txt)"; STATUS=1; }
  done
done
exit $STATUS
