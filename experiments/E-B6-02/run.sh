#!/usr/bin/env bash
# E-B6-02: grounding prompt on general VLMs (Qwen2.5-VL-7B-Instruct, InternVL3-8B). See README.md.
#
#   MODEL=qwen GPU_ID=2 TARGET=probe bash run.sh                 # 60 probe pages -> runs/<date>-experimenter-vlm-grounding-probe
#   MODEL=qwen GPU_ID=2 TARGET=odb SUBSET=400 bash run.sh        # OmniDocBench v1.5 inference (SUBSET=0: all 1355 pages)
#   MODEL=qwen TARGET=odb-score SUBSET=400 bash run.sh           # convert + official toolkit layout scoring (CPU)
#   TARGET=odb-score-eb601 SUBSET=400 bash run.sh                # E-B6-01 parser predictions on the same pages
#   TARGET=report SUBSET=400 bash run.sh                         # rebuild probe and OmniDocBench tables from what exists
# Options: LIMIT (first N pages, smoke), BATCH (default 1), MAX_NEW_TOKENS (4096), RUN_DATE (default today),
#          QWEN_MIN_PIXELS / QWEN_MAX_PIXELS (512*28*28 / 2048*28*28), IVL_MAX_NUM (12 tiles),
#          SCORE_MODE=one|order for odb-score (order = sensitivity variant, files get suffix -order).
# Before each inference start the GPU must hold <= 1024 MiB and show 0 % utilisation, or the script stops.
set -euo pipefail
die() { echo "ERROR: $*" >&2; exit 1; }
: "${KB_ROOT:?set KB_ROOT}"; : "${DATA_ROOT:?set DATA_ROOT}"; : "${TARGET:?set TARGET=probe|odb|odb-score|odb-score-eb601|report}"
MODEL="${MODEL:-}"; GPU_ID="${GPU_ID:-}"; SUBSET="${SUBSET:-0}"; LIMIT="${LIMIT:-0}"; BATCH="${BATCH:-1}"
MAX_NEW_TOKENS="${MAX_NEW_TOKENS:-4096}"; RUN_DATE="${RUN_DATE:-$(date +%Y%m%d)}"
QWEN_MIN_PIXELS="${QWEN_MIN_PIXELS:-401408}"; QWEN_MAX_PIXELS="${QWEN_MAX_PIXELS:-1605632}"; IVL_MAX_NUM="${IVL_MAX_NUM:-12}"
PACK="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export HF_HOME="$DATA_ROOT/_hf_home" HF_HUB_OFFLINE=1 PIP_NO_CACHE_DIR=1 TMPDIR="$DATA_ROOT/_tmp" OMP_NUM_THREADS=8
PY="$DATA_ROOT/_envs/e-b6-02/bin/python"; PY_O="$DATA_ROOT/_envs/omnidocbench/bin/python"
ODB_SRC="$DATA_ROOT/_src/OmniDocBench"; D="$DATA_ROOT/_work/E-B6-02/odb/omnidocbench/raw/v1_5"
WROOT="$DATA_ROOT/_work/E-B6-02"
PROBE_RUN="$KB_ROOT/runs/${RUN_DATE}-experimenter-vlm-grounding-probe"
ODB_RUN="$KB_ROOT/runs/${RUN_DATE}-experimenter-vlm-grounding-omnidocbench"
SUF=""; [ "$LIMIT" -gt 0 ] && SUF="-smoke$LIMIT"
ODB_WORK="$WROOT/odb-preds$SUF"
[ "$LIMIT" -gt 0 ] && ODB_RUN="${ODB_RUN}${SUF}"
case "$MODEL" in
  qwen) W="$DATA_ROOT/_weights/Qwen2.5-VL-7B-Instruct"; MARGS=(--min-pixels "$QWEN_MIN_PIXELS" --max-pixels "$QWEN_MAX_PIXELS") ;;
  internvl) W="$DATA_ROOT/_weights/InternVL3-8B"; MARGS=(--max-num "$IVL_MAX_NUM") ;;
  "") case "$TARGET" in report|odb-score-eb601) ;; *) die "set MODEL=qwen|internvl" ;; esac ;;
  *) die "unknown MODEL $MODEL" ;;
esac

gpu_guard() {
  local i used util
  for i in 1 2 3; do
    IFS=', ' read -r used util < <(nvidia-smi -i "$GPU_ID" --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits)
    echo "[gpu-guard] GPU $GPU_ID: ${used} MiB used, ${util} % util"
    if [ "$used" -gt 1024 ] || [ "$util" -gt 0 ]; then
      nvidia-smi -i "$GPU_ID" --query-compute-apps=pid,process_name,used_memory --format=csv
      die "GPU $GPU_ID is busy; not sharing it"
    fi
    sleep 1
  done
}

record_env() {  # run_dir
  { echo "######## $(date -Is) MODEL=$MODEL TARGET=$TARGET"; echo "## host"; hostname
    echo "## nvidia-smi header"; nvidia-smi | sed -n 1,4p
    echo "## GPU"; nvidia-smi -i "$GPU_ID" --query-gpu=index,name,memory.total,driver_version --format=csv
    echo "## kb repo commit"; git -C "$KB_ROOT" rev-parse HEAD; git -C "$KB_ROOT" status --short experiments/E-B6-02
    echo "## weights"; cat "$W/.pinned_revision"
    echo "## venv $DATA_ROOT/_envs/e-b6-02 (layered on _envs/e-b2-04-doclayout-yolo via .pth)"; "$PY" --version
    "$PY" -c "import torch, transformers, qwen_vl_utils, accelerate, PIL; print('torch', torch.__version__, 'cuda', torch.version.cuda, 'transformers', transformers.__version__, 'accelerate', accelerate.__version__, 'pillow', PIL.__version__)"
    "$PY" -m pip freeze 2>/dev/null | grep -iE "^(torch|torchvision|transformers|accelerate|qwen|tokenizers|safetensors|einops|timm|av|numpy|pillow|huggingface)" || true
  } >> "$1/env.txt" 2>&1
}

write_config() {  # run_dir pages_desc
  "$PY" - "$1" "$2" <<EOF
import sys, yaml, os
sys.path.insert(0, "$PACK")
import prompts, convert_odb
rd, pages = sys.argv[1:3]
cfg = {"experiment": "E-B6-02", "tier": "T2", "machine": "DGX, one A100 40 GB (GPU ${GPU_ID:-2})", "pages": pages,
       "models": {
         "qwen": {"weights": "Qwen/Qwen2.5-VL-7B-Instruct@cc594898137f460bfe9f0759e9844b3ce807cfb5", "dtype": "bfloat16",
                  "attn": "sdpa", "class": "Qwen2_5_VLForConditionalGeneration", "min_pixels": int("$QWEN_MIN_PIXELS"),
                  "max_pixels": int("$QWEN_MAX_PIXELS"), "coords": "absolute pixels of the resized input (image_grid_thw*14)"},
         "internvl": {"weights": "OpenGVLab/InternVL3-8B@853e3a797a661694b1b8ece0cb72dc2b23e3dac9", "dtype": "bfloat16",
                      "attn": "eager vision (no flash-attn installed)", "class": "AutoModel trust_remote_code",
                      "tiles": "448 px, dynamic_preprocess max_num ${IVL_MAX_NUM} + thumbnail", "coords": "0-1000 of image width/height"}},
       "decoding": {"do_sample": False, "max_new_tokens": int("$MAX_NEW_TOKENS"), "batch_size": int("$BATCH")},
       "prompt_id": prompts.PROMPT_ID, "labels": prompts.LABELS,
       "prompts": {"qwen_system": prompts.QWEN_SYSTEM, "qwen_user": prompts.QWEN_PROMPT, "internvl_user": prompts.INTERNVL_PROMPT},
       "parsing": "parse_vlm.py (status ok / salvaged / empty / unparsable; clip, drop degenerate; 'label: [box]' line salvage)",
       "label_synonyms": convert_odb.SYNONYMS, "score_per_box": 1.0,
       "post_processing": "exact duplicate (class, box) dropped; bare caption/footnote resolved by nearest table vs figure (E-B6-01 rule)"}
if "omnidocbench" in rd:
    cfg["dataset"] = {"name": "OmniDocBench", "version": "v1.5", "hf_revision": "91fe284bbfacfa687959ae3eb00846ca852aa907",
                      "restored_from": "Drive catalogue ds-omnidocbench"}
    cfg["toolkit"] = {"commit": "59b103c4b47d3a01fada83491585d6512a40c0bc", "task": "detection_eval / COCODet (mmeval, maxDets 100)",
                      "config": "experiments/E-B6-01/layout_detection.yaml"}
yaml.safe_dump(cfg, open(os.path.join(rd, "config.yaml"), "w"), sort_keys=False, allow_unicode=True, width=120)
EOF
}

case "$TARGET" in
probe)
  [ -n "$GPU_ID" ] || die "set GPU_ID"
  RD="$PROBE_RUN"; WK="$WROOT/probe/$MODEL"; mkdir -p "$RD/examples" "$WK"
  exec > >(tee -a "$RD/log.txt") 2>&1
  echo "# $(date -Is) MODEL=$MODEL TARGET=probe GPU_ID=$GPU_ID BATCH=$BATCH MAX_NEW_TOKENS=$MAX_NEW_TOKENS bash $PACK/run.sh" >> "$RD/command.txt"
  record_env "$RD"; write_config "$RD" "probe/ (60 pages, manifest sha256 $(sha256sum "$KB_ROOT/probe/manifest.csv" | cut -c1-64))"
  python3 "$PACK/select_pages.py" probe --manifest "$KB_ROOT/probe/manifest.csv" --probe-dir "$KB_ROOT/probe" --out "$WK/pages.tsv"
  gpu_guard
  T0=$(date +%s)
  CUDA_VISIBLE_DEVICES="$GPU_ID" "$PY" "$PACK/vlm_infer.py" --model "$MODEL" --weights "$W" --pages "$WK/pages.tsv" \
    --out-dir "$WK" --batch-size "$BATCH" --max-new-tokens "$MAX_NEW_TOKENS" "${MARGS[@]}"
  echo "=== $(date -Is) $MODEL probe done: $(( $(date +%s) - T0 )) s wall including model load"
  "$PY" "$PACK/probe_report.py" --work "$WROOT/probe" --manifest "$KB_ROOT/probe/manifest.csv" --probe-dir "$KB_ROOT/probe" --run-dir "$RD"
  ;;
odb)
  [ -n "$GPU_ID" ] || die "set GPU_ID"
  [ -f "$D/OmniDocBench.json" ] || die "OmniDocBench missing; PART=odb SKIP_TOOLKIT=1 bash setup.sh"
  RD="$ODB_RUN"; WK="$ODB_WORK/$MODEL"; mkdir -p "$RD" "$WK"
  exec > >(tee -a "$RD/log.txt") 2>&1
  echo "# $(date -Is) MODEL=$MODEL TARGET=odb GPU_ID=$GPU_ID SUBSET=$SUBSET LIMIT=$LIMIT BATCH=$BATCH MAX_NEW_TOKENS=$MAX_NEW_TOKENS bash $PACK/run.sh" >> "$RD/command.txt"
  python3 "$PACK/select_pages.py" odb --gt-json "$D/OmniDocBench.json" --images-dir "$D/images" --subset "$SUBSET" \
    --limit "$LIMIT" --out "$ODB_WORK/pages.tsv" --gt-out "$ODB_WORK/gt.json"
  N=$(wc -l < "$ODB_WORK/pages.tsv")
  DESC="OmniDocBench v1.5: $N pages"; [ "$SUBSET" -gt 0 ] && DESC="$DESC (fixed random subset of $SUBSET, seed 0, stratified by data_source)"
  record_env "$RD"; write_config "$RD" "$DESC"
  gpu_guard
  ( while true; do nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -i "$GPU_ID" >> "$WK/gpu_mem_samples.txt" 2>/dev/null || true; sleep 10; done ) &
  SAMPLER=$!; trap 'kill $SAMPLER 2>/dev/null || true' EXIT
  T0=$(date +%s)
  CUDA_VISIBLE_DEVICES="$GPU_ID" "$PY" "$PACK/vlm_infer.py" --model "$MODEL" --weights "$W" --pages "$ODB_WORK/pages.tsv" \
    --out-dir "$WK" --batch-size "$BATCH" --max-new-tokens "$MAX_NEW_TOKENS" "${MARGS[@]}"
  echo "=== $(date -Is) $MODEL OmniDocBench inference done: $(( $(date +%s) - T0 )) s wall including model load"
  ;;
odb-score)
  # SCORE_MODE=one (main: every box 1.0) or order (sensitivity: score = 1/(1+output index)); files get suffix -order
  [ -x "$PY_O" ] || die "toolkit venv missing; PART=odb bash setup.sh"
  SCORE_MODE="${SCORE_MODE:-one}"; TAG="$MODEL"; [ "$SCORE_MODE" = "order" ] && TAG="${MODEL}-order"
  RD="$ODB_RUN"; WK="$ODB_WORK/$MODEL"; mkdir -p "$RD"
  exec > >(tee -a "$RD/log.txt") 2>&1
  echo "# $(date -Is) MODEL=$MODEL TARGET=odb-score SCORE_MODE=$SCORE_MODE SUBSET=$SUBSET LIMIT=$LIMIT bash $PACK/run.sh" >> "$RD/command.txt"
  LJ="$WK/${TAG}_layout_omnidocbench.json"
  python3 "$PACK/convert_odb.py" --gt-json "$ODB_WORK/gt.json" --raw-dir "$WK/raw" --layout-out "$LJ" --score-mode "$SCORE_MODE" \
    --stats-out "$RD/conversion_stats_${TAG}.json" --per-page-out "$WK/per_page.jsonl"
  sed -e "s#@GT_JSON@#$ODB_WORK/gt.json#" -e "s#@PRED_JSON@#$LJ#" "$KB_ROOT/experiments/E-B6-01/layout_detection.yaml" > "$RD/layout_detection_${TAG}.yaml"
  "$PY_O" "$KB_ROOT/experiments/E-B6-01/odb_layout_eval.py" --odb-dir "$ODB_SRC" --config "$RD/layout_detection_${TAG}.yaml" \
    --out "$RD/layout_metrics_${TAG}.json" 2>&1 | grep -v "^detect_matrix" || true
  [ -s "$RD/layout_metrics_${TAG}.json" ] || die "scoring failed"
  ;;
odb-score-eb601)
  # Re-score the E-B6-01 parser layout predictions on the same pages (only needed for a subset run).
  # Files: $WROOT/eb601-preds/<parser>_layout_omnidocbench.json, restored from Drive (README, "Data and scoring").
  [ -x "$PY_O" ] || die "toolkit venv missing; PART=odb bash setup.sh"
  RD="$ODB_RUN"; mkdir -p "$RD"
  exec > >(tee -a "$RD/log.txt") 2>&1
  echo "# $(date -Is) TARGET=odb-score-eb601 SUBSET=$SUBSET LIMIT=$LIMIT bash $PACK/run.sh" >> "$RD/command.txt"
  for P in paddleocrvl glmocr mineru dots; do
    LJ="$WROOT/eb601-preds/${P}_layout_omnidocbench.json"
    [ -f "$LJ" ] || { echo "skip $P: $LJ missing"; continue; }
    sed -e "s#@GT_JSON@#$ODB_WORK/gt.json#" -e "s#@PRED_JSON@#$LJ#" "$KB_ROOT/experiments/E-B6-01/layout_detection.yaml" > "$RD/layout_detection_eb601-${P}.yaml"
    "$PY_O" "$KB_ROOT/experiments/E-B6-01/odb_layout_eval.py" --odb-dir "$ODB_SRC" --config "$RD/layout_detection_eb601-${P}.yaml" \
      --out "$RD/layout_metrics_eb601-${P}.json" --split-by "" 2>&1 | grep -v "^detect_matrix" || true
  done
  ;;
report)
  [ -d "$WROOT/probe" ] && python3 "$PACK/probe_report.py" --work "$WROOT/probe" --manifest "$KB_ROOT/probe/manifest.csv" \
    --probe-dir "$KB_ROOT/probe" --run-dir "$PROBE_RUN" || true
  [ -d "$ODB_RUN" ] && python3 "$PACK/odb_report.py" --run-dir "$ODB_RUN" --work "$ODB_WORK" --kb-root "$KB_ROOT" || true
  ;;
*) die "unknown TARGET $TARGET" ;;
esac
