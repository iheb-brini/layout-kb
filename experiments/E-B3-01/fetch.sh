#!/usr/bin/env bash
# Restore cBAD 2017 test (both tracks) and train (both tracks, for tuning on train only) from the
# Drive copy datasets/cbad-2017/cbad-2017.zip into $DATA_ROOT/cbad-2017/raw, streaming two byte ranges
# (no zip on disk). Byte ranges come from the archive listing (see fetch_cbad.py). About 4.25 GB on disk.
set -euo pipefail
: "${DATA_ROOT:?}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
L="$DATA_ROOT/_archives/contents/datasets__cbad-2017__cbad-2017.zip.txt"
R=(rclone --drive-root-folder-id 1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO)
Z=gdrive:datasets/cbad-2017/cbad-2017.zip
DEST="$DATA_ROOT/cbad-2017"
mkdir -p "$DEST"
# Each range is padded by 1 MiB: the end offsets below are header offset + compressed size of the last member,
# which leaves out the length of its local header.
# range 1: Test Simple + Train Complex + Train Simple; range 2: Test Complex (offsets from the listing)
fetch() {  # start end
  "${R[@]}" cat --offset "$1" --count "$(( $2 - $1 + 1048576 ))" "$Z" \
    | python3 -I "$HERE/fetch_cbad.py" --listing "$L" --start "$1" --dest "$DEST" --keep cbad-2017/raw/
}
fetch 48913 1868749452 > "$DEST/fetch1.log" 2>&1 &
p1=$!
fetch 1868749602 4190265886 > "$DEST/fetch2.log" 2>&1 &
p2=$!
wait $p1; wait $p2
tail -n 1 "$DEST/fetch1.log" "$DEST/fetch2.log"
# counts as in experiments/E-B3-02/setup.sh
cnt() { find "$DEST/raw/$1" -mindepth 2 -maxdepth 2 -type f -iname '*.jpg' | wc -l; }
cntx() { find "$DEST/raw/$1" -path '*/page/*' -type f -name '*.xml' | wc -l; }
for s in "Test-Baseline Competition - Simple Documents:539" "Test-Baseline Competition - Complex Documents:1010" \
         "Train-Baseline Competition - Simple Documents:216" "Train-Baseline Competition - Complex Documents:270"; do
  d="${s%:*}"; n="${s##*:}"
  [ "$(cnt "$d")" = "$n" ] && [ "$(cntx "$d")" = "$n" ] || { echo "count mismatch in $d"; exit 1; }
  echo "ok: $d $n images + $n PAGE XML"
done
touch "$DEST/raw/.extracted_ok"
