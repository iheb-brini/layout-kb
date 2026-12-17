#!/usr/bin/env bash
# E-B1-01: audit five layout datasets from their annotations only (CPU and network; no GPU, no images unpacked).
#   1. extract.py  -> $WORK/pages/<dataset>.json (common page/box format)
#   2. audit.py    -> $WORK/audit/<dataset>.json
#   3. leakage.py  -> $WORK/audit/leakage.json
#   4. report.py   -> $RUN/table.md, $RUN/metrics.json
# Needs: setup.sh run first (venv + PubLayNet val + DocBank annotations under $DATA_ROOT), rclone remote "gdrive:"
#        with the layout-kb Drive (DocLayNet, M6Doc and D4LA json are read from the Drive archives).
# Env: DATA_ROOT (required), KB_ROOT (default: repository root), RUN_ID (default 20261217-experimenter-b1-dataset-audit)
set -euo pipefail
: "${DATA_ROOT:?set DATA_ROOT}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KB_ROOT="${KB_ROOT:-$(cd "$HERE/../.." && pwd)}"
RUN="$KB_ROOT/runs/${RUN_ID:-20261217-experimenter-b1-dataset-audit}"
PY="$DATA_ROOT/_envs/e-b1-01/bin/python"
WORK="$DATA_ROOT/_work/E-B1-01"
export TMPDIR="$DATA_ROOT/_tmp" PIP_NO_CACHE_DIR=1
mkdir -p "$RUN" "$WORK" "$TMPDIR"
[[ -x "$PY" ]] || { echo "run setup.sh first"; exit 1; }

cd "$TMPDIR"     # never run Python from inside downloaded data
{
  echo "# E-B1-01 run $(date -Iseconds)"
  "$PY" -I "$HERE/extract.py" --work "$WORK" --data-root "$DATA_ROOT" publaynet docbank doclaynet m6doc d4la
  "$PY" -I "$HERE/audit.py" --work "$WORK" publaynet docbank doclaynet m6doc d4la
  "$PY" -I "$HERE/leakage.py" --work "$WORK" --data-root "$DATA_ROOT" | grep '^\[leakage\]'
  "$PY" -I "$HERE/report.py" --work "$WORK" --out "$RUN" > /dev/null
  echo "# done $(date -Iseconds)"
} 2>&1 | tee -a "$RUN/log.txt"

echo "bash experiments/E-B1-01/run.sh   # DATA_ROOT=$DATA_ROOT" > "$RUN/command.txt"
{
  echo "date: $(date -Iseconds)"; echo "host: $(hostname)"; echo "python: $("$PY" --version 2>&1)"
  echo "code commit: $(git -C "$KB_ROOT" rev-parse HEAD 2>/dev/null) (working tree, uncommitted pack files)"
  echo "rclone: $(rclone version 2>/dev/null | head -1)"; echo "zstd: $(zstd --version)"
  echo "gpu: none (CPU and network only)"; echo "--- pip freeze"; "$PY" -m pip freeze
} > "$RUN/env.txt"
