#!/usr/bin/env bash
# E-B5-02 (CPU): TEDS / TEDS-Struct per table on the E-B5-01 structure predictions, and agreement with GriTS.
# Env: KB_ROOT, DATA_ROOT (required); POOL=8; STR_RUN = E-B5-01 structure run folder name
#      (default 20261217-experimenter-table-transformer-pubtables-structure); SUBSET=N (optional, seed 0).
set -euo pipefail
die() { echo "E-B5-02: ERROR: $*" >&2; exit 1; }
: "${KB_ROOT:?}"; : "${DATA_ROOT:?}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$KB_ROOT/experiments/E-B5-01/common.sh"      # same venv and paths as E-B5-01
POOL="${POOL:-8}"; STR_RUN="${STR_RUN:-20261217-experimenter-table-transformer-pubtables-structure}"
PUBTABNET_SRC="$DATA_ROOT/_src/PubTabNet"
PUBTABNET_COMMIT="8ffde9024bd331f5a61c3c549fdf30dd3c3e43a5"   # ibm-aur-nlp/PubTabNet master, src/metric.py
PARTS="$PRED_ROOT/$STR_RUN"
RUN="$KB_ROOT/runs/${RUN_DATE:-20261217}-experimenter-teds-vs-grits-pubtables${SUBSET:+-subset$SUBSET}"
OUT="$DATA_ROOT/_preds/E-B5-02/$(basename "$RUN")"
PY="$ENV/bin/python"

# setup: TEDS reference code at a pinned commit and its requirements (apted, Distance, lxml) in the E-B5-01 venv
if [[ ! -d "$PUBTABNET_SRC/.git" ]]; then git clone --quiet https://github.com/ibm-aur-nlp/PubTabNet.git "$PUBTABNET_SRC" || die clone; fi
git -C "$PUBTABNET_SRC" checkout --quiet "$PUBTABNET_COMMIT" || die checkout
"$PY" -c 'import apted, distance, lxml' 2>/dev/null || "$ENV/bin/pip" install apted==1.0.3 Distance==0.1.3 lxml==6.2.1 || die pip
ls "$PARTS"/structure-part-*.jsonl >/dev/null 2>&1 || die "no E-B5-01 structure predictions in $PARTS"

mkdir -p "$RUN" "$OUT"
CMD=("$PY" -I "$HERE/teds_vs_grits.py" --parts "$PARTS" --pubtabnet-src "$PUBTABNET_SRC/src" --out "$OUT" --pool "$POOL"
     ${SUBSET:+--subset "$SUBSET" --seed 0})
CMD2=("$PY" -I "$HERE/analyze.py" --per-table "$OUT/per_table.jsonl" --run "$RUN")
{ printf '%q ' "${CMD[@]}"; echo; printf '%q ' "${CMD2[@]}"; echo; } > "$RUN/command.txt"
{ echo "# env: $ENV (torch etc. from $BASE_ENV via .pth; TEDS needs only apted, Distance, lxml, numpy, scipy)"
  "$PY" -V; "$PY" -m pip freeze 2>/dev/null | grep -i -E '^(apted|distance|lxml|numpy|scipy|tqdm)=='
  echo "# PubTabNet $(git -C "$PUBTABNET_SRC" rev-parse HEAD)"; } > "$RUN/env.txt"
t0=$(date +%s)
echo "start $(date -u +%FT%TZ) parts=$PARTS pool=$POOL" | tee "$RUN/log.txt"
"${CMD[@]}" >> "$RUN/log.txt" 2>&1 || die "teds_vs_grits failed"
"${CMD2[@]}" >> "$RUN/log.txt" 2>&1 || die "analyze failed"
echo "end $(date -u +%FT%TZ) wall_s=$(( $(date +%s) - t0 ))" | tee -a "$RUN/log.txt"
cat > "$RUN/config.yaml" <<EOF
experiment: "E-B5-02"
tier: "T2"
machine: "DGX, CPU only ($POOL processes)"
dataset: "PubTables-1M test split, the tables scored in E-B5-01 ($STR_RUN)"
predictions: "E-B5-01 structure predictions: released TATR v1.0 (pubtables1m_structure_detr_r18.pth), cells from src/eval.py objects_to_cells with the PubTables-1M table words"
teds_code: "github.com/ibm-aur-nlp/PubTabNet@$PUBTABNET_COMMIT src/metric.py (TEDS, structure_only False/True)"
grits_code: "github.com/microsoft/table-transformer@16d124f616109746b7785f03085100f1f6247575 src/grits.py (values from E-B5-01)"
html: "teds_vs_grits.py cells_to_html: thead = column-header rows, tbody = other rows, td with colspan/rowspan, escaped cell text"
empty_prediction: "TEDS.evaluate returns 0.0 for an empty prediction string (reference behaviour)"
correlations: "scipy.stats spearmanr, kendalltau (tau-b), pearsonr; bootstrap CIs seed 0"
subset: "${SUBSET:-all tables scored in E-B5-01}"
EOF
