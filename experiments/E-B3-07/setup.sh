#!/usr/bin/env bash
# E-B3-07 setup: checks everything the pack reuses; installs and downloads nothing.
#   * shared data/scoring layer experiments/shared/arabic_lines/ (prepare.py, score.py,
#     datasets.json) and the prepared datasets under $DATA_ROOT/arabic-lines/  <- E-B3-06 setup
#   * kraken 7.2 venv $DATA_ROOT/_envs/kraken and experiments/E-B3-05/eb305.py  <- E-B3-02 / E-B3-05
#   * U-Net venv $DATA_ROOT/_envs/e-b7-04-unet (torch, torchvision, segmentation-models-pytorch
#     0.5.0) and the ImageNet ResNet-34 encoder file                             <- E-B7-04
# Then compiles the pack, runs its unit tests with the interpreters it will use, checks every
# prepared dataset's few-shot draws, and writes a readiness table. Idempotent.
# Knobs: ALLOW_CPU=1 (continue without a visible GPU), SCORE_PY (interpreter for score.py,
# default the kraken venv's python).
set -euo pipefail

: "${KB_ROOT:?set KB_ROOT to the repository root}"
: "${DATA_ROOT:?set DATA_ROOT to the data directory (outside the repository)}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHARED="$KB_ROOT/experiments/shared/arabic_lines"
KENV="$DATA_ROOT/_envs/kraken"; KPY="$KENV/bin/python"
UENV="$DATA_ROOT/_envs/e-b7-04-unet"; UPY="$UENV/bin/python"
EB305="$KB_ROOT/experiments/E-B3-05/eb305.py"
WEIGHTS="$DATA_ROOT/_weights/smp-resnet34-imagenet/model.safetensors"
W_SHA256="6549ccd46a2d20a0a74fca866cfc5c6f9b3672d468b0a92aa94a58545a61103e"   # pin of E-B7-04 setup.sh
BLLA_MD5="f3d933d00dba8b47bbc2f11804cd32f0"                                    # pin of E-B3-05 setup.sh
WORK="$DATA_ROOT/arabic-lines/_work/e-b3-07"
SCORE_PY="${SCORE_PY:-$KPY}"

log()  { printf '[setup %(%H:%M:%S)T] %s\n' -1 "$*"; }
fail() { printf '[setup] FAILED: %s\n' "$*" >&2; exit 1; }

# ---------------------------------------------------------------- shared layer (E-B3-06)
for f in prepare.py score.py datasets.json; do
  [ -f "$SHARED/$f" ] || fail "missing $SHARED/$f. This pack uses the shared Arabic text-line data and
  scoring layer that the zero-shot pack builds: run
      cd \$KB_ROOT/experiments/E-B3-06 && bash setup.sh
  first (it prepares the datasets with shared/arabic_lines/prepare.py), then re-run this script."
done
log "shared layer present: $SHARED"

# ---------------------------------------------------------------- kraken venv (E-B3-02) + eb305.py (E-B3-05)
[ -x "$KPY" ] || fail "no kraken venv at $KENV: run experiments/E-B3-02/setup.sh first"
kver=$("$KPY" -c 'import importlib.metadata as m; print(m.version("kraken"))' 2>/dev/null || true)
[ "$kver" = "7.2" ] || fail "kraken in $KENV is '${kver:-absent}', expected 7.2 (experiments/E-B3-02/setup.sh)"
[ -x "$KENV/bin/ketos" ] || fail "ketos not found in $KENV"
[ -f "$EB305" ] || fail "missing $EB305 (this pack reuses E-B3-05's expfile/ckpts helpers; pull that pack)"
"$KPY" -m py_compile "$EB305" || fail "$EB305 does not compile"
BLLA=$("$KPY" -c 'from importlib import resources; print(resources.files("kraken").joinpath("blla.mlmodel"))')
[ -f "$BLLA" ] || fail "default model not found at $BLLA"
[ "$(md5sum "$BLLA" | cut -d' ' -f1)" = "$BLLA_MD5" ] || log "WARNING: blla.mlmodel md5 differs from Zenodo 22879549 (E-B3-05 pin)"
log "kraken $kver, ketos, blla.mlmodel, eb305.py: ok"

# ---------------------------------------------------------------- U-Net venv and weights (E-B7-04)
[ -x "$UPY" ] || fail "no U-Net venv at $UENV: run experiments/E-B7-04/setup.sh first"
have=$("$UPY" -c 'import importlib.metadata as m; print(m.version("segmentation-models-pytorch"))' 2>/dev/null || true)
[ "$have" = "0.5.0" ] || fail "segmentation-models-pytorch in $UENV is '${have:-absent}', expected 0.5.0 (E-B7-04)"
[ -f "$WEIGHTS" ] || fail "encoder weights missing at $WEIGHTS: run experiments/E-B7-04/setup.sh with ACCEPT_IMAGENET_WEIGHTS=1"
echo "$W_SHA256  $WEIGHTS" | sha256sum -c --quiet - || fail "encoder weights checksum differs from E-B7-04's pin"
"$UPY" - "$WEIGHTS" <<'EOF' || fail "smp Unet/UnetPlusPlus or torchvision affine check failed in $UENV"
import sys, torch, segmentation_models_pytorch as smp
from safetensors.torch import load_file
import torchvision.transforms.functional as TF
from torchvision.transforms import InterpolationMode
w = load_file(sys.argv[1])
for cls in (smp.Unet, smp.UnetPlusPlus):
    m = cls(encoder_name="resnet34", encoder_weights=None, classes=1)
    m.encoder.load_state_dict(w)
    y = m(torch.zeros(1, 3, 64, 64))
    assert tuple(y.shape) == (1, 1, 64, 64), y.shape
x = TF.affine(torch.zeros(3, 32, 32), angle=3.0, translate=[0, 0], scale=1.0, shear=[1.0, -1.0],
              interpolation=InterpolationMode.BILINEAR, fill=[0.0, 0.0, 0.0])
print("smp", smp.__version__, "Unet + UnetPlusPlus(resnet34) with ImageNet encoder: ok; torchvision affine: ok")
EOF
for py in "$KPY" "$UPY"; do
  "$py" -c 'import torch; raise SystemExit(0 if torch.cuda.is_available() else 1)' \
    || { [ "${ALLOW_CPU:-0}" = 1 ] || fail "torch in $py sees no CUDA GPU (ALLOW_CPU=1 to continue)"; }
done

# ---------------------------------------------------------------- pack code
for f in pagexml.py postprocess.py cc_loss.py pixel_train.py eb307.py summarize.py tests/test_pack.py; do
  "$UPY" -m py_compile "$HERE/$f" || fail "$f does not compile"
done
bash -n "$HERE/run.sh" && bash -n "$HERE/run_one.sh" || fail "shell syntax"
log "unit tests (U-Net venv: numpy, Pillow, torch)"
mkdir -p "$WORK"
"$UPY" -m unittest discover -s "$HERE/tests" > "$WORK/unit_tests.txt" 2>&1 \
  || { cat "$WORK/unit_tests.txt"; fail "unit tests failed"; }
tail -3 "$WORK/unit_tests.txt"

# ---------------------------------------------------------------- scorer
"$SCORE_PY" "$SHARED/score.py" --help > /dev/null 2>&1 \
  || fail "'$SCORE_PY $SHARED/score.py --help' fails; set SCORE_PY to the interpreter E-B3-06 uses for it"
"$SCORE_PY" "$SHARED/score.py" --help 2>&1 | grep -q -- "--split-file" \
  || log "WARNING: score.py --help does not mention --split-file (interface assumed in README 'Shared interface')"

# ---------------------------------------------------------------- datasets
free_gb=$(df -Pk "$DATA_ROOT" | awk 'NR==2{printf "%d", $4/1024/1024}')
log "free space under DATA_ROOT: ${free_gb} GB (work folders need about 2-3 GB per dataset, UNVERIFIED)"
[ "$free_gb" -ge 20 ] || log "WARNING: under 20 GB free"
rc=0
"$KPY" - "$HERE" "$SHARED/datasets.json" "$DATA_ROOT" > "$WORK/readiness.txt" 2>&1 <<'EOF' || rc=$?
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import eb307
rows, ready = [], 0
for name, e in eb307.dataset_entries(sys.argv[2]):
    lic = eb307.licence_of(e) or "-"
    d = eb307.ds_dir(sys.argv[3], name)
    if not eb307.is_prepared(sys.argv[3], name):
        rows.append(f"{name:14s} NOT PREPARED  ({d}; run E-B3-06 setup / prepare.py)  licence {lic}")
        continue
    sp = json.loads((d / "splits.json").read_text())
    test, val = sp.get("test") or [], sp.get("val") or []
    probs = []
    for k in ("1", "3", "5"):
        for s in ("s0", "s1", "s2"):
            ids = ((sp.get("fewshot") or {}).get(k) or {}).get(s) or []
            if len(ids) != int(k):
                probs.append(f"fewshot[{k}][{s}] has {len(ids)} pages")
            if set(ids) & set(test):
                probs.append(f"fewshot[{k}][{s}] overlaps test")
            for i in ids + val[:5]:
                if not (d / "gt" / f"{i}.xml").is_file() or not any((d / "images").glob(f"{i}.*")):
                    probs.append(f"no image/GT for {i}")
    if not val:
        probs.append("empty val split")
    state = "ok" if not probs else "PROBLEM: " + "; ".join(sorted(set(probs))[:5])
    ready += not probs
    ex = "examples allowed" if eb307.examples_allowed(lic) else "no examples (licence)"
    rows.append(f"{name:14s} test {len(test):5d}  val {len(val):4d}  pool {len(sp.get('fewshot_pool') or []):5d}  "
                f"licence {lic}  {ex}  {state}")
print("\n".join(rows))
print(f"{ready} dataset(s) ready for E-B3-07")
sys.exit(0 if ready else 1)
EOF
cat "$WORK/readiness.txt"
[ "$rc" = 0 ] || fail "no prepared dataset is usable (see $WORK/readiness.txt)"
touch "$WORK/.setup_ok"
log "setup complete. Next: GPUS=0 SMOKE=1 bash $HERE/run.sh, then ESTIMATE_ONLY=1 bash $HERE/run.sh"
