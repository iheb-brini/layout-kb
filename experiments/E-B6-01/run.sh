#!/usr/bin/env bash
# E-B6-01 run: PaddleOCR-VL (pipeline v1) on OmniDocBench v1.5, layout mAP + end-to-end metrics.
#
#   GPU_ID=0 bash run.sh                 # full run, 1355 pages, one GPU
#   GPU_ID=0 LIMIT=20 bash run.sh        # smoke test on the first 20 GT pages (separate run folder)
#
# Options (environment):
#   GPU_ID            physical GPU index (default 0); CUDA_VISIBLE_DEVICES is set to it
#   LIMIT             0 = all pages (default); N = first N pages in OmniDocBench.json order
#   LAYOUT_THRESHOLD  empty = pipeline default per-class thresholds (0.4-0.5); a number overrides all classes
#                     (UNVERIFIED that a single float replaces the per-class dict; doc: "Any value between 0-1")
#   SKIP_E2E          1 = skip the end-to-end evaluation
#   RESUME            1 = reuse an existing run folder and skip pages already predicted
#   RUN_ID            name of the run to resume (default: today's date + method + dataset); a RESUME
#                     after midnight needs it, or the date changes and a new, empty run starts
set -euo pipefail

die() { echo "ERROR: $*" >&2; exit 1; }
: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT}"
GPU_ID="${GPU_ID:-0}"
LIMIT="${LIMIT:-0}"
LAYOUT_THRESHOLD="${LAYOUT_THRESHOLD:-}"
SKIP_E2E="${SKIP_E2E:-0}"
RESUME="${RESUME:-0}"

PACK_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_PARSER="$DATA_ROOT/_envs/vlm-parser-paddleocr-vl"
ENV_ODB="$DATA_ROOT/_envs/omnidocbench"
PY_P="$ENV_PARSER/bin/python"
PY_O="$ENV_ODB/bin/python"
ODB_DIR="$DATA_ROOT/_src/OmniDocBench"
DATA_DIR="$DATA_ROOT/omnidocbench/raw/v1_5"
W_VL="$DATA_ROOT/_weights/PaddleOCR-VL"
W_LAYOUT="$DATA_ROOT/_weights/PP-DocLayoutV2"

[ -x "$PY_P" ] || die "parser venv missing; run setup.sh"
[ -x "$PY_O" ] || die "toolkit venv missing; run setup.sh"
[ -f "$DATA_DIR/OmniDocBench.json" ] || die "dataset missing in $DATA_DIR; see setup.sh section 4 (licence gate)"
[ -f "$W_VL/model.safetensors" ] || die "PaddleOCR-VL weights missing; run setup.sh"
[ -f "$W_LAYOUT/inference.pdiparams" ] || die "PP-DocLayoutV2 weights missing; run setup.sh"
[ -f "$ODB_DIR/task/detection_eval.py" ] || die "toolkit checkout missing; run setup.sh"

if [ -z "${RUN_ID:-}" ]; then
  RUN_ID="$(date +%Y%m%d)-experimenter-paddleocrvl-omnidocbench"
  [ "$LIMIT" -gt 0 ] && RUN_ID="${RUN_ID}-smoke${LIMIT}"
fi
[ "$RESUME" = "1" ] && [ ! -d "$KB_ROOT/runs/$RUN_ID" ] && die "RESUME=1 but runs/$RUN_ID does not exist; set RUN_ID"
RUN_DIR="$KB_ROOT/runs/$RUN_ID"
PRED_DIR="$DATA_ROOT/omnidocbench/preds/$RUN_ID"      # large outputs stay outside the repository
if [ -d "$RUN_DIR" ] && [ "$RESUME" != "1" ]; then
  die "$RUN_DIR exists; set RESUME=1 to continue it or move it away"
fi
mkdir -p "$RUN_DIR/examples" "$PRED_DIR"
exec > >(tee -a "$RUN_DIR/log.txt") 2>&1
echo "=== $(date -Is) E-B6-01 run $RUN_ID on GPU $GPU_ID (LIMIT=$LIMIT)"

CMD_FILE="$RUN_DIR/command.txt"
run() {  # record the exact command, then run it
  printf '%q ' "$@" >> "$CMD_FILE"; echo >> "$CMD_FILE"
  "$@"
}
echo "# $(date -Is)  cwd=$PWD  GPU_ID=$GPU_ID LIMIT=$LIMIT LAYOUT_THRESHOLD=$LAYOUT_THRESHOLD SKIP_E2E=$SKIP_E2E" >> "$CMD_FILE"
echo "# entry: bash $PACK_DIR/run.sh" >> "$CMD_FILE"

# ------------------------------------------------------------------ GT (subset for smoke runs)
GT_JSON="$DATA_DIR/OmniDocBench.json"
if [ "$LIMIT" -gt 0 ]; then
  GT_JSON="$PRED_DIR/gt_first${LIMIT}.json"
  "$PY_O" -c "import json,sys; d=json.load(open(sys.argv[1])); json.dump(d[:int(sys.argv[2])], open(sys.argv[3],'w'), ensure_ascii=False)" \
    "$DATA_DIR/OmniDocBench.json" "$LIMIT" "$GT_JSON"
fi

# ------------------------------------------------------------------ env.txt
{
  echo "## date"; date -Is
  echo "## host"; hostname
  echo "## nvidia-smi header"; nvidia-smi | sed -n 1,12p  # not head: SIGPIPE (exit 141) under pipefail
  echo "## kb repo commit"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
  echo "## OmniDocBench toolkit commit"; git -C "$ODB_DIR" rev-parse HEAD
  echo "## weights"; cat "$W_VL/.pinned_revision" "$W_LAYOUT/.pinned_revision" 2>/dev/null || true
  echo "## parser venv: $ENV_PARSER"; "$PY_P" --version; "$PY_P" -m pip freeze
  echo "## toolkit venv: $ENV_ODB"; "$PY_O" --version; "$PY_O" -m pip freeze
} > "$RUN_DIR/env.txt" 2>&1

# ------------------------------------------------------------------ config.yaml
"$PY_O" - "$RUN_DIR/config.yaml" <<EOF
import sys, yaml, importlib.util
spec = importlib.util.spec_from_file_location("conv", "$PACK_DIR/convert_to_omnidocbench.py")
conv = importlib.util.module_from_spec(spec); spec.loader.exec_module(conv)
cfg = {
  "experiment": "E-B6-01", "tier": "T2", "machine": "DGX", "gpu_id": "$GPU_ID",
  "parser": {"name": "PaddleOCR-VL", "paper": "arXiv:2510.14528", "pipeline_version": "v1",
             "paddleocr": "3.7.0", "paddlepaddle_gpu": "3.2.1", "vl_rec_backend": "native (pipeline default)",
             "vl_weights": "PaddlePaddle/PaddleOCR-VL@dae2996584399c9fb7eabfeecf8acd2c7cae95b7",
             "layout_weights": "PaddlePaddle/PP-DocLayoutV2@b73668227b14316a38f8b345d6b474e4f1f0b84d",
             "layout_threshold": "$LAYOUT_THRESHOLD" or "pipeline default (PaddleX configs/pipelines/PaddleOCR-VL.yaml)",
             "use_doc_orientation_classify": False, "use_doc_unwarping": False},
  "dataset": {"name": "OmniDocBench", "version": "v1.5", "hf_revision": "91fe284bbfacfa687959ae3eb00846ca852aa907",
              "pages": "all 1355" if int("$LIMIT") == 0 else "first $LIMIT in OmniDocBench.json order"},
  "toolkit": {"repo": "opendatalab/OmniDocBench", "commit": "59b103c4b47d3a01fada83491585d6512a40c0bc",
              "layout_task": "detection_eval / COCODet (mmeval COCODetection, bbox, classwise)",
              "layout_config": "layout_detection.yaml in this pack (official v1_5 file, loader detection_dataset)",
              "e2e_config": "end2end.yaml in this pack (official v1_5 file without CDM)", "e2e_run": "$SKIP_E2E" != "1"},
  "prediction_boxes": "layout_det_res.boxes (layout stage output, before the VLM)",
  "label_map_pp_doclayoutv2_to_omnidocbench": conv.LABEL_MAP,
  "label_map_notes": "CAPTION: figure_title -> table_caption if the nearest table is nearer than the nearest figure, else figure_caption. FOOTNOTE: vision_footnote -> table_footnote if nearer a table, else dropped.",
}
yaml.safe_dump(cfg, open(sys.argv[1], "w"), sort_keys=False, allow_unicode=True)
EOF

# ------------------------------------------------------------------ GPU memory sampler
nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader,nounits -i "$GPU_ID" > "$RUN_DIR/gpu_mem_baseline.csv"
( while true; do
    nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -i "$GPU_ID" >> "$PRED_DIR/gpu_mem_samples.txt" 2>/dev/null || true
    sleep 5
  done ) &
SAMPLER_PID=$!
trap 'kill $SAMPLER_PID 2>/dev/null || true' EXIT

# ------------------------------------------------------------------ 1. inference (GPU)
export CUDA_VISIBLE_DEVICES="$GPU_ID"
export PADDLE_PDX_CACHE_HOME="$DATA_ROOT/_weights/paddlex_cache"   # PaddleX cache dir (paddlex/utils/cache.py)
export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True                 # local model dirs are given (official_models.py)
THR_ARGS=()
[ -n "$LAYOUT_THRESHOLD" ] && THR_ARGS=(--layout-threshold "$LAYOUT_THRESHOLD")
T0=$(date +%s)
run "$PY_P" "$PACK_DIR/paddleocrvl_infer.py" \
  --gt-json "$GT_JSON" --images-dir "$DATA_DIR/images" --out-dir "$PRED_DIR" \
  --vl-model-dir "$W_VL" --layout-model-dir "$W_LAYOUT" --pipeline-version v1 \
  --device gpu:0 ${THR_ARGS[@]+"${THR_ARGS[@]}"}
T1=$(date +%s)
kill $SAMPLER_PID 2>/dev/null || true
echo "inference wall time: $((T1 - T0)) s"
cp "$PRED_DIR/paddlex_pipeline_config.yaml" "$RUN_DIR/" 2>/dev/null || echo "WARNING: no paddlex_pipeline_config.yaml"

# ------------------------------------------------------------------ 2. convert (CPU)
LAYOUT_JSON="$PRED_DIR/paddleocrvl_layout_omnidocbench.json"
MD_DIR="$PRED_DIR/${RUN_ID}_md"
run "$PY_O" "$PACK_DIR/convert_to_omnidocbench.py" \
  --gt-json "$GT_JSON" --images-dir "$DATA_DIR/images" --pred-dir "$PRED_DIR" \
  --layout-out "$LAYOUT_JSON" --md-out "$MD_DIR" --stats-out "$RUN_DIR/conversion_stats.json"

# ------------------------------------------------------------------ 3. layout mAP (official toolkit)
sed -e "s#@GT_JSON@#$GT_JSON#" -e "s#@PRED_JSON@#$LAYOUT_JSON#" "$PACK_DIR/layout_detection.yaml" > "$RUN_DIR/layout_detection.yaml"
run "$PY_O" "$PACK_DIR/odb_layout_eval.py" --odb-dir "$ODB_DIR" \
  --config "$RUN_DIR/layout_detection.yaml" --out "$RUN_DIR/layout_metrics.json"

# ------------------------------------------------------------------ 4. end-to-end (official toolkit, no CDM)
E2E_JSON=""
if [ "$SKIP_E2E" != "1" ]; then
  sed -e "s#@GT_JSON@#$GT_JSON#" -e "s#@MD_DIR@#$MD_DIR#" "$PACK_DIR/end2end.yaml" > "$RUN_DIR/end2end.yaml"
  # pdf_validation.py writes ./result/<basename(prediction dir)>_quick_match_*.json relative to the cwd
  # (v1_5 task/end2end_run_eval.py), so it runs inside the checkout; outputs are moved out afterwards.
  echo "# next command runs with cwd=$ODB_DIR" >> "$CMD_FILE"
  ( cd "$ODB_DIR" && run "$PY_O" pdf_validation.py --config "$RUN_DIR/end2end.yaml" )
  SAVE="$(basename "$MD_DIR")_quick_match"
  mkdir -p "$PRED_DIR/e2e_result"
  mv "$ODB_DIR/result/${SAVE}"_* "$PRED_DIR/e2e_result/"
  E2E_JSON="$PRED_DIR/e2e_result/${SAVE}_metric_result.json"
  cp "$E2E_JSON" "$RUN_DIR/e2e_metric_result.json"
fi

# ------------------------------------------------------------------ 5. three example pages
run "$PY_O" "$PACK_DIR/visualize.py" --gt-json "$GT_JSON" --pred-json "$LAYOUT_JSON" \
  --layout-config "$RUN_DIR/layout_detection.yaml" --images-dir "$DATA_DIR/images" \
  --out-dir "$RUN_DIR/examples" --n 3

# ------------------------------------------------------------------ 6. metrics.json + notes.md
"$PY_O" - "$RUN_DIR" "$PRED_DIR" "$E2E_JSON" "$((T1 - T0))" <<'EOF'
import json, os, sys
run_dir, pred_dir, e2e_path, wall = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
lay = json.load(open(os.path.join(run_dir, "layout_metrics.json")))
conv = json.load(open(os.path.join(run_dir, "conversion_stats.json")))
def pick(d):
    out = {"pages": d["pages"], "coco-map": d.get("bbox_mAP"), "coco-map-50": d.get("bbox_mAP_50"),
           "coco-map-75": d.get("bbox_mAP_75")}
    out["ap-per-class"] = {k[len("bbox_"):-len("_precision")]: v for k, v in d.items()
                           if k.startswith("bbox_") and k.endswith("_precision")}
    return out
times = {}
for l in open(os.path.join(pred_dir, "timings.jsonl")):  # last status per image (RESUME may append)
    t = json.loads(l); times[t["image"]] = t
times = list(times.values())
ok = [t for t in times if t["status"] == "success"]
mem = [int(x) for x in open(os.path.join(pred_dir, "gpu_mem_samples.txt")).read().split() if x.isdigit()] \
      if os.path.exists(os.path.join(pred_dir, "gpu_mem_samples.txt")) else []
base = open(os.path.join(run_dir, "gpu_mem_baseline.csv")).read().strip().split(",")
m = {
  "experiment": "E-B6-01", "method": "PaddleOCR-VL (pipeline v1, layout stage PP-DocLayoutV2)",
  "dataset": "OmniDocBench v1.5", "unit": "fraction (0-1) for all values (mAP, AP, edit distance, TEDS)",
  "layout": {"all": pick(lay["all"]),
             "by_data_source": {k: pick(v) for k, v in lay.get("by_data_source", {}).items()}},
  "end2end": None,
  "runtime": {"pages_predicted": len(ok), "pages_failed": len(times) - len(ok),
              "inference_wall_s_this_call": wall,
              "s_per_page_mean": round(sum(t["seconds"] for t in ok) / len(ok), 3) if ok else None},
  "gpu_memory_mib": {"baseline_used": int(base[0]), "total": int(base[1].strip()),
                     "peak_used_during_inference": max(mem) if mem else None,
                     "note": "whole-GPU nvidia-smi samples every 5 s; includes other processes and allocator cache"},
  "conversion": {k: v for k, v in conv.items() if not isinstance(v, dict)},
}
if e2e_path and os.path.exists(e2e_path):
    e = json.load(open(e2e_path))
    g = lambda el, met, key: (((e.get(el) or {}).get("all") or {}).get(met) or {}).get(key)
    m["end2end"] = {
      "text-edit-distance": g("text_block", "Edit_dist", "ALL_page_avg"),
      "formula-edit-distance": g("display_formula", "Edit_dist", "ALL_page_avg"),
      "table-teds": g("table", "TEDS", "all"),
      "table-teds-structure-only": g("table", "TEDS_structure_only", "all"),
      "table-edit-distance": g("table", "Edit_dist", "ALL_page_avg"),
      "reading-order-edit-distance": g("reading_order", "Edit_dist", "ALL_page_avg"),
      "overall": None, "overall_note": "not computed: needs formula CDM, which this pack does not install",
      "toolkit_all": {el: v.get("all") for el, v in e.items()},
    }
json.dump(m, open(os.path.join(run_dir, "metrics.json"), "w"), indent=2)
L = m["layout"]["all"]
with open(os.path.join(run_dir, "notes.md"), "w") as f:
    f.write(f"""# E-B6-01 PaddleOCR-VL layout stage on OmniDocBench v1.5

## What was run
- PaddleOCR 3.7.0, pipeline_version v1 (PP-DocLayoutV2 + PaddleOCR-VL-0.9B), native backend, one GPU.
- Layout boxes = `layout_det_res` (layout stage, before the VLM), mapped to the 10 OmniDocBench layout classes
  with the map in config.yaml (ours, not official). Scored with the OmniDocBench v1_5 toolkit `detection_eval` (COCODet).
- End-to-end: toolkit `end2end_eval`, quick_match, without CDM.

## Result (fractions)
- pages evaluated: {L['pages']}; layout mAP@[.5:.95] = {L['coco-map']}; mAP@.5 = {L['coco-map-50']}
- pages failed in inference: {m['runtime']['pages_failed']}; mean s/page: {m['runtime']['s_per_page_mean']}
- peak GPU memory used (MiB, whole GPU): {m['gpu_memory_mib']['peak_used_during_inference']}

## Differences from the paper / toolkit defaults
- The toolkit's layout table in its README is on OmniDocBench v1.0; this run uses v1.5 (1355 pages).
- The PP-DocLayoutV2 -> OmniDocBench class map is our choice; captions are split into figure/table by proximity.
- Formula CDM and the leaderboard Overall are not computed.

## To fill in after the run
- Comparison with reported numbers (from read_paper leads only; none are entered here).
- Anything surprising (classes with AP near 0, pages that failed, memory peaks).
""")
print(json.dumps(m["layout"]["all"], indent=2))
EOF

echo "=== $(date -Is) done. Run folder: $RUN_DIR  (large outputs: $PRED_DIR)"
