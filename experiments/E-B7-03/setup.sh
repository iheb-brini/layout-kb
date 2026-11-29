#!/usr/bin/env bash
# E-B7-03 setup: check the environments and weights of E-B2-02, E-B2-04 and E-B6-01 (reused, not
# rebuilt), download HORAE-LSv2 (md5-checked) and TextBite v1.0.2 (CRC per file) from Zenodo, convert both to COCO, apply
# the committed splits, and prepare the YOLO training copies. Safe to re-run.
#
# Env:
#   KB_ROOT, DATA_ROOT        required
#   ACCEPT_HORAE_IMAGES=1     required to download the HORAE-LSv2 images (README "Licences": the
#                             annotations are CC BY 4.0, the images keep each library's own terms)
#   NO_PADDLE=1               do not require the E-B6-01 environment (then run.sh needs
#                             ZS_METHODS without paddleocr-vl)
#   DATASETS                  "horae-lsv2 textbite" (default)
#   PREP_WORKERS=8            processes for the resized training copies
#   HORAE_SIZE_MISMATCH=drop  drop (default), keep or scale: what prep_data.py horae does with pages whose CSV
#                             width/height differ from the JPEG (47 on the DGX, 2026-11-28; see prep_data.py)
#   HORAE_NO_README=1         go on without the HORAE record README.md (Zenodo blocked; provenance only)
#   SKIP_YOLO_COPIES=1        stop before the YOLO training copies (section 5); zero-shot jobs only
#   NO_ZS_DETECTORS=1         do not require the E-B2-02 detector venvs (their zero-shot runs are done)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$HERE/common.sh"
DATASETS="${DATASETS:-horae-lsv2 textbite}"
for t in curl md5sum sha256sum git; do command -v "$t" >/dev/null || die "$t not found"; done

# ---------------------------------------------------------------- 1. earlier packs (reused by path)
# NO_ZS_DETECTORS=1: do not require the three E-B2-02 detector venvs (only the scorer). On the DGX, 2026-11-28, they
# were deleted to free quota after all six detector zero-shot runs had finished; the fine-tuning steps do not use them.
[ "${NO_ZS_DETECTORS:-0}" = 1 ] && E_B2_02_METHODS=""
MISSING="$( { check_e_b2_02 || true; check_e_b2_04 || true; [ "${NO_PADDLE:-0}" = 1 ] || check_e_b6_01 || true; } 2>&1 )"
if [ -n "$MISSING" ]; then
  echo "$MISSING" >&2
  die "E-B7-03 reuses the environments and weights of E-B2-02, E-B2-04 and E-B6-01. Run the setup.sh named above first
  (E-B2-02/setup.sh also fetches DocLayNet val+test, 4.2 GB; E-B2-04/setup.sh fetches the full DocLayNet, 30 GB;
  E-B6-01/setup.sh builds its env and weights before it stops at its OmniDocBench licence gate, which is enough here).
  Set NO_PADDLE=1 to go on without PaddleOCR-VL."
fi
info "earlier packs: environments and weights present"
# yolov8n.pt for the AMP check of the fine-tuning jobs (see job.sh): the fork's own URL does not exist.
if ! { [ -f "$W_YOLOV8N" ] && echo "$YOLOV8N_SHA256  $W_YOLOV8N" | sha256sum -c --quiet - 2>/dev/null; }; then
  mkdir -p "$(dirname "$W_YOLOV8N")"
  curl -fsSL --retry 3 -o "$W_YOLOV8N.part" "$YOLOV8N_URL" || die "download failed: $YOLOV8N_URL"
  echo "$YOLOV8N_SHA256  $W_YOLOV8N.part" | sha256sum -c --quiet - || die "sha256 mismatch for yolov8n.pt"
  mv "$W_YOLOV8N.part" "$W_YOLOV8N"
fi
info "ok: $W_YOLOV8N"
"$PY_STD" -I "$PACK_DIR/views.py" check-mapping "$PACK_DIR/mapping_horae-lsv2.json" "$PACK_DIR/mapping_textbite.json" \
  || die "mapping check failed"
"$PY_YOLO" -c "import PIL; print('Pillow', PIL.__version__)" || die "Pillow missing in $ENV_YOLO"

# ---------------------------------------------------------------- download helper (Zenodo REST API)
# URL form https://zenodo.org/api/records/<id>/files/<key>/content = "links.self" of each file in
# https://zenodo.org/api/records/<id>; md5 and size from the same JSON (read 2026-11-28).
fetch_zenodo() {  # record key dest md5 size
  local rec="$1" key="$2" dest="$3" md5="$4" size="$5"
  if [ -f "$dest" ] && [ -f "$dest.md5ok" ]; then info "ok: $dest"; return 0; fi
  mkdir -p "$(dirname "$dest")"
  info "downloading $key from Zenodo record $rec ($size bytes)"
  curl -fL --retry 5 --retry-delay 10 -C - -o "$dest.part" "https://zenodo.org/api/records/$rec/files/$key/content" \
    || die "download failed: record $rec file $key (re-run setup.sh to resume)"
  [ "$(stat -c %s "$dest.part")" = "$size" ] || die "size mismatch for $key: want $size bytes (delete $dest.part and re-run)"
  echo "$md5  $dest.part" | md5sum -c --quiet - || die "md5 mismatch for $key (delete $dest.part and re-run)"
  mv "$dest.part" "$dest"; date -u +%FT%TZ > "$dest.md5ok"
}
free_gb() { df -Pk "$1" | awk 'NR==2 {printf "%d", $4/1048576}'; }

for DS in $DATASETS; do
  ds_settings "$DS"
  RAW="$DS_DIR/raw"; mkdir -p "$RAW" "$DS_COCO"
  case "$DS" in
  # ---------------------------------------------------------------- 2. HORAE-LSv2
  horae-lsv2)
    # Record 16919911 (v2.0, 2025-08-21, cc-by-4.0). We need README.md, metadata.zip, images.zip;
    # labels.zip (YOLO, another 14-class ontology) and extras.zip (HTML views) are not used.
    # HORAE_NO_README=1: go on without the record's README.md (provenance only, not read by any script).
    # Used on the DGX on 2026-11-28, where Zenodo answered 403 and the owner copied the zips in by hand.
    if [ "${HORAE_NO_README:-0}" = "1" ] && [ ! -f "$RAW/README.md.md5ok" ]; then
      info "HORAE_NO_README=1: README.md not fetched (see Zenodo record 16919911 for the licence text)"
    else
      fetch_zenodo 16919911 README.md "$RAW/README.md" 066c951402b61dd5027e63c15d73179a 17640
    fi
    fetch_zenodo 16919911 metadata.zip "$RAW/metadata.zip" a4de7cc226b8aeda32f35b297499dde5 3892857
    if [ ! -f "$RAW/images.zip.md5ok" ]; then
      [ "${ACCEPT_HORAE_IMAGES:-0}" = "1" ] || die "HORAE-LSv2 images keep the terms of each holding library (Zenodo README.md, 'License';
  README of this pack, 'Licences'). Read that section, then re-run with ACCEPT_HORAE_IMAGES=1 (1.53 GB)."
      fetch_zenodo 16919911 images.zip "$RAW/images.zip" 9a6b73e3282040b45a12c17b922f9404 1528196957
    fi
    "$PY_YOLO" -I "$PACK_DIR/prep_data.py" unzip "$RAW/metadata.zip" "$RAW/metadata"
    "$PY_YOLO" -I "$PACK_DIR/prep_data.py" unzip "$RAW/images.zip" "$RAW/images"
    n=$(find "$RAW/images" -maxdepth 1 -name '*.jpg' | wc -l)
    [ "$n" -eq 555 ] || die "expected 555 JPEG files in $RAW/images (Zenodo description), found $n"
    if [ ! -f "$DS_COCO/all.json" ]; then
      "$PY_YOLO" -I "$PACK_DIR/prep_data.py" horae --csv "$RAW/metadata/HORAE_LSv2_elements.csv" --images-dir "$RAW/images" \
        --out "$DS_COCO/all.json" --stats "$DS_COCO/convert_stats.json" --on-size-mismatch "${HORAE_SIZE_MISMATCH:-drop}" \
        || die "HORAE conversion failed"
    fi
    # Measured on 2026-11-28 from metadata.zip (md5 a4de7cc2...): 22,964 CSV rows, 546 page names,
    # 542 matching an image of images.zip, 22,711 boxes after dropping 18 degenerate ones.
    "$PY_STD" -I - "$DS_COCO/convert_stats.json" <<'EOF' || die "HORAE conversion counts differ from the measured ones (see convert_stats.json)"
import json, sys
s = json.load(open(sys.argv[1]))
print({k: (len(v) if isinstance(v, list) else v) for k, v in s.items() if k != "per_class"})
assert s["csv_rows"] == 22964 and s["csv_pages"] == 546, "CSV changed"
dropped = [m for m in s["pages_size_mismatch"] if m.get("action", "dropped") == "dropped"]
if s["pages_size_mismatch"]:
    print(f"WARNING: {len(s['pages_size_mismatch'])} pages have CSV width/height != JPEG; {len(dropped)} dropped "
          "(HORAE_SIZE_MISMATCH=scale keeps them, see convert_stats.json 'action')")
assert s["pages_matched"] + len(dropped) == 542, "page/image matching changed"
EOF
    ;;
  # ---------------------------------------------------------------- 3. TextBite
  textbite)
    # Record 15746283 (v1.0.2, 2025-06-26, cc-by-4.0), the version the dataset's GitHub README links;
    # E-B4-03 scores the same record. Only coco/{dev,test}.json and the 8,449 images are fetched,
    # member by member with HTTP range requests through experiments/E-B4-03/textbite_zip.py (CRC-32
    # per member, resumable), into the folder E-B4-03 also uses. alto/ and pagexml/ are not needed.
    # No whole-archive md5 is possible this way; the archive size is checked against the Zenodo API.
    RAW="$TEXTBITE_RAW"; mkdir -p "$RAW"
    [ -f "$B403_ZIP" ] || die "missing $B403_ZIP (pull the E-B4-03 pack; it holds the TextBite range helper)"
    if [ ! -f "$RAW/.e-b7-03-fetched" ]; then
      fg=$(free_gb "$RAW"); [ "$fg" -ge 18 ] || die "need about 18 GB free in $RAW (images 11.6 GB + training copies), have ${fg} GB"
      "$PY_YOLO" -I "$PACK_DIR/prep_data.py" textbite-fetch "$TEXTBITE_URL" "$RAW" --expect-size "$TEXTBITE_ZIP_SIZE" -j 8 \
        || die "TextBite range download failed (re-run setup.sh to resume)"
      date -u +%FT%TZ > "$RAW/.e-b7-03-fetched"
    fi
    n=$(find "$RAW/images" -maxdepth 1 -name '*.jpg' | wc -l)
    [ "$n" -eq 8449 ] || die "expected 8449 JPEG files in $RAW/images (Zenodo description: 8,449 pages), found $n"
    [ -f "$RAW/coco/dev.json" ] && [ -f "$RAW/coco/test.json" ] || die "missing $RAW/coco/dev.json or test.json"
    for s in dev test; do
      if [ ! -f "$DS_COCO/$s.json" ] || [ ! -f "$DS_COCO/convert_stats_$s.json" ]; then
        "$PY_YOLO" -I "$PACK_DIR/prep_data.py" textbite --in "$RAW/coco/$s.json" --images-dir "$RAW/images" \
          --out "$DS_COCO/$s.json" --stats "$DS_COCO/convert_stats_$s.json" || die "TextBite $s conversion failed"
      fi
    done
    # Measured 2026-11-28 (coco/*.json of record 15746283; the same boxes as 15113923): dev 7,485 pages /
    # 119,062 boxes, test 964 / 16,397.
    "$PY_STD" -I - "$DS_COCO" <<'EOF' || die "TextBite counts differ from the measured ones"
import json, sys
for s, n_img, n_box in (("dev", 7485, 119062), ("test", 964, 16397)):
    st = json.load(open(f"{sys.argv[1]}/convert_stats_{s}.json"))
    print(s, {k: (len(v) if isinstance(v, list) else v) for k, v in st.items() if k not in ("per_class",)})
    assert st["images_in"] == n_img and st["annotations_in"] == n_box, s
    if st["pages_size_mismatch"]:
        print(f"WARNING {s}: {len(st['pages_size_mismatch'])} pages dropped: JSON width/height differ from the JPEG")
EOF
    ;;
  esac

  # ---------------------------------------------------------------- 4. splits, predictor inputs
  "$PY_YOLO" -I "$PACK_DIR/prep_data.py" apply-split --split "$SPLIT_FILE" --dataset "$DS" --coco-dir "$DS_COCO" \
    || die "applying $SPLIT_FILE failed"
  "$PY_YOLO" -I "$PACK_DIR/prep_data.py" pseudo-gt --gt "$DS_COCO/test.json" --out "$DS_COCO/test_doclaynet_space.json"
  "$PY_YOLO" -I "$PACK_DIR/prep_data.py" pagelist --gt "$DS_COCO/test.json" --out "$DS_COCO/test_pagelist.json"

  # ---------------------------------------------------------------- 5. YOLO training copies (train + val pages)
  # SKIP_YOLO_COPIES=1: stop after section 4 (enough for the zero-shot jobs). Used on the DGX, 2026-11-28, to run
  # the zero-shot detectors before freeing the quota the training copies need; re-run without it before fine-tuning.
  if [ "${SKIP_YOLO_COPIES:-0}" = "1" ]; then
    info "SKIP_YOLO_COPIES=1: $DS training copies not made (zero-shot inputs are ready)"
  elif [ ! -f "$DS_DIR/yolo/.ok" ]; then
    "$PY_YOLO" -I "$PACK_DIR/prep_data.py" yolo-images --coco "$DS_COCO/train.json" "$DS_COCO/val.json" \
      --images-dir "$DS_IMAGES" --out "$DS_DIR/yolo/images" --max-side 1600 --workers "${PREP_WORKERS:-8}" || die "resizing failed"
    "$PY_YOLO" -I "$PACK_DIR/prep_data.py" yolo-labels --coco "$DS_COCO/train.json" "$DS_COCO/val.json" \
      --out "$DS_DIR/yolo/labels" || die "YOLO labels failed"
    date -u +%FT%TZ > "$DS_DIR/yolo/.ok"
  fi
  info "$DS ready: $(cat "$DS_COCO/split_stats.json" | tr -d '\n' | cut -c1-300)"
done

du -sh "$HORAE_DIR" "$TEXTBITE_DIR" 2>/dev/null || true
info "setup done. Next: SHORT=1 bash run.sh   (smoke test), then bash run.sh"
