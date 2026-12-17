#!/usr/bin/env python3
"""E-B8-03 summary: test mAP / AP50 / AP75 / per-class AP against the label-noise rate p, from the four run folders.

  python summary.py --runs RUN_p00 RUN_p10 RUN_p20 RUN_p40 --full E-B2-04-metrics.json --out SUMMARY_DIR
Writes SUMMARY_DIR/table.md, SUMMARY_DIR/summary.json and SUMMARY_DIR/map_vs_p.png.
"""
import argparse
import csv
import json
import os

CLASSES = ["Caption", "Footnote", "Formula", "List-item", "Page-footer", "Page-header",
           "Picture", "Section-header", "Table", "Text", "Title"]


def load(run):
    m = json.load(open(os.path.join(run, "metrics.json")))
    c = json.load(open(os.path.join(run, "noise_counts.json")))
    t = m["scores"]["test"]
    best = None
    rc = os.path.join(run, "train_results.csv")
    if os.path.exists(rc):
        rows = [{k.strip(): v.strip() for k, v in r.items()} for r in csv.DictReader(open(rc))]
        key = "metrics/mAP50-95(B)"
        if rows and key in rows[0]:
            # trainer fitness = 0.1 mAP50 + 0.9 mAP50-95 (doclayout_yolo/utils/metrics.py)
            fit = [0.1 * float(r["metrics/mAP50(B)"]) + 0.9 * float(r[key]) for r in rows]
            i = max(range(len(rows)), key=fit.__getitem__)
            best = {"epoch": int(float(rows[i]["epoch"])), "val1000_map": round(100 * float(rows[i][key]), 2),
                    "val1000_map50": round(100 * float(rows[i]["metrics/mAP50(B)"]), 2), "epochs_logged": len(rows)}
    return {"run": os.path.basename(run.rstrip("/")), "p": float(m["noise_p"]), "map": t["coco-map"],
            "ap50": t["coco-map-50"], "ap75": t["coco-map-75"], "per_class": t["per_class_ap"],
            "gpu_h": m.get("train_gpu_hours"), "epochs": m.get("epochs"), "batch": m.get("batch"),
            "best": best, "counts": c}


def fmt(x, nd=1):
    return f"{x:.{nd}f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--full", required=True, help="metrics.json of the full-data E-B2-04 run (r-0487)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    R = sorted((load(r) for r in a.runs), key=lambda r: r["p"])
    clean = R[0]
    assert clean["p"] == 0.0, "first level must be the clean run"
    full = json.load(open(a.full))["scores"]["test"]

    L = ["# E-B8-03: DocLayout-YOLO on 9% of DocLayNet train under label noise", "",
         "DocLayNet **test** (4,999 pages), COCO AP in %, `experiments/E-B2-02/eval_coco.py`. "
         f"Trained on 6,244 pages (9%, seed 0), {clean['epochs']} epochs, batch {clean['batch']}, one GPU; "
         "best.pt chosen on 1,000 val pages. Drop = clean minus noisy, in points.", "",
         "## Overall", "",
         "| p | mAP | drop | AP50 | drop | AP75 | drop | best epoch (val-1000 mAP) | train GPU-h | run |",
         "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- |"]
    for r in R:
        b = r["best"]
        bs = f"{b['epoch']} ({b['val1000_map']})" if b else "-"
        L.append(f"| {r['p']:.2f} | {fmt(r['map'], 2)} | {fmt(clean['map'] - r['map'], 2)} | {fmt(r['ap50'], 2)} | "
                 f"{fmt(clean['ap50'] - r['ap50'], 2)} | {fmt(r['ap75'], 2)} | {fmt(clean['ap75'] - r['ap75'], 2)} | "
                 f"{bs} | {r['gpu_h']} | `{r['run']}` |")
    L += ["", "## Per-class AP (mAP@[.5:.95])", "",
          "| class | " + " | ".join(f"p={r['p']:.2f}" for r in R) + " | drop at " + f"{R[-1]['p']:.2f}" +
          " | relative drop | train boxes (clean) |",
          "| --- | " + " | ".join("---:" for _ in R) + " | ---: | ---: | ---: |"]
    ncls = {k: v["boxes"] for k, v in clean["counts"]["by_class"].items()}
    drops = []
    for c in CLASSES:
        vals = [r["per_class"][c] for r in R]
        d = vals[0] - vals[-1]
        drops.append((d, c))
        L.append(f"| {c} | " + " | ".join(fmt(v) for v in vals) +
                 f" | {fmt(d)} | {fmt(100 * d / vals[0])}% | {ncls.get(c, 0):,} |")
    drops.sort(reverse=True)
    L += ["", f"Largest drops at p = {R[-1]['p']:.2f}: " +
          ", ".join(f"{c} ({fmt(d)})" for d, c in drops[:4]) + "; smallest: " +
          ", ".join(f"{c} ({fmt(d)})" for d, c in drops[-3:]) + ".", ""]

    L += ["## Realised noise (training labels)", "",
          "| p | boxes | corrupted | jitter | drop | relabel | boxes kept |", "| ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for r in R:
        c = r["counts"]
        L.append(f"| {r['p']:.2f} | {c['boxes_in']:,} | {c['corrupted']:,} ({100 * c['corrupted'] / c['boxes_in']:.1f}%) | "
                 f"{c['by_type']['jitter']:,} | {c['by_type']['drop']:,} | {c['by_type']['relabel']:,} | {c['boxes_out']:,} |")
    L += ["", "Per-class counts per type: `noise_counts.json` in each run folder.", "",
          "## Cost of using 9% of the data (clean runs)", "",
          "| training data | epochs | mAP | AP50 | AP75 | GPU-h |", "| --- | ---: | ---: | ---: | ---: | ---: |",
          f"| full DocLayNet train, 69,375 pages (E-B2-04, r-0487) | 15 | {fmt(full['coco-map'], 2)} | "
          f"{fmt(full['coco-map-50'], 2)} | {fmt(full['coco-map-75'], 2)} | 68.4 |",
          f"| 9% subset, 6,244 pages (this run, p = 0) | {clean['epochs']} | {fmt(clean['map'], 2)} | "
          f"{fmt(clean['ap50'], 2)} | {fmt(clean['ap75'], 2)} | {clean['gpu_h']} |",
          f"| difference | | {fmt(full['coco-map'] - clean['map'], 2)} | {fmt(full['coco-map-50'] - clean['ap50'], 2)} | "
          f"{fmt(full['coco-map-75'] - clean['ap75'], 2)} | |", "",
          "Per class, full minus 9% clean: " + ", ".join(
              f"{c} {fmt(full['per_class_ap'][c] - clean['per_class'][c])}" for c in CLASSES) + ".", "",
          "Plot: `map_vs_p.png`."]
    open(os.path.join(a.out, "table.md"), "w").write("\n".join(L) + "\n")
    json.dump({"levels": R, "full_data": {k: full[k] for k in ("coco-map", "coco-map-50", "coco-map-75", "per_class_ap")}},
              open(os.path.join(a.out, "summary.json"), "w"), indent=1)

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ps = [100 * r["p"] for r in R]
    fig, ax = plt.subplots(figsize=(6.4, 4.2), dpi=150)
    for key, name, col in (("ap50", "AP50", "#257de0"), ("ap75", "AP75", "#f47230"), ("map", "mAP@[.5:.95]", "#00b894")):
        ys = [r[key] for r in R]
        ax.plot(ps, ys, color=col, lw=2, marker="o", ms=5, mec="white", mew=1.5)
        ax.annotate(name, (ps[-1], ys[-1]), xytext=(6, 0), textcoords="offset points", va="center",
                    fontsize=9, color="#333333")
    ax.axhline(full["coco-map"], color="#9c9c9c", lw=1, ls="--")
    ax.annotate(f"mAP, full train set ({full['coco-map']:.1f})", (ps[0], full["coco-map"]), xytext=(2, 4),
                textcoords="offset points", fontsize=8, color="#666666")
    ax.set_xticks(ps)
    ax.set_xlabel("label noise p (% of training boxes corrupted)")
    ax.set_ylabel("DocLayNet test AP (%)")
    ax.set_title(f"DocLayout-YOLO, 9% of DocLayNet train, {len(R)} noise levels", fontsize=10, loc="left")
    ax.set_xlim(-2, ps[-1] + 9)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color="#e5e5e5", lw=0.8)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "map_vs_p.png"))
    print("\n".join(L))


if __name__ == "__main__":
    main()
