#!/usr/bin/env bash
# E-B3-04 — do pixel-level and object-level metrics rank the same methods in the same order?
# Rescoring only: CPU, no training, no GPU. See README.md.
#
#   KB_ROOT=... DATA_ROOT=... bash run.sh            # fetch (range reads / streams), score, compare
#   STAGES="regions lines bcov compare" bash run.sh  # skip the fetch if the work dir is filled
#
# Knobs: WORKERS (8), RUN_DATE (20261217), WORK ($DATA_ROOT/_tmp/e-b3-04), PY (/usr/bin/python3),
#        STAGES (fetch regions lines bcov compare).
set -euo pipefail
KB_ROOT=${KB_ROOT:-$(cd "$(dirname "$0")/../.." && pwd)}
DATA_ROOT=${DATA_ROOT:-/home/ihebri/data/layout-kb}
WORK=${WORK:-$DATA_ROOT/_tmp/e-b3-04}
WORKERS=${WORKERS:-8}
RUN_DATE=${RUN_DATE:-20261217}
PY=${PY:-/usr/bin/python3}
STAGES=${STAGES:-fetch regions lines bcov compare}
HERE=$KB_ROOT/experiments/E-B3-04
RUN_DIR=$KB_ROOT/runs/${RUN_DATE}-experimenter-pixel-vs-object-metrics
ZIP=experiments/E-B7-04/E-B7-04-diva-hisdb-work-2026-11-29.zip
LISTING=$DATA_ROOT/_archives/contents/experiments__E-B7-04__E-B7-04-diva-hisdb-work-2026-11-29.zip.txt
EB704=$WORK/eb704            # extracted E-B7-04 members (untrusted data: only read, never executed)
EB307=$WORK/eb307            # extracted E-B3-07 members
export TMPDIR=$DATA_ROOT/_tmp PIP_NO_CACHE_DIR=1
mkdir -p "$WORK" "$RUN_DIR"
has() { [[ " $STAGES " == *" $1 "* ]]; }
log() { echo "[$(date +%T)] $*"; }

if has fetch; then
  log "fetch: index of E-B7-04 (range reads)"
  $PY "$HERE/fetch_zip.py" --listing "$LISTING" --drive-path "$ZIP" --dest "$EB704" diva-hisdb/index.json
  $PY -I - "$EB704/diva-hisdb/index.json" > "$WORK/eb704_members.txt" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1]))
for p in d["pages"]:
    if p["split"] == "test":
        for k in ("pixel_gt", "line_xml"):
            print(p[k].replace("/home/ihebri/data/layout-kb/", ""))
EOF
  log "fetch: E-B7-04 test GT + predictions (range reads, ~720 MB transferred)"
  $PY "$HERE/fetch_zip.py" --gap 30000000 --listing "$LISTING" --drive-path "$ZIP" --dest "$EB704" \
    $(cat "$WORK/eb704_members.txt") \
    'diva-hisdb/work/runs/20261129-experimenter-e-b7-04-*-s[0-9]/pred_png/test/*.png' \
    'diva-hisdb/work/runs/20261129-experimenter-e-b7-04-kraken*-s[0-9]/pred_json/test/*.json'
  log "fetch: E-B3-07 predictions + GT (two tar.zst streams, nothing stored but the selected members)"
  bash "$HERE/fetch_eb307.sh" "$EB307"
fi

if has regions; then
  log "DIVA regions: pixel + object counts"
  $PY "$HERE/diva_regions.py" --index "$EB704/diva-hisdb/index.json" --data-prefix "$EB704" \
    --runs-dir "$EB704/diva-hisdb/work/runs" --out "$WORK/diva_regions.csv" --workers "$WORKERS"
fi

if has lines; then
  log "DIVA lines: PAGE XML from kraken JSON, then the shared scorer"
  $PY "$HERE/diva_lines.py" prepare --index "$EB704/diva-hisdb/index.json" --data-prefix "$EB704" \
    --runs-dir "$EB704/diva-hisdb/work/runs" --out "$WORK/diva_lines"
  mkdir -p "$WORK/diva_lines/score"
  jobs=()
  for d in "$WORK"/diva_lines/pred/*/; do
    run=$(basename "$d"); ms=$(echo "$run" | sed -E 's/.*-(cb55|csg18|csg863)-.*/\1/' | tr a-z A-Z)
    for v in region all; do jobs+=("$run $ms $v"); done
  done
  printf '%s\n' "${jobs[@]}" | xargs -P "$WORKERS" -L 1 bash -c '
    run=$0 ms=$1 v=$2
    out='"$WORK"'/diva_lines/score/${run}__${v}.json
    [ -s "$out" ] && exit 0
    '"$PY"' '"$KB_ROOT"'/experiments/shared/arabic_lines/score.py --gt-dir '"$WORK"'/diva_lines/gt \
      --pred-dir '"$WORK"'/diva_lines/pred/$run/$v --split-file '"$WORK"'/diva_lines/$ms/splits.json \
      --out "$out" --pages test --data-root '"$DATA_ROOT"' --work '"$WORK"'/diva_lines/cbad/${run}__${v} \
      --label "E-B3-04 $run $v" > /dev/null'
fi

if has bcov; then
  log "baseline pixel coverage (DIVA lines + E-B3-07 + E-B3-06 zero-shot)"
  $PY - "$KB_ROOT" "$WORK" > "$WORK/bcov_jobs.json" <<'EOF'
import json, re, sys
from pathlib import Path
kb, work = Path(sys.argv[1]), Path(sys.argv[2])
jobs = []
for f in sorted((work / "diva_lines/score").glob("*__region.json")):
    run = f.name.split("__")[0]
    pages = sorted(json.loads(f.read_text())["per_page"])
    jobs.append({"name": f"diva__{run}", "gt_dir": str(work / "diva_lines/gt"),
                 "pred_dir": str(work / "diva_lines/pred" / run / "region"), "pages": pages})
eb = work / "eb307"
for ds in ["badam", "muharaf", "arams", "vml-ahte"]:
    gt = eb / "p2/arabic-lines" / ds / "gt"
    for d in sorted(kb.glob(f"runs/2026121*-experimenter-*-{ds}-k?-s?")):
        m = re.match(rf"\d+-experimenter-((kraken-ft|unet|unetpp-cc)-{re.escape(ds)}-k\d-s\d)$", d.name)
        if not m:
            continue
        job = m.group(1)
        pages = sorted(json.loads((d / "eval/score.json").read_text())["per_page"])
        cands = [eb / "p1" / job / "pred_xml", eb / "p2/arabic-lines/_work/e-b3-07" / job / "pred_xml"]
        pd = next((c for c in cands if c.is_dir()), None)
        if pd is None:
            print(f"no predictions for {job}", file=sys.stderr); continue
        jobs.append({"name": f"eb307__{job}", "gt_dir": str(gt), "pred_dir": str(pd), "pages": pages})
    for zm in ["docufcn", "kraken", "paddle", "paddle-quad", "surya"]:
        mj = kb / "runs" / f"20261211-experimenter-{zm}-{ds}-zeroshot" / "metrics.json"
        pd = eb / "p2/_preds/E-B3-06" / zm / ds / "page"
        if mj.is_file() and pd.is_dir():
            pages = sorted(json.loads(mj.read_text())["per_page"])
            jobs.append({"name": f"zs__{zm}-{ds}", "gt_dir": str(gt), "pred_dir": str(pd), "pages": pages})
print(json.dumps(jobs))
EOF
  $PY "$HERE/baseline_cov.py" --jobs "$WORK/bcov_jobs.json" --out-dir "$WORK/bcov" --workers "$WORKERS"
fi

if has compare; then
  log "compare rankings"
  $PY "$HERE/compare.py" --kb "$KB_ROOT" --work "$WORK" --run-dir "$RUN_DIR"
fi
log "done"
