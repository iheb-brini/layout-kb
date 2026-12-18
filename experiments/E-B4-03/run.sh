#!/usr/bin/env bash
# E-B4-03 run: reading order on historical pages from ground-truth geometry.
# Rule-based orders (CPU), layout-only LayoutReader (GPU), PaddleOCR-VL's own order (GPU), one metric code.
#
#   bash run.sh                          # full run (PaddleOCR-VL on at most 500 pages per dataset)
#   LIMIT=20 bash run.sh                 # smoke test: 20 pages per dataset, separate run folder
#
# Options (environment):
#   DATASETS        default: the datasets present under $DATA_ROOT ("textbite ocrd-dta cbad2019 arams")
#   LIMIT           0 = all pages (default); N = first N pages per dataset (sorted file / page id)
#   GPU_IDS         space list of physical GPU ids, default "0". LayoutReader uses the first one;
#                   PaddleOCR-VL pages are split over all of them (one process per GPU).
#   SKIP_RULES=1, SKIP_LR=1, SKIP_PVL=1
#   PVL_MAX_PAGES   per dataset, default 500 (deterministic SHA-1 sample); 0 = all pages, which needs
#                   ALLOW_LONG_PVL=1 (may exceed the 6 GPU-hour budget, README "Budget")
#   PVL_IOU         IoU threshold for matching PaddleOCR-VL blocks to GT items, default 0.5
#   CBAD_SPLITS     default "test"; ARAMS_SPLITS default "test"
#   RESUME=1        reuse an existing run folder; PaddleOCR-VL pages already done are skipped
set -euo pipefail

die() { echo "run E-B4-03: ERROR: $*" >&2; exit 1; }
: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT}"
LIMIT="${LIMIT:-0}"
GPU_IDS="${GPU_IDS:-0}"
SKIP_RULES="${SKIP_RULES:-0}"; SKIP_LR="${SKIP_LR:-0}"; SKIP_PVL="${SKIP_PVL:-0}"
PVL_MAX_PAGES="${PVL_MAX_PAGES:-500}"
PVL_IOU="${PVL_IOU:-0.5}"
CBAD_SPLITS="${CBAD_SPLITS:-test}"; ARAMS_SPLITS="${ARAMS_SPLITS:-test}"
RESUME="${RESUME:-0}"
[[ "$LIMIT" -gt 0 ]] && PVL_MAX_PAGES="$LIMIT"
if [[ "$PVL_MAX_PAGES" -eq 0 || "$PVL_MAX_PAGES" -gt 500 ]] && [[ "$SKIP_PVL" != 1 ]] && [[ "${ALLOW_LONG_PVL:-0}" != 1 ]]; then
  die "PVL_MAX_PAGES=$PVL_MAX_PAGES may exceed 6 GPU-hours (README 'Budget'); set ALLOW_LONG_PVL=1 after the owner's go-ahead"
fi

PACK="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENVS="$DATA_ROOT/_envs"
PYE="$ENVS/ro-eval/bin/python"
PYL="$ENVS/ro-layoutreader/bin/python"
PYP="$ENVS/vlm-parser-paddleocr-vl/bin/python"
W_LR="$DATA_ROOT/_weights/hantian-layoutreader"
SRC_LR="$DATA_ROOT/_src/layoutreader-3b46ee8"
W_VL="$DATA_ROOT/_weights/PaddleOCR-VL"
W_LAYOUT="$DATA_ROOT/_weights/PP-DocLayoutV2"
declare -A RAW=( [textbite]="$DATA_ROOT/textbite/raw/v1.0.2" [ocrd-dta]="$DATA_ROOT/ocrd-layout-gt-dta/raw"
                 [cbad2019]="$DATA_ROOT/cbad-2019/raw" [arams]="$DATA_ROOT/arams-28k/raw" )
[[ -x "$PYE" ]] || die "ro-eval venv missing; run setup.sh"

if [[ -z "${DATASETS:-}" ]]; then
  DATASETS=""
  for ds in textbite ocrd-dta cbad2019 arams; do
    [[ -d "${RAW[$ds]}" ]] && [[ -n "$(find "${RAW[$ds]}" -name '*.xml' -o -name 'test.json' -o -name '*_unified.json' 2>/dev/null | head -n 1)" ]] \
      && DATASETS="$DATASETS $ds"
  done
fi
[[ -n "${DATASETS// /}" ]] || die "no dataset found under $DATA_ROOT; run setup.sh"
[[ "$SKIP_LR" != 1 && ! -f "$W_LR/model.safetensors" ]] && { echo "NOTE: LayoutReader weights missing (licence gate in setup.sh); LayoutReader skipped"; SKIP_LR=1; }
[[ "$SKIP_PVL" != 1 && ! -x "$PYP" ]] && die "PaddleOCR-VL venv missing ($PYP); run E-B6-01/setup.sh or set SKIP_PVL=1"

# RUN_SUFFIX: a second run on the same day (e.g. more datasets, rules only) gets its own folder,
# because step 6 rewrites metrics.json/notes.md for the datasets of this call only.
RUN_ID="$(date +%Y%m%d)-experimenter-reading-order-historical${RUN_SUFFIX:+-$RUN_SUFFIX}"
[[ "$LIMIT" -gt 0 ]] && RUN_ID="${RUN_ID}-smoke${LIMIT}"
RUN_DIR="$KB_ROOT/runs/$RUN_ID"
PRED="$DATA_ROOT/_preds/E-B4-03/$RUN_ID"      # large outputs stay outside the repository
if [[ -d "$RUN_DIR" && "$RESUME" != 1 ]]; then die "$RUN_DIR exists; set RESUME=1 or move it away"; fi
mkdir -p "$RUN_DIR/examples" "$PRED"
exec > >(tee -a "$RUN_DIR/log.txt") 2>&1
echo "=== $(date -Is) E-B4-03 $RUN_ID datasets:$DATASETS LIMIT=$LIMIT GPU_IDS=$GPU_IDS PVL_MAX_PAGES=$PVL_MAX_PAGES"

CMD_FILE="$RUN_DIR/command.txt"
run() { printf '%q ' "$@" >> "$CMD_FILE"; echo >> "$CMD_FILE"; "$@"; }
echo "# $(date -Is) entry: bash $PACK/run.sh  DATASETS='$DATASETS' LIMIT=$LIMIT GPU_IDS='$GPU_IDS' SKIP_RULES=$SKIP_RULES SKIP_LR=$SKIP_LR SKIP_PVL=$SKIP_PVL PVL_MAX_PAGES=$PVL_MAX_PAGES PVL_IOU=$PVL_IOU" >> "$CMD_FILE"

# ------------------------------------------------------------------ env.txt
{
  echo "## date"; date -Is
  echo "## host"; hostname
  echo "## nvidia-smi header"; nvidia-smi 2>/dev/null | sed -n 1,12p || echo "no nvidia-smi"   # sed, not head (SIGPIPE 141 under pipefail)
  echo "## kb repo commit"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
  echo "## pack files sha256"; (cd "$PACK" && sha256sum ./*.py ./*.sh)
  echo "## LayoutReader weights / helpers"; cat "$W_LR/.pinned_revision" 2>/dev/null || echo "none"; sha256sum "$SRC_LR/helpers.py" 2>/dev/null || true
  echo "## PaddleOCR-VL weights"; cat "$W_VL/.pinned_revision" "$W_LAYOUT/.pinned_revision" 2>/dev/null || echo "none"
  echo "## ro-eval venv"; "$PYE" --version; "$PYE" -m pip freeze
  if [[ -x "$PYL" ]]; then echo "## ro-layoutreader venv"; "$PYL" --version; "$PYL" -m pip freeze; fi
  if [[ -x "$PYP" ]]; then echo "## vlm-parser-paddleocr-vl venv"; "$PYP" --version; "$PYP" -m pip freeze; fi
} > "$RUN_DIR/env.txt" 2>&1

# ------------------------------------------------------------------ 0. unit tests of the metric code
( cd "$PACK" && run "$PYE" -m unittest test_ro_metrics test_ro_rules_data test_layoutreader_order ) || die "unit tests failed"

# ------------------------------------------------------------------ 1. prepare GT pages (CPU)
for ds in $DATASETS; do
  SPL=test; [[ "$ds" == cbad2019 ]] && SPL="$CBAD_SPLITS"; [[ "$ds" == arams ]] && SPL="$ARAMS_SPLITS"
  run "$PYE" -I "$PACK/ro_data.py" prepare --dataset "$ds" --raw "${RAW[$ds]}" --out "$PRED/pages_$ds.jsonl" \
      --stats "$RUN_DIR/data_stats_$ds.json" --limit "$LIMIT" --splits "$SPL" 2> "$PRED/prepare_$ds.err" \
      || { tail -n 30 "$PRED/prepare_$ds.err"; die "prepare $ds failed"; }
  echo "prepare $ds: $(wc -l < "$PRED/prepare_$ds.err") warning line(s) in $PRED/prepare_$ds.err"; head -n 5 "$PRED/prepare_$ds.err"
done

# ------------------------------------------------------------------ 2. rule-based (CPU)
if [[ "$SKIP_RULES" != 1 ]]; then
  for ds in $DATASETS; do
    run "$PYE" -I "$PACK/ro_rules.py" --pages "$PRED/pages_$ds.jsonl" --out "$PRED/rules_$ds.jsonl"
  done
fi

# ------------------------------------------------------------------ GPU memory sampler
FIRST_GPU="${GPU_IDS%% *}"
if command -v nvidia-smi >/dev/null; then
  nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader,nounits > "$RUN_DIR/gpu_mem_baseline.csv"
  ( while true; do nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits >> "$PRED/gpu_mem_samples.csv" 2>/dev/null || true; sleep 5; done ) &
  SAMPLER=$!
  trap 'kill $SAMPLER 2>/dev/null || true' EXIT
fi

# ------------------------------------------------------------------ 3. LayoutReader (GPU)
LR_S=0
if [[ "$SKIP_LR" != 1 ]]; then
  T0=$(date +%s)
  for ds in $DATASETS; do
    run env CUDA_VISIBLE_DEVICES="$FIRST_GPU" "$PYL" -I "$PACK/layoutreader_infer.py" --pages "$PRED/pages_$ds.jsonl" \
        --out "$PRED/lr_$ds.jsonl" --model-dir "$W_LR" --helpers-dir "$SRC_LR"
  done
  LR_S=$(( $(date +%s) - T0 ))
fi

# ------------------------------------------------------------------ 4. PaddleOCR-VL (GPU, sharded over GPU_IDS)
PVL_S=0
PVL_OUT="$PRED/pvl"
if [[ "$SKIP_PVL" != 1 ]]; then
  export PADDLE_PDX_CACHE_HOME="$DATA_ROOT/_weights/paddlex_cache"     # as in E-B6-01/run.sh
  export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True
  PAGES_ARGS=(); for ds in $DATASETS; do PAGES_ARGS+=("$PRED/pages_$ds.jsonl"); done
  run "$PYE" -I "$PACK/pvl_infer.py" --pages "${PAGES_ARGS[@]}" --out-dir "$PVL_OUT" --vl-model-dir "$W_VL" \
      --layout-model-dir "$W_LAYOUT" --max-pages "$PVL_MAX_PAGES" --list-only
  read -r -a GPUS <<< "$GPU_IDS"
  T0=$(date +%s); PIDS=()
  for k in "${!GPUS[@]}"; do
    run env CUDA_VISIBLE_DEVICES="${GPUS[$k]}" "$PYP" "$PACK/pvl_infer.py" --pages "${PAGES_ARGS[@]}" --out-dir "$PVL_OUT" \
        --vl-model-dir "$W_VL" --layout-model-dir "$W_LAYOUT" --pipeline-version v1 --max-pages "$PVL_MAX_PAGES" \
        --shard "$k" --nshards "${#GPUS[@]}" --device gpu:0 > "$PRED/pvl_shard$k.log" 2>&1 &
    PIDS+=($!)
  done
  FAIL=0; for p in "${PIDS[@]}"; do wait "$p" || FAIL=1; done
  PVL_S=$(( $(date +%s) - T0 ))
  for k in "${!GPUS[@]}"; do echo "--- PaddleOCR-VL shard $k (tail)"; tail -n 20 "$PRED/pvl_shard$k.log"; done
  [[ "$FAIL" == 0 ]] || echo "WARNING: a PaddleOCR-VL shard exited non-zero; scored pages are those with results"
  cp "$PVL_OUT"/paddlex_pipeline_config_shard0.yaml "$RUN_DIR/paddlex_pipeline_config.yaml" 2>/dev/null || true
  for ds in $DATASETS; do
    run "$PYE" -I "$PACK/pvl_match.py" --pages "$PRED/pages_$ds.jsonl" --raw-dir "$PVL_OUT/raw_json/$ds" \
        --out "$PRED/pvl_$ds.jsonl" --iou "$PVL_IOU"
  done
fi
[[ -n "${SAMPLER:-}" ]] && kill "$SAMPLER" 2>/dev/null || true

# ------------------------------------------------------------------ 5. score (CPU, one metric code)
for ds in $DATASETS; do
  GB=""; [[ "$ds" == textbite ]] && GB="handwritten"; [[ "$ds" == arams ]] && GB="book"
  run "$PYE" -I "$PACK/score.py" --pages "$PRED/pages_$ds.jsonl" \
      --preds "$PRED/rules_$ds.jsonl" "$PRED/lr_$ds.jsonl" "$PRED/pvl_$ds.jsonl" \
      --out "$RUN_DIR/metrics_$ds.json" --per-page "$PRED/per_page_$ds.jsonl" --group-by "$GB"
done

# ------------------------------------------------------------------ 6. config.yaml, metrics.json, examples, notes.md
"$PYE" -I - "$RUN_DIR" "$PRED" "$LIMIT" "$GPU_IDS" "$PVL_MAX_PAGES" "$PVL_IOU" "$LR_S" "$PVL_S" "$CBAD_SPLITS" "$ARAMS_SPLITS" $DATASETS <<'EOF'
import glob, json, os, sys, yaml
run_dir, pred, limit, gpus, pvl_max, pvl_iou, lr_s, pvl_s, cbad_spl, arams_spl, *datasets = sys.argv[1:]
cfg = {
  "experiment": "E-B4-03", "tier": "T2", "machine": "DGX", "gpu_ids": gpus,
  "task": "order GT regions/lines of historical pages; GT geometry given, so detection errors are excluded",
  "datasets": {
    "textbite": {"source": "zenodo 15746283 (v1.0.2), CC-BY-4.0", "split": "test (964 pages)", "unit": "COCO boxes",
                 "gt": "relations = directed edges between consecutive boxes of one segment (partial order)", "quality": "gold"},
    "ocrd-dta": {"source": "zenodo 19348674 (v1.0), CC-BY-SA-4.0", "split": "all 4,413 DTA pages (batches/)", "unit": "PAGE regions",
                 "gt": "PAGE ReadingOrder (OrderedGroup/UnorderedGroup)", "quality": "gold (pages checked in LAREX)"},
    "cbad2019": {"source": "zenodo 3568023, CC-BY-4.0", "split": cbad_spl, "unit": "PAGE regions",
                 "gt": "PAGE ReadingOrder if present; not documented as annotated", "quality": "silver, scored separately"},
    "arams": {"source": "HF Archatext/AraMS-28k@23ef0913, CC-BY-NC-SA-4.0", "split": arams_spl, "unit": "lines",
              "gt": "main lines by line_idx + confident margin insertion anchors (partial order)", "quality": "gold (human-reviewed)"},
  },
  "datasets_run": datasets, "limit_pages_per_dataset": int(limit),
  "methods": {
    "rules": "naive, xycut, columns and their -rtl (x-mirrored) variants; ro_rules.py (SPAN_FACTOR 1.6, COL_OVERLAP 0.3)",
    "layoutreader": "hantian/layoutreader@629be376 (LayoutLMv3-large, layout only, ReadingBank), helpers.py @3b46ee8; input in naive order; -mirror = x mirrored; max 510 boxes",
    "paddleocr-vl": "PaddleOCR 3.7.0 pipeline v1 (PP-DocLayoutV2 + PaddleOCR-VL-0.9B), its own blocks, order = parsing_res_list index; GT matched one-to-one by IoU",
  },
  "paddleocr_vl": {"max_pages_per_dataset": int(pvl_max), "sample": "lowest SHA-1 of '<dataset>/<page_id>'",
                   "iou_threshold": float(pvl_iou), "use_doc_orientation_classify": False, "use_doc_unwarping": False,
                   "merge_layout_blocks": "pipeline default"},
  "metrics": {"kendall-tau": "(C-D)/(C+D) over GT-ordered pairs, mean over pages", "kendall-tau-distance": "D/(C+D)",
              "ro-edit-distance": "Levenshtein over GT chains / chain length", "exact-order-rate": "share of pages with D = 0",
              "micro": "pooled over pairs / chain items", "code": "ro_metrics.py (unit-tested)"},
  "leak_guard": "items shuffled per page (seed = SHA-1 of page id); methods never see ids or GT order",
}
yaml.safe_dump(cfg, open(os.path.join(run_dir, "config.yaml"), "w"), sort_keys=False, allow_unicode=True)

m = {"experiment": "E-B4-03", "unit": "kendall-tau in [-1,1] (higher better); kendall-tau-distance, ro-edit-distance in [0,1] (lower better); exact-order-rate fraction",
     "runtime_s": {"layoutreader_all_datasets": int(lr_s), "paddleocr_vl_all_shards_wall": int(pvl_s)}, "datasets": {}}
for ds in datasets:
    f = os.path.join(run_dir, f"metrics_{ds}.json")
    if os.path.exists(f):
        m["datasets"][ds] = json.load(open(f))
    st = os.path.join(run_dir, f"data_stats_{ds}.json")
    if os.path.exists(st):
        m["datasets"].setdefault(ds, {})["data_stats"] = json.load(open(st))
t = []
for f in glob.glob(os.path.join(pred, "pvl", "timings_shard*.jsonl")):
    t += [json.loads(l) for l in open(f)]
ok = [x for x in t if x.get("status") == "success"]
m["paddleocr_vl_runtime"] = {"pages_ok": len(ok), "pages_failed": len(t) - len(ok),
                             "s_per_page_mean": round(sum(x["seconds"] for x in ok) / len(ok), 3) if ok else None}
lr = []
for f in glob.glob(os.path.join(pred, "lr_*.jsonl")):
    lr += [json.loads(l).get("seconds") for l in open(f)]
lr = [x for x in lr if x is not None]
m["layoutreader_runtime"] = {"forward_passes": len(lr), "s_per_page_mean": round(sum(lr) / len(lr), 4) if lr else None}
mem = os.path.join(pred, "gpu_mem_samples.csv")
if os.path.exists(mem):
    peak = {}
    for l in open(mem):
        p = [x.strip() for x in l.split(",")]
        if len(p) == 2 and p[1].isdigit():
            peak[p[0]] = max(peak.get(p[0], 0), int(p[1]))
    m["gpu_memory_peak_mib_by_gpu"] = peak
json.dump(m, open(os.path.join(run_dir, "metrics.json"), "w"), indent=2)

# three example pages per dataset: GT chains and a few predicted orders (ids only, small)
with open(os.path.join(run_dir, "examples", "examples.jsonl"), "w") as fo:
    for ds in datasets:
        pages = [json.loads(l) for _, l in zip(range(3), open(os.path.join(pred, f"pages_{ds}.jsonl")))]
        ids = {p["page_id"] for p in pages}
        preds = {}
        for f in (f"rules_{ds}.jsonl", f"lr_{ds}.jsonl", f"pvl_{ds}.jsonl"):
            fp = os.path.join(pred, f)
            if os.path.exists(fp):
                for l in open(fp):
                    r = json.loads(l)
                    if r["page_id"] in ids and r["method"] in ("naive", "columns", "layoutreader", "paddleocr-vl", "columns-rtl"):
                        preds.setdefault(r["page_id"], {})[r["method"]] = r.get("order") or r.get("skipped")
        for p in pages:
            fo.write(json.dumps({"dataset": ds, "page_id": p["page_id"], "items": p["items"], "gt": p["gt"],
                                 "pred": preds.get(p["page_id"], {})}, ensure_ascii=False) + "\n")

lines = ["# E-B4-03 reading order on historical pages", "", "## What was run",
         f"- datasets: {', '.join(datasets)}; LIMIT={limit}; PaddleOCR-VL max pages per dataset: {pvl_max}",
         "- methods: rules (naive, xycut, columns, each also -rtl), LayoutReader layout-only (+ mirrored), PaddleOCR-VL (own blocks, IoU-matched)",
         "", "## Results (kendall-tau macro / ro-edit-distance macro / exact-order-rate)"]
for ds, d in m["datasets"].items():
    lines.append(f"### {ds} ({d.get('quality')}, {d.get('level')})")
    for meth, a in (d.get("methods") or {}).items():
        mr = (a.get("match") or {}).get("gt_match_rate")
        lines.append(f"- {meth}: pages {a.get('pages_scored')}, tau {a.get('kendall-tau')}, ned {a.get('ro-edit-distance')}, "
                     f"exact {a.get('exact-order-rate')}" + (f", GT match rate {mr}" if mr is not None else ""))
lines += ["", "## To fill in after the run",
          "- cBAD 2019 is silver: say how many pages had a ReadingOrder and how many equal the XML order (data_stats_cbad2019.json).",
          "- PaddleOCR-VL scores cover matched GT items only; compare with naive@pvl-matched / columns@pvl-matched, not with the full-page rows.",
          "- Reported numbers come only through read_paper leads; none are entered here.", ""]
open(os.path.join(run_dir, "notes.md"), "w").write("\n".join(lines))
print("\n".join(lines))
EOF

echo "=== $(date -Is) done. Run folder: $RUN_DIR  (large outputs: $PRED)"
