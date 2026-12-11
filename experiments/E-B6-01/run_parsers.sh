#!/usr/bin/env bash
# E-B6-01 part 2: layout stage of MinerU2.5 / dots.ocr / GLM-OCR on OmniDocBench v1.5, scored like the
# PaddleOCR-VL run (official v1_5 detection_eval, COCODet). Layout only: no end-to-end parsing.
#   PARSER=mineru|dots|glmocr  (required)
#   GPU_ID=0   LIMIT=0 (all 1355 pages) or N (first N GT pages, run id gets -smokeN)
#   RESUME=1 RUN_ID=...   continue a run (pages with a raw JSON are skipped)
#   BATCH=8 (mineru, glmocr)   DOTS_ATTN=flash_attention_2|sdpa   DOTS_MAX_NEW_TOKENS=8192
set -euo pipefail
die() { echo "ERROR: $*" >&2; exit 1; }
: "${KB_ROOT:?}"; : "${DATA_ROOT:?}"; : "${PARSER:?set PARSER=mineru|dots|glmocr}"
GPU_ID="${GPU_ID:-0}"; LIMIT="${LIMIT:-0}"; RESUME="${RESUME:-0}"; BATCH="${BATCH:-8}"
DOTS_ATTN="${DOTS_ATTN:-flash_attention_2}"; DOTS_MAX_NEW_TOKENS="${DOTS_MAX_NEW_TOKENS:-8192}"
PACK_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export HF_HOME="$DATA_ROOT/_hf_home" HF_HUB_OFFLINE=1
case "$PARSER" in
  mineru) ENV="$DATA_ROOT/_envs/vlm-parser-hf5"; WEIGHTS="$DATA_ROOT/_weights/MinerU2.5-2509-1.2B"; SLUG=mineru2-5
          DESC="MinerU2.5-2509-1.2B Stage I (layout_detect), mineru-vl-utils 2.0.10, transformers back end" ;;
  dots)   ENV="$DATA_ROOT/_envs/vlm-parser-dots"; WEIGHTS="$DATA_ROOT/_weights/DotsOCR"; SLUG=dots-ocr
          DESC="dots.ocr, prompt_layout_only_en, HF transformers 4.51.3, greedy, attn $DOTS_ATTN" ;;
  glmocr) ENV="$DATA_ROOT/_envs/vlm-parser-hf5"; WEIGHTS="$DATA_ROOT/_weights/PP-DocLayoutV3_safetensors"; SLUG=glm-ocr
          DESC="GLM-OCR 0.1.5 layout stage (PP-DocLayoutV3, GLM-OCR defaults and post-processing)" ;;
  *) die "unknown PARSER $PARSER" ;;
esac
PY_P="$ENV/bin/python"; PY_O="$DATA_ROOT/_envs/omnidocbench/bin/python"
ODB_DIR="$DATA_ROOT/_src/OmniDocBench"; DATA_DIR="$DATA_ROOT/omnidocbench/raw/v1_5"
[ -x "$PY_P" ] && [ -x "$PY_O" ] || die "venvs missing; run setup_parsers.sh"
[ -f "$WEIGHTS/.pinned_revision" ] || die "weights missing in $WEIGHTS; run setup_parsers.sh"
[ -f "$DATA_DIR/OmniDocBench.json" ] || die "OmniDocBench data missing; run setup_parsers.sh"

if [ -z "${RUN_ID:-}" ]; then
  RUN_ID="$(date +%Y%m%d)-experimenter-${SLUG}-omnidocbench"
  [ "$LIMIT" -gt 0 ] && RUN_ID="${RUN_ID}-smoke${LIMIT}"
fi
RUN_DIR="$KB_ROOT/runs/$RUN_ID"; PRED_DIR="$DATA_ROOT/omnidocbench/preds/$RUN_ID"
[ "$RESUME" = "1" ] && [ ! -d "$RUN_DIR" ] && die "RESUME=1 but $RUN_DIR does not exist; set RUN_ID"
[ -d "$RUN_DIR" ] && [ "$RESUME" != "1" ] && die "$RUN_DIR exists; set RESUME=1 or move it away"
mkdir -p "$RUN_DIR/examples" "$PRED_DIR"
exec > >(tee -a "$RUN_DIR/log.txt") 2>&1
echo "=== $(date -Is) E-B6-01 $PARSER run $RUN_ID on GPU $GPU_ID (LIMIT=$LIMIT)"
CMD_FILE="$RUN_DIR/command.txt"
run() { printf '%q ' "$@" >> "$CMD_FILE"; echo >> "$CMD_FILE"; "$@"; }
echo "# $(date -Is) PARSER=$PARSER GPU_ID=$GPU_ID LIMIT=$LIMIT BATCH=$BATCH DOTS_ATTN=$DOTS_ATTN DOTS_MAX_NEW_TOKENS=$DOTS_MAX_NEW_TOKENS" >> "$CMD_FILE"

GT_JSON="$DATA_DIR/OmniDocBench.json"
if [ "$LIMIT" -gt 0 ]; then
  GT_JSON="$PRED_DIR/gt_first${LIMIT}.json"
  "$PY_O" -c "import json,sys; d=json.load(open(sys.argv[1])); json.dump(d[:int(sys.argv[2])], open(sys.argv[3],'w'), ensure_ascii=False)" \
    "$DATA_DIR/OmniDocBench.json" "$LIMIT" "$GT_JSON"
fi

{ echo "## date"; date -Is; echo "## host"; hostname
  echo "## nvidia-smi header"; nvidia-smi | sed -n 1,12p
  echo "## kb repo commit"; git -C "$KB_ROOT" rev-parse HEAD
  echo "## OmniDocBench toolkit commit"; git -C "$ODB_DIR" rev-parse HEAD
  echo "## weights"; cat "$WEIGHTS/.pinned_revision"
  echo "## parser venv $ENV"; "$PY_P" --version; "$PY_P" -m pip freeze
  echo "## toolkit venv"; "$PY_O" -m pip freeze; } > "$RUN_DIR/env.txt" 2>&1

"$PY_O" - "$RUN_DIR/config.yaml" "$PARSER" <<EOF
import sys, yaml, importlib.util
spec = importlib.util.spec_from_file_location("c", "$PACK_DIR/convert_parsers.py")
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
m = {k: (list(v) if isinstance(v, tuple) else v) for k, v in c.MAPS[sys.argv[2]].items()}
cfg = {"experiment": "E-B6-01", "part": "2 (more parsers, layout stage only)", "tier": "T2", "machine": "DGX",
       "gpu_id": "$GPU_ID", "parser": sys.argv[2], "method": "$DESC", "weights": open("$WEIGHTS/.pinned_revision").read().strip(),
       "batch": int("$BATCH"), "dots_attn": "$DOTS_ATTN", "dots_max_new_tokens": int("$DOTS_MAX_NEW_TOKENS"),
       "dataset": {"name": "OmniDocBench", "version": "v1.5", "hf_revision": "91fe284bbfacfa687959ae3eb00846ca852aa907",
                   "pages": "all 1355" if int("$LIMIT") == 0 else "first $LIMIT in OmniDocBench.json order"},
       "toolkit": {"commit": "59b103c4b47d3a01fada83491585d6512a40c0bc", "layout_task": "detection_eval / COCODet",
                   "layout_config": "layout_detection.yaml in this pack (same file as the PaddleOCR-VL run)"},
       "label_map_to_omnidocbench": m, "label_map_notes": c.__doc__}
yaml.safe_dump(cfg, open(sys.argv[1], "w"), sort_keys=False, allow_unicode=True)
EOF

nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader,nounits -i "$GPU_ID" > "$RUN_DIR/gpu_mem_baseline.csv"
( while true; do nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -i "$GPU_ID" >> "$PRED_DIR/gpu_mem_samples.txt" 2>/dev/null || true; sleep 5; done ) &
SAMPLER_PID=$!; trap 'kill $SAMPLER_PID 2>/dev/null || true' EXIT

export CUDA_VISIBLE_DEVICES="$GPU_ID"
T0=$(date +%s)
run "$PY_P" "$PACK_DIR/parsers_infer.py" --parser "$PARSER" --gt-json "$GT_JSON" --images-dir "$DATA_DIR/images" \
  --out-dir "$PRED_DIR" --weights "$WEIGHTS" --batch-size "$BATCH" --attn "$DOTS_ATTN" --max-new-tokens "$DOTS_MAX_NEW_TOKENS"
T1=$(date +%s); kill $SAMPLER_PID 2>/dev/null || true
echo "inference wall time: $((T1 - T0)) s"

LAYOUT_JSON="$PRED_DIR/${PARSER}_layout_omnidocbench.json"
run "$PY_O" "$PACK_DIR/convert_parsers.py" --parser "$PARSER" --gt-json "$GT_JSON" --pred-dir "$PRED_DIR" \
  --layout-out "$LAYOUT_JSON" --stats-out "$RUN_DIR/conversion_stats.json"
sed -e "s#@GT_JSON@#$GT_JSON#" -e "s#@PRED_JSON@#$LAYOUT_JSON#" "$PACK_DIR/layout_detection.yaml" > "$RUN_DIR/layout_detection.yaml"
run "$PY_O" "$PACK_DIR/odb_layout_eval.py" --odb-dir "$ODB_DIR" --config "$RUN_DIR/layout_detection.yaml" --out "$RUN_DIR/layout_metrics.json"
run "$PY_O" "$PACK_DIR/visualize.py" --gt-json "$GT_JSON" --pred-json "$LAYOUT_JSON" \
  --layout-config "$RUN_DIR/layout_detection.yaml" --images-dir "$DATA_DIR/images" --out-dir "$RUN_DIR/examples" --n 3

"$PY_O" - "$RUN_DIR" "$PRED_DIR" "$PARSER" "$DESC" <<'EOF'
import json, os, sys
run_dir, pred_dir, parser, desc = sys.argv[1:5]
lay = json.load(open(os.path.join(run_dir, "layout_metrics.json")))
conv = json.load(open(os.path.join(run_dir, "conversion_stats.json")))
def pick(d):
    o = {"pages": d["pages"], "coco-map": d.get("bbox_mAP"), "coco-map-50": d.get("bbox_mAP_50"), "coco-map-75": d.get("bbox_mAP_75")}
    o["ap-per-class"] = {k[5:-10]: v for k, v in d.items() if k.startswith("bbox_") and k.endswith("_precision")}
    return o
times = {}
for l in open(os.path.join(pred_dir, "timings.jsonl")):
    t = json.loads(l); times[t["image"]] = t
ok = [t for t in times.values() if t["status"] == "success"]
f = os.path.join(pred_dir, "gpu_mem_samples.txt")
mem = [int(x) for x in open(f).read().split() if x.isdigit()] if os.path.exists(f) else []
base = open(os.path.join(run_dir, "gpu_mem_baseline.csv")).read().strip().split(",")
m = {"experiment": "E-B6-01", "parser": parser, "method": desc, "dataset": "OmniDocBench v1.5", "unit": "fraction (0-1)",
     "layout": {"all": pick(lay["all"]), "by_data_source": {k: pick(v) for k, v in lay.get("by_data_source", {}).items()}},
     "runtime": {"pages_predicted": len(ok), "pages_failed": len(times) - len(ok),
                 "gpu_seconds_total": round(sum(t["seconds"] for t in ok), 1),
                 "s_per_page_mean": round(sum(t["seconds"] for t in ok) / len(ok), 3) if ok else None},
     "gpu_memory_mib": {"baseline_used": int(base[0]), "total": int(base[1]), "peak_used_during_inference": max(mem) if mem else None},
     "conversion": {k: v for k, v in conv.items() if not isinstance(v, dict) or k in ("dots_parse", "unknown_labels")}}
json.dump(m, open(os.path.join(run_dir, "metrics.json"), "w"), indent=2)
L = m["layout"]["all"]
open(os.path.join(run_dir, "notes.md"), "w").write(f"""# E-B6-01 part 2: {parser} layout stage on OmniDocBench v1.5

## What was run
- {desc}; zero-shot, no training.
- Boxes mapped to the 10 OmniDocBench layout classes with the map in config.yaml (ours, not official) and scored
  with the OmniDocBench v1_5 toolkit `detection_eval` (COCODet), the same config as the PaddleOCR-VL run
  (runs/20261128-experimenter-paddleocrvl-omnidocbench). Layout only; no end-to-end parsing.

## Result (fractions)
- pages evaluated: {L['pages']}; layout mAP@[.5:.95] = {L['coco-map']}; mAP@.5 = {L['coco-map-50']}
- pages failed in inference: {m['runtime']['pages_failed']}; mean s/page: {m['runtime']['s_per_page_mean']}
- peak GPU memory used (MiB, whole GPU): {m['gpu_memory_mib']['peak_used_during_inference']}

## Surprises / problems
- (to fill in)
""")
print(json.dumps(L, indent=2))
EOF
echo "=== $(date -Is) done. Run folder: $RUN_DIR (large outputs: $PRED_DIR)"
