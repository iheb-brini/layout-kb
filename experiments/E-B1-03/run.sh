#!/usr/bin/env bash
# E-B1-03 preparation: draw 200 pages per dataset (seed 0), build the viewer folder, archive it, upload it to Drive.
# The judging itself is manual and the owner's; nothing here judges a label.
#
# Needs: E-B1-01 run first (its $DATA_ROOT/_work/E-B1-01/pages/*.json and the local PubLayNet/DocBank downloads),
#        the venv $DATA_ROOT/_envs/e-b1-01, rclone remote "gdrive:", and for DocLayNet the full test PNGs
#        (default $DATA_ROOT/_work/E-B8-03/doclaynet9/PNG; else DOCLAYNET_PNG=<dir>).
# Env: DATA_ROOT (required); UPLOAD=0 to skip the Drive upload.
set -euo pipefail
: "${DATA_ROOT:?set DATA_ROOT}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="$DATA_ROOT/_envs/e-b1-01/bin/python"
WORK="$DATA_ROOT/_work/E-B1-01"
OUT="$DATA_ROOT/_work/E-B1-03"
ARC="$DATA_ROOT/_archives/E-B1-03-sample.tar.zst"
export TMPDIR="$DATA_ROOT/_tmp" PIP_NO_CACHE_DIR=1
R=(rclone --drive-root-folder-id 1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO --drive-chunk-size 8M --tpslimit 1 --low-level-retries 200)   # 256M chunks stalled on 403 quota errors, 2026-12-17
[[ -x "$PY" ]] || { echo "run experiments/E-B1-01/setup.sh first"; exit 1; }
[[ -f "$WORK/pages/m6doc.json" ]] || { echo "run experiments/E-B1-01/run.sh first"; exit 1; }

cd "$TMPDIR"
# M6Doc and D4LA images: Drive range reads by default. When the Drive API quota is short (as on 2026-12-17),
# download the zips whole and pass M6DOC_ZIP / D4LA_ZIP (4.0 GB and 1.4 GB; delete them afterwards).
"$PY" -I "$HERE/sample.py" --work "$WORK" --out "$OUT" --data-root "$DATA_ROOT" --threads 3 \
  ${DOCLAYNET_PNG:+--doclaynet-png "$DOCLAYNET_PNG"} ${M6DOC_ZIP:+--m6doc-zip "$M6DOC_ZIP"} ${D4LA_ZIP:+--d4la-zip "$D4LA_ZIP"} \
  publaynet docbank doclaynet m6doc d4la

# archive (top folder E-B1-03/), verify, upload
tar -C "$(dirname "$OUT")" -cf - "$(basename "$OUT")" | zstd -T4 -3 -q -o "$ARC" -f
zstd -tq "$ARC"
n_arc=$(zstd -dc "$ARC" | tar -tf - | grep -vc '/$')
n_dir=$(find "$OUT" -type f | wc -l)
[[ "$n_arc" == "$n_dir" ]] || { echo "archive has $n_arc files, folder $n_dir"; exit 1; }
echo "archive ok: $n_arc files, $(stat -c %s "$ARC") B, md5 $(md5sum "$ARC" | cut -d' ' -f1)"
if [[ "${UPLOAD:-1}" == 1 ]]; then
  "${R[@]}" copy "$ARC" gdrive:experiments/E-B1-03/
  "${R[@]}" lsf --format psh --hash MD5 gdrive:experiments/E-B1-03/
fi
