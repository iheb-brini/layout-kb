#!/usr/bin/env bash
# E-B6-01 part 2 setup: MinerU2.5, dots.ocr and GLM-OCR (layout stage) for OmniDocBench v1.5.
# Idempotent. Toolkit venv, toolkit checkout and OmniDocBench data come from setup.sh (SKIP_PADDLE=1).
#   PARSERS="mineru dots glmocr"   which parsers to set up (default all three)
#   PYTHON_BIN=python3.10
# Pins and sources: README.md, section "Part 2: three more parsers".
set -euo pipefail
die() { echo "ERROR: $*" >&2; exit 1; }
say() { echo "[setup-parsers] $*"; }
: "${KB_ROOT:?set KB_ROOT}"; : "${DATA_ROOT:?set DATA_ROOT}"
PYTHON_BIN="${PYTHON_BIN:-python3.10}"
PARSERS="${PARSERS:-mineru dots glmocr}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PIP_NO_CACHE_DIR=1                       # keep pip's cache out of the (quota-limited) home directory
export HF_HOME="$DATA_ROOT/_hf_home"            # same for the Hugging Face cache
W="$DATA_ROOT/_weights"; E="$DATA_ROOT/_envs"
mkdir -p "$W" "$E"

# ---------------------------------------------------------------- toolkit + data (shared with part 1)
# SKIP_ODB=1 (probe run, run_probe.sh): parsers only, no OmniDocBench toolkit or data.
if [ "${SKIP_ODB:-0}" = "1" ]; then
  say "SKIP_ODB=1: skipping the OmniDocBench toolkit and data"
else
  SKIP_PADDLE=1 bash "$HERE/setup.sh"
fi

# ---------------------------------------------------------------- weights
dl() {  # env_python repo rev dir [file size sha256]
  local py="$1" repo="$2" rev="$3" dir="$4" file="${5:-}" size="${6:-}" sha="${7:-}"
  if [ -f "$dir/.pinned_revision" ] && [ "$(cat "$dir/.pinned_revision")" = "$repo@$rev" ]; then
    say "weights ready: $repo@$rev"; return; fi
  "$py" -I - "$repo" "$rev" "$dir" <<'EOF'
import sys
from huggingface_hub import snapshot_download
repo, rev, d = sys.argv[1:4]
snapshot_download(repo_id=repo, revision=rev, local_dir=d)
print("downloaded", repo, rev, "->", d)
EOF
  if [ -n "$file" ]; then
    [ "$(stat -c %s "$dir/$file")" = "$size" ] || die "size mismatch for $dir/$file"
    [ -z "$sha" ] || { echo "$sha  $dir/$file" | sha256sum -c --quiet - || die "sha256 mismatch for $dir/$file"; }
  fi
  echo "$repo@$rev" > "$dir/.pinned_revision"
}

venv() {  # dir
  [ -x "$1/bin/python" ] || "$PYTHON_BIN" -m venv "$1"
  "$1/bin/python" -m pip install --quiet --upgrade pip
}

# ---------------------------------------------------------------- MinerU2.5 + GLM-OCR: one transformers-5 venv
# Driver 555 (CUDA 12.5): PyPI torch >= 2.11 is a CUDA 13 build, so torch comes from the cu126 index.
# torch 2.14.1 / transformers 5.20.2 / accelerate 1.15.0 are the newest releases for Python 3.10.
ENV_HF5="$E/vlm-parser-hf5"
case " $PARSERS " in *" mineru "*|*" glmocr "*)
  if [ ! -f "$ENV_HF5/.ok" ]; then
    venv "$ENV_HF5"
    "$ENV_HF5/bin/pip" install --quiet torch==2.14.1 torchvision==0.29.1 --index-url https://download.pytorch.org/whl/cu126
    "$ENV_HF5/bin/pip" install --quiet "mineru-vl-utils[transformers]==2.0.10" transformers==5.20.2 accelerate==1.15.0 \
      "glmocr[layout]==0.1.5" opencv-python-headless "torch==2.14.1" "torchvision==0.29.1" \
      --extra-index-url https://download.pytorch.org/whl/cu126
    "$ENV_HF5/bin/python" -c "import torch; assert torch.cuda.is_available(); print('torch', torch.__version__, torch.version.cuda)"
    "$ENV_HF5/bin/python" -c "import mineru_vl_utils, glmocr.layout.layout_detector, transformers; print('transformers', transformers.__version__)"
    date -Is > "$ENV_HF5/.ok"
  fi ;;
esac
case " $PARSERS " in *" mineru "*)
  # AGPL-3.0 weights (HF card); research use, owner rule. Revision = HF main on 2026-12-10.
  dl "$ENV_HF5/bin/python" opendatalab/MinerU2.5-2509-1.2B 1aa090b41282e64fadd79c10572221f91ec21924 \
     "$W/MinerU2.5-2509-1.2B" model.safetensors 2312126640 ;;
esac
case " $PARSERS " in *" glmocr "*)
  # GLM-OCR config.yaml L180 names this repo (transformers port of PP-DocLayoutV3), Apache-2.0.
  dl "$ENV_HF5/bin/python" PaddlePaddle/PP-DocLayoutV3_safetensors e4f489dc536556fc1be02b973ba06756e0d4a2ac \
     "$W/PP-DocLayoutV3_safetensors" model.safetensors 133270468 5ea422c6cc5fe759a47e1357c35639b58173508e025a3131cbe4b6ac59e2b85e ;;
esac

# ---------------------------------------------------------------- dots.ocr: its own venv (transformers 4.51.3)
# requirements.txt @c3084bd pins transformers==4.51.3 (newer versions break its remote processor code).
# The README's torch 2.7.0 cu128 needs a newer driver; torch 2.6.0 cu124 is our choice (transformers 4.51.3 needs >=2.0).
ENV_DOTS="$E/vlm-parser-dots"
case " $PARSERS " in *" dots "*)
  if [ ! -f "$ENV_DOTS/.ok" ]; then
    venv "$ENV_DOTS"
    "$ENV_DOTS/bin/pip" install --quiet torch==2.6.0 torchvision==0.21.0 --index-url https://download.pytorch.org/whl/cu124
    "$ENV_DOTS/bin/pip" install --quiet transformers==4.51.3 qwen_vl_utils==0.0.14 accelerate==1.6.0 huggingface-hub \
      "torch==2.6.0" --extra-index-url https://download.pytorch.org/whl/cu124
    # flash-attn: requirements.txt @c3084bd L10 pins 2.8.0.post2, but its cu12torch2.6cxx11abiFALSE wheel is
    # built with the new C++ ABI (needs c10::Error(SourceLocation, std::__cxx11::string); torch 2.6.0+cu124
    # exports only the old-ABI symbol), so import fails with "undefined symbol" (found 2026-12-10).
    # 2.7.4.post1's abiFALSE wheel really is old-ABI and has flash_attn_varlen_func, which dots.ocr uses.
    abi=$("$ENV_DOTS/bin/python" -c "import torch; print('TRUE' if torch._C._GLIBCXX_USE_CXX11_ABI else 'FALSE')")
    "$ENV_DOTS/bin/pip" install --quiet --no-deps \
      "https://github.com/Dao-AILab/flash-attention/releases/download/v2.7.4.post1/flash_attn-2.7.4.post1+cu12torch2.6cxx11abi${abi}-cp310-cp310-linux_x86_64.whl" \
      || say "WARNING: flash-attn wheel failed; run_parsers.sh will need DOTS_ATTN=sdpa"
    # --no-deps above skips flash-attn's einops dependency; without it transformers' qwen2 import fails.
    "$ENV_DOTS/bin/pip" install --quiet einops==0.8.1
    "$ENV_DOTS/bin/python" -c "import torch, transformers; assert torch.cuda.is_available(); print('torch', torch.__version__, 'transformers', transformers.__version__)"
    "$ENV_DOTS/bin/python" -c "import flash_attn; from flash_attn import flash_attn_varlen_func; print('flash_attn', flash_attn.__version__)" \
      || say "WARNING: flash_attn does not import; run_parsers.sh will need DOTS_ATTN=sdpa"
    date -Is > "$ENV_DOTS/.ok"
  fi
  # MIT (+ dots.ocr licence agreement). Directory name must not contain a period (README L1018 @c3084bd).
  dl "$ENV_DOTS/bin/python" dots-studio/dots.ocr c0111ce6bc07803dbc267932ffef0ae3a51dc951 "$W/DotsOCR" ;;
esac
say "done. Next: PARSER=glmocr GPU_ID=0 LIMIT=20 bash run_parsers.sh"
