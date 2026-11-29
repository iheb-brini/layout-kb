#!/usr/bin/env bash
# E-B7-04 run: few-page adaptation on DIVA-HisDB. Builds the job list (method x manuscript x
# training-set size x subset seed), runs the jobs on one or more GPUs in parallel lanes
# (one job per GPU at a time, each with its own CUDA_VISIBLE_DEVICES), then writes a summary
# run folder. Every job is one run folder (HANDOVER 6.6), written by run_one.sh.
#
# Knobs (environment variables):
#   GPUS="0"                physical GPU ids, one lane each, e.g. GPUS="0 1 2"
#   SMOKE=0                 1 = smoke test: CSG18 only, 3 pages seed 0, kraken 2 epochs,
#                           U-Net 60 steps, 2 val and 2 test pages, all three methods
#   METHODS="kraken unet"   add kraken0 via ZERO_SHOT
#   ZERO_SHOT=1             also score kraken's default model without training (baselines only)
#   MANUSCRIPTS="CB55 CSG18 CSG863"
#   SIZES="3 10 all"
#   SEEDS_3="0 1 2"         subset seeds for the 3-page setting (10 and all use seed 0)
#   OVERWRITE=0, KRAKEN_STEPS=1000, UNET_STEPS=3000, UNET_INIT=auto|random, CPU_JOBS=8,
#   EVAL_SPLITS="test public_test"
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DS="$DATA_ROOT/diva-hisdb"
[ -f "$DS/.setup_ok" ] || { echo "run setup.sh first"; exit 1; }
KPY="$DATA_ROOT/_envs/kraken/bin/python"

SMOKE="${SMOKE:-0}"
GPUS="${GPUS:-${CUDA_VISIBLE_DEVICES:-0}}"; GPUS="${GPUS//,/ }"
METHODS="${METHODS:-kraken unet}"
ZERO_SHOT="${ZERO_SHOT:-1}"
MANUSCRIPTS="${MANUSCRIPTS:-CB55 CSG18 CSG863}"
SIZES="${SIZES:-3 10 all}"
SEEDS_3="${SEEDS_3:-0 1 2}"
if [ "$SMOKE" = 1 ]; then MANUSCRIPTS="CSG18"; SIZES="3"; SEEDS_3="0"; fi
export SMOKE OVERWRITE="${OVERWRITE:-0}" RUN_DATE="${RUN_DATE:-$(date +%Y%m%d)}"
export KRAKEN_STEPS="${KRAKEN_STEPS:-1000}" UNET_STEPS="${UNET_STEPS:-3000}" UNET_INIT="${UNET_INIT:-auto}"
export CPU_JOBS="${CPU_JOBS:-8}"
[ -n "${EVAL_SPLITS:-}" ] && export EVAL_SPLITS

# ---------------------------------------------------------------- job list
JOBS=()
for ms in $MANUSCRIPTS; do
  [ "$ZERO_SHOT" = 1 ] && JOBS+=("kraken0 $ms 0 0")
  for m in $METHODS; do
    for n in $SIZES; do
      if [ "$n" = 3 ]; then seeds="$SEEDS_3"; else seeds="0"; fi
      for s in $seeds; do JOBS+=("$m $ms $n $s"); done
    done
  done
done
read -r -a LANES <<< "$GPUS"
NL=${#LANES[@]}
# Run fix 2026-11-29: "|| true" because under set -e a false test in this assignment's
# command substitution made run.sh exit silently (status 1) whenever SMOKE=0.
SUM_ID="${RUN_DATE}-experimenter-e-b7-04-summary$( [ "$SMOKE" = 1 ] && echo -smoke || true)"
SUM_DIR="$KB_ROOT/runs/$SUM_ID"
mkdir -p "$SUM_DIR"
JOBLOG="$SUM_DIR/jobs.tsv"
printf 'lane\tgpu\tjob\tstatus\tseconds\n' > "$JOBLOG"
echo "[run] ${#JOBS[@]} jobs on $NL lane(s) (GPUs: ${LANES[*]}); smoke=$SMOKE"
printf '  %s\n' "${JOBS[@]}"

# ---------------------------------------------------------------- lanes
lane() {  # lane index
  local li="$1" g="${LANES[$1]}" j i=0
  for j in "${JOBS[@]}"; do
    if [ $(( i % NL )) -eq "$li" ]; then
      local t0 st
      t0=$(date +%s)
      # shellcheck disable=SC2086
      if CUDA_VISIBLE_DEVICES="$g" bash "$HERE/run_one.sh" $j > "$SUM_DIR/lane${li}_$(echo "$j" | tr ' ' '_').log" 2>&1; then st=ok; else st=FAILED; fi
      printf '%s\t%s\t%s\t%s\t%s\n' "$li" "$g" "$j" "$st" "$(( $(date +%s) - t0 ))" >> "$JOBLOG"
      echo "[run] lane $li (GPU $g): $j -> $st"
    fi
    i=$((i + 1))
  done
}
PIDS=()
for li in $(seq 0 $((NL - 1))); do lane "$li" & PIDS+=($!); done
for p in "${PIDS[@]}"; do wait "$p" || true; done

# ---------------------------------------------------------------- summary run folder
{
  echo "# E-B7-04 summary: commands"
  echo "GPUS=\"$GPUS\" SMOKE=$SMOKE METHODS=\"$METHODS\" ZERO_SHOT=$ZERO_SHOT MANUSCRIPTS=\"$MANUSCRIPTS\" SIZES=\"$SIZES\" SEEDS_3=\"$SEEDS_3\" bash experiments/E-B7-04/run.sh"
  echo "# per-job commands: runs/<run-id>/command.txt"
} > "$SUM_DIR/command.txt"
{
  echo "## date"; date -Is; echo "## host"; hostname
  echo "## code commit"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
  echo "## nvidia-smi"; (nvidia-smi 2>&1 | head -15) || true
  echo "## per-run env.txt files hold pip freeze of the venv each run used"
} > "$SUM_DIR/env.txt"
cat > "$SUM_DIR/config.yaml" <<EOF
experiment: E-B7-04
tier: T2
machine: DGX
kind: summary
gpus: "$GPUS"
smoke: $SMOKE
methods: "$METHODS"
zero_shot: $ZERO_SHOT
manuscripts: "$MANUSCRIPTS"
sizes: "$SIZES"
seeds_3_pages: "$SEEDS_3"
kraken_steps: $KRAKEN_STEPS
unet_steps: $UNET_STEPS
unet_init: $UNET_INIT
EOF
PREFIX="${RUN_DATE}-experimenter-e-b7-04-"
"$KPY" "$HERE/diva_data.py" summarize --runs "$KB_ROOT/runs" --prefix "$PREFIX" \
    --out "$SUM_DIR/metrics.json" --md "$SUM_DIR/table.md" $( [ "$SMOKE" = 1 ] && echo --smoke) 2>&1 | tee "$SUM_DIR/log.txt" || true
cp "$DS/subsets/subsets.json" "$SUM_DIR/subsets.json"
cp "$DS/inventory.txt" "$SUM_DIR/dataset_inventory.txt"
nfail=$(awk -F'\t' 'NR>1 && $4!="ok"' "$JOBLOG" | wc -l)
cat > "$SUM_DIR/notes.md" <<EOF
# E-B7-04 summary$( [ "$SMOKE" = 1 ] && echo " (SMOKE TEST)")

Jobs: ${#JOBS[@]}, failed: $nfail (jobs.tsv; per-job logs lane*_*.log). Per-run folders:
runs/${PREFIX}<method>-<ms>-n<pages>-s<seed>/. The table (table.md) groups runs by manuscript,
method and training-set size; for 3 pages it gives mean ± population std over subset seeds.

Note: summarize collects every run folder with the prefix $PREFIX, including runs from
earlier invocations on the same date (check the "runs" column). Smoke runs (id ending in
"-smoke") go only into the smoke summary.

## Reading the numbers
- "official" = average over test pages of the DIVA tool's per-page Mean IU (4 classes,
  NaN classes skipped by the tool). "port, pooled" = confusion counts summed over pages.
- Baseline F: Transkribus scheme; "in GT region" keeps predicted baselines whose midpoint is
  inside the GT TextRegion (competition Task 2 scope); "all" keeps every prediction.

## Comparison with reported numbers (fill in later, from read_paper leads)
EOF
echo "[run] summary: $SUM_DIR (failed jobs: $nfail)"
