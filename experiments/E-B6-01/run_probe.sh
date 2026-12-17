#!/usr/bin/env bash
# E-B6-01 probe run: the four VLM parsers of this pack on the 60 probe pages (probe/manifest.csv).
# No ground truth: records layout boxes, labels, reading order, seconds and peak VRAM per page; nothing is scored.
#
#   GPU_ID=1 PAGES="paper-02-astro-figure-table handwriting-03-quran-folio print-07-al-ahram" \
#     WORK=$DATA_ROOT/_work/E-B6-01-probe-smoke bash run_probe.sh        # smoke test, 3 pages
#   GPU_ID=1 RUN_DIR=$KB_ROOT/runs/<date>-experimenter-vlm-parsers-probe bash run_probe.sh   # all 60 pages
#
# Options (environment):
#   GPU_ID    physical GPU (required). Before each parser starts, the GPU must hold <= GPU_MAX_USED_MIB (1024)
#             and show 0 % utilisation, or the script stops: never share a GPU with another job.
#   PARSERS   default "paddleocrvl mineru glmocr dots"
#   PAGES     page stems (default: all manifest pages)
#   WORK      default $DATA_ROOT/_work/E-B6-01-probe (one folder per parser; pages already done are skipped)
#   RUN_DIR   run folder in the repo: config.yaml, command.txt, env.txt, log.txt, then per-page.csv,
#             metrics.json, table.md and examples/ (written by probe_report.py)
#   EXAMPLES  page stems for the side-by-side sheets in RUN_DIR/examples
#   DOTS_ATTN=flash_attention_2|sdpa   DOTS_MAX_NEW_TOKENS=8192
# Venvs and weights: setup.sh (PaddleOCR-VL) and setup_parsers.sh, both with SKIP_ODB=1 (no OmniDocBench needed).
set -euo pipefail
die() { echo "ERROR: $*" >&2; exit 1; }
: "${KB_ROOT:?set KB_ROOT}"; : "${DATA_ROOT:?set DATA_ROOT}"; : "${GPU_ID:?set GPU_ID (physical GPU index)}"
PARSERS="${PARSERS:-paddleocrvl mineru glmocr dots}"
PAGES="${PAGES:-}"
WORK="${WORK:-$DATA_ROOT/_work/E-B6-01-probe}"
RUN_DIR="${RUN_DIR:-}"
EXAMPLES="${EXAMPLES:-paper-02-astro-figure-table report-07-fed-tables form-05-gsa-sf1449 print-06-gartenlaube handwriting-03-quran-folio drawing-07-lock-gates}"
DOTS_ATTN="${DOTS_ATTN:-flash_attention_2}"; DOTS_MAX_NEW_TOKENS="${DOTS_MAX_NEW_TOKENS:-8192}"
GPU_MAX_USED_MIB="${GPU_MAX_USED_MIB:-1024}"
PACK_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROBE="$KB_ROOT/probe"; MANIFEST="$PROBE/manifest.csv"
W="$DATA_ROOT/_weights"; E="$DATA_ROOT/_envs"
export HF_HOME="$DATA_ROOT/_hf_home" HF_HUB_OFFLINE=1 PIP_NO_CACHE_DIR=1
export TMPDIR="${TMPDIR:-$DATA_ROOT/_tmp}"
export PADDLE_PDX_CACHE_HOME="$W/paddlex_cache" PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True
mkdir -p "$WORK" "$TMPDIR"

if [ -n "$RUN_DIR" ]; then
  mkdir -p "$RUN_DIR/examples"
  exec > >(tee -a "$RUN_DIR/log.txt") 2>&1
  { echo "# $(date -Is) cwd=$PWD"; echo "GPU_ID=$GPU_ID PARSERS=\"$PARSERS\" PAGES=\"$PAGES\" WORK=$WORK RUN_DIR=$RUN_DIR DOTS_ATTN=$DOTS_ATTN DOTS_MAX_NEW_TOKENS=$DOTS_MAX_NEW_TOKENS bash $PACK_DIR/run_probe.sh"; } >> "$RUN_DIR/command.txt"
fi
echo "=== $(date -Is) E-B6-01 probe: parsers [$PARSERS] on GPU $GPU_ID, work $WORK"

gpu_guard() {  # stop unless the GPU is idle apart from small contexts (3 samples, 1 s apart)
  local i used util
  for i in 1 2 3; do
    IFS=', ' read -r used util < <(nvidia-smi -i "$GPU_ID" --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits)
    echo "[gpu-guard] GPU $GPU_ID: ${used} MiB used, ${util} % util"
    if [ "$used" -gt "$GPU_MAX_USED_MIB" ] || [ "$util" -gt 0 ]; then
      nvidia-smi -i "$GPU_ID" --query-compute-apps=pid,process_name,used_memory --format=csv
      die "GPU $GPU_ID is busy (${used} MiB, ${util} %); not sharing it. Stopping."
    fi
    sleep 1
  done
}

parser_cmd() {  # sets PY and ARGS for one parser
  case "$1" in
    paddleocrvl) PY="$E/vlm-parser-paddleocr-vl/bin/python"
                 ARGS=(--vl-model-dir "$W/PaddleOCR-VL" --layout-model-dir "$W/PP-DocLayoutV2")
                 [ -f "$W/PaddleOCR-VL/model.safetensors" ] || die "PaddleOCR-VL weights missing; SKIP_ODB=1 bash setup.sh" ;;
    mineru)      PY="$E/vlm-parser-hf5/bin/python"; ARGS=(--weights "$W/MinerU2.5-2509-1.2B") ;;
    glmocr)      PY="$E/vlm-parser-hf5/bin/python"; ARGS=(--weights "$W/PP-DocLayoutV3_safetensors") ;;
    dots)        PY="$E/vlm-parser-dots/bin/python"
                 ARGS=(--weights "$W/DotsOCR" --attn "$DOTS_ATTN" --max-new-tokens "$DOTS_MAX_NEW_TOKENS") ;;
    *) die "unknown parser $1" ;;
  esac
  [ -x "$PY" ] || die "venv for $1 missing ($PY); run setup.sh / setup_parsers.sh with SKIP_ODB=1"
}

if [ -n "$RUN_DIR" ]; then
  # Appended, not overwritten: with little disk, each parser is installed, run and deleted in turn
  # (PARSERS=<one> per call), so each call records the venv that exists at that moment.
  { echo "######## run_probe.sh PARSERS=\"$PARSERS\""; echo "## date"; date -Is; echo "## host"; hostname
    echo "## nvidia-smi header"; nvidia-smi | sed -n 1,4p
    echo "## GPU"; nvidia-smi -i "$GPU_ID" --query-gpu=index,name,memory.total,driver_version --format=csv
    echo "## kb repo commit"; git -C "$KB_ROOT" rev-parse HEAD; git -C "$KB_ROOT" status --short experiments/E-B6-01
    echo "## probe manifest sha256"; sha256sum "$MANIFEST"
    echo "## weights"; for d in PaddleOCR-VL PP-DocLayoutV2 MinerU2.5-2509-1.2B PP-DocLayoutV3_safetensors DotsOCR; do
      cat "$W/$d/.pinned_revision" 2>/dev/null || echo "$d: missing"; done
    for v in vlm-parser-paddleocr-vl vlm-parser-hf5 vlm-parser-dots; do
      [ -x "$E/$v/bin/python" ] || continue
      echo "## venv $v"; "$E/$v/bin/python" --version 2>&1 || true; "$E/$v/bin/python" -m pip freeze 2>/dev/null || true; done
  } >> "$RUN_DIR/env.txt" 2>&1
  N_PAGES=$(python3 -c "import csv,sys; print(len(list(csv.DictReader(open(sys.argv[1])))))" "$MANIFEST")
  cat > "$RUN_DIR/config.yaml" <<EOF
experiment: E-B6-01
part: probe run (no ground truth, nothing scored)
tier: T2
machine: DGX, one A100 40 GB (GPU $GPU_ID)
pages: probe/ ($N_PAGES pages, manifest sha256 $(sha256sum "$MANIFEST" | cut -c1-64))
page_subset: "${PAGES:-all}"
batch_size: 1
parsers:
  paddleocrvl: {what: "PaddleOCR 3.7.0 PaddleOCRVL pipeline v1, full pipeline (PP-DocLayoutV2 layout + reading order, then PaddleOCR-VL-0.9B on each block), native backend; boxes = layout_det_res, order = parsing_res_list block_order", weights: [PaddlePaddle/PaddleOCR-VL@dae2996584399c9fb7eabfeecf8acd2c7cae95b7, PaddlePaddle/PP-DocLayoutV2@b73668227b14316a38f8b345d6b474e4f1f0b84d], use_doc_orientation_classify: false, use_doc_unwarping: false, thresholds: pipeline defaults}
  mineru: {what: "MinerU2.5 Stage I only (batch_layout_detect, prompt 'Layout Detection:'), mineru-vl-utils 2.0.10, transformers back end; order = output sequence", weights: opendatalab/MinerU2.5-2509-1.2B@1aa090b41282e64fadd79c10572221f91ec21924}
  glmocr: {what: "GLM-OCR 0.1.5 layout stage only (PP-DocLayoutV3 + GLM-OCR config and apply_layout_postprocess), VLM not run; header/footer labels kept; order = model order head", weights: PaddlePaddle/PP-DocLayoutV3_safetensors@e4f489dc536556fc1be02b973ba06756e0d4a2ac}
  dots: {what: "dots.ocr prompt_layout_only_en, HF transformers 4.51.3, greedy, attn $DOTS_ATTN, max_new_tokens $DOTS_MAX_NEW_TOKENS; regex salvage of truncated JSON; order = output sequence", weights: dots-studio/dots.ocr@c0111ce6bc07803dbc267932ffef0ae3a51dc951}
labels: raw parser labels, no class mapping
seconds: wall time per page, excluding model load (the first page also includes CUDA warm-up)
peak_vram: per page, highest GPU memory of the parser process (nvidia-smi --query-compute-apps, sampled about every 0.1 s)
EOF
fi

export CUDA_VISIBLE_DEVICES="$GPU_ID"
for P in $PARSERS; do
  parser_cmd "$P"
  gpu_guard
  echo "=== $(date -Is) start $P"
  mkdir -p "$WORK/$P"
  T0=$(date +%s)
  "$PY" "$PACK_DIR/probe_infer.py" --parser "$P" --manifest "$MANIFEST" --pages-dir "$PROBE" \
    --out-dir "$WORK/$P" --gpu-index "$GPU_ID" --pages "$PAGES" "${ARGS[@]}" 2>&1 | tee -a "$WORK/$P/log.txt" \
    || echo "WARNING: $P exited with an error (see $WORK/$P/log.txt); continuing with the next parser"
  echo "=== $(date -Is) end $P: $(( $(date +%s) - T0 )) s wall (including model load)"
done

REP_ARGS=(--work "$WORK" --manifest "$MANIFEST" --probe-dir "$PROBE")
[ -n "$RUN_DIR" ] && REP_ARGS+=(--run-dir "$RUN_DIR" --examples "$EXAMPLES")
python3 "$PACK_DIR/probe_report.py" "${REP_ARGS[@]}"
echo "=== $(date -Is) done. Work folder: $WORK"
