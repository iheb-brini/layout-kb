#!/usr/bin/env bash
# E-B4-01 run: rule-based reading order (E-B4-03 rules + metric code) on OmniDocBench v1.5, GT blocks given.
# CPU only, standard library only (one optional venv with Levenshtein for the toolkit cross-check).
#
#   KB_ROOT=... DATA_ROOT=... bash run.sh
#   LIMIT=50 bash run.sh                       # smoke test on the first 50 pages, folder ...-smoke50
#
# Options (environment):
#   ODB_JSON      default $DATA_ROOT/omnidocbench/raw/v1_5/OmniDocBench.json
#                 (Drive datasets/omnidocbench/omnidocbench.tar.zst, catalogue id ds-omnidocbench)
#   PY            default /usr/bin/python3 (3.9+, standard library only)
#   TOOLKIT_SRC   checkout of github.com/opendatalab/OmniDocBench @59b103c4 (branch v1_5); with PY_CHECK
#                 (a python that has Levenshtein==0.25.1) the toolkit's own get_order_paired() re-scores
#                 every page as a cross-check of odb_official.py. Optional.
#   LIMIT         0 = all pages (default)
set -euo pipefail
die() { echo "run E-B4-01: ERROR: $*" >&2; exit 1; }
: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT}"
export PYTHONDONTWRITEBYTECODE=1
PY="${PY:-/usr/bin/python3}"
LIMIT="${LIMIT:-0}"
ODB_JSON="${ODB_JSON:-$DATA_ROOT/omnidocbench/raw/v1_5/OmniDocBench.json}"
TOOLKIT_SRC="${TOOLKIT_SRC:-}"; PY_CHECK="${PY_CHECK:-}"
PACK="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
B403="$KB_ROOT/experiments/E-B4-03"
METHODS="naive,xycut,columns"
[[ -f "$ODB_JSON" ]] || die "missing $ODB_JSON (python scripts/drive_catalog.py get ds-omnidocbench --dest \$DATA_ROOT)"

RUN_ID="$(date +%Y%m%d)-experimenter-rule-reading-order-omnidocbench"
[[ "$LIMIT" -gt 0 ]] && RUN_ID="${RUN_ID}-smoke${LIMIT}"
RUN_DIR="$KB_ROOT/runs/$RUN_ID"
WORK="$DATA_ROOT/_preds/E-B4-01/$RUN_ID"
[[ -e "$RUN_DIR" ]] && die "$RUN_DIR exists; move it away first"
mkdir -p "$RUN_DIR" "$WORK"
exec > >(tee -a "$RUN_DIR/log.txt") 2>&1
echo "=== $(date -Is) E-B4-01 $RUN_ID LIMIT=$LIMIT"
CMD_FILE="$RUN_DIR/command.txt"
run() { printf '%q ' "$@" >> "$CMD_FILE"; echo >> "$CMD_FILE"; "$@"; }
echo "# $(date -Is) entry: bash $PACK/run.sh  LIMIT=$LIMIT ODB_JSON=$ODB_JSON PY=$PY TOOLKIT_SRC=$TOOLKIT_SRC PY_CHECK=$PY_CHECK" >> "$CMD_FILE"

# ------------------------------------------------------------------ env.txt
{
  echo "## date"; date -Is
  echo "## host"; hostname
  echo "## cpu"; nproc; uptime
  echo "## kb repo commit"; git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null || echo "not a git checkout"
  echo "## kb repo status (experiments/E-B4-0[13])"; git -C "$KB_ROOT" status --short -- experiments/E-B4-01 experiments/E-B4-03 2>/dev/null || true
  echo "## python"; "$PY" --version
  echo "## OmniDocBench.json"; ls -l "$ODB_JSON"; md5sum "$ODB_JSON"
  if [[ -n "$TOOLKIT_SRC" ]]; then echo "## toolkit commit"; git -C "$TOOLKIT_SRC" rev-parse HEAD; fi
  if [[ -n "$PY_CHECK" ]]; then echo "## check venv"; "$PY_CHECK" --version; "$PY_CHECK" -m pip freeze 2>/dev/null; fi
} > "$RUN_DIR/env.txt"

# ------------------------------------------------------------------ config.yaml (protocol, written before scoring)
cat > "$RUN_DIR/config.yaml" <<EOF
experiment: E-B4-01
tier: T1
machine: DGX (CPU only)
approved: 2026-12-17
task: order the GT layout blocks of OmniDocBench v1.5 with rules; detection and recognition errors excluded
dataset:
  name: OmniDocBench v1.5
  source: HF opendatalab/OmniDocBench branch v1_5 rev 91fe284b (Drive datasets/omnidocbench/omnidocbench.tar.zst, md5 fff12b193b5f33924d1160a1ed79ac62)
  file: $ODB_JSON
  pages: 1355
  licence: research-only, non-commercial terms; no page images in the repository
limit_pages: $LIMIT
methods:
  code: experiments/E-B4-03/ro_rules.py (imported unchanged; SPAN_FACTOR 1.6, COL_OVERLAP 0.3)
  rules: [naive, xycut, columns]   # no -rtl: OmniDocBench is English/Chinese, left-to-right
  input: GT block boxes (axis-aligned hull of poly), shuffled per page (E-B4-03 seed); ids never used
protocol:   # fixed before any score was computed
  blocks:
    take_part: order is an int AND ignore is false AND category not in furniture_or_mask
    furniture_or_mask: [abandon, header, footer, page_number, page_footnote, text_mask, table_mask, need_mask]
    no_order: dropped (not scored, not given to the rules); in v1.5 every such block is furniture or a mask
    merge_list_children: not separate blocks (the parent block is the unit, as in the toolkit)
    truncated_relations: ignored in views content/text (each piece is its own block with its own order); merged in view official
  ties: blocks with equal order form an unordered group (no GT relation between them); none occur in v1.5
  views:
    content: every taking-part block (text, titles, figures, tables, captions, footnotes, equations, code)  # primary
    text: only the toolkit reading-order categories [text_block, title, code_txt, code_txt_caption, reference]
    official: same blocks and predictions as text, scored with the toolkit convention (see metrics.official)
  rules_see: only the blocks of the view being scored
metrics:
  code: experiments/E-B4-03/ro_metrics.py + score.py (imported unchanged)
  kendall-tau: (C-D)/(C+D) over GT pairs, mean over pages with >= 2 blocks
  kendall-tau-distance: D/(C+D)
  ro-edit-distance: Levenshtein(pred restricted to GT chain, GT chain) / chain length; mean over pages
  exact-order-rate: share of pages with D = 0
  official:
    source: toolkit github.com/opendatalab/OmniDocBench @59b103c4 (v1_5) dataset/end2end_dataset.py get_page_elements + get_order_paired, metrics/cal_metric.py Edit_dist ALL_page_avg, metrics/show_result.py get_page_split
    per_page: Levenshtein(sorted GT orders, GT orders in predicted order) / max(len) over truncation-merged text units
    merged_unit_position: earliest predicted position of its members (our adaptation; the toolkit sees one parser paragraph)
    match: oracle (every GT unit is matched); published parser numbers also contain matching errors
    pages: every page with >= 1 unit (single-unit pages count with edit 0); groups = page_attribute data_source/layout/language
  group_by: [data_source, layout, language]
EOF

# ------------------------------------------------------------------ tests
(cd "$B403" && run "$PY" -m unittest test_ro_metrics test_ro_rules_data)
(cd "$PACK" && run "$PY" -m unittest test_odb)

# ------------------------------------------------------------------ prepare, rules, score
run "$PY" -I "$PACK/odb_prepare.py" --gt "$ODB_JSON" --out-dir "$WORK" --stats "$RUN_DIR/data_stats.json" --limit "$LIMIT"
for v in content text; do
  run "$PY" -I "$B403/ro_rules.py" --pages "$WORK/pages_$v.jsonl" --out "$WORK/rules_$v.jsonl" --methods "$METHODS"
  run "$PY" -I "$B403/score.py" --pages "$WORK/pages_$v.jsonl" --preds "$WORK/rules_$v.jsonl" \
      --out "$WORK/metrics_$v.json" --per-page "$WORK/per_page_$v.jsonl" --group-by data_source,layout,language
done
OFF=( --pages "$WORK/pages_text.jsonl" --preds "$WORK/rules_text.jsonl" --out "$WORK/official.json" --per-page "$WORK/official_per_page.jsonl" )
if [[ -n "$TOOLKIT_SRC" && -n "$PY_CHECK" ]]; then
  run "$PY_CHECK" -I "$PACK/odb_official.py" "${OFF[@]}" --toolkit-src "$TOOLKIT_SRC"
else
  run "$PY" -I "$PACK/odb_official.py" "${OFF[@]}"
fi
run "$PY" -I "$PACK/summarise.py" --work "$WORK" --run-dir "$RUN_DIR"
du -sh "$WORK"
echo "=== $(date -Is) done: $RUN_DIR (work files in $WORK)"
