#!/usr/bin/env bash
# E-B0-03 environments, no root, no conda, CPU only. Everything goes under $DATA_ROOT/_envs/e-b0-03 (about 3 GB;
# delete it when done). These are the steps run by hand on the DGX on 2026-12-17, collected here; each is skipped
# when its result exists. Needs uv, gcc/g++/make, curl, git; zlib headers for Python 2.7 (no SSL needed).
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}"
E="$DATA_ROOT/_envs/e-b0-03"
export TMPDIR="${TMPDIR:-$DATA_ROOT/_tmp}" PIP_NO_CACHE_DIR=1 UV_CACHE_DIR="$DATA_ROOT/_tmp/uvcache-eb003"
mkdir -p "$E/src" "$TMPDIR"; cd "$E"

# 1. Tesseract 5.5.4: the tesserocr 2.13.0 manylinux wheel bundles libtesseract 5.5.4 and leptonica 1.87.0
#    (https://pypi.org/project/tesserocr/). Models: tessdata_fast eng + osd, commit 87416418 (2024-08-01).
[ -x venv/bin/python ] || uv venv -q -p 3.10 venv
VIRTUAL_ENV=$E/venv uv pip install -q tesserocr==2.13.0 numpy==2.2.6 scipy==1.15.3 opencv-python-headless pillow
mkdir -p tessdata
for f in eng osd; do
  [ -s tessdata/$f.traineddata ] || curl -sSL -o tessdata/$f.traineddata \
    https://github.com/tesseract-ocr/tessdata_fast/raw/87416418657359cb625c412a48b6e1d6d41c29bd/$f.traineddata
done
sha256sum -c - <<'EOF'
7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2  tessdata/eng.traineddata
9cf5d576fcc47564f11265841e5ca839001e7e6f38ff7f7aacf46d15a96b00ff  tessdata/osd.traineddata
EOF

# 2. Gamera 4.1.0 from PyPI (sdist, compiled here, about 5 minutes). Built without libpng/libtiff headers, so it
#    reads images only through numpy. One Python 2 leftover in kise_block_extraction (float slice index) is patched.
if [ ! -x gamera-venv/bin/python ]; then
  uv venv -q -p 3.10 gamera-venv
  VIRTUAL_ENV=$E/gamera-venv uv pip install -q "setuptools<70" wheel numpy pillow
  VIRTUAL_ENV=$E/gamera-venv uv pip install -q --no-build-isolation gamera==4.1.0
fi
PS=$(echo "$E"/gamera-venv/lib/python3.*/site-packages/gamera/plugins/pagesegmentation.py)
[ -f "$PS.orig" ] || cp "$PS" "$PS.orig"
sed -i 's|distances\[len(distances) / 20:(len(distances) - len(distances) / 20)\]|distances[len(distances) // 20:(len(distances) - len(distances) // 20)]|' "$PS"
grep -q 'len(distances) // 20' "$PS"

# 3. kraken 7.3 (Python 3 port of OCRopus' nlbin and gpageseg as kraken.binarization / kraken.pageseg), CPU torch.
if [ ! -x kraken-venv/bin/python ]; then
  uv venv -q -p 3.11 kraken-venv
  VIRTUAL_ENV=$E/kraken-venv uv pip install -q --index-strategy unsafe-best-match \
    --extra-index-url https://download.pytorch.org/whl/cpu kraken==7.3 torch==2.14.0+cpu
fi

# 4. Original OCRopus (ocropy, Python 2 only): CPython 2.7.18 from source, wheels fetched by the Python 3 pip for
#    cp27mu and installed offline (the build has no _ssl module), ocropy at its last commit fe78a04 (2020-12-03).
if [ ! -x py27/bin/python2.7 ]; then
  cd src
  [ -f Python-2.7.18.tgz ] || curl -sSLO https://www.python.org/ftp/python/2.7.18/Python-2.7.18.tgz
  echo "da3080e3b488f648a3d7a4560ddee895284c3380b11d6de75edb986526b9a814  Python-2.7.18.tgz" | sha256sum -c -
  tar xzf Python-2.7.18.tgz && cd Python-2.7.18
  ./configure --prefix="$E/py27" --enable-unicode=ucs4 > ../py27-build.log 2>&1
  make -j4 >> ../py27-build.log 2>&1 && make install >> ../py27-build.log 2>&1
  cd "$E"
fi
if ! "$E/py27/bin/python2.7" -c "import scipy, matplotlib, PIL" 2>/dev/null; then
  mkdir -p py27-wheels
  pip download -q --no-deps --only-binary=:all: --python-version 27 --implementation cp --abi cp27mu \
    --platform manylinux1_x86_64 -d py27-wheels numpy==1.16.6 scipy==1.2.3 matplotlib==2.2.5 Pillow==6.2.2 \
    cycler==0.10.0 kiwisolver==1.1.0 pyparsing==2.4.7 python-dateutil==2.8.2 pytz==2023.3 six==1.16.0 \
    backports.functools_lru_cache==1.6.6
  pip download -q --no-deps --only-binary=:all: --python-version 27 --implementation cp --abi cp27mu \
    --platform manylinux_2_5_x86_64 -d py27-wheels lxml==4.9.2
  "$E/py27/bin/python2.7" -m ensurepip
  "$E/py27/bin/python2.7" -m pip install -q --no-index --no-deps py27-wheels/*.whl
fi
[ -d src/ocropy ] || git clone -q https://github.com/tmbdev/ocropy.git src/ocropy
git -C src/ocropy checkout -q fe78a044691d06f769dafa5876ad552caba36c95
echo "setup ok: $E"
