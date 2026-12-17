#!/usr/bin/env python3
"""E-B2-01: summarise and draw the six detectors' predictions on the probe set (no ground truth).

  python probe_report.py --coco probe.json --images probe/pages --preds $WORK/preds/probe \
      --manifest probe/manifest.csv --run RUN_DIR [--conf 0.3] [--examples paper-02,form-05,...]

Writes RUN_DIR/per-page.csv (page, method, boxes at conf >= CONF, per-class counts),
RUN_DIR/summary.csv (per method: images, s/image, peak GPU MB, median boxes, class shares),
RUN_DIR/table.md, and RUN_DIR/examples/sheet-<page>.jpg (2x3 grid, one panel per method) with credits.
A score threshold is needed only for counting and drawing: the predictions keep every box
(conf 0.001 / 0.0 as released) so they can be scored later.
"""
import argparse
import collections
import csv
import json
import os

import cv2
import numpy as np

COLORS = {  # BGR, one per DocLayNet class
    "Caption": (0, 140, 255), "Footnote": (128, 0, 128), "Formula": (255, 0, 255), "List-item": (0, 200, 200),
    "Page-footer": (128, 128, 128), "Page-header": (90, 90, 90), "Picture": (0, 0, 255), "Section-header": (255, 0, 0),
    "Table": (0, 160, 0), "Text": (200, 120, 0), "Title": (0, 0, 160)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--coco", required=True); ap.add_argument("--images", required=True)
    ap.add_argument("--preds", required=True); ap.add_argument("--manifest", required=True)
    ap.add_argument("--run", required=True); ap.add_argument("--conf", type=float, default=0.3)
    ap.add_argument("--methods", default="doclayout-yolo yolo-doclaynet aryn-deformable-detr docling-heron "
                                          "ours-doclayout-yolo-15ep ours-rtdetrv2-r50-12ep")
    ap.add_argument("--examples", default="paper-02,report-07,form-05,print-06,handwriting-03,drawing-07")
    a = ap.parse_args()
    methods = a.methods.split()
    coco = json.load(open(a.coco))
    cats = {c["id"]: c["name"] for c in coco["categories"]}
    imgs = {im["id"]: im for im in coco["images"]}
    preds, runs = {}, {}
    for m in methods:
        preds[m] = collections.defaultdict(list)
        for p in json.load(open(os.path.join(a.preds, m, "pred.json"))):
            preds[m][p["image_id"]].append(p)
        runs[m] = json.load(open(os.path.join(a.preds, m, "run.json")))
    os.makedirs(os.path.join(a.run, "examples"), exist_ok=True)

    rows = []
    for iid, im in sorted(imgs.items()):
        page = os.path.splitext(im["file_name"])[0]
        for m in methods:
            kept = [p for p in preds[m][iid] if p["score"] >= a.conf]
            cnt = collections.Counter(cats[p["category_id"]] for p in kept)
            rows.append({"page": page, "type": page.split("-")[0], "method": m, "boxes": len(kept),
                         "boxes_all_scores": len(preds[m][iid]),
                         **{f"n_{c}": cnt.get(c, 0) for c in cats.values()}})
    with open(os.path.join(a.run, "per-page.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

    summ = []
    for m in methods:
        r = [x for x in rows if x["method"] == m]
        tot = collections.Counter()
        for x in r:
            for c in cats.values():
                tot[c] += x[f"n_{c}"]
        allb = sum(tot.values()) or 1
        types = sorted({x["type"] for x in r})
        summ.append({"method": m, "images": runs[m]["images"], "s_per_image": runs[m]["s_per_image"],
                     "wall_s": runs[m]["wall_s"], "peak_gpu_mb_above_idle": runs[m]["peak_above_idle_mb"],
                     "median_boxes": float(np.median([x["boxes"] for x in r])),
                     "pages_zero_boxes": sum(1 for x in r if x["boxes"] == 0),
                     **{f"median_boxes_{t}": float(np.median([x["boxes"] for x in r if x["type"] == t])) for t in types},
                     **{f"share_{c}": round(tot[c] / allb, 3) for c in cats.values()}})
    with open(os.path.join(a.run, "summary.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summ[0])); w.writeheader(); w.writerows(summ)
    types = sorted({x["type"] for x in rows})
    with open(os.path.join(a.run, "table.md"), "w") as f:
        f.write(f"Probe set, {len(imgs)} pages, boxes counted at score >= {a.conf}. s/page = inference loop only (model load excluded), batch as released; peak GPU MB = whole-GPU memory above idle, sampled every 1 s.\n\n")
        f.write("| method | s/page | peak GPU MB | median boxes | pages with 0 boxes | " + " | ".join(types) + " |\n")
        f.write("|---|---|---|---|---|" + "---|" * len(types) + "\n")
        for s in summ:
            f.write(f"| {s['method']} | {s['s_per_image']:.3f} | {s['peak_gpu_mb_above_idle']} | {s['median_boxes']:.0f} | "
                    f"{s['pages_zero_boxes']} | " + " | ".join(f"{s[f'median_boxes_{t}']:.0f}" for t in types) + " |\n")
        f.write("\n(per-type columns: median boxes per page)\n\nClass shares of all kept boxes:\n\n| method | "
                + " | ".join(cats.values()) + " |\n|---|" + "---|" * len(cats) + "\n")
        for s in summ:
            f.write(f"| {s['method']} | " + " | ".join(f"{s[f'share_{c}']:.2f}" for c in cats.values()) + " |\n")

    credits = []
    by_name = {os.path.splitext(im["file_name"])[0]: iid for iid, im in imgs.items()}
    for ex in a.examples.split(","):
        iid = next((v for k, v in by_name.items() if k.startswith(ex)), None)
        if iid is None:
            continue
        im = imgs[iid]; page = os.path.splitext(im["file_name"])[0]
        base = cv2.imread(os.path.join(a.images, im["file_name"]), cv2.IMREAD_COLOR)
        panels = []
        for m in methods:
            img = base.copy()
            t = max(2, int(round(max(img.shape[:2]) / 600)))
            for p in preds[m][iid]:
                if p["score"] < a.conf:
                    continue
                x, y, w, h = [int(round(v)) for v in p["bbox"]]
                cv2.rectangle(img, (x, y), (x + w, y + h), COLORS.get(cats[p["category_id"]], (0, 0, 0)), t)
            s = 900 / img.shape[1]
            img = cv2.resize(img, (900, int(img.shape[0] * s)), interpolation=cv2.INTER_AREA)
            cv2.rectangle(img, (0, 0), (900, 44), (255, 255, 255), -1)
            cv2.putText(img, m, (8, 32), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 0), 2)
            panels.append(img)
        hmax = max(p.shape[0] for p in panels)
        panels = [cv2.copyMakeBorder(p, 0, hmax - p.shape[0], 0, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for p in panels]
        sheet = np.vstack([np.hstack(panels[:3]), np.hstack(panels[3:6])])
        s = min(1.0, 1500 / sheet.shape[1])
        sheet = cv2.resize(sheet, (int(sheet.shape[1] * s), int(sheet.shape[0] * s)), interpolation=cv2.INTER_AREA)
        q = 80
        while True:
            ok, buf = cv2.imencode(".jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, q])
            if len(buf) < 320_000 or q <= 40:
                break
            q -= 8
        open(os.path.join(a.run, "examples", f"sheet-{page}.jpg"), "wb").write(buf.tobytes())
        row = next((r for r in csv.DictReader(open(a.manifest)) if os.path.basename(r["file"]) == im["file_name"]), None)
        credits.append(f"- `sheet-{page}.jpg`: " + (f"{row['title']}, {row['attribution']}, {row['date']}. {row['licence']} "
                                                  f"({row['licence_url']}), {row['source_url']}" if row else "see probe/manifest.csv"))
    with open(os.path.join(a.run, "examples", "README.md"), "w") as f:
        f.write("# Examples: six detectors on probe pages\n\nPanels, left to right then top to bottom: "
                + ", ".join(methods) + f". Boxes with score >= {a.conf}; colours by DocLayNet class "
                "(Text orange-blue, Table green, Picture red, Section-header blue, List-item teal, Caption orange, "
                "Page-header/-footer grey, Title dark red, Formula magenta, Footnote purple).\n\n"
                "Page credits (from probe/manifest.csv; open licences or public domain):\n\n" + "\n".join(credits) + "\n")
    print(open(os.path.join(a.run, "table.md")).read())


if __name__ == "__main__":
    main()
