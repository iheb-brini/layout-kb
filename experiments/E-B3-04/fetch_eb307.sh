#!/usr/bin/env bash
# Stream the two E-B3-07 tar.zst archives from Drive and extract only predictions, GT and split files.
# Nothing but the selected members touches the disk (the archives are never stored locally).
# Usage: bash fetch_eb307.sh <dest_dir>      (writes <dest>/p1, <dest>/p2, <dest>/*.stream.md5)
set -euo pipefail
DEST=${1:?dest dir}
RC=(rclone --drive-root-folder-id 1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO --tpslimit 2)
mkdir -p "$DEST/p1" "$DEST/p2"
part() {  # name, drive path, expected md5, patterns...
  local name=$1 path=$2 want=$3; shift 3
  "${RC[@]}" cat "gdrive:$path" | tee >(md5sum > "$DEST/$name.stream.md5") \
    | zstd -dc | tar -xf - -C "$DEST/$name" --wildcards --no-same-owner "$@" || true
  sleep 3
  local got; got=$(cut -d' ' -f1 "$DEST/$name.stream.md5")
  echo "$name stream md5 $got expected $want $([ "$got" = "$want" ] && echo OK || echo MISMATCH)"
}
part p1 experiments/E-B3-07/E-B3-07-work-part1-45jobs.tar.zst 10b40b7e903a5fec9c7d0cc030d67982 \
  '*/pred_xml/*.xml' '*/splits_run.json' &
part p2 experiments/E-B3-07/E-B3-07-outputs-part2.tar.zst b35e61f86fc8f794f6d98054c0bc6dcf \
  'arabic-lines/badam/gt/*.xml' 'arabic-lines/muharaf/gt/*.xml' 'arabic-lines/arams/gt/*.xml' 'arabic-lines/vml-ahte/gt/*.xml' \
  'arabic-lines/*/splits.json' 'arabic-lines/*/difficulty.json' 'arabic-lines/*/prep_summary.json' \
  'arabic-lines/_work/e-b3-07/*/pred_xml/*.xml' 'arabic-lines/_work/e-b3-07/*/splits_run.json' \
  '_preds/E-B3-06/*/badam/page/*.xml' '_preds/E-B3-06/*/muharaf/page/*.xml' \
  '_preds/E-B3-06/*/arams/page/*.xml' '_preds/E-B3-06/*/vml-ahte/page/*.xml' &
wait
