#!/usr/bin/env bash
# E-B2-02 run: released DocLayNet weights -> predictions on DocLayNet test -> one scorer.
# One run folder per method: $KB_ROOT/runs/<YYYYMMDD>-experimenter-<method>-doclaynet/
#
# Env:
#   KB_ROOT, DATA_ROOT  required
#   METHODS             default "doclayout-yolo aryn-deformable-detr docling-heron"
#                       (to use 3 GPUs, start three shells, each with its own
#                        CUDA_VISIBLE_DEVICES=<n> METHODS=<one method> bash run.sh)
#   SPLITS              default "test"; DocLayout-YOLO also scores "val" because its
#                       reported number is on the validation split (README, Methods)
#   SMOKE=N             only the first N images; run folder gets suffix -smoke
#   BATCH               images per forward pass, default 8
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT}"
METHODS="${METHODS:-doclayout-yolo aryn-deformable-detr docling-heron}"
SPLITS="${SPLITS:-test}"
SMOKE="${SMOKE:-0}"
BATCH="${BATCH:-8}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENVS="$DATA_ROOT/_envs"
W="$DATA_ROOT/_weights"
RAW="$DATA_ROOT/doclaynet/raw"
SCORER="$ENVS/E-B2-02-scorer/bin/python"
DAY="$(date +%Y%m%d)"
die() { echo "run E-B2-02: ERROR: $*" >&2; exit 1; }

[[ -x "$SCORER" ]] || die "scorer env missing; run setup.sh"
command -v nvidia-smi >/dev/null || die "nvidia-smi not found: this pack needs a GPU"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1   # everything was fetched by setup.sh

# Per-method settings. Sources are in README.md, section "Methods".
method_settings() {
  case "$1" in
    doclayout-yolo)
      WEIGHTS="$W/doclayout-yolo-doclaynet-docsynth/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt"
      REPO="juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained"; REV="51b2c54a642013022382c3d2bd76e84b07656b4a"
      # imgsz 1120: README table + paper Sec. 5.3. conf 0.001 / iou 0.7 / max_det 300: the
      # fork's cfg/default.yaml values for val mode.
      ARGS=(--imgsz 1120 --conf 0.001 --iou 0.7 --max-det 300)
      INPUT="longest side 1120 (letterbox)"
      EXTRA_SPLITS="val" ;;
    yolo-doclaynet)
      WEIGHTS="$W/hantian-yolo-doclaynet/yolo26l-doclaynet.pt"
      REPO="hantian/yolo-doclaynet"; REV="49b97586dbd3bdae169e8f5e165710d0facf5f1e"
      # imgsz 1024: the repo's train.py default, which Ultralytics keeps in the checkpoint and its
      # eval.py (model.val) reuses. conf 0.001 / iou 0.7 / max_det 300: Ultralytics val defaults.
      ARGS=(--imgsz 1024 --conf 0.001 --iou 0.7 --max-det 300)
      INPUT="longest side 1024 (letterbox)"
      EXTRA_SPLITS="" ;;
    aryn-deformable-detr)
      WEIGHTS="$W/aryn-deformable-detr-doclaynet"
      REPO="Aryn/deformable-detr-DocLayNet"; REV="d5503a90ae08dd43565de6984a5dd7924cad2400"
      # input: preprocessor_config.json (shortest_edge 800, longest_edge 1333). threshold 0
      # keeps all boxes for mAP; top_k 100 is the processor default and equals COCO maxDets.
      ARGS=(--conf 0.0 --max-det 100)
      INPUT="shortest edge 800, longest edge 1333 (preprocessor_config.json)"
      EXTRA_SPLITS="" ;;
    docling-heron)
      WEIGHTS="$W/docling-layout-heron"
      REPO="docling-project/docling-layout-heron"; REV="8f39ad3c0b4c58e9c2d2c84a38465abf757272d8"
      # input: preprocessor_config.json (640x640). threshold 0 = the "all scores, no
      # post-processing" setting of arXiv 2509.11720 Table 3.
      ARGS=(--conf 0.0 --max-det 300)
      INPUT="640x640 resize (preprocessor_config.json)"
      EXTRA_SPLITS="" ;;
    *) die "unknown method $1" ;;
  esac
}

for m in $METHODS; do
  method_settings "$m"
  PYM="$ENVS/E-B2-02-$m/bin/python"
  [[ -x "$PYM" ]] || die "env for $m missing; run setup.sh"
  [[ -e "$WEIGHTS" ]] || die "weights for $m missing at $WEIGHTS; run setup.sh"
  RUN_ID="$DAY-experimenter-$m-doclaynet"; [[ "$SMOKE" != 0 ]] && RUN_ID="$RUN_ID-smoke"
  RUN="$KB_ROOT/runs/$RUN_ID"
  [[ -e "$RUN/metrics.json" ]] && die "$RUN already has metrics.json; move it away or run another day"
  mkdir -p "$RUN"
  PRED_DIR="$DATA_ROOT/_preds/E-B2-02/$RUN_ID"; mkdir -p "$PRED_DIR"
  LIMIT=(); [[ "$SMOKE" != 0 ]] && LIMIT=(--limit "$SMOKE")
  ALL_SPLITS="$SPLITS"; [[ -n "$EXTRA_SPLITS" ]] && ALL_SPLITS="$SPLITS $EXTRA_SPLITS"

  # ---- env.txt
  {
    echo "# method env: $ENVS/E-B2-02-$m"
    "$PYM" --version
    "$PYM" -m pip freeze
    echo; echo "# scorer env: $ENVS/E-B2-02-scorer"
    "$SCORER" --version
    "$SCORER" -m pip freeze
    echo; echo "# nvidia-smi"
    # sed reads all input: `| head -n 12` made nvidia-smi die of SIGPIPE (exit 141) under pipefail on the 8-GPU DGX
    nvidia-smi | sed -n 1,12p
    echo "CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}"
    echo; echo "# code"
    echo "layout-kb commit: $(git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo unknown)"
    echo "layout-kb dirty files: $(git -C "$KB_ROOT" status --porcelain 2>/dev/null | wc -l)"
    echo "weights: $REPO@$REV"
    echo "host: $(hostname)"
  } > "$RUN/env.txt" 2>&1

  # ---- config.yaml
  {
    echo "experiment: E-B2-02"
    echo "tier: T1"
    echo "machine: DGX"
    echo "method: $m"
    echo "weights_repo: https://huggingface.co/$REPO"
    echo "weights_revision: $REV"
    echo "weights_path: $WEIGHTS"
    echo "dataset: DocLayNet v1.0 (DocLayNet_core.zip, COCO/<split>.json)"
    echo "splits: [${ALL_SPLITS// /, }]"
    echo "input_size: \"$INPUT\""
    echo "predict_args: \"${ARGS[*]}\""
    echo "batch: $BATCH"
    echo "precision: fp32"
    echo "smoke_limit: $SMOKE"
    echo "scorer: experiments/E-B2-02/eval_coco.py (pycocotools COCOeval bbox, default params)"
    echo "class_mapping: by name to GT categories; non-DocLayNet classes dropped (predict.py DROP)"
  } > "$RUN/config.yaml"

  : > "$RUN/command.txt"
  {
    echo "== $RUN_ID  $(date -u +%FT%TZ)"
    for s in $ALL_SPLITS; do
      GT="$RAW/COCO/$s.json"
      [[ -f "$GT" ]] || die "$GT missing; run setup.sh (DOCLAYNET_SPLITS must include $s)"
      PRED="$PRED_DIR/pred_$s.json"
      CMD1=("$PYM" "$HERE/predict.py" --method "$m" --gt "$GT" --images "$RAW/PNG" --weights "$WEIGHTS"
            --out "$PRED" --device cuda:0 --batch "$BATCH" "${ARGS[@]}" "${LIMIT[@]}")
      CMD2=("$SCORER" "$HERE/eval_coco.py" --gt "$GT" --pred "$PRED" --out "$RUN/metrics_$s.json" --method "$m" --split "$s")
      printf '%q ' "${CMD1[@]}" >> "$RUN/command.txt"; echo >> "$RUN/command.txt"
      printf '%q ' "${CMD2[@]}" >> "$RUN/command.txt"; echo >> "$RUN/command.txt"
      echo "-- predict $s"; "${CMD1[@]}" || die "predict $m $s failed"
      if [[ "$SMOKE" != 0 ]]; then
        # score only the images that were predicted
        "$SCORER" -I - "$GT" "$PRED_DIR/gt_$s.json" "$SMOKE" <<'EOF'
import json, sys
g = json.load(open(sys.argv[1])); n = int(sys.argv[3])
g["images"] = g["images"][:n]; ids = {i["id"] for i in g["images"]}
g["annotations"] = [a for a in g["annotations"] if a["image_id"] in ids]
json.dump(g, open(sys.argv[2], "w"))
EOF
        CMD2[3]="$PRED_DIR/gt_$s.json"
        printf "%q " "${CMD2[@]}" >> "$RUN/command.txt"; echo "  # smoke: GT cut to the first $SMOKE images" >> "$RUN/command.txt"
      fi
      echo "-- score $s"; "${CMD2[@]}" || die "scoring $m $s failed"
      cp "$PRED.stats.json" "$RUN/predict_stats_$s.json"
    done
  } 2>&1 | tee "$RUN/log.txt"
  [[ "${PIPESTATUS[0]}" == 0 ]] || die "$m failed; see $RUN/log.txt"

  # ---- metrics.json: primary = first split in SPLITS; every scored split under "splits"
  "$SCORER" -I - "$RUN" $ALL_SPLITS <<'EOF'
import json, os, sys
run, splits = sys.argv[1], sys.argv[2:]
per = {s: json.load(open(os.path.join(run, f"metrics_{s}.json"))) for s in splits}
first = per[splits[0]]
out = {k: first[k] for k in ("method", "split", "unit", "scorer", "coco-map", "coco-map-50", "coco-map-75", "per_class_ap")}
out["splits"] = per
json.dump(out, open(os.path.join(run, "metrics.json"), "w"), indent=2)
print("metrics.json written:", run)
EOF

  # ---- notes.md (skeleton; the comparison with reported numbers is added afterwards)
  cat > "$RUN/notes.md" <<EOF
# $RUN_ID

Experiment E-B2-02 (reproduce DocLayNet results from released weights). Method: $m.
Weights: https://huggingface.co/$REPO (revision $REV). Splits scored: $ALL_SPLITS.
Input: $INPUT. Predict args: ${ARGS[*]}. fp32, batch $BATCH.
Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters.

## Known differences from the reported setting (written before the run)
$(case "$m" in
  doclayout-yolo) echo "- Reported 79.7 mAP is on DocLayNet **val** with the authors' YOLO-format split (69,103/6,480/4,994 pages, arXiv 2410.12628 Sec. 5.1) and scored by the Ultralytics-fork validator, not pycocotools. We score official COCO val (6,489) and test (4,999) with pycocotools." ;;
  yolo-doclaynet) echo "- Reported 0.82 mAP50-95 (YOLO26-L) is on DocLayNet **test**, from the repo README table, scored by the Ultralytics validator on the author's YOLO-format conversion (boxes divided by 1025), not pycocotools. Single-author release, no paper. AGPL-3.0 weights." ;;
  aryn-deformable-detr) echo "- Model card states 57.1 box mAP on DocLayNet without naming the split or scorer." ;;
  docling-heron) echo "- Trained on a unified corpus that includes post-processed DocLayNet plus other data (arXiv 2509.11720, Data section); whether DocLayNet test pages were excluded is not stated. Classes 11-16 are dropped before scoring." ;;
esac)

## Result vs reported
To fill after the run from metrics.json and the reported rows in results.csv (do not edit metrics.json).

## Surprises / problems
EOF
  echo "run E-B2-02: $m done -> $RUN"
done
