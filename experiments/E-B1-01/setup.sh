#!/usr/bin/env bash
# E-B1-01 setup: a small CPU venv and the two new raw downloads (owner's "smaller parts" scope, 2026-12-17):
#   PubLayNet validation split, HF creative-graphic-design/PubLayNet (8 parquet files, 3,440,885,401 B)
#   DocBank annotations without images, HF liminghao1630/DocBank: DocBank_500K_txt.zip + MSCOCO_Format_Annotation.zip (3,376,741,712 B)
# Files are kept exactly as downloaded (names, bytes); sha256 = HF LFS oid at the pinned revision.
# DocLayNet, M6Doc and D4LA are NOT downloaded: extract.py streams only their COCO json from Drive.
# Idempotent. Sources: README.md ("Sources").
#
# Env: DATA_ROOT (required); ONLY=publaynet|docbank|env to do one part.
set -euo pipefail
die() { echo "setup E-B1-01: ERROR: $*" >&2; exit 1; }
say() { echo "[setup E-B1-01] $(date +%T) $*"; }

: "${DATA_ROOT:?set DATA_ROOT}"
ENV="$DATA_ROOT/_envs/e-b1-01"
export PIP_NO_CACHE_DIR=1 HF_HOME="$DATA_ROOT/_hf_home" TMPDIR="$DATA_ROOT/_tmp"
mkdir -p "$TMPDIR"
ONLY="${ONLY:-all}"

# ------------------------------------------------------------------ pins (HF API, read 2026-12-17)
PLN_REPO=creative-graphic-design/PubLayNet
PLN_REV=4bfc1ae32abdad8953c0b81e5cdf236f1745de50
PLN_FILES=(
  "data/validation-00000-of-00008.parquet 0aeb5fc4ceb0dde77a47dc13a80e933c6312fa08732dcca87b9fb5065ee086d6"
  "data/validation-00001-of-00008.parquet 6debb1db23b926e7822ae9e3b7fa31c2fba7170da8c5c0ef2b8d38942a94994f"
  "data/validation-00002-of-00008.parquet 164747d02e24bc70d25c22781b49d8c5987986b869bd60dc46b920dd3f543b6f"
  "data/validation-00003-of-00008.parquet fba28037d5bd501cfa2864a06a37791e5f07e02c95ce18a6ddd1c1b2b6feca3b"
  "data/validation-00004-of-00008.parquet 1c982ba14e453b8defeab74b70ee680976290ed67ece7d8d2dfe12f188bd0749"
  "data/validation-00005-of-00008.parquet 18478d3c0bf0b8b8f6f7bef15c5a228d78eb819edf5df599c67ad19dc935edaa"
  "data/validation-00006-of-00008.parquet 6de1ea557c6d3d002edb702925539378d012cf45bb32d0627dadb37722161b87"
  "data/validation-00007-of-00008.parquet 41181be483daa46dcb0bab7dab2399a653ce86bf50653a8a0a43c4e11ee8436a"
)
DBK_REPO=liminghao1630/DocBank
DBK_REV=783cc7351436c27c64e4f2910c667d50d8e53070
DBK_FILES=(
  "MSCOCO_Format_Annotation.zip 8666d9a8ae77e471309c27ea514b30cb4e21ce2418cb28c2640736aa75ac7816"
  "DocBank_500K_txt.zip 984668c0241d68476ff1e793c5e9c5dc525c557538250130b8af969200491318"
)
PIP_PINS=(numpy==1.26.4 pillow==10.4.0 pyarrow==17.0.0)

fetch() {  # repo rev path sha256 outdir
  local url="https://huggingface.co/datasets/$1/resolve/$2/$3" out="$5/$(basename "$3")"
  if [[ -f "$out.ok" ]]; then say "have $out"; return; fi
  say "get $url"
  curl -sL --fail --retry 5 -C - -o "$out" "$url" || die "download $url"
  local got; got=$(sha256sum "$out" | cut -d' ' -f1)
  [[ "$got" == "$4" ]] || die "sha256 mismatch for $out: $got != $4"
  echo "$4  $(basename "$out")" > "$out.ok"; say "sha256 ok $(basename "$out")"
}

# ------------------------------------------------------------------ 1. venv
if [[ "$ONLY" == all || "$ONLY" == env ]] && [[ ! -f "$ENV/.ok" ]]; then
  /usr/bin/python3 -m venv "$ENV" || die "venv"
  "$ENV/bin/pip" install -q "${PIP_PINS[@]}" || die "pip install"
  date -u +%FT%TZ > "$ENV/.ok"; say "venv ok $ENV"
fi

# ------------------------------------------------------------------ 2. PubLayNet validation (CDLA-Permissive-1.0)
if [[ "$ONLY" == all || "$ONLY" == publaynet ]]; then
  D="$DATA_ROOT/publaynet/raw"; mkdir -p "$D"
  for x in "${PLN_FILES[@]}"; do set -- $x; fetch "$PLN_REPO" "$PLN_REV" "$1" "$2" "$D"; done
fi

# ------------------------------------------------------------------ 3. DocBank annotations (Apache-2.0 on the HF card)
if [[ "$ONLY" == all || "$ONLY" == docbank ]]; then
  D="$DATA_ROOT/docbank/raw"; mkdir -p "$D"
  for x in "${DBK_FILES[@]}"; do set -- $x; fetch "$DBK_REPO" "$DBK_REV" "$1" "$2" "$D"; done
fi
say "done ($ONLY)"
