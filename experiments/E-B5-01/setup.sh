#!/usr/bin/env bash
# E-B5-01 setup: venv (torch reused from BASE_ENV), table-transformer at the pinned commit, released
# PubTables-1M weights (restored from Drive m-tatr, else HF at the pinned revision; sha256-checked),
# PubTables-1M test data check, strict weight load. Idempotent. Sources: README.md.
set -euo pipefail
die() { echo "setup E-B5-01: ERROR: $*" >&2; exit 1; }
info() { echo "[E-B5-01 setup] $*"; }
: "${KB_ROOT:?set KB_ROOT}"; : "${DATA_ROOT:?set DATA_ROOT}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$HERE/common.sh"
mkdir -p "$DATA_ROOT/_envs" "$DATA_ROOT/_src" "$W_DIR" "$TORCH_HOME" "$TMPDIR"

# 1. venv: new venv + .pth pointing at BASE_ENV's site-packages (torch 2.4.1+cu121, torchvision 0.19.1,
#    numpy, scipy, pandas, pycocotools, matplotlib). Only PyMuPDF and editdistance are installed here
#    (table-transformer environment.yml versions).
if [[ ! -f "$ENV/.ok" ]]; then
  [[ -x "$BASE_ENV/bin/python" ]] || die "BASE_ENV $BASE_ENV not found"
  /usr/bin/python3.10 -m venv "$ENV" || die venv
  SP="$("$ENV/bin/python" -c 'import site; print(site.getsitepackages()[0])')"
  echo "$BASE_ENV/lib/python3.10/site-packages" > "$SP/_reuse_base_env.pth"
  "$ENV/bin/pip" install PyMuPDF==1.21.1 editdistance==0.6.2 || die "pip install"
  date -u +%FT%TZ > "$ENV/.ok"
fi
"$ENV/bin/python" -c 'import torch, torchvision, fitz, editdistance, pycocotools; assert torch.cuda.is_available(); print("torch", torch.__version__, "torchvision", torchvision.__version__)' \
  || die "venv check"

# 2. code
if [[ ! -d "$TATR_SRC/.git" ]]; then git clone --quiet https://github.com/microsoft/table-transformer.git "$TATR_SRC" || die clone; fi
[[ "$(git -C "$TATR_SRC" rev-parse HEAD)" == "$TATR_COMMIT" ]] || git -C "$TATR_SRC" checkout --quiet "$TATR_COMMIT" || die checkout
[[ -z "$(git -C "$TATR_SRC" status --porcelain)" ]] || die "$TATR_SRC has local changes"
info "table-transformer @ $TATR_COMMIT"

# 3. weights: Drive catalogue entry m-tatr (unchanged HF files), fallback HF at the pinned revision.
ok() { [[ -f "$1" ]] && echo "$2  $1" | sha256sum -c --status -; }
if ! ok "$W_DET" "$SHA_DET" || ! ok "$W_STR" "$SHA_STR"; then
  python3 "$KB_ROOT/scripts/drive_catalog.py" get m-tatr --dest "$DATA_ROOT" || info "Drive restore failed; trying HF"
fi
for spec in "$W_DET|$SHA_DET|pubtables1m_detection_detr_r18.pth" "$W_STR|$SHA_STR|pubtables1m_structure_detr_r18.pth"; do
  IFS='|' read -r f sha name <<< "$spec"
  if ! ok "$f" "$sha"; then
    curl -fL --retry 3 -o "$f.part" "https://huggingface.co/bsmock/tatr-pubtables1m-v1.0/resolve/$REV_V10/$name" || die "download $name"
    echo "$sha  $f.part" | sha256sum -c - || die "sha256 $name"; mv "$f.part" "$f"
  fi
  info "ok $(basename "$f") sha256 $sha"
done

# 4. data
for spec in "$DET_ROOT/images jpg 57125" "$DET_ROOT/test xml 57125" "$STR_ROOT/images jpg 93834" \
            "$STR_ROOT/test xml 93834" "$STR_ROOT/words json 93834"; do
  read -r d ext n <<< "$spec"
  c=$(find "$d" -maxdepth 1 -name "*.$ext" | wc -l); [[ "$c" == "$n" ]] || die "$d: $c .$ext files, expected $n"
done
[[ "$(wc -l < "$DET_ROOT/test_filelist.txt")" == 57125 && "$(wc -l < "$STR_ROOT/test_filelist.txt")" == 93834 ]] || die "filelists"
info "PubTables-1M test data ok (57,125 pages; 93,834 tables with words)"

# 5. strict load (src/main.py get_model silently skips mismatching keys)
for spec in "detection|$W_DET" "structure|$W_STR"; do
  IFS='|' read -r kind w <<< "$spec"
  (cd "$TATR_SRC/src" && "$ENV/bin/python" - "$kind" "$w" <<'EOF') || die "$w does not load strictly"
import json, sys, torch
sys.path.append("../detr")
from models import build_model
kind, w = sys.argv[1], sys.argv[2]
cfg = json.load(open(f"{kind}_config.json")); cfg["device"] = "cpu"
args = type("A", (), cfg)
model, _, _ = build_model(args)
model.load_state_dict(torch.load(w, map_location="cpu", weights_only=True), strict=True)
print("strict load ok:", kind, w)
EOF
done
info "done"
