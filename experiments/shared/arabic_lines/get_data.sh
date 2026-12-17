#!/usr/bin/env bash
# Download (or accept hand-placed copies of) the raw Arabic-script line datasets, then run
# prepare.py for each. Idempotent: finished steps are skipped. Facts and sources: README.md,
# datasets.json.
#
#   DATASETS="badam vml-ahte" bash get_data.sh       # subset (default: every ungated dataset)
#   ACCEPT_ARAMS=1   adds arams   (CC BY-NC-SA 4.0; owner approved research use)
#   ACCEPT_MAKHZAN=1 adds makhzan (CC-BY-NC-SA-4.0; needs the owner's decision)
#   PREPARE=0        download only;  OVERWRITE=1  rebuild prepared folders
#   KEEP_ARCHIVES=1  (default) keep archives after extraction; 0 deletes them after the checks
#   PY=...           python with numpy + Pillow for prepare.py (default: E-B3-02's kraken venv)
#
# Every download also accepts a file the owner saved by hand at the printed path (Zenodo sometimes
# answers HTTP 403 to the DGX): the size (and md5/sha256 where published) is checked, then used.
# USER_AGENT (default research-page-fetcher/1.0): Zenodo answers 403 to curl's default agent (2026-12-17).
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory (outside the repository)}"

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_ROOT="$DATA_ROOT/arabic-lines"
RAW_ROOT="$OUT_ROOT/_raw"
PY="${PY:-$DATA_ROOT/_envs/kraken/bin/python}"
ACCEPT_ARAMS="${ACCEPT_ARAMS:-0}"
ACCEPT_MAKHZAN="${ACCEPT_MAKHZAN:-0}"
DEFAULT="badam muharaf vml-ahte vml-moc rasm agapet tq2025"
[ "$ACCEPT_ARAMS" = 1 ] && DEFAULT="$DEFAULT arams"
[ "$ACCEPT_MAKHZAN" = 1 ] && DEFAULT="$DEFAULT makhzan"
DATASETS="${DATASETS:-$DEFAULT}"
KEEP_ARCHIVES="${KEEP_ARCHIVES:-1}"

log()  { printf '[get_data %(%H:%M:%S)T] %s\n' -1 "$*"; }
fail() { printf '[get_data] FAILED: %s\n' "$*" >&2; exit 1; }
mkdir -p "$RAW_ROOT"

# fetch URL DEST SIZE [md5:<hex>|sha256:<hex>|tofu]
# tofu = no checksum published: the sha256 of the first good copy is stored next to it and checked later.
fetch() {
  local url="$1" dest="$2" size="$3" sum="${4:-}"
  mkdir -p "$(dirname "$dest")"
  if [ -f "$dest" ] && [ "$(stat -c %s "$dest")" = "$size" ]; then
    log "present: $(basename "$dest") ($size bytes)"
  else
    log "downloading $(basename "$dest") ($size bytes) from $url"
    if ! curl -fL --retry 5 -C - -A "${USER_AGENT:-research-page-fetcher/1.0}" -o "$dest" "$url"; then
      fail "download of $url failed (Zenodo sometimes answers 403 to this host).
  Download it by hand and save it as
    $dest
  (expected size $size bytes${sum:+, $sum}), then re-run this script."
    fi
  fi
  [ "$(stat -c %s "$dest")" = "$size" ] || fail "$dest: size $(stat -c %s "$dest") != $size (delete it and re-run)"
  case "$sum" in
    md5:*)    echo "${sum#md5:}  $dest" | md5sum -c --quiet - || fail "$dest: md5 mismatch" ;;
    sha256:*) echo "${sum#sha256:}  $dest" | sha256sum -c --quiet - || fail "$dest: sha256 mismatch" ;;
    tofu)     if [ -f "$dest.sha256" ]; then sha256sum -c --quiet "$dest.sha256" || fail "$dest: differs from the first copy"
              else sha256sum "$dest" > "$dest.sha256"; log "no published checksum; stored $(cut -c1-16 "$dest.sha256")… in $dest.sha256"; fi ;;
  esac
}
drop() { if [ "$KEEP_ARCHIVES" = 0 ]; then rm -f "$1"; log "removed $1"; fi; }
unzip_py() { python3 -I -m zipfile -e "$1" "$2" || fail "could not extract $1"; }

# ------------------------------------------------------------------ kraken default-model lists
# Same files and pins as experiments/E-B3-05/setup.sh (Zenodo 22879549, Apache-2.0): which pages the
# kraken 7.2 default segmentation model was trained, validated and tested on (blla_trained flag).
BL_DIR="$DATA_ROOT/_weights/kraken-7.2-blla-lists"
for spec in "train 407388 4a1459d45955401d5f14808dc2deddbf" "val 36889 bc1ef5afd206ea8046e269b8ef88b35f" \
            "test 36131 165ebaa4f720eb4b904a06786d4d8de7"; do
  read -r n sz m <<<"$spec"
  fetch "https://zenodo.org/api/records/22879549/files/$n.lst/content" "$BL_DIR/$n.lst" "$sz" "md5:$m"
done

get_one() {
  local ds="$1" R
  case "$ds" in
  badam)
    # Zenodo 3274428, CC-BY-SA-4.0. Same location and pins as E-B3-05 (shared with it).
    R="$DATA_ROOT/badam/raw"; mkdir -p "$R"
    if [ ! -f "$R/.extracted_ok" ]; then
      fetch "https://zenodo.org/api/records/3274428/files/badam.tar/content" "$R/badam.tar" 4645529600 \
            md5:02b9f8fbc1077e0c2d23bb1304c4931f
      tar --no-same-owner -xf "$R/badam.tar" -C "$R" || fail "BADAM extraction failed"
      for s in "train 320" "val 80"; do
        read -r d n <<<"$s"
        x=$(find "$R/badam/$d" -type f -name '*.plain.xml' | wc -l)
        [ "$x" = "$n" ] || fail "BADAM $d: $x PAGE files, expected $n"
      done
      touch "$R/.extracted_ok"; drop "$R/badam.tar"
    fi ;;
  muharaf)
    # Zenodo 21453896, CC-BY-NC-SA-4.0 (owner approved research use 2026-11-28). Split set0 from
    # Muharaf-public, Zenodo 11492215. Same location and pins as E-B3-05.
    log "Muharaf is non-commercial (CC-BY-NC-SA-4.0): no overlays, nothing into probe/."
    R="$DATA_ROOT/muharaf-pagexml/raw"; local S="$DATA_ROOT/muharaf-pagexml/split"; mkdir -p "$R" "$S"
    if [ ! -f "$R/.extracted_ok" ]; then
      fetch "https://zenodo.org/api/records/21453896/files/public_data_files_corrected.tar.bz2/content" \
            "$R/public_data_files_corrected.tar.bz2" 3038458355 md5:d8f9cbf3a4307da3c46d5f263826e49f
      tar --no-same-owner -xjf "$R/public_data_files_corrected.tar.bz2" -C "$R" || fail "Muharaf extraction failed"
      x=$(find "$R/muharaf" -maxdepth 1 -name '*.xml' | wc -l)
      [ "$x" -ge 1216 ] || fail "Muharaf: $x PAGE files, expected at least 1216"
      touch "$R/.extracted_ok"; drop "$R/public_data_files_corrected.tar.bz2"
    fi
    if [ ! -f "$S/.ok" ]; then
      fetch "https://zenodo.org/api/records/11492215/files/public_1100_untrained.zip/content" \
            "$S/public_1100_untrained.zip" 96461 md5:6b54aeada83897392038f31cd15a45ce
      python3 -I - "$S" <<'EOF' || fail "Muharaf split: could not read set0"
import json, sys, zipfile
from pathlib import Path
d = Path(sys.argv[1])
with zipfile.ZipFile(d / "public_1100_untrained.zip") as z:
    for n in ("train", "valid", "test"):
        m = f"trials/public_1100_untrained/set0/pretrain_{n}_1150.json"
        (d / Path(m).name).write_bytes(z.read(m))
        print(n, len(json.loads((d / Path(m).name).read_text())))
EOF
      touch "$S/.ok"
    fi ;;
  arams)
    # HF Archatext/AraMS-28k @ 23ef0913…, CC BY-NC-SA 4.0. Same file, pins and location as E-B4-03.
    [ "$ACCEPT_ARAMS" = 1 ] || fail "AraMS-28k is CC BY-NC-SA 4.0: set ACCEPT_ARAMS=1 (owner approved research use)"
    R="$DATA_ROOT/arams-28k/raw"; mkdir -p "$R"
    if [ -z "$(find "$R" -name '*_unified.json' 2>/dev/null | sed -n 1p)" ]; then
      fetch "https://huggingface.co/datasets/Archatext/AraMS-28k/resolve/23ef0913232cec0a0c23bde075e5e5c005acab55/AraMS-28k.zip" \
            "$R/AraMS-28k.zip" 2042258305 sha256:376c1e19bf04d678f1052505e45e805dd2753ea182cb146614a546027925fa55
      unzip_py "$R/AraMS-28k.zip" "$R"; drop "$R/AraMS-28k.zip"
    fi
    [ -n "$(find "$R" -name '*_unified.json' | sed -n 1p)" ] || fail "AraMS-28k: no *_unified.json in $R" ;;
  vml-ahte)
    # GitHub beratkurar/arabic_handwritten_textline_extraction_dataset (MIT), ahte_dataset.zip
    # 45,521,082 bytes (GitHub tree API); no checksum published -> tofu.
    R="$RAW_ROOT/vml-ahte"; mkdir -p "$R"
    if [ ! -f "$R/.extracted_ok" ]; then
      fetch "https://raw.githubusercontent.com/beratkurar/arabic_handwritten_textline_extraction_dataset/cea11557ad4501ac02085bdd66a661ae51fae139/ahte_dataset.zip" \
            "$R/ahte_dataset.zip" 45521082 tofu
      unzip_py "$R/ahte_dataset.zip" "$R"
      for s in "train 20" "test 10"; do
        read -r d n <<<"$s"; x=$(find "$R/ahte_${d}_ground_xml" -name '*.xml' | wc -l)
        [ "$x" = "$n" ] || fail "VML-AHTE $d: $x xml, expected $n"
      done
      touch "$R/.extracted_ok"
    fi ;;
  vml-moc)
    # Zenodo 3559101, CC-BY-4.0, moc_dataset.zip.
    R="$RAW_ROOT/vml-moc"; mkdir -p "$R"
    if [ ! -f "$R/.extracted_ok" ]; then
      fetch "https://zenodo.org/api/records/3559101/files/moc_dataset.zip/content" "$R/moc_dataset.zip" 27133981 \
            md5:c13ed7fd81af7404643ab0986aee6566
      unzip_py "$R/moc_dataset.zip" "$R"
      for s in "train 20" "test 10"; do
        read -r d n <<<"$s"; x=$(find "$R/moc_dataset/$d/moc_${d}_xml" -name '*.xml' | wc -l)
        [ "$x" = "$n" ] || fail "VML-MOC $d: $x xml, expected $n"
      done
      touch "$R/.extracted_ok"
    fi ;;
  rasm)
    # British Library, DOI 10.23636/1135, Public Domain Mark 1.0. Two zips (9.34 GB), Deflate64
    # entries (zip method 9): Python's zipfile cannot read them, `unzip` (Info-ZIP) or `7z` can.
    # The BL page gives CRC64NVME checksums only; size + tofu sha256 are checked here.
    R="$RAW_ROOT/rasm"; mkdir -p "$R"
    if [ ! -f "$R/.extracted_ok" ]; then
      fetch "https://bl.iro.bl.uk/bitstreams/ddf88f7e-4729-4d6a-8d1e-5eabf6fbbea5/download" "$R/RASM2019_part_1.zip" 4007976591 tofu
      fetch "https://bl.iro.bl.uk/bitstreams/16fac2b4-5314-43ef-b079-a361e6fbfb97/download" "$R/RASM2019_part_2.zip" 5334502505 tofu
      for p in 1 2; do
        mkdir -p "$R/part$p"
        if command -v unzip >/dev/null; then unzip -q -o "$R/RASM2019_part_$p.zip" -d "$R/part$p" || fail "unzip part $p failed"
        elif command -v 7z >/dev/null; then 7z x -y -o"$R/part$p" "$R/RASM2019_part_$p.zip" >/dev/null || fail "7z part $p failed"
        else fail "RASM zips use Deflate64: install unzip or p7zip"; fi
      done
      x=$(find "$R/part1" "$R/part2" -name '*.xml' | wc -l)
      [ "$x" = 120 ] || fail "RASM: $x xml, expected 120 (60 per part)"
      touch "$R/.extracted_ok"; drop "$R/RASM2019_part_1.zip"; drop "$R/RASM2019_part_2.zip"
    fi ;;
  agapet)
    # Zenodo 15473122, CC-BY-4.0, three zips (Transkribus PAGE).
    R="$RAW_ROOT/agapet"; mkdir -p "$R"
    if [ ! -f "$R/.extracted_ok" ]; then
      local base="https://zenodo.org/api/records/15473122/files"
      fetch "$base/SA-418%20(13th%20cent).zip/content" "$R/zips/SA-418.zip" 366104900 md5:4cf6ebb1be75511f59bd6c23726cfef0
      fetch "$base/Sin423%20(17th%20cent).zip/content" "$R/zips/Sin423.zip" 63458654 md5:c27b5ed444d587f27f330dc7684dce85
      fetch "$base/BnF%20Arabe%2076%20pp%2068-78.zip/content" "$R/zips/BnF_Arabe_76.zip" 97007724 md5:23348293f23da17ba20956971cb076b4
      for z in SA-418 Sin423 BnF_Arabe_76; do unzip_py "$R/zips/$z.zip" "$R/$z"; done
      x=$(find "$R/SA-418" "$R/Sin423" "$R/BnF_Arabe_76" -name '*.xml' ! -iname 'mets*' | wc -l)
      [ "$x" = 592 ] || log "WARNING: agapet: $x PAGE files, expected 592 (342 + 239 + 11; zip directories read 2026-12-02)"
      touch "$R/.extracted_ok"
    fi ;;
  tq2025)
    # Zenodo 17107061, CC-BY-SA-4.0, ten ALTO zips + metadata CSV (45 folios).
    R="$RAW_ROOT/tq2025"; mkdir -p "$R/zips"
    if [ ! -f "$R/.extracted_ok" ]; then
      local base="https://zenodo.org/api/records/17107061/files"
      while read -r f sz m; do
        fetch "$base/$f/content" "$R/zips/$f" "$sz" "md5:$m"
        case "$f" in *.zip) unzip_py "$R/zips/$f" "$R/${f%.zip}" ;; esac
      done <<'EOF'
bnf_arabe3431_alto.zip 14579516 98ea1d76b16a5b72d3b4dcfb279d9940
Istanbul_alto.zip 52929740 1973962aeffbf57d327c96b5b4c42423
gotha_msorienta109_alto.zip 1644510 12bd965be1b5c6df8ccec0851b2e6906
gotha_msorient_a26_alto.zip 4324933 254b0fe3800d5b06844569b2e48edace
berlin_glaser129_alto.zip 2454764 708431785175f39d414f4a544a010bfa
bnf_arabe3318_alto.zip 14789751 9dd8fdd2e6b121e34b7df618798a19f6
gotha_msorienta2169_alto.zip 2255250 53321a2550bedcf62728a7881fa2ce08
bnf_arabe1666_alto.zip 63646202 dbfa8fac8e78271d3d260f0380e8ece2
berlin_msoroct2546_alto.zip 2525223 3181828f2c49c119da32b5b1a7500812
bnf_arabe1031_alto.zip 29149896 80d4dac4dd067ae9155745edab1ff4a6
TranscriboQuest_2025_Arabic_metadata.csv 1272 9cd7611057b856f9fa37c1d17871f73f
EOF
      x=$(find "$R" -path "$R/zips" -prune -o -name '*.xml' ! -iname 'mets*' -print | wc -l)
      [ "$x" = 45 ] || log "WARNING: tq2025: $x ALTO files, the metadata CSV's folio_count sums to 45"
      touch "$R/.extracted_ok"
    fi ;;
  makhzan)
    # Zenodo 19861912, CC-BY-NC-SA-4.0: NON-COMMERCIAL, needs the owner's decision (ACCEPT_MAKHZAN=1).
    [ "$ACCEPT_MAKHZAN" = 1 ] || fail "OpenITI MAKHZAN is CC-BY-NC-SA-4.0: set ACCEPT_MAKHZAN=1 once the owner approves"
    R="$RAW_ROOT/makhzan"; mkdir -p "$R"
    if [ ! -f "$R/.extracted_ok" ]; then
      local base="https://zenodo.org/api/records/19861912/files"
      fetch "$base/OpenITI-Makhzan_Metadata_2026-1-2.tsv/content" "$R/OpenITI-Makhzan_Metadata_2026-1-2.tsv" 568495 \
            md5:26e448803e90274a228ebee2a9df7e96
      fetch "$base/OpenITI-Makhzan_Data_2026-1-2.zip/content" "$R/OpenITI-Makhzan_Data_2026-1-2.zip" 6109859716 \
            md5:347a06a5714091665b7292775840a0f0
      unzip_py "$R/OpenITI-Makhzan_Data_2026-1-2.zip" "$R/outer"
      n=0
      while IFS= read -r -d '' z; do
        unzip_py "$z" "$R/docs/$(basename "${z%.zip}")"; n=$((n + 1))
      done < <(find "$R/outer" -name 'Doc*.zip' -print0)
      [ "$n" = 208 ] || log "WARNING: makhzan: $n document zips, expected 208 (outer zip directory read 2026-12-02)"
      touch "$R/.extracted_ok"; drop "$R/OpenITI-Makhzan_Data_2026-1-2.zip"
    fi ;;
  *) fail "unknown dataset '$ds' (badam muharaf arams vml-ahte vml-moc rasm agapet tq2025 makhzan)" ;;
  esac
}

for ds in $DATASETS; do
  log "== $ds"
  get_one "$ds"
  if [ "${PREPARE:-1}" = 1 ]; then
    [ -x "$PY" ] || fail "no python at $PY (run experiments/E-B3-02/setup.sh, or set PY to a python with numpy + Pillow)"
    if [ -f "$OUT_ROOT/$ds/splits.json" ] && [ "${OVERWRITE:-0}" != 1 ]; then
      log "$ds already prepared in $OUT_ROOT/$ds (OVERWRITE=1 to rebuild)"
    else
      "$PY" "$HERE/prepare.py" "$ds" --out "$OUT_ROOT/$ds" --data-root "$DATA_ROOT" --overwrite \
        || fail "prepare.py $ds failed"
    fi
  fi
done
log "done: $DATASETS -> $OUT_ROOT/<dataset>/"
