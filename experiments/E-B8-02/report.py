#!/usr/bin/env python3
"""E-B8-02 report: overlays (page | YOLO EigenCAM | RT-DETRv2 EigenCAM | RT-DETRv2 decoder attention) and summary tables.

  python report.py --pages probe/pages --yolo OUT_YOLO --detr OUT_DETR --manifest probe/manifest.csv --run RUN_DIR [--examples a,b]
"""
import argparse
import csv
import json
import os

import cv2
import numpy as np


def heat(img, m, boxes, color):
    m = m.astype(np.float32)
    m = m / (m.max() + 1e-12)
    hm = cv2.applyColorMap((m * 255).astype(np.uint8), cv2.COLORMAP_JET)
    out = cv2.addWeighted(img, 0.45, hm, 0.55, 0)
    t = max(2, int(round(max(img.shape[:2]) / 500)))
    for x0, y0, x1, y1 in boxes:
        cv2.rectangle(out, (int(x0), int(y0)), (int(x1), int(y1)), color, t)
    return out


def label(img, text, width=600):
    s = width / img.shape[1]
    img = cv2.resize(img, (width, int(img.shape[0] * s)), interpolation=cv2.INTER_AREA)
    cv2.rectangle(img, (0, 0), (width, 34), (255, 255, 255), -1)
    cv2.putText(img, text, (6, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    return img


def summarise(rows):
    out = {}
    for key in sorted({(r["model"], r["map"]) for r in rows}):
        rs = [r for r in rows if (r["model"], r["map"]) == key and r["lift"] not in ("", None)]
        d = {"pages": len(rs),
             "mean_lift": round(float(np.mean([float(r["lift"]) for r in rs])), 3),
             "median_lift": round(float(np.median([float(r["lift"]) for r in rs])), 3),
             "mean_mass_in_boxes": round(float(np.mean([float(r["mass_in_boxes"]) for r in rs])), 3),
             "mean_area_in_boxes": round(float(np.mean([float(r["area_in_boxes"]) for r in rs])), 3),
             "pointing_hit_rate": round(float(np.mean([int(r["pointing"]) for r in rs])), 3),
             "pages_lift_above_1": sum(1 for r in rs if float(r["lift"]) > 1)}
        own = [float(r["own_box_mass_median"]) for r in rs if r.get("own_box_mass_median") not in ("", None)]
        if own:
            d["median_own_box_mass"] = round(float(np.median(own)), 3)
        d["by_type"] = {}
        for t in sorted({r["type"] for r in rs}):
            rt = [r for r in rs if r["type"] == t]
            d["by_type"][t] = {"pages": len(rt), "mean_lift": round(float(np.mean([float(r["lift"]) for r in rt])), 3),
                               "pointing_hit_rate": round(float(np.mean([int(r["pointing"]) for r in rt])), 3)}
        out[f"{key[0]}/{key[1]}"] = d
    return out


def main():
    ap = argparse.ArgumentParser()
    for k in ["pages", "yolo", "detr", "manifest", "run"]:
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--examples", default="paper-02,report-07,form-05,print-06,handwriting-03,drawing-07")
    a = ap.parse_args()
    os.makedirs(os.path.join(a.run, "examples"), exist_ok=True)
    rows = list(csv.DictReader(open(os.path.join(a.yolo, "measures.csv")))) + list(csv.DictReader(open(os.path.join(a.detr, "measures.csv"))))
    with open(os.path.join(a.run, "per-page.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    summ = summarise(rows)
    json.dump({"experiment": "E-B8-02", "conf": 0.3, "maps": summ}, open(os.path.join(a.run, "metrics.json"), "w"), indent=2)
    types = sorted({t for d in summ.values() for t in d["by_type"]})
    with open(os.path.join(a.run, "table.md"), "w") as f:
        f.write("Lift = share of map mass inside the union of kept boxes (score >= 0.3) / share of page area they cover "
                "(1 = no more than a uniform map). Pointing = map maximum inside a kept box.\n\n")
        f.write("| map | pages | mean lift | median lift | pages lift > 1 | mass in boxes | area in boxes | pointing hit rate | median own-box mass |\n")
        f.write("|---|---|---|---|---|---|---|---|---|\n")
        for k, d in summ.items():
            f.write(f"| {k} | {d['pages']} | {d['mean_lift']} | {d['median_lift']} | {d['pages_lift_above_1']} | {d['mean_mass_in_boxes']} | "
                    f"{d['mean_area_in_boxes']} | {d['pointing_hit_rate']} | {d.get('median_own_box_mass', '')} |\n")
        f.write("\nMean lift (pointing hit rate) by page type:\n\n| map | " + " | ".join(types) + " |\n|---|" + "---|" * len(types) + "\n")
        for k, d in summ.items():
            f.write(f"| {k} | " + " | ".join(f"{d['by_type'][t]['mean_lift']} ({d['by_type'][t]['pointing_hit_rate']})" if t in d["by_type"] else "" for t in types) + " |\n")
    man = {os.path.basename(r["file"]): r for r in csv.DictReader(open(a.manifest))}
    credits = []
    names = sorted(os.path.splitext(n)[0] for n in os.listdir(a.pages))
    for ex in a.examples.split(","):
        name = next((n for n in names if n.startswith(ex)), None)
        if not name:
            continue
        fn = next(n for n in os.listdir(a.pages) if os.path.splitext(n)[0] == name)
        img = cv2.imread(os.path.join(a.pages, fn))
        y = np.load(os.path.join(a.yolo, name + ".npz")); d = np.load(os.path.join(a.detr, name + ".npz"))
        panels = [label(img.copy(), "page"),
                  label(heat(img, y["eigencam"], y["boxes"], (255, 255, 255)), "DocLayout-YOLO EigenCAM"),
                  label(heat(img, d["eigencam"], d["boxes"], (255, 255, 255)), "RT-DETRv2 EigenCAM"),
                  label(heat(img, d["decoder_attention"], d["boxes"], (255, 255, 255)), "RT-DETRv2 decoder attn")]
        hmax = max(p.shape[0] for p in panels)
        sheet = np.hstack([cv2.copyMakeBorder(p, 0, hmax - p.shape[0], 0, 4, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for p in panels])
        q = 80
        while True:
            ok, buf = cv2.imencode(".jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, q])
            if len(buf) < 300_000 or q <= 40:
                break
            q -= 8
        open(os.path.join(a.run, "examples", f"maps-{name}.jpg"), "wb").write(buf.tobytes())
        r = man.get(fn)
        credits.append(f"- `maps-{name}.jpg`: " + (f"{r['title']}, {r['attribution']}, {r['date']}. {r['licence']} ({r['licence_url']}), {r['source_url']}" if r else "see probe/manifest.csv"))
    with open(os.path.join(a.run, "examples", "README.md"), "w") as f:
        f.write("# Examples: attribution maps on probe pages\n\nPanels: page, DocLayout-YOLO EigenCAM, RT-DETRv2 EigenCAM, RT-DETRv2 last-decoder-layer "
                "sampling attention. White boxes: the model's kept boxes (score >= 0.3). Jet colour map, red = high.\n\n"
                "Page credits (probe/manifest.csv; open licences or public domain):\n\n" + "\n".join(credits) + "\n")
    print(open(os.path.join(a.run, "table.md")).read())


if __name__ == "__main__":
    main()
