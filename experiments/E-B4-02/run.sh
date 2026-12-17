#!/usr/bin/env bash
# E-B4-02: LayoutReader on the ReadingBank test split (50,009 pages), official released weights
# (+ the layout-only port), scored with the paper's Average Page-level BLEU and ARD.
# Run setup.sh first. Env:
#   DATA_ROOT        required
#   GPU=4            one physical GPU id (CUDA_VISIBLE_DEVICES)
#   LIMIT=0          first N pages (smoke test); the run folder then gets a -smokeN suffix
#   BATCH_OFF=128    official decoder batch size (the official command uses 32)
#   BATCH_PORT=64    port batch size
#   SKIP_OFFICIAL=0 SKIP_PORT=0   skip a model (reuse its predictions if present)
#   PROCS=8          CPU processes for scoring
set -euo pipefail
: "${DATA_ROOT:?set DATA_ROOT}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KB_ROOT="${KB_ROOT:-$(cd "$HERE/../.." && pwd)}"
GPU="${GPU:-4}"; LIMIT="${LIMIT:-0}"; BATCH_OFF="${BATCH_OFF:-128}"; BATCH_PORT="${BATCH_PORT:-64}"; PROCS="${PROCS:-8}"
ENV="$DATA_ROOT/_envs/e-b4-02"; PY="$ENV/bin/python"
WORK="${WORK:-$DATA_ROOT/_work/E-B4-02}"
RB="$DATA_ROOT/readingbank/raw/data"
NAME="$(date +%Y%m%d)-experimenter-layoutreader-readingbank"; [[ "$LIMIT" != 0 ]] && NAME="$NAME-smoke$LIMIT"
RUN="$KB_ROOT/runs/$NAME"; PRED="$WORK/preds/$NAME"
mkdir -p "$RUN" "$PRED"
export CUDA_VISIBLE_DEVICES="$GPU" OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 HF_HUB_OFFLINE=1 \
       HF_HOME="$DATA_ROOT/_hf_home" TMPDIR="$DATA_ROOT/_tmp" PIP_NO_CACHE_DIR=1
LOG="$RUN/log.txt"
say() { echo "[$(date -u +%FT%TZ)] $*" | tee -a "$LOG"; }

# GPU guard: refuse if anything but an idle (< 1 GiB, < 10 % util) context is on the GPU
read -r util < <(nvidia-smi -i "$GPU" --query-gpu=utilization.gpu --format=csv,noheader,nounits)
apps=$(nvidia-smi -i "$GPU" --query-compute-apps=pid,used_memory --format=csv,noheader,nounits || true)
say "GPU $GPU before launch: util ${util}%; apps: ${apps:-none}"
big=$(echo "$apps" | awk -F', ' 'NF==2 && $2+0 >= 1024' | wc -l)
[[ "$big" -eq 0 && "$util" -lt 10 ]] || { say "GPU $GPU busy; stopping"; exit 3; }

echo "cd $HERE && DATA_ROOT=$DATA_ROOT GPU=$GPU LIMIT=$LIMIT BATCH_OFF=$BATCH_OFF BATCH_PORT=$BATCH_PORT bash run.sh" > "$RUN/command.txt"
{
  echo "date_utc: $(date -u +%FT%TZ)"; echo "host: $(hostname)"; echo "git_commit: $(git -C "$KB_ROOT" rev-parse HEAD)"
  "$PY" -c "import sys, torch, transformers, nltk, pyarrow; print('python:', sys.version.split()[0]); print('torch:', torch.__version__, 'cuda', torch.version.cuda); print('transformers:', transformers.__version__); print('nltk:', nltk.__version__); print('pyarrow:', pyarrow.__version__); print('gpu:', torch.cuda.get_device_name(0))"
  echo "venv: $ENV (torch/transformers from $(cat "$("$PY" -c 'import site; print(site.getsitepackages()[0])')"/_reuse_base_env.pth))"
  nvidia-smi --query-gpu=driver_version --format=csv,noheader -i "$GPU" | sed 's/^/driver: /'
  echo "official_code_sha256:"; sed 's/^/  /' "$WORK/_src/code_sha256.txt"
} > "$RUN/env.txt"
cat > "$RUN/config.yaml" <<EOF
experiment: E-B4-02
machine: DGX
gpu: "$GPU (CUDA_VISIBLE_DEVICES)"
dataset: dataset/readingbank
dataset_source: "HF zilongwang/ReadingBank @ dc9308f00d87136714dc0c96be8edf850dc53d7d, data/test-0000{0,1}-of-00002.parquet"
split: test
limit: $LIMIT
input_order: "ReadingBank src (left-to-right, top-to-bottom), as in paper Table 2"
models:
  layoutreader:
    weights: "zilongwang/layoutreader-base @ 61c825955d72bb2824c67d906dbda59efee6572c (model.safetensors sha256 75285cc4b69ffcd2b96a93257621291f292acfb8f79c4329457fc98b26e825aa)"
    code: "microsoft/unilm @ 31c5b904ca1bf2afb4c234a6675c683a4e5fc7cd layoutreader/s2s_ft (modeling_decoding, s2s_loader, utils)"
    tokenizer: "google-bert/bert-base-uncased @ 86b5e0934494bd15c9632b12f734a8a67f723594 vocab.txt, BertTokenizer(do_lower_case=True)"
    decoding: "greedy (beam 1), fp16, max_seq_length 1024, max_tgt_length 511, max_src 511 pieces, batch $BATCH_OFF (pages sorted by length as in decode_seq2seq.py), each batch stops after its longest reference, apex FusedLayerNorm replaced by torch.nn.LayerNorm"
  port-layout-only:
    weights: "hantian/layoutreader @ 629be376d86fbab624ddc4020804a4e93b5515bc (model.safetensors sha256 9df7c046b212c1892a649cbf98f2a521bbb32741e8cbc06f10ffd4247b53c451)"
    code: "FreeOCR-AI/layoutreader @ 3b46ee82cd02dcea94ee4064152e5f4de91e205e v3/helpers.py (sha256 21550570d303177fa48a8f812318e9a479d64b77873eabef362848c367db2053)"
    inference: "word boxes in src order, fp32, batch $BATCH_PORT, parse_logits post-processing, MAX_LEN 510"
metrics: "Average Page-level BLEU (nltk 3.9.1 sentence_bleu, defaults) and ARD (paper Sec. 5.3), tokenisations ws and bert (rb_metrics.py)"
predictions: "$PRED"
EOF

LIM=(); [[ "$LIMIT" != 0 ]] && LIM=(--limit "$LIMIT")
if [[ "${SKIP_OFFICIAL:-0}" != 1 ]]; then
  say "official decode -> $PRED/official.jsonl"
  /usr/bin/time -v "$PY" "$HERE/decode_official.py" --data-dir "$RB" --code-dir "$WORK/_src/unilm-layoutreader-31c5b90" \
    --model-dir "$WORK/_weights/layoutreader-base" --tokenizer-dir "$WORK/_weights/bert-base-uncased" \
    --out "$PRED/official.jsonl" --batch-size "$BATCH_OFF" --fp16 "${LIM[@]}" 2>&1 \
    | grep --line-buffered -v '^Better speed' | grep --line-buffered -vE '^\s+(Average|Socket|Signals|Swaps|File system|Page size|Voluntary|Involuntary|Exit|Minor|Major|Percent|System time|User time|Command)' | tee -a "$LOG"
fi
if [[ "${SKIP_PORT:-0}" != 1 && -f "$WORK/_weights/hantian-layoutreader/model.safetensors" ]]; then
  say "port inference -> $PRED/port.jsonl"
  /usr/bin/time -v "$PY" "$HERE/infer_port.py" --data-dir "$RB" --model-dir "$WORK/_weights/hantian-layoutreader" \
    --helpers-dir "$WORK/_src/layoutreader-port-3b46ee8" --out "$PRED/port.jsonl" --batch-size "$BATCH_PORT" "${LIM[@]}" 2>&1 \
    | grep --line-buffered -vE '^\s+(Average|Socket|Signals|Swaps|File system|Page size|Voluntary|Involuntary|Exit|Minor|Major|Percent|System time|User time|Command)' | tee -a "$LOG"
fi
say "scoring"
OMP_NUM_THREADS=1 "$PY" "$HERE/score.py" --data-dir "$RB" --tokenizer-dir "$WORK/_weights/bert-base-uncased" \
  --official "$PRED/official.jsonl" --port "$PRED/port.jsonl" --out-dir "$PRED" --procs "$PROCS" \
  --per-page-csv "$PRED/per_page_scores.csv" "${LIM[@]}" > "$PRED/score_stdout.json"
"$PY" "$HERE/report.py" --scored "$PRED/metrics_scored.json" --log "$LOG" --run-dir "$RUN"
sz=$(stat -c %s "$PRED/per_page_scores.csv")
if [[ "$sz" -lt 10000000 ]]; then cp "$PRED/per_page_scores.csv" "$RUN/"; else say "per-page CSV is $sz B (>= 10 MB): kept in $PRED only"; fi
say "done -> $RUN"
