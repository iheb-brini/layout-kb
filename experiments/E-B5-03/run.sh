#!/usr/bin/env bash
# E-B5-03 run: Table Transformer (TATR) on GloSAT test (129 pages; 128 with Fine cell annotations).
#   det-zeroshot  released PubTables-1M detection weights -> COCO mAP (shared scorer E-B2-02/eval_coco.py)
#   str-zeroshot  released structure weights on ground-truth table crops -> GriTS_Top / GriTS_Loc (TATR src/grits.py)
#   det-ft        fine-tune detection on GloSAT train with the repository's training command, then score
#   str-ft        fine-tune structure on GloSAT train (Fine cells), then score
# Each step writes its own run folder $KB_ROOT/runs/<YYYYMMDD>-experimenter-<name>/ (HANDOVER 6.6).
#
# Env:
#   KB_ROOT, DATA_ROOT   required
#   STEPS                default "det-zeroshot str-zeroshot det-ft str-ft"
#   SMOKE=1              short check: predictions on 10 test pages, training 1 epoch on 16 train / 8 val
#                        images; run folders get the suffix -smoke
#   EPOCHS               fine-tuning epochs, default 20 (= "epochs" in src/detection_config.json and
#                        src/structure_config.json); a non-default value adds -e<N> to the run name
#   STR_MODELS           zero-shot structure weights, default "v1.0 v1.1-all v1.1-pub v1.1-fin"
#   STR_INIT             structure fine-tuning start point, default v1.1-all
#   NUM_WORKERS          data-loader workers for training, default 4 (configs say 1; only speed)
#   TATR_EVAL=0          skip the cross-check with the repository's own "main.py --mode eval"
#   POOL                 CPU processes for GriTS, default 8
# One GPU per step: src/main.py has no multi-GPU code. To use two GPUs, start two shells, e.g.
#   CUDA_VISIBLE_DEVICES=0 STEPS="det-zeroshot det-ft" bash run.sh
#   CUDA_VISIBLE_DEVICES=1 STEPS="str-zeroshot str-ft" bash run.sh
set -Eeuo pipefail

die() { echo "run E-B5-03: ERROR: $*" >&2; exit 1; }
trap 'echo "run E-B5-03: ERROR: command failed at line $LINENO; see ${RUN:-<no run folder yet>}/log.txt" >&2' ERR
: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=common.sh
source "$HERE/common.sh"
STEPS="${STEPS:-det-zeroshot str-zeroshot det-ft str-ft}"
SMOKE="${SMOKE:-0}"
EPOCHS_DEFAULT=20
EPOCHS="${EPOCHS:-$EPOCHS_DEFAULT}"
STR_MODELS="${STR_MODELS:-v1.0 v1.1-all v1.1-pub v1.1-fin}"
STR_INIT="${STR_INIT:-v1.1-all}"
NUM_WORKERS="${NUM_WORKERS:-4}"
TATR_EVAL="${TATR_EVAL:-1}"
POOL="${POOL:-8}"
PYE="$ENV/bin/python"
DAY="$(date +%Y%m%d)"
export MPLBACKEND=Agg PYTHONHASHSEED=0

[[ -x "$PYE" && -f "$ENV/.ok" ]] || die "env $ENV missing; run setup.sh"
[[ -f "$PREP/.ok" ]] || die "prepared data missing ($PREP); run setup.sh"
[[ -f "$EVAL_COCO" ]] || die "shared scorer $EVAL_COCO missing (it belongs to experiments/E-B2-02)"
command -v nvidia-smi >/dev/null || die "nvidia-smi not found: this pack needs a GPU"
"$PYE" -c 'import torch, sys; sys.exit(0 if torch.cuda.is_available() else 1)' || die "torch sees no GPU"

LIMIT_PAGES=0; TRAIN_LIMIT=(); SUFFIX=""
if [[ "$SMOKE" != 0 ]]; then
  LIMIT_PAGES=10; EPOCHS=1; TRAIN_LIMIT=(--train_max_size 16 --val_max_size 8); SUFFIX="-smoke"
elif [[ "$EPOCHS" != "$EPOCHS_DEFAULT" ]]; then
  SUFFIX="-e$EPOCHS"
fi
GT_FINE_DIR="$GLOSAT_RAW/datasets/Test/Fine/ICDAR"
GT_COARSE_DIR="$GLOSAT_RAW/datasets/Test/Coarse/ICDAR"

# ------------------------------------------------------------------ run-folder helpers
start_run() {  # sets RUN, PRED
  RUN_ID="$DAY-experimenter-$1$SUFFIX"
  RUN="$KB_ROOT/runs/$RUN_ID"
  [[ -e "$RUN/metrics.json" ]] && die "$RUN already has metrics.json; move it away or run another day"
  mkdir -p "$RUN"
  PRED="$PRED_ROOT/$RUN_ID"; mkdir -p "$PRED"
  : > "$RUN/command.txt"
  {
    echo "# env: $ENV"; "$PYE" --version; "$PYE" -m pip freeze
    echo; echo "# nvidia-smi"; nvidia-smi | sed -n 1,12p
    echo "CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}"
    echo; echo "# code"
    echo "layout-kb commit: $(git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo unknown)"
    echo "layout-kb dirty files: $(git -C "$KB_ROOT" status --porcelain 2>/dev/null | wc -l)"
    echo "table-transformer: $(git -C "$TATR_SRC" rev-parse HEAD)"
    echo "glosat_table_dataset: $(git -C "$GLOSAT_SRC" rev-parse HEAD)"
    echo "host: $(hostname)"
  } > "$RUN/env.txt" 2>&1
  cp "$PREP/stats.json" "$RUN/data_stats.json"
  cp "$PREP/splits.json" "$RUN/splits.json"
}
cmd() {  # log and run a command (array) from the current directory
  printf '%q ' "$@" >> "$RUN/command.txt"; echo >> "$RUN/command.txt"
  "$@"
}
glosat_eval() {  # script out_file args...  (GloSAT scripts import xml_utils from their own folder)
  local script="$1" out="$2"; shift 2
  printf '(cd %q && %q %q %s) > %q\n' "$GLOSAT_SRC/dla/src" "$PYE" "$script" "$*" "$out" >> "$RUN/command.txt"
  (cd "$GLOSAT_SRC/dla/src" && "$PYE" "$script" "$@") > "$out" 2>&1 || echo "WARNING: GloSAT $script failed, see $out"
  tail -n 4 "$out"
}
tatr_eval() {  # data_type weights out_file [extra args]
  local dt="$1" w="$2" out="$3"; shift 3
  [[ "$TATR_EVAL" == 1 ]] || return 0
  local lim=(); [[ "$LIMIT_PAGES" != 0 ]] && lim=(--test_max_size "$LIMIT_PAGES")
  printf 'cd %q && ' "$TATR_SRC/src" >> "$RUN/command.txt"
  # E-B5-03 fix (DGX 2026-11-29): src/eval.py forks a multiprocessing.Pool for GriTS after CUDA/DataLoader
  # threads exist; the forked workers deadlocked (futex, 0 s CPU). Run main.py unchanged under the
  # "spawn" start method instead (verified: same code path completes).
  local SPAWN=(-c 'import multiprocessing as m, runpy, sys; m.set_start_method("spawn"); sys.argv = sys.argv[1:]; runpy.run_path("main.py", run_name="__main__")')
  (cd "$TATR_SRC/src" && cmd "$PYE" "${SPAWN[@]}" main.py --mode eval --data_type "$dt" --config_file "${dt}_config.json" \
     --data_root_dir "$PREP/tatr_$( [[ $dt == detection ]] && echo det || echo str )" --model_load_path "$w" \
     --device cuda --batch_size 2 --num_workers "$NUM_WORKERS" "${lim[@]}" "$@") > "$out" 2>&1 \
     || echo "WARNING: TATR main.py --mode eval failed, see $out"
  grep -E "COCO metrics summary|GriTS_(Top|Loc)" "$out" | tail -n 4 || true
}

score_detection() {  # weights method
  local w="$1" m="$2" gt="$PREP/coco/test.json"
  local lim=(); [[ "$LIMIT_PAGES" != 0 ]] && lim=(--limit "$LIMIT_PAGES")
  cmd "$PYE" -I "$HERE/predict_detection.py" --src "$TATR_SRC" --config "$TATR_SRC/src/detection_config.json" \
      --weights "$w" --gt "$gt" --raw "$GLOSAT_RAW" --out "$PRED/pred_test.json" --icdar-out "$PRED/icdar" \
      --device cuda "${lim[@]}"
  [[ "$LIMIT_PAGES" != 0 ]] && gt="$PRED/pred_test.json.gt.json"
  cmd "$PYE" -I "$EVAL_COCO" --gt "$gt" --pred "$PRED/pred_test.json" --out "$RUN/score_coco.json" --method "$m" --split test
  cp "$PRED/pred_test.json.stats.json" "$RUN/predict_stats.json"
  glosat_eval eval_ICDAR.py "$RUN/glosat_table_iou0.1.txt" "$GT_COARSE_DIR" "$PRED/icdar" --IoU_threshold 0.1
  glosat_eval eval_ICDAR.py "$RUN/glosat_table_iou0.5.txt" "$GT_COARSE_DIR" "$PRED/icdar" --IoU_threshold 0.5
  tatr_eval detection "$w" "$RUN/tatr_eval.txt"
}

score_structure() {  # weights method pad
  local w="$1" m="$2" pad="$3"
  cmd "$PYE" -I "$HERE/predict_structure.py" --src "$TATR_SRC" --config "$TATR_SRC/src/structure_config.json" \
      --weights "$w" --gt-tables "$PREP/gt_tables/fine_test.json" "$PREP/gt_tables/coarse_test.json" \
      --raw "$GLOSAT_RAW" --pad "$pad" --out "$PRED/pred_test.json" --device cuda --limit-pages "$LIMIT_PAGES"
  cp "$PRED/pred_test.json.stats.json" "$RUN/predict_stats.json"
  for style in fine coarse; do
    cmd "$PYE" -I "$HERE/score_grits.py" --src "$TATR_SRC" --gt "$PREP/gt_tables/${style}_test.json" \
        --pred "$PRED/pred_test.json" --out "$RUN/score_grits_$style.json" --per-table "$RUN/grits_per_table_$style.jsonl" \
        --icdar-out "$PRED/icdar_$style" --pool "$POOL" --method "$m" --style "$style"
  done
  glosat_eval eval_ICDAR_wF1.py "$RUN/glosat_cells_wf1_fine.txt" "$GT_FINE_DIR" "$PRED/icdar_fine"
  glosat_eval eval_rows_n_cols_only.py "$RUN/glosat_rowcol_fine.txt" "$GT_FINE_DIR" "$PRED/icdar_fine" --IoU_threshold 0.5
  glosat_eval eval_ICDAR_wF1.py "$RUN/glosat_cells_wf1_coarse.txt" "$GT_COARSE_DIR" "$PRED/icdar_coarse"
  glosat_eval eval_rows_n_cols_only.py "$RUN/glosat_rowcol_coarse.txt" "$GT_COARSE_DIR" "$PRED/icdar_coarse" --IoU_threshold 0.5
  tatr_eval structure "$w" "$RUN/tatr_eval.txt" --table_words_dir "$PREP/tatr_str/words" \
      --eval_pool_size "$POOL" --metrics_save_filepath "$PRED/tatr_eval_per_table.json" \
      --eval_step 1000000  # one GriTS pool at the end instead of one per batch (spawned pools cost ~8 s each)
}

finish_metrics() {  # kind seconds  (kind = detection | structure)
  local kind="$1" secs="$2" args=()
  if [[ "$kind" == detection ]]; then
    args=(--main "$RUN/score_coco.json" --glosat "table_iou0.1=$RUN/glosat_table_iou0.1.txt"
          --glosat "table_iou0.5=$RUN/glosat_table_iou0.5.txt")
  else
    args=(--main "$RUN/score_grits_fine.json" --json "coarse=$RUN/score_grits_coarse.json"
          --glosat "cells_wf1_fine=$RUN/glosat_cells_wf1_fine.txt" --glosat "rowcol_fine=$RUN/glosat_rowcol_fine.txt"
          --glosat "cells_wf1_coarse=$RUN/glosat_cells_wf1_coarse.txt" --glosat "rowcol_coarse=$RUN/glosat_rowcol_coarse.txt")
  fi
  [[ -f "$RUN/train_epochs.json" ]] && args+=(--json "train_val_epochs=$RUN/train_epochs.json")
  args+=(--json "predict_stats=$RUN/predict_stats.json" --set "wall_seconds=$secs"
         --set "gpu_hours=$(awk -v s="$secs" 'BEGIN{printf "%.3f", s/3600}')" --set "n_gpus=1")
  "$PYE" -I "$HERE/runinfo.py" metrics "$RUN/metrics.json" "${args[@]}"
  [[ -f "$RUN/tatr_eval.txt" ]] && grep -E "COCO metrics summary|Results on|GriTS_(Top|Loc)" "$RUN/tatr_eval.txt" > "$RUN/tatr_eval_summary.txt" || true
}

write_config() {  # extra key=value pairs
  "$PYE" -I "$HERE/runinfo.py" config "$RUN/config.yaml" experiment=E-B5-03 tier=T2 machine=DGX \
    "dataset=GloSAT Historical Measurement Table Dataset, Zenodo 10.5281/zenodo.5363457, datasets.zip" \
    "split=official Test folder (129 pages; 128 with Fine cells)" smoke="$SMOKE" \
    tatr_code="github.com/microsoft/table-transformer@$TATR_COMMIT" \
    glosat_code="github.com/stuartemiddleton/glosat_table_dataset@$GLOSAT_COMMIT" \
    edge_tol_px="$EDGE_TOL" "$@"
}

write_notes() {  # title, what, deviations
  cat > "$RUN/notes.md" <<EOF
# $RUN_ID

Experiment E-B5-03 (historical tables on GloSAT). $1
$2

## Known differences from reported settings (written before the run)
$3

## Result vs reported
To fill after the run from metrics.json (do not edit metrics.json). Reported numbers come through read_paper leads.

## Surprises / problems
EOF
}

run_step() {  # name body-function kind args...
  local name="$1" fn="$2" kind="$3"; shift 3
  start_run "$name"
  local t0=$SECONDS
  # Log through a process substitution, not a pipeline, so that set -e stays active inside the step
  # (in a pipeline that is tested with if/||, bash ignores -e in the whole step).
  exec 3>&1 4>&2
  exec > >(tee "$RUN/log.txt") 2>&1
  echo "== $RUN_ID  $(date -u +%FT%TZ)"
  "$fn" "$@"
  exec 1>&3 2>&4 3>&- 4>&-
  finish_metrics "$kind" "$((SECONDS - t0))"
  echo "run E-B5-03: $name done -> $RUN"
}

# ------------------------------------------------------------------ steps
DET_NOTE="TATR detection classes 'table' and 'table rotated' are both scored as GloSAT 'table'. GloSAT's own table-detection numbers use P/R/F1 at IoU 0.1 (repo README, eval_ICDAR.py); COCO mAP is this pack's primary metric. Input: MaxResize(800) as src/inference.py."
STR_NOTE="Structure is run on ground-truth table crops (GloSAT 'table provided' setting). The GriTS ground truth comes from GloSAT cell boxes with the row/column grid rebuilt from geometry (prepare_glosat.py, edge tolerance $EDGE_TOL px); GloSAT has no projected-row-header label and no cell text, so GriTS_Con is not reported. GloSAT's own metrics (cTDaR weighted-average F1 over IoU 0.6-0.9, row/col F1) are computed with its scripts as a secondary view."

step_det_zeroshot() {
  write_config method=tatr-det-pubtables1m-v1.0 "weights=huggingface.co/bsmock/tatr-pubtables1m-v1.0@$REV_V10 pubtables1m_detection_detr_r18.pth" \
    input_size="MaxResize 800 (src/inference.py)" scorer="experiments/E-B2-02/eval_coco.py" training=none
  write_notes "Method: released TATR detection weights (PubTables-1M), zero-shot." "" "- $DET_NOTE"
  score_detection "$W_DET" tatr-det-pubtables1m-v1.0
}

step_str_zeroshot() {  # model
  local m="$1" w; w="$(str_weights "$m")"; [[ -f "$w" ]] || die "weights for $m missing ($w); run setup.sh with STR_MODELS including $m"
  local pad; pad="$(str_pad "$m")"
  write_config method="tatr-str-$m" weights="$w" crop_pad_px="$pad" input_size="MaxResize 1000 (src/inference.py)" \
    scorer="table-transformer src/grits.py via score_grits.py" class_thresholds=0.5 training=none
  write_notes "Method: released TATR structure weights $m, zero-shot, crop margin $pad px." "" "- $STR_NOTE"
  score_structure "$w" "tatr-str-$m" "$pad"
}

train_tatr() {  # data_type init_weights
  local dt="$1" init="$2" sub; sub=$([[ $dt == detection ]] && echo det || echo str)
  CK="$CKPT_ROOT/$RUN_ID"; mkdir -p "$CK"
  [[ -e "$CK/model_$EPOCHS.pth" ]] && die "$CK/model_$EPOCHS.pth exists; move it away"
  # Command from the table-transformer README ("Model Training", "Fine-tuning and Other Model Training Scenarios").
  printf 'cd %q && ' "$TATR_SRC/src" >> "$RUN/command.txt"
  (cd "$TATR_SRC/src" && cmd "$PYE" main.py --data_type "$dt" --config_file "${dt}_config.json" \
      --data_root_dir "$PREP/tatr_$sub" --model_load_path "$init" --load_weights_only \
      --model_save_dir "$CK" --epochs "$EPOCHS" --checkpoint_freq "$EPOCHS" --num_workers "$NUM_WORKERS" \
      --device cuda "${TRAIN_LIMIT[@]}") 2>&1 | tee "$CK/train.log"   # pipefail + set -e stop on failure
  [[ -f "$CK/model_$EPOCHS.pth" ]] || die "expected checkpoint $CK/model_$EPOCHS.pth not written"
  "$PYE" -I "$HERE/runinfo.py" epochs "$CK/train.log" "$RUN/train_epochs.json"
  cp "$TATR_SRC/src/${dt}_config.json" "$RUN/"
}

step_det_ft() {
  write_config method=tatr-det-ft-glosat init="huggingface.co/bsmock/tatr-pubtables1m-v1.0@$REV_V10 pubtables1m_detection_detr_r18.pth" \
    epochs="$EPOCHS" training_config="src/detection_config.json (lr 5e-5, lr_backbone 1e-5, batch 2, lr_drop 1, lr_gamma 0.9, seed 42)" \
    num_workers="$NUM_WORKERS" train_split="Train minus seeded val (splits.json)" checkpoint_scored="model_$EPOCHS.pth (last epoch)" \
    scorer="experiments/E-B2-02/eval_coco.py"
  write_notes "Method: TATR detection fine-tuned on GloSAT train from the PubTables-1M weights, $EPOCHS epochs." \
    "Val (for the trainer's per-epoch AP only) = seeded 10% of the official Train folder; the last epoch is scored." "- $DET_NOTE"
  train_tatr detection "$W_DET"
  score_detection "$CK/model_$EPOCHS.pth" tatr-det-ft-glosat
}

step_str_ft() {
  local w; w="$(str_weights "$STR_INIT")"; [[ -f "$w" ]] || die "init weights $STR_INIT missing ($w)"
  write_config method="tatr-str-ft-glosat-from-$STR_INIT" init="$w" epochs="$EPOCHS" crop_pad_px=10 \
    training_config="src/structure_config.json (lr 5e-5, lr_backbone 1e-5, batch 2, lr_drop 1, lr_gamma 0.9, seed 42)" \
    num_workers="$NUM_WORKERS" train_data="Fine cells, table crops with 40 px margin (TightAnnotationCrop 10/30 px in training)" \
    checkpoint_scored="model_$EPOCHS.pth (last epoch)"
  write_notes "Method: TATR structure fine-tuned on GloSAT train (Fine cells) from $STR_INIT, $EPOCHS epochs." \
    "Val = seeded 10% of the official Train folder (trainer's own per-epoch AP only); the last epoch is scored." "- $STR_NOTE"
  train_tatr structure "$w"
  score_structure "$CK/model_$EPOCHS.pth" "tatr-str-ft-glosat-from-$STR_INIT" 10
}

for s in $STEPS; do
  case "$s" in
    det-zeroshot) run_step tatr-det-pub1m-glosat step_det_zeroshot detection ;;
    str-zeroshot) for m in $STR_MODELS; do run_step "tatr-str-$m-glosat" step_str_zeroshot structure "$m"; done ;;
    det-ft)       run_step tatr-det-ft-glosat step_det_ft detection ;;
    str-ft)       run_step "tatr-str-ft-$STR_INIT-glosat" step_str_ft structure ;;
    *) die "unknown step $s (det-zeroshot str-zeroshot det-ft str-ft)" ;;
  esac
done
echo "run E-B5-03: all steps done ($STEPS)"
