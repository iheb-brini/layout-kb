#!/usr/bin/env bash
# E-B4-02 setup: one small venv, the official LayoutReader code + weights, the layout-only port,
# and a check of the local ReadingBank test split. Idempotent. Sources: README.md ("Sources").
#
# Env:
#   DATA_ROOT            required (ReadingBank under $DATA_ROOT/readingbank/raw/data)
#   BASE_ENV             venv whose site-packages give torch 2.4.1+cu121 / transformers 4.57.6
#                        (default $DATA_ROOT/_envs/e-b2-04-doclayout-yolo); linked with a .pth file
#   WORK                 default $DATA_ROOT/_work/E-B4-02 (weights, code, predictions; deleted at the end)
#   ACCEPT_LAYOUTREADER_NC=1  also fetch hantian/layoutreader (CC BY-NC-SA 4.0)
set -euo pipefail
die() { echo "setup E-B4-02: ERROR: $*" >&2; exit 1; }
say() { echo "[setup E-B4-02] $*"; }

: "${DATA_ROOT:?set DATA_ROOT}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE_ENV="${BASE_ENV:-$DATA_ROOT/_envs/e-b2-04-doclayout-yolo}"
ENV="$DATA_ROOT/_envs/e-b4-02"
WORK="${WORK:-$DATA_ROOT/_work/E-B4-02}"
export PIP_NO_CACHE_DIR=1 HF_HOME="$DATA_ROOT/_hf_home" TMPDIR="$DATA_ROOT/_tmp"
mkdir -p "$TMPDIR" "$WORK/_weights" "$WORK/_src"

# ------------------------------------------------------------------ pins
UNILM_COMMIT=31c5b904ca1bf2afb4c234a6675c683a4e5fc7cd          # microsoft/unilm, 2026-09-21
LR_BASE_REV=61c825955d72bb2824c67d906dbda59efee6572c           # zilongwang/layoutreader-base main, 2026-09-21
LR_BASE_SHA256=75285cc4b69ffcd2b96a93257621291f292acfb8f79c4329457fc98b26e825aa   # model.safetensors (HF LFS oid)
LR_BASE_CONFIG_SHA256=9209861119966e25531bb4bf8d1afcabaafdf3ad36af5295afbd567d6579c28b
BERT_REV=86b5e0934494bd15c9632b12f734a8a67f723594             # google-bert/bert-base-uncased
BERT_VOCAB_SHA256=07eced375cec144d27c900241f3e339478dec958f92fddbc551f295c992038a3
PORT_REV=629be376d86fbab624ddc4020804a4e93b5515bc              # hantian/layoutreader
PORT_SHA256=9df7c046b212c1892a649cbf98f2a521bbb32741e8cbc06f10ffd4247b53c451
PORT_CODE_COMMIT=3b46ee82cd02dcea94ee4064152e5f4de91e205e     # FreeOCR-AI/layoutreader
PORT_HELPERS_SHA256=21550570d303177fa48a8f812318e9a479d64b77873eabef362848c367db2053
RB_TEST0_SHA256=f63d9eee7c0e0197c3e9c9839dfd6d92130fa7765fded83e6c19b7ef8dde741d
RB_TEST1_SHA256=8deb37a853c8c5942034842bed027fc2ff3512d3b4fadfd69987f8c93b7f6500
PIP_PINS=(nltk==3.9.1 pyarrow==17.0.0)

sha_check() { local got; got=$(sha256sum "$1" | cut -d' ' -f1); [[ "$got" == "$2" ]] || die "sha256 mismatch for $1: $got != $2"; say "sha256 ok: $1"; }
get() { [[ -s "$2" ]] || curl -sL --fail --retry 3 -o "$2" "$1" || die "download $1"; }

# ------------------------------------------------------------------ 1. venv (torch/transformers reused via .pth)
if [[ ! -f "$ENV/.ok" ]]; then
  [[ -x "$BASE_ENV/bin/python" ]] || die "base env $BASE_ENV missing"
  /usr/bin/python3 -m venv "$ENV" || die "venv"
  SP=$("$ENV/bin/python" -c "import site; print(site.getsitepackages()[0])")
  BSP=$("$BASE_ENV/bin/python" -c "import site; print(site.getsitepackages()[0])")
  echo "$BSP" > "$SP/_reuse_base_env.pth"
  "$ENV/bin/pip" install -q "${PIP_PINS[@]}" || die "pip install"
  date -u +%FT%TZ > "$ENV/.ok"
fi
"$ENV/bin/python" -c "import torch, transformers, nltk, pyarrow, safetensors; print('torch', torch.__version__, 'transformers', transformers.__version__, 'nltk', nltk.__version__, 'pyarrow', pyarrow.__version__)"
( cd "$HERE" && "$ENV/bin/python" -m unittest -q test_rb_metrics ) || die "unit tests"

# ------------------------------------------------------------------ 2. data check
RB="$DATA_ROOT/readingbank/raw/data"
sha_check "$RB/test-00000-of-00002.parquet" "$RB_TEST0_SHA256"
sha_check "$RB/test-00001-of-00002.parquet" "$RB_TEST1_SHA256"

# ------------------------------------------------------------------ 3. official code (MIT) + weights (Apache-2.0)
SRC="$WORK/_src/unilm-layoutreader-${UNILM_COMMIT:0:7}"
mkdir -p "$SRC/s2s_ft"
U="https://raw.githubusercontent.com/microsoft/unilm/$UNILM_COMMIT/layoutreader"
get "$U/decode_seq2seq.py" "$SRC/decode_seq2seq.py"
get "$U/README.md" "$SRC/README.md"
# only the three modules decode_official.py imports (upstream s2s_ft has no __init__.py: namespace package)
for f in modeling_decoding.py s2s_loader.py utils.py; do get "$U/s2s_ft/$f" "$SRC/s2s_ft/$f"; done
( cd "$SRC" && sha256sum decode_seq2seq.py s2s_ft/modeling_decoding.py s2s_ft/s2s_loader.py s2s_ft/utils.py ) > "$WORK/_src/code_sha256.txt"
say "official code at $UNILM_COMMIT -> $SRC"

W="$WORK/_weights/layoutreader-base"; mkdir -p "$W"
H="https://huggingface.co/zilongwang/layoutreader-base/resolve/$LR_BASE_REV"
get "$H/config.json" "$W/config.json"; get "$H/README.md" "$W/README.md"; get "$H/model.safetensors" "$W/model.safetensors"
sha_check "$W/model.safetensors" "$LR_BASE_SHA256"
sha_check "$W/config.json" "$LR_BASE_CONFIG_SHA256"

T="$WORK/_weights/bert-base-uncased"; mkdir -p "$T"
for f in vocab.txt tokenizer_config.json; do get "https://huggingface.co/google-bert/bert-base-uncased/resolve/$BERT_REV/$f" "$T/$f"; done
sha_check "$T/vocab.txt" "$BERT_VOCAB_SHA256"

# ------------------------------------------------------------------ 4. layout-only port (CC BY-NC-SA 4.0)
if [[ "${ACCEPT_LAYOUTREADER_NC:-0}" == 1 ]]; then
  P="$WORK/_weights/hantian-layoutreader"; mkdir -p "$P"
  HP="https://huggingface.co/hantian/layoutreader/resolve/$PORT_REV"
  get "$HP/config.json" "$P/config.json"; get "$HP/README.md" "$P/README.md"; get "$HP/model.safetensors" "$P/model.safetensors"
  sha_check "$P/model.safetensors" "$PORT_SHA256"
  PS="$WORK/_src/layoutreader-port-${PORT_CODE_COMMIT:0:7}"; mkdir -p "$PS"
  get "https://raw.githubusercontent.com/FreeOCR-AI/layoutreader/$PORT_CODE_COMMIT/v3/helpers.py" "$PS/helpers.py"
  sha_check "$PS/helpers.py" "$PORT_HELPERS_SHA256"
else
  say "port SKIPPED (set ACCEPT_LAYOUTREADER_NC=1: hantian/layoutreader is CC BY-NC-SA 4.0)"
fi
say "setup done"
