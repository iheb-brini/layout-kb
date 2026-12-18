#!/usr/bin/env python3
"""E-B1-03 machine judging: validate one page verdict and append it to <out>/<dataset>_<part>.jsonl.

Usage (one call per page, after looking at overlays/<dataset>/<rank>.jpg):
  record.py --sample DIR --out DIR --dataset doclaynet --part a --rank 3 --json '[]'                 # clean page
  record.py ... --rank 3 --json '[{"box_no": 4, "type": "loose_box", "note": "includes the footer line"},
                                  {"box_no": null, "type": "missing_box", "note": "page number bottom right"},
                                  {"box_no": 2, "type": "wrong_class", "correct_class": "Section-header"}]'
Re-recording a rank replaces the earlier verdict (last line wins at aggregation).
"""
import argparse, csv, json, sys, time
from pathlib import Path

TYPES = ["wrong_class", "loose_box", "cut_box", "missing_box", "spurious_box",
         "should_split", "should_merge", "duplicate", "other"]

ap = argparse.ArgumentParser()
ap.add_argument("--sample", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--dataset", required=True); ap.add_argument("--part", required=True)
ap.add_argument("--rank", type=int, required=True); ap.add_argument("--json", required=True)
ap.add_argument("--judge", default="claude-opus-5-5 (machine)")
a = ap.parse_args()

boxes = [r for r in csv.DictReader(open(Path(a.sample) / "boxes.csv"))
         if r["dataset"] == a.dataset and int(r["rank"]) == a.rank]
if not (Path(a.sample) / "overlays" / a.dataset / f"{a.rank:03d}.jpg").is_file():
    sys.exit(f"no overlay for {a.dataset} rank {a.rank}")
by_no = {int(b["box_no"]): b for b in boxes}
classes = sorted({r["class"] for r in csv.DictReader(open(Path(a.sample) / "boxes.csv")) if r["dataset"] == a.dataset})
try:
    issues = json.loads(a.json)
except json.JSONDecodeError as e:
    sys.exit(f"bad json: {e}")
if not isinstance(issues, list):
    sys.exit("json must be a list of issues ([] for a clean page)")
clean = []
for i, it in enumerate(issues):
    t = it.get("type")
    if t not in TYPES:
        sys.exit(f"issue {i}: type {t!r} not in {TYPES}")
    bn = it.get("box_no")
    if t == "missing_box":
        bn = None
    elif bn is None or int(bn) not in by_no:
        sys.exit(f"issue {i}: box_no {bn!r} not on this page (boxes {sorted(by_no)})")
    cc = (it.get("correct_class") or "").strip()
    if t == "wrong_class" and not cc:
        sys.exit(f"issue {i}: wrong_class needs correct_class")
    if t == "missing_box" and not (it.get("note") or "").strip():
        sys.exit(f"issue {i}: missing_box needs a note saying what and where")
    b = by_no.get(int(bn)) if bn is not None else None
    clean.append({"box_no": None if bn is None else int(bn), "ann_id": b["ann_id"] if b else "",
                  "class": b["class"] if b else (it.get("class") or ""), "issue_type": t,
                  "correct_class": cc, "note": (it.get("note") or "").strip()})
rec = {"dataset": a.dataset, "rank": a.rank, "page_id": boxes[0]["page_id"] if boxes else "",
       "n_boxes": len(boxes), "issues": clean, "judge": a.judge, "time": time.strftime("%Y-%m-%dT%H:%M:%S")}
out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
with open(out / f"{a.dataset}_{a.part}.jsonl", "a") as f:
    f.write(json.dumps(rec) + "\n")
warn = [c["correct_class"] for c in clean if c["correct_class"] and c["correct_class"] not in classes]
print(f"ok {a.dataset} rank {a.rank}: {len(clean)} issue(s), {len(boxes)} boxes"
      + (f"; note: correct_class {warn} is not a class used in this dataset's sample" if warn else ""))
