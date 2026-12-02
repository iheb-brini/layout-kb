#!/usr/bin/env bash
# E-B3-07 run: very few-shot text-line detection on cluttered Arabic-script pages.
# For every dataset x method x k x seeded draw: adapt on the k few-shot pages, predict the test
# split, write PAGE XML, score with experiments/shared/arabic_lines/score.py, write one run
# folder (run_one.sh). Jobs run in parallel lanes, one job per GPU at a time, taken from a shared
# queue. Then summarize.py writes one summary folder with the table.
#
# Knobs (environment variables, defaults in brackets):
#   GPUS="0"                 physical GPU ids, one lane each, e.g. GPUS="0 1 2"  [CUDA_VISIBLE_DEVICES or 0]
#   SMOKE=0                  1 = smoke test: one dataset (SMOKE_DATASET or the first prepared one), k=1, s0,
#                            all three methods, 3 test and 2 validation pages, tiny schedules
#   DATASETS                 [every dataset in shared/arabic_lines/datasets.json that is prepared]
#   METHODS="kraken-ft unetpp-cc unet"
#   KS="1 3 5"  SEEDS="s0 s1 s2"  SEEDS_K1 / SEEDS_K3 / SEEDS_K5  draws for one k only (e.g. SEEDS_K5="s0")
#   OVERWRITE=0              1 = redo finished jobs (default: finished jobs are skipped, unfinished resumed)
#   APPROVE_OVER_BUDGET=0    1 = run although the estimate is above 40 GPU-hours or a job above 6
#   ESTIMATE_ONLY=0          1 = print the job list and the estimate, then stop
#   VAL_LIMIT=5 TEST_LIMIT=0 KRAKEN_STEPS=1000 KRAKEN_QUIT=fixed KRAKEN_EPOCH_PAGES=20 KRAKEN_MIN_STEPS=300 KRAKEN_LAG=10
#   UNET_STEPS=3000 UNET_VAL_EVERY=250 UNETPP_EPOCHS1=100 UNETPP_EPOCHS2=100 UNETPP_PATIENCE1=10
#   UNETPP_PATIENCE2=30 UNETPP_EPOCH_PATCHES=256 CC_WORKERS=4 MAX_SIDE=2048 EDGE_PX=1 PP_EXTRA=""
#   EXAMPLES=1 SCORE_PY=<kraken venv python> RUN_DATE=<today>
#   SEC_* speed constants of the estimate (UNVERIFIED; README "Time"): replace with smoke-test values
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHARED="$KB_ROOT/experiments/shared/arabic_lines"
KPY="$DATA_ROOT/_envs/kraken/bin/python"
[ -f "$DATA_ROOT/arabic-lines/_work/e-b3-07/.setup_ok" ] || { echo "run setup.sh first"; exit 1; }
[ -f "$SHARED/datasets.json" ] || { echo "$SHARED/datasets.json missing: run experiments/E-B3-06/setup.sh first"; exit 1; }

SMOKE="${SMOKE:-0}"
GPUS="${GPUS:-${CUDA_VISIBLE_DEVICES:-0}}"; GPUS="${GPUS//,/ }"
METHODS="${METHODS:-kraken-ft unetpp-cc unet}"
KS="${KS:-1 3 5}"; SEEDS="${SEEDS:-s0 s1 s2}"
export SMOKE OVERWRITE="${OVERWRITE:-0}" RUN_DATE="${RUN_DATE:-$(date +%Y%m%d)}"
for v in VAL_LIMIT TEST_LIMIT KRAKEN_STEPS KRAKEN_QUIT KRAKEN_EPOCH_PAGES KRAKEN_MIN_STEPS KRAKEN_LAG KRAKEN_WORKERS \
         UNET_STEPS UNET_VAL_EVERY UNETPP_EPOCHS1 UNETPP_EPOCHS2 UNETPP_PATIENCE1 UNETPP_PATIENCE2 \
         UNETPP_EPOCH_PATCHES CC_WORKERS MAX_SIDE EDGE_PX PP_EXTRA EXAMPLES SCORE_PY CHUNK; do
  [ -n "${!v:-}" ] && export "${v?}"
done

mapfile -t DSLINES < <("$KPY" "$HERE/eb307.py" datasets --file "$SHARED/datasets.json" --data-root "$DATA_ROOT")
READY=(); for l in "${DSLINES[@]}"; do IFS=$'\t' read -r n ok _ _ <<< "$l"; [ "$ok" = 1 ] && READY+=("$n"); done
echo "[run] datasets in datasets.json: $(printf '%s ' "${DSLINES[@]%%$'\t'*}")"
echo "[run] prepared under \$DATA_ROOT/arabic-lines: ${READY[*]:-none}"
DATASETS="${DATASETS:-${READY[*]:-}}"
[ -n "$DATASETS" ] || { echo "no prepared dataset: run experiments/E-B3-06/setup.sh (shared prepare.py)"; exit 1; }
if [ "$SMOKE" = 1 ]; then
  DATASETS="${SMOKE_DATASET:-${DATASETS%% *}}"; KS="1"; SEEDS="s0"
  : "${VAL_LIMIT:=2}"; : "${TEST_LIMIT:=3}"; export VAL_LIMIT TEST_LIMIT
fi
VAL_LIMIT_E="${VAL_LIMIT:-5}"; TEST_LIMIT_E="${TEST_LIMIT:-0}"

SUF=""; [ "$SMOKE" = 1 ] && SUF="-smoke"
SUM_DIR="$KB_ROOT/runs/${RUN_DATE}-experimenter-e-b3-07-summary$SUF"
mkdir -p "$SUM_DIR"
JOBS_FILE="$SUM_DIR/jobs.txt"
PERK=(); for k in 1 3 5; do v="SEEDS_K$k"; [ -n "${!v:-}" ] && [ "$SMOKE" != 1 ] && PERK+=(--seeds-k$k "${!v}"); done
"$KPY" "$HERE/eb307.py" jobs --data-root "$DATA_ROOT" --datasets "$DATASETS" --methods "$METHODS" \
  --ks "$KS" --seeds "$SEEDS" "${PERK[@]}" --out "$JOBS_FILE" > /dev/null || { echo "job list failed (see above)"; exit 1; }
NJ=$(wc -l < "$JOBS_FILE")
echo "[run] $NJ jobs (methods: $METHODS; k: $KS; draws: $SEEDS; datasets: $DATASETS); smoke=$SMOKE"

# ---------------------------------------------------------------- budget gate (UNVERIFIED speeds)
CONST=(
  "KRAKEN_STEPS=${KRAKEN_STEPS:-$([ "$SMOKE" = 1 ] && echo 40 || echo 1000)}" "KRAKEN_EPOCH_PAGES=${KRAKEN_EPOCH_PAGES:-20}"
  "UNET_STEPS=${UNET_STEPS:-$([ "$SMOKE" = 1 ] && echo 60 || echo 3000)}" "UNET_VAL_EVERY=${UNET_VAL_EVERY:-$([ "$SMOKE" = 1 ] && echo 30 || echo 250)}"
  "UNETPP_EPOCHS1=${UNETPP_EPOCHS1:-$([ "$SMOKE" = 1 ] && echo 2 || echo 100)}" "UNETPP_EPOCHS2=${UNETPP_EPOCHS2:-$([ "$SMOKE" = 1 ] && echo 2 || echo 100)}"
  "UNETPP_EPOCH_PATCHES=${UNETPP_EPOCH_PATCHES:-$([ "$SMOKE" = 1 ] && echo 32 || echo 256)}"
  "SEC_KRAKEN_STEP=${SEC_KRAKEN_STEP:-0.35}" "SEC_KRAKEN_EPOCH=${SEC_KRAKEN_EPOCH:-5}"
  "SEC_KRAKEN_VAL_PAGE=${SEC_KRAKEN_VAL_PAGE:-1.0}" "SEC_KRAKEN_TEST_PAGE=${SEC_KRAKEN_TEST_PAGE:-3.7}"
  "SEC_UNET_STEP=${SEC_UNET_STEP:-0.16}" "SEC_UNETPP_STEP=${SEC_UNETPP_STEP:-0.15}" "SEC_CC_STEP=${SEC_CC_STEP:-0.05}"
  "SEC_PIX_VAL_PAGE=${SEC_PIX_VAL_PAGE:-0.4}" "SEC_PIX_TEST_PAGE=${SEC_PIX_TEST_PAGE:-1.5}"
)
set +e
"$KPY" "$HERE/eb307.py" estimate --jobs "$JOBS_FILE" --data-root "$DATA_ROOT" --val-limit "$VAL_LIMIT_E" \
  --test-limit "$TEST_LIMIT_E" --budget 40 --max-job 6 --const "${CONST[@]}" --out "$SUM_DIR/estimate.json" \
  | tee "$SUM_DIR/estimate.txt"
est=${PIPESTATUS[0]}
set -e
if [ "$est" = 3 ] && [ "$SMOKE" != 1 ] && [ "${APPROVE_OVER_BUDGET:-0}" != 1 ]; then
  echo "[run] Estimate above 40 GPU-hours in total or above 6 GPU-hours for one job (HANDOVER section 9)."
  echo "      Cut the grid (README 'What to cut': e.g. SEEDS for k=5, fewer DATASETS, KS=\"1 3\"),"
  echo "      measure real speeds with SMOKE=1 and set SEC_*, or set APPROVE_OVER_BUDGET=1 with the owner's go-ahead."
  exit 1
elif [ "$est" != 0 ] && [ "$est" != 3 ]; then
  echo "[run] estimate failed"; exit 1
fi
[ "${ESTIMATE_ONLY:-0}" = 1 ] && { echo "[run] ESTIMATE_ONLY=1: stopping"; exit 0; }

# ---------------------------------------------------------------- lanes with a shared queue
read -r -a LANES <<< "$GPUS"
NL=${#LANES[@]}
QDIR="$SUM_DIR/.queue"; rm -rf "$QDIR"; mkdir -p "$QDIR"; echo 0 > "$QDIR/next"
JOBLOG="$SUM_DIR/jobs.tsv"
[ -f "$JOBLOG" ] || printf 'lane\tgpu\tjob\tstatus\tseconds\tlog\n' > "$JOBLOG"
next_job() {   # prints the next job line, or nothing when the queue is empty
  (
    flock 9
    i=$(cat "$QDIR/next"); echo $((i + 1)) > "$QDIR/next"
    sed -n "$((i + 1))p" "$JOBS_FILE"
  ) 9>"$QDIR/lock"
}
lane() {
  local li="$1" g="${LANES[$1]}" j t0 st lg
  while true; do
    j="$(next_job)"; [ -n "$j" ] || break
    t0=$(date +%s); lg="$SUM_DIR/lane${li}_$(echo "$j" | tr ' ' '_').log"
    # shellcheck disable=SC2086
    if CUDA_VISIBLE_DEVICES="$g" bash "$HERE/run_one.sh" $j > "$lg" 2>&1; then st=ok; else st=FAILED; fi
    (flock 9; printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$li" "$g" "$j" "$st" "$(( $(date +%s) - t0 ))" "$(basename "$lg")" >> "$JOBLOG") 9>"$QDIR/loglock"
    echo "[run] lane $li (GPU $g): $j -> $st ($(( $(date +%s) - t0 )) s)"
  done
}
echo "[run] $NL lane(s) on GPUs: ${LANES[*]}"
PIDS=()
for li in $(seq 0 $((NL - 1))); do lane "$li" & PIDS+=($!); done
for p in "${PIDS[@]}"; do wait "$p" || true; done
rm -rf "$QDIR"

# ---------------------------------------------------------------- summary run folder
{
  echo "# E-B3-07 summary: commands"
  echo "GPUS=\"$GPUS\" SMOKE=$SMOKE DATASETS=\"$DATASETS\" METHODS=\"$METHODS\" KS=\"$KS\" SEEDS=\"$SEEDS\" ${PERK[*]} bash experiments/E-B3-07/run.sh"
  echo "$KPY experiments/E-B3-07/summarize.py --runs $KB_ROOT/runs --out-dir $SUM_DIR $( [ "$SMOKE" = 1 ] && echo --smoke)"
  echo "# per-job commands: runs/<run-id>/command.txt"
} > "$SUM_DIR/command.txt"
{
  echo "## date"; date -Is; echo "## host"; hostname
  echo "## code commit"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
  echo "## nvidia-smi"; (nvidia-smi 2>&1 | head -15) || true
  echo "## per-run env.txt files hold the pip freeze of the venv each run used"
} > "$SUM_DIR/env.txt"
cat > "$SUM_DIR/config.yaml" <<EOF
experiment: E-B3-07
tier: T2
machine: DGX
kind: summary
smoke: $SMOKE
gpus: "$GPUS"
datasets: "$DATASETS"
methods: "$METHODS"
ks: "$KS"
seeds: "$SEEDS"
val_limit: $VAL_LIMIT_E
test_limit: $TEST_LIMIT_E
estimate: estimate.json
EOF
"$KPY" "$HERE/summarize.py" --runs "$KB_ROOT/runs" --out-dir "$SUM_DIR" $( [ "$SMOKE" = 1 ] && echo --smoke) \
  > "$SUM_DIR/log.txt" 2>&1 || echo "[run] summarize.py failed (see $SUM_DIR/log.txt)"
nfail=$(awk -F'\t' 'NR>1 && $4!="ok"' "$JOBLOG" | wc -l)
cat > "$SUM_DIR/notes.md" <<EOF
# E-B3-07 summary$( [ "$SMOKE" = 1 ] && echo " (SMOKE TEST)")

Jobs this invocation: $NJ; rows in jobs.tsv not ok: $nfail (per-job logs lane*_*.log; a job that
finished earlier is reported ok and skipped). Per-run folders:
runs/<date>-experimenter-<method>-<dataset>-k<k>-<seed>$SUF/. table.md: method x dataset x k,
mean ± population std over the seeded draws, next to E-B3-06 zero-shot rows (k = 0) when their
run folders are in runs/. long.csv and metrics.json hold every metric.

estimate.txt is the UNVERIFIED budget estimate made before the jobs ran; compare it with the
train_seconds in each run's metrics.json and correct README "Time".

## Comparison with reported numbers (fill in later, from read_paper leads)
EOF
echo "[run] summary: $SUM_DIR (jobs not ok: $nfail)"
