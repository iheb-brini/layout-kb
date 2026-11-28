#!/usr/bin/env bash
# E-B3-05 setup: checks the E-B3-02 kraken environment and evaluator, then downloads and
# unpacks cBAD 2019, BADAM, Muharaf (PAGE XML) and DIVA-HisDB, plus two small metadata
# files: the default model's train/val/test lists and the Muharaf authors' split.
# Idempotent: finished steps are skipped. Sources for every pinned value: README.md.
#
# Knobs: DATASETS="cbad2019 badam muharaf diva" (subset allowed), KEEP_ARCHIVES=1 (0 deletes
# each archive after its checks pass).
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory (outside the repository)}"

DATASETS="${DATASETS:-cbad2019 badam muharaf diva}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_DIR="$DATA_ROOT/_envs/kraken"
E302="$KB_ROOT/experiments/E-B3-02"
EVAL_DIR="$ENV_DIR/tools/TranskribusBaseLineEvaluationScheme_v0.1.3"
EVAL_JAR="$EVAL_DIR/TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar"
EVAL_JAR_SHA256="ede5b057efec80d548e280041234b0c5c567f98ab75cdc4215355532b98df440"  # same pin as E-B3-02
KRAKEN_VERSION="7.2"
BLLA_MD5="f3d933d00dba8b47bbc2f11804cd32f0"   # Zenodo 22879549 files[] blla.mlmodel

log()  { printf '[setup %(%H:%M:%S)T] %s\n' -1 "$*"; }
fail() { printf '[setup] FAILED: %s\n' "$*" >&2; exit 1; }
need_e302() { fail "$1. This pack reuses E-B3-02's kraken venv, Java and evaluator: run
    cd \$KB_ROOT/experiments/E-B3-02 && bash setup.sh
  first (it also downloads cBAD 2017, 4.19 GB), then re-run this script."; }

# ---------------------------------------------------------------- E-B3-02 assets
[ -f "$E302/cbad_eval.py" ] || need_e302 "missing $E302/cbad_eval.py"
[ -x "$ENV_DIR/bin/python" ] || need_e302 "no kraken venv at $ENV_DIR"
# shellcheck disable=SC1091
source "$ENV_DIR/bin/activate"
have=$(python -c 'import importlib.metadata as m; print(m.version("kraken"))' 2>/dev/null || true)
[ "$have" = "$KRAKEN_VERSION" ] || need_e302 "kraken in $ENV_DIR is '${have:-absent}', expected $KRAKEN_VERSION"
command -v ketos >/dev/null || need_e302 "ketos CLI not found in $ENV_DIR"
[ -f "$ENV_DIR/java_path.txt" ] || need_e302 "no $ENV_DIR/java_path.txt"
JAVA_BIN="$(cat "$ENV_DIR/java_path.txt")"
"$JAVA_BIN" -version >/dev/null 2>&1 || need_e302 "java at $JAVA_BIN does not run"
[ -f "$EVAL_JAR" ] || need_e302 "evaluator jar missing at $EVAL_JAR"
echo "$EVAL_JAR_SHA256  $EVAL_JAR" | sha256sum -c --quiet - || need_e302 "evaluator jar checksum mismatch"
grep -q "Resulting F_1 value: 0.8058" "$ENV_DIR/tools/selftest.txt" 2>/dev/null \
  || log "WARNING: E-B3-02 evaluator self-test result not found or different ($ENV_DIR/tools/selftest.txt)"
BLLA=$(python -c 'from importlib import resources; print(resources.files("kraken").joinpath("blla.mlmodel"))')
[ -f "$BLLA" ] || need_e302 "default model not found at $BLLA"
[ "$(md5sum "$BLLA" | cut -d' ' -f1)" = "$BLLA_MD5" ] \
  || log "WARNING: blla.mlmodel md5 differs from Zenodo 22879549; the contamination subsets assume that model"
python -c 'import torch; raise SystemExit(0 if torch.cuda.is_available() else 1)' \
  || { [ "${ALLOW_CPU:-0}" = 1 ] || fail "torch sees no CUDA GPU (ALLOW_CPU=1 to continue)"; }
python -m py_compile "$HERE/eb305.py" || fail "eb305.py does not compile"
log "E-B3-02 environment ok: kraken $have, ketos, java, evaluator jar, $E302/cbad_eval.py"

# ---------------------------------------------------------------- helpers
fetch() {  # url dest size md5 label
  local url="$1" dest="$2" size="$3" md5="$4" label="$5"
  if [ -f "$dest" ] && [ "$(stat -c %s "$dest")" = "$size" ]; then
    log "$label: archive present"
  else
    log "$label: downloading $(basename "$dest") ($size bytes); resumes if interrupted"
    curl -fL --retry 5 -C - -o "$dest" "$url" || fail "$label: download failed (re-run to resume)"
  fi
  [ "$(stat -c %s "$dest")" = "$size" ] || fail "$label: size $(stat -c %s "$dest") != $size"
  log "$label: checking md5"
  echo "$md5  $dest" | md5sum -c --quiet - || fail "$label: md5 mismatch; delete $dest and re-run"
}
drop_archive() { if [ "${KEEP_ARCHIVES:-1}" = 0 ]; then rm -f "$1"; log "removed $1"; fi; }
count_files() { find "$1" -type f -iname "$2" | wc -l; }

need_gb=0
for d in $DATASETS; do
  case "$d" in
    cbad2019) need_gb=$((need_gb + 12)) ;;   # 4.67 zip + 4.75 extracted + work
    badam)    need_gb=$((need_gb + 12)) ;;   # 4.65 tar + ~4.6 extracted + work
    muharaf)  need_gb=$((need_gb + 8)) ;;    # 3.04 tar.bz2 + extracted (UNVERIFIED, about the same) + work
    diva)     need_gb=$((need_gb + 6)) ;;    # 1.30 tar.gz + extracted + nested zips unpacked
    *) fail "unknown dataset '$d' (cbad2019 badam muharaf diva)" ;;
  esac
done
mkdir -p "$DATA_ROOT"
free_gb=$(df -Pk "$DATA_ROOT" | awk 'NR==2{printf "%d", $4/1024/1024}')
log "free space under DATA_ROOT: ${free_gb} GB; this setup needs up to about ${need_gb} GB (less if already done)"
[ "$free_gb" -ge "$need_gb" ] || log "WARNING: less free space than the worst case; steps already done need none"

# ---------------------------------------------------------------- default model split lists
# Zenodo 22879549 (BLLA base model, Apache-2.0): train.lst / val.lst / test.lst, paths of the
# PAGE files the default model was trained, validated and tested on. Used to flag which
# cBAD 2019 and Muharaf test pages the zero-shot model has seen.
BL_DIR="$DATA_ROOT/_weights/kraken-7.2-blla-lists"
mkdir -p "$BL_DIR"
for spec in "train 407388 4a1459d45955401d5f14808dc2deddbf" "val 36889 bc1ef5afd206ea8046e269b8ef88b35f" \
            "test 36131 165ebaa4f720eb4b904a06786d4d8de7"; do
  read -r n sz m <<<"$spec"
  fetch "https://zenodo.org/api/records/22879549/files/$n.lst/content" "$BL_DIR/$n.lst" "$sz" "$m" "blla $n.lst"
done

# ---------------------------------------------------------------- cBAD 2019
# Zenodo 3568023, CC-BY-4.0. One zip: train/ (755), eval/ (755), test/ (1511), each with
# <stem>.jpg and page/<stem>.xml; test PAGE files contain Baseline elements.
if [[ " $DATASETS " == *" cbad2019 "* ]]; then
  R="$DATA_ROOT/cbad-2019/raw"; mkdir -p "$R"
  Z="$R/READ-ICDAR2019-cBAD-dataset.zip"
  if [ ! -f "$R/.extracted_ok" ]; then
    fetch "https://zenodo.org/api/records/3568023/files/READ-ICDAR2019-cBAD-dataset.zip/content" \
          "$Z" 4667928667 17f28f57b1239af40a8ef7cd80101059 "cBAD 2019"
    log "cBAD 2019: extracting"
    python -m zipfile -e "$Z" "$R" || fail "cBAD 2019: extraction failed"
    for spec in "train 755" "eval 755" "test 1511"; do
      read -r s n <<<"$spec"
      i=$(find "$R/$s" -maxdepth 1 -type f -iname '*.jpg' | wc -l); x=$(find "$R/$s/page" -maxdepth 1 -name '*.xml' | wc -l)
      [ "$i" = "$n" ] && [ "$x" = "$n" ] || fail "cBAD 2019 $s: $i images / $x xml, expected $n / $n"
      log "cBAD 2019 $s: $i images, $x PAGE XML"
    done
    touch "$R/.extracted_ok"
  fi
  drop_archive "$Z"
fi

# ---------------------------------------------------------------- BADAM
# Zenodo 3274428, CC-BY-SA-4.0 (record and the LICENSE file inside the tar). badam.tar:
# badam/{train,val}/<collection>/[<manuscript>/]<id>.plain.{xml,png,path}; 320 + 80 pages
# (all tar headers read 2026-11-28). The paper's 80-page test set is the val/ folder.
if [[ " $DATASETS " == *" badam "* ]]; then
  R="$DATA_ROOT/badam/raw"; mkdir -p "$R"
  T="$R/badam.tar"
  if [ ! -f "$R/.extracted_ok" ]; then
    fetch "https://zenodo.org/api/records/3274428/files/badam.tar/content" \
          "$T" 4645529600 02b9f8fbc1077e0c2d23bb1304c4931f "BADAM"
    log "BADAM: extracting"
    tar --no-same-owner -xf "$T" -C "$R" || fail "BADAM: extraction failed"
    for spec in "train 320" "val 80"; do
      read -r s n <<<"$spec"
      x=$(count_files "$R/badam/$s" '*.plain.xml'); i=$(count_files "$R/badam/$s" '*.plain.png')
      [ "$x" = "$n" ] && [ "$i" = "$n" ] || fail "BADAM $s: $x xml / $i png, expected $n / $n"
      log "BADAM $s: $x PAGE XML, $i PNG"
    done
    touch "$R/.extracted_ok"
  fi
  drop_archive "$T"
fi

# ---------------------------------------------------------------- Muharaf (PAGE XML)
# Zenodo 21453896, CC-BY-NC-SA-4.0: NON-COMMERCIAL. Owner approved research use on
# 2026-11-28 (resources/experiments.csv E-B3-05). Never copy it into probe/.
# Split: set0 of public_1100_untrained.zip in Muharaf-public (Zenodo 11492215, 96 KB,
# licence on that record: cc-by-nc-sa-2.0).
if [[ " $DATASETS " == *" muharaf "* ]]; then
  log "Muharaf: CC-BY-NC-SA-4.0, research use only (owner approval 2026-11-28). Do not copy into probe/."
  R="$DATA_ROOT/muharaf-pagexml/raw"; S="$DATA_ROOT/muharaf-pagexml/split"; mkdir -p "$R" "$S"
  B="$R/public_data_files_corrected.tar.bz2"
  if [ ! -f "$R/.extracted_ok" ]; then
    fetch "https://zenodo.org/api/records/21453896/files/public_data_files_corrected.tar.bz2/content" \
          "$B" 3038458355 d8f9cbf3a4307da3c46d5f263826e49f "Muharaf"
    log "Muharaf: extracting (bzip2, slow)"
    tar --no-same-owner -xjf "$B" -C "$R" || fail "Muharaf: extraction failed"
    x=$(find "$R/muharaf" -maxdepth 1 -name '*.xml' | wc -l)
    # UNVERIFIED: the number of PAGE files in the corrected archive. The authors' splits
    # cover 1216 pages (1100 + 50 + 66) and prepare checks that each has a PAGE file.
    [ "$x" -ge 1216 ] || fail "Muharaf: only $x PAGE XML under $R/muharaf, expected at least 1216"
    log "Muharaf: $x PAGE XML"
    touch "$R/.extracted_ok"
  fi
  drop_archive "$B"
  if [ ! -f "$S/.ok" ]; then
    fetch "https://zenodo.org/api/records/11492215/files/public_1100_untrained.zip/content" \
          "$S/public_1100_untrained.zip" 96461 6b54aeada83897392038f31cd15a45ce "Muharaf split"
    python - "$S" <<'EOF' || fail "Muharaf split: could not read set0"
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
  fi
fi

# ---------------------------------------------------------------- DIVA-HisDB
# Zenodo 19127869, CC-BY-4.0. DIVAHisDB.tar.gz is a mirror of the old HisDoc website; the
# data are nested zips under .../files/uploads/diva-hisdb/, e.g.
# private-test/PAGE-gt-CB55-privateTest.zip and img-CB55-privateTest.zip.
if [[ " $DATASETS " == *" diva "* ]]; then
  R="$DATA_ROOT/diva-hisdb/raw"; mkdir -p "$R"
  G="$R/DIVAHisDB.tar.gz"
  if [ ! -f "$R/.extracted_ok" ]; then
    fetch "https://zenodo.org/api/records/19127869/files/DIVAHisDB.tar.gz/content" \
          "$G" 1295308933 23a0e03fa885af887536b7632fe7592d "DIVA-HisDB"
    log "DIVA-HisDB: extracting"
    mkdir -p "$R/tar"
    tar --no-same-owner -xzf "$G" -C "$R/tar" || fail "DIVA-HisDB: extraction failed"
    touch "$R/.extracted_ok"
  fi
  drop_archive "$G"
  if [ ! -f "$R/unpacked/.ok" ]; then
    log "DIVA-HisDB: unpacking per-manuscript zips by split"
    python "$HERE/eb305.py" unpack-diva --raw "$R/tar" --out "$R/unpacked" || fail "DIVA-HisDB: unpack failed"
    # private test: 10 pages per manuscript (read from PAGE-gt-*-privateTest.zip, 2026-11-28).
    # UNVERIFIED: train 20 / validation 10 / public test 10 per manuscript; see page_counts.json.
    python - "$R/unpacked/page_counts.json" <<'EOF' || fail "DIVA-HisDB: unexpected page counts (see page_counts.json)"
import json, sys
c = json.load(open(sys.argv[1]))
bad = [k for k, v in c.items() if k.startswith("test/") and v != 10]
for k, v in sorted(c.items()):
    print(f"  {k}: {v}")
if any(c.get(f"train/{m}", 0) == 0 for m in ("CB55", "CSG18", "CSG863")):
    print("WARNING: no training PAGE files found for some manuscript; fine-tuning on DIVA-HisDB will fail")
raise SystemExit(1 if bad else 0)
EOF
    touch "$R/unpacked/.ok"
  fi
fi

log "setup complete for: $DATASETS. Next: bash $HERE/run.sh (see README for a LIMIT=10 EPOCHS=1 smoke test)"
