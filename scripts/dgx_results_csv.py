#!/usr/bin/env python3
"""Build the CSV files behind the "Layout-KB DGX Results" dashboard from the run folders.

    python3 -I scripts/dgx_results_csv.py OUT_DIR [--data-root /home/ihebri/data/layout-kb]

Reads runs/*/metrics.json (smoke runs skipped) and, for E-B6-01 while it runs, the page count of
its predictions folder. Writes experiments.csv, cbad.csv, doclaynet.csv, doclaynet_classes.csv,
historical.csv to OUT_DIR. Values are copied as the run folders hold them (pct or fraction as noted).
"""
import argparse, csv, glob, json, os, re

KB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(KB, "runs")

# Reported numbers quoted in the E-B2-02 run notes (provisional until results.csv rows exist).
REPORTED = {
    ("doclayout-yolo", "val"): (79.7, "DocLayout-YOLO README table, authors' split and validator"),
    ("aryn-deformable-detr", "test"): (57.1, "model card, split and scorer not stated"),
    ("docling-heron", "test"): (69.9, "arXiv 2509.11720 Table 3, all scores"),
    ("yolo-doclaynet", "test"): (82.0, "hantian/yolo-doclaynet README, Ultralytics validator on author's conversion"),
}
LABEL = {"doclayout-yolo": "DocLayout-YOLO", "aryn-deformable-detr": "Aryn Deformable DETR",
         "docling-heron": "Docling heron", "yolo-doclaynet": "YOLO26-L (hantian)", "paddleocr-vl": "PaddleOCR-VL", "kraken": "kraken",
         "doclayout-yolo-ft-doclaynet": "DocLayout-YOLO"}


def load(run):
    p = os.path.join(RUNS, run, "metrics.json")
    return json.load(open(p)) if os.path.exists(p) else None


def write(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--data-root", default="/home/ihebri/data/layout-kb")
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    runs = sorted(r for r in os.listdir(RUNS) if os.path.isdir(os.path.join(RUNS, r)) and "smoke" not in r)

    # cBAD (E-B3-02)
    cb = load(next(r for r in runs if r.endswith("kraken-cbad2017")))
    cbad = []
    for key, track in (("simple", "Track A (simple)"), ("complex", "Track B (complex)"), ("simple_region_UNVERIFIED", "Track A, region filter (unverified)")):
        v = cb["results"][key]
        cbad.append([track, v["metric/cbad-baseline-p"], v["metric/cbad-baseline-r"], v["metric/cbad-baseline-f"],
                     v["pages_loaded"], v["gt_lines"], v["hypo_lines"]])
    write(os.path.join(a.out, "cbad.csv"), ["track", "precision", "recall", "f1", "pages", "gt_baselines", "predicted_baselines"], cbad)

    # DocLayNet (E-B2-02)
    dl, cls = [], []
    for m in ("doclayout-yolo", "aryn-deformable-detr", "docling-heron", "yolo-doclaynet"):
        r = next(x for x in runs if x.endswith(f"-{m}-doclaynet"))
        d = load(r)
        for split, s in d["splits"].items():
            rep, note = REPORTED.get((m, split), ("", ""))
            dl.append([LABEL[m], split, s["coco-map"], s["coco-map-50"], s["coco-map-75"], s["n_gt_images"], rep, note])
        for c, ap_ in d["per_class_ap"].items():
            cls.append([LABEL[m], c, ap_])
    write(os.path.join(a.out, "doclaynet.csv"), ["method", "split", "map", "map50", "map75", "images", "reported_map", "reported_source"], dl)
    write(os.path.join(a.out, "doclaynet_classes.csv"), ["method", "class", "ap"], cls)

    # Historical pages (E-B7-03)
    hist = []
    for r in runs:
        d = load(r)
        if not d or d.get("experiment") != "E-B7-03" or d.get("smoke"):
            continue
        s = d["scores"]; g = lambda v, f="coco-map": s.get(v, {}).get(f, "")
        setting = "zero-shot" if d["kind"] == "zeroshot" else f"fine-tuned on {d.get('train_pages')} pages"
        hist.append([re.sub(r"^\d{8}-experimenter-", "", r), LABEL.get(d["method"], d["method"]),
                     {"horae-lsv2": "HORAE-LSv2", "textbite": "TextBite"}[d["dataset"]], setting,
                     d.get("train_pages", 0), g("mapped"), g("mapped", "coco-map-50"), g("agnostic"), g("agnostic-blocks"),
                     d.get("test_pages"), d.get("gpu_hours")])
    write(os.path.join(a.out, "historical.csv"), ["run", "method", "dataset", "setting", "train_pages", "map_mapped", "map50_mapped",
                                                  "map_agnostic", "map_agnostic_blocks", "test_pages", "gpu_hours"], hist)
    planned_b703 = 22

    # E-B6-01 progress (PaddleOCR-VL on OmniDocBench)
    pv = load("20261128-experimenter-paddleocrvl-omnidocbench") if "20261128-experimenter-paddleocrvl-omnidocbench" in runs else None
    preds = os.path.join(a.data_root, "omnidocbench/preds/20261128-experimenter-paddleocrvl-omnidocbench/raw_json")
    done = len(os.listdir(preds)) if os.path.isdir(preds) else 0
    tj = os.path.join(os.path.dirname(preds), "timings.jsonl")  # summed per-process seconds (shards ran in parallel)
    pv_hours = round(sum(json.loads(l).get("seconds", 0) for l in open(tj)) / 3600, 2) if os.path.exists(tj) else ""
    pct = lambda m: round(100 * m["layout"]["all"]["coco-map"], 2)  # E-B6-01 stores fractions
    # Smoke metrics only matter while the full run is missing; the smoke folder may be archived away.
    smoke_map = "" if pv else pct(json.load(open(glob.glob(os.path.join(a.data_root, "_smoke_runs/E-B6-01/*/metrics.json"))[0])))

    exp = [
        ["E-B3-02", "Kraken baselines on cBAD 2017", "cBAD 2017 test (1,549 pages)", "done", 1549, 1549,
         round(sum(json.load(open(os.path.join(RUNS, next(r for r in runs if r.endswith('kraken-cbad2017')), 'metrics.json')))["timing_presegment"][k].get(t, {}).get("seconds", 0)
                   for k in ("smoke_limit20_gpu0", "gpu0", "gpu1", "gpu3") for t in ("simple", "complex")) / 3600, 2),
         "F1 Track B", cbad[1][3]],
        ["E-B2-02", "Released detectors on DocLayNet", "DocLayNet test (4,999 pages)", "done", 4999, 4999, 0.4,
         "best test mAP", max(r[2] for r in dl if r[1] == "test")],
        ["E-B7-03", "Detectors on historical pages", "HORAE-LSv2, TextBite", "running", len(hist), planned_b703,
         round(sum(float(h[10] or 0) for h in hist), 2), "best fine-tuned mAP", max((h[5] for h in hist if h[4]), default="")],
        ["E-B6-01", "PaddleOCR-VL layout on OmniDocBench", "OmniDocBench v1.5 (1,355 pages)", "done" if pv else "running", done, 1355, pv_hours,
         "layout mAP" if pv else "smoke mAP (20 pages)", pct(pv) if pv else smoke_map],
        ["E-B2-04", "Fine-tune DocLayout-YOLO and RT-DETRv2", "DocLayNet (full)", "not started", 0, 0, "", "", ""],
    ]
    write(os.path.join(a.out, "experiments.csv"), ["experiment", "title", "data", "status", "done", "planned", "gpu_hours", "headline", "headline_value"], exp)
    for f in sorted(os.listdir(a.out)):
        print(f, sum(1 for _ in open(os.path.join(a.out, f))) - 1, "rows")


if __name__ == "__main__":
    main()
