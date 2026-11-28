#!/usr/bin/env bash
# Shared DocLayNet v1.0 downloader (used by E-B2-02 and E-B2-04).
#
# Source:  https://github.com/DS4SD/DocLayNet  (README, "Download" table)
#   DocLayNet_core.zip  "28 GiB"  -> PNG/ + COCO/{train,val,test}.json   (this script)
#   DocLayNet_extra.zip "7.5 GiB" -> PDF/ + JSON/                          (not fetched)
# Licence: CDLA-Permissive-1.0, https://github.com/DS4SD/DocLayNet/blob/main/LICENSE
# Measured on 2026-11-28 (HTTP HEAD + central directory of the archive):
#   DocLayNet_core.zip Content-Length 30,012,083,650 bytes; extracted 32,328,767,897 bytes
#   (PNG/ 31,663,998,667 + COCO/ 664,769,230). No checksum is published; the ETag is a
#   multipart ETag, not an MD5. Integrity = exact byte size + zip CRC32 of every member
#   + image counts per split (69,375 / 6,489 / 4,999) + every referenced PNG present.
#   Subset sizes (download / disk, incl. all COCO json): test 1,902,584,342 / 2,580,180,072;
#   val,test 4,152,165,663 / 4,971,893,524.
#
# Usage:
#   DATA_ROOT=/data bash get_doclaynet.sh                  # all splits (full zip, ~30.0 GB)
#   DATA_ROOT=/data DOCLAYNET_SPLITS=test bash get_doclaynet.sh       # test only (1.9 GB)
#   DATA_ROOT=/data DOCLAYNET_SPLITS=val,test bash get_doclaynet.sh   # val + test (4.2 GB)
# Options (env):
#   DOCLAYNET_SPLITS  all (default) | comma list of train,val,test. A subset is fetched
#                     member by member with HTTP range requests from the same zip.
#                     COCO json for all three splits is always fetched (96 MB).
#   KEEP_ZIP=1        keep DocLayNet_core.zip after extraction (default: delete it, saves 30 GB)
#   ALLOW_OVER_50GB=1 allow a download over 50 GB (not reached by this script's options)
#   JOBS=8            parallel range requests in subset mode
# Result: $DATA_ROOT/doclaynet/raw/{COCO,PNG}/ and $DATA_ROOT/doclaynet/raw/.complete-<split>
set -euo pipefail

: "${DATA_ROOT:?set DATA_ROOT (outside the repository)}"
SPLITS="${DOCLAYNET_SPLITS:-all}"
KEEP_ZIP="${KEEP_ZIP:-0}"
JOBS="${JOBS:-8}"
URL="https://codait-cos-dax.s3.us.cloud-object-storage.appdomain.cloud/dax-doclaynet/1.0.0/DocLayNet_core.zip"
ZIP_BYTES=30012083650          # measured Content-Length, 2026-11-28
EXTRACTED_BYTES=32328767897    # sum of member sizes from the central directory
LIMIT_BYTES=50000000000        # 50 GB budget (experiments/README.md)
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HELPER="$HERE/doclaynet_zip.py"
OUT="$DATA_ROOT/doclaynet/raw"
PY="${PYTHON:-python3}"

die() { echo "get_doclaynet: ERROR: $*" >&2; exit 1; }
mkdir -p "$OUT"
command -v "$PY" >/dev/null || die "$PY not found"
command -v curl >/dev/null || die "curl not found"

if [[ "$SPLITS" == "all" ]]; then SPLIT_LIST="train,val,test"; else SPLIT_LIST="$SPLITS"; fi

all_done=1
for s in ${SPLIT_LIST//,/ }; do [[ -f "$OUT/.complete-$s" ]] || all_done=0; done
if [[ $all_done == 1 ]]; then
  echo "get_doclaynet: splits $SPLIT_LIST already complete in $OUT (delete $OUT/.complete-* to recheck)"
  exit 0
fi

free_bytes() { df -PB1 "$1" | awk 'NR==2 {print $4}'; }

if [[ "$SPLITS" == "all" ]]; then
  (( ZIP_BYTES <= LIMIT_BYTES )) || [[ "${ALLOW_OVER_50GB:-0}" == 1 ]] \
    || die "download $ZIP_BYTES bytes exceeds 50 GB; set ALLOW_OVER_50GB=1 after owner approval"
  ZIP="$OUT/DocLayNet_core.zip"
  if [[ ! -f "$ZIP" ]]; then
    have=0; [[ -f "$ZIP.part" ]] && have=$(stat -c %s "$ZIP.part")
    need=$(( ZIP_BYTES - have + EXTRACTED_BYTES ))
    (( $(free_bytes "$OUT") > need )) || die "need ~$need free bytes in $OUT for zip + extraction"
    echo "get_doclaynet: downloading $URL ($ZIP_BYTES bytes, resumes if interrupted)"
    curl -L --fail --retry 5 --retry-delay 10 -C - -o "$ZIP.part" "$URL"
    got=$(stat -c %s "$ZIP.part")
    [[ "$got" == "$ZIP_BYTES" ]] || die "size $got != expected $ZIP_BYTES; delete $ZIP.part and retry"
    mv "$ZIP.part" "$ZIP"
  fi
  echo "get_doclaynet: extracting (CRC of every member is checked)"
  if command -v unzip >/dev/null; then
    unzip -q -n "$ZIP" 'COCO/*.json' 'PNG/*' -d "$OUT" || die "unzip failed"
  else
    "$PY" -I -c 'import sys,zipfile; z=zipfile.ZipFile(sys.argv[1]); \
[z.extract(m, sys.argv[2]) for m in z.infolist() if m.filename.startswith(("COCO/","PNG/")) and not m.filename.endswith(".DS_Store")]' \
      "$ZIP" "$OUT" || die "python extraction failed"
  fi
else
  echo "get_doclaynet: planning subset $SPLIT_LIST (reads the zip index with range requests)"
  plan=$("$PY" -I "$HELPER" plan "$URL" "$SPLIT_LIST") || die "could not read the archive index"
  dl=$("$PY" -I -c 'import json,sys; print(json.loads(sys.argv[1])["download_bytes"])' "$plan")
  disk=$("$PY" -I -c 'import json,sys; print(json.loads(sys.argv[1])["disk_bytes"])' "$plan")
  echo "get_doclaynet: subset needs $dl bytes download, $disk bytes on disk"
  (( dl <= LIMIT_BYTES )) || [[ "${ALLOW_OVER_50GB:-0}" == 1 ]] \
    || die "download $dl bytes exceeds 50 GB; set ALLOW_OVER_50GB=1 after owner approval"
  (( $(free_bytes "$OUT") > disk )) || die "not enough free space in $OUT ($disk bytes needed)"
  "$PY" -I "$HELPER" extract "$URL" "$SPLIT_LIST" "$OUT" -j "$JOBS" || die "range extraction failed (re-run to resume)"
fi

echo "get_doclaynet: verifying"
"$PY" -I "$HELPER" verify "$OUT" "$SPLIT_LIST" || die "verification failed; see lines above"
for s in ${SPLIT_LIST//,/ }; do date -u +%FT%TZ > "$OUT/.complete-$s"; done
if [[ "$SPLITS" == "all" && "$KEEP_ZIP" != 1 && -f "$OUT/DocLayNet_core.zip" ]]; then
  rm -f "$OUT/DocLayNet_core.zip"; echo "get_doclaynet: removed zip (KEEP_ZIP=1 keeps it)"
fi
echo "get_doclaynet: done -> $OUT"
