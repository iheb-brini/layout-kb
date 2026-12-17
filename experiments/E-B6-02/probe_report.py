"""E-B6-02 probe report: parse rate, boxes per page and timing of the two VLMs on the 60 probe pages (no GT).

Reads <work>/<model>/raw/<stem>.json (vlm_infer.py) and writes into --run-dir:
  per-page.csv, metrics.json, table.md, examples/<stem>.jpg (side by side: Qwen2.5-VL | InternVL3, each <= 300 KB)
  and examples/README.md with page credits from probe/manifest.csv.
Needs Pillow (examples only).
"""
import argparse
import csv
import io
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from convert_odb import new_stats, page_boxes  # noqa: E402

MODELS = [("qwen", "Qwen2.5-VL-7B-Instruct"), ("internvl", "InternVL3-8B")]
CATS = ["paper", "report", "form", "print", "handwriting", "drawing"]
COLOURS = {"title": (230, 25, 75), "text": (0, 130, 200), "abandon": (128, 128, 128), "figure": (60, 180, 75),
           "figure_caption": (145, 30, 180), "table": (245, 130, 48), "table_caption": (240, 50, 230),
           "table_footnote": (170, 110, 40), "isolate_formula": (0, 128, 128), "formula_caption": (128, 0, 0)}


def med(v):
    return round(statistics.median(v), 2) if v else None


def draw(img_path, dets, title, side):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(img_path).convert("RGB")
    s = side / max(im.size)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    try:
        f = ImageFont.load_default(size=max(10, im.width // 60))
    except TypeError:
        f = ImageFont.load_default()
    for det in dets:
        x1, y1, x2, y2 = [v * s for v in (det["poly"][0], det["poly"][1], det["poly"][4], det["poly"][5])]
        c = COLOURS.get(det["category_type"], (0, 0, 0))
        d.rectangle([x1, y1, x2, y2], outline=c, width=2)
        tb = d.textbbox((x1 + 1, y1 + 1), det["category_type"], font=f)
        d.rectangle(tb, fill=(255, 255, 255))
        d.text((x1 + 1, y1 + 1), det["category_type"], fill=c, font=f)
    head = Image.new("RGB", (im.width, 24), (255, 255, 255))
    ImageDraw.Draw(head).text((4, 4), title, fill=(0, 0, 0), font=f)
    out = Image.new("RGB", (im.width, im.height + 24), (255, 255, 255))
    out.paste(head, (0, 0)); out.paste(im, (0, 24))
    return out


def save_small(img, path, limit=300 * 1024):
    for q in (85, 75, 65, 55, 45):
        b = io.BytesIO(); img.save(b, "JPEG", quality=q, optimize=True)
        if b.tell() <= limit:
            open(path, "wb").write(b.getvalue()); return q, b.tell()
    img = img.resize((img.width * 3 // 4, img.height * 3 // 4))
    return save_small(img, path, limit)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--work", required=True)
    p.add_argument("--manifest", required=True)
    p.add_argument("--probe-dir", required=True)
    p.add_argument("--run-dir", required=True)
    p.add_argument("--examples", default="paper-02-astro-figure-table report-07-fed-tables form-05-gsa-sf1449 print-06-gartenlaube")
    a = p.parse_args()
    man = list(csv.DictReader(open(a.manifest, encoding="utf-8")))
    rows, metrics, dets_by = [], {}, {}
    for key, name in MODELS:
        raw = os.path.join(a.work, key, "raw")
        if not os.path.isdir(raw):
            continue
        st = new_stats()
        per = []
        for m in man:
            stem = os.path.splitext(os.path.basename(m["file"]))[0]
            f = os.path.join(raw, stem + ".json")
            if not os.path.exists(f):
                st["pages_without_raw"] += 1; continue
            rec = json.load(open(f, encoding="utf-8"))
            st["pages"] += 1
            status, boxes, dets = page_boxes(rec, st)
            st["boxes_parsed"] += len(boxes); st["boxes_out"] += len(dets)
            dets_by[(key, stem)] = dets
            r = {"page": stem, "category": m["category"], "model": key, "status": status, "boxes_parsed": len(boxes),
                 "boxes_mapped": len(dets), "seconds": rec["seconds"], "n_new_tokens": rec.get("n_new_tokens"),
                 "hit_token_cap": rec.get("hit_token_cap"), "error": rec.get("error", "")}
            per.append(r); rows.append(r)
        ok = [r for r in per if r["status"] in ("ok", "salvaged", "empty")]
        lab_total = st["label_in_list"] + st["label_synonym"] + sum(st["unknown_labels"].values())
        metrics[key] = {
            "model": name, "pages": st["pages"], "parse_status": st["parse_status"],
            "parse_rate_strict": round(st["parse_status"].get("ok", 0) / max(1, st["pages"]), 4),
            "parse_rate_any_boxes": round(sum(1 for r in per if r["boxes_parsed"] > 0) / max(1, st["pages"]), 4),
            "hit_token_cap": st["hit_token_cap"],
            "boxes_per_page": {"median": med([r["boxes_mapped"] for r in per]), "mean": round(st["boxes_out"] / max(1, st["pages"]), 2),
                               "min": min((r["boxes_mapped"] for r in per), default=None),
                               "max": max((r["boxes_mapped"] for r in per), default=None)},
            "boxes_per_page_by_category": {c: med([r["boxes_mapped"] for r in per if r["category"] == c]) for c in CATS},
            "seconds_per_page": {"median": med([r["seconds"] for r in per]), "max": max((r["seconds"] for r in per), default=None),
                                 "total": round(sum(r["seconds"] for r in per), 1)},
            "seconds_per_page_by_category": {c: med([r["seconds"] for r in per if r["category"] == c]) for c in CATS},
            "new_tokens_median": med([r["n_new_tokens"] for r in per if r["n_new_tokens"] is not None]),
            "label_in_list_rate": round(st["label_in_list"] / max(1, lab_total), 4),
            "label_synonym": st["synonym_counts"], "unknown_labels": st["unknown_labels"],
            "box_fixes": st["box_fixes"], "dropped_duplicate": st["dropped_duplicate"],
            "eval_class_counts": st["eval_class_counts"], "pages_failed_or_unparsable": [r["page"] for r in per if r not in ok],
            "pages_zero_boxes": [r["page"] for r in per if r["boxes_mapped"] == 0],
        }
        tl = os.path.join(a.work, key, "timings.jsonl")
        if os.path.exists(tl):
            pk = [json.loads(l).get("peak_mem_mib") for l in open(tl)]
            metrics[key]["peak_torch_reserved_mib"] = max([x for x in pk if x], default=None)
    rd = a.run_dir
    os.makedirs(os.path.join(rd, "examples"), exist_ok=True)
    with open(os.path.join(rd, "per-page.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    json.dump({"experiment": "E-B6-02", "dataset": "probe set (60 pages, no GT)", "models": metrics},
              open(os.path.join(rd, "metrics.json"), "w"), indent=2, ensure_ascii=False)

    L = ["# E-B6-02 probe: grounding prompt on two general VLMs, 60 probe pages", "",
         "No ground truth: parse rate, counts and times only. One A100 40 GB (GPU 2), greedy decoding. "
         "Parse 'ok' = the documented format parsed as a whole; 'salvaged' = elements recovered by regex "
         "from a broken / cut-off answer or another format (InternVL3: 'label: [box]' lines); boxes = after label mapping and duplicate removal. "
         "Seconds = generation wall time per page (batch time / batch size), model load excluded.", "",
         "| Model | Pages | ok | salvaged | empty | unparsable / error | Hit token cap | Labels in list | Boxes median | mean | min | max | s / page median | max | Total s | Peak MiB (torch) |",
         "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for key, name in MODELS:
        if key not in metrics: continue
        m = metrics[key]; ps = m["parse_status"]
        L.append(f"| {name} | {m['pages']} | {ps.get('ok', 0)} | {ps.get('salvaged', 0)} | {ps.get('empty', 0)} | "
                 f"{ps.get('unparsable', 0) + ps.get('error', 0)} | {m['hit_token_cap']} | {m['label_in_list_rate']:.1%} | "
                 f"{m['boxes_per_page']['median']} | {m['boxes_per_page']['mean']} | {m['boxes_per_page']['min']} | "
                 f"{m['boxes_per_page']['max']} | {m['seconds_per_page']['median']} | {m['seconds_per_page']['max']} | "
                 f"{m['seconds_per_page']['total']} | {m.get('peak_torch_reserved_mib')} |")
    for title, k in (("Median boxes per page by category", "boxes_per_page_by_category"),
                     ("Median seconds per page by category", "seconds_per_page_by_category")):
        L += ["", f"{title}:", "", "| Model | " + " | ".join(CATS) + " |", "| --- |" + " ---: |" * len(CATS)]
        for key, name in MODELS:
            if key in metrics:
                L.append(f"| {name} | " + " | ".join(str(metrics[key][k][c]) for c in CATS) + " |")
    L += ["", "Mapped class totals over all pages:", ""]
    for key, name in MODELS:
        if key in metrics:
            ec = sorted(metrics[key]["eval_class_counts"].items(), key=lambda x: -x[1])
            L.append(f"- **{name}**: " + ", ".join(f"{c} {n}" for c, n in ec)
                     + f"; synonyms used: {metrics[key]['label_synonym'] or 'none'}; unknown labels: {metrics[key]['unknown_labels'] or 'none'}")
    L += ["", "Pages with no box or a failed parse:", ""]
    for key, name in MODELS:
        if key in metrics:
            L.append(f"- {name}: 0 boxes: {', '.join(metrics[key]['pages_zero_boxes']) or 'none'}; "
                     f"unparsable/error: {', '.join(metrics[key]['pages_failed_or_unparsable']) or 'none'}")
    open(os.path.join(rd, "table.md"), "w").write("\n".join(L) + "\n")

    # examples: side by side
    from PIL import Image
    byname = {os.path.splitext(os.path.basename(m["file"]))[0]: m for m in man}
    ex = ["# Examples", "", "Each sheet: one probe page, left Qwen2.5-VL-7B-Instruct, right InternVL3-8B; boxes after "
          "label mapping, colour = OmniDocBench class. Page credits (probe/manifest.csv):", ""]
    for stem in a.examples.split():
        m = byname[stem]
        img = os.path.join(a.probe_dir, m["file"])
        panels = [draw(img, dets_by.get((k, stem), []), f"{n}: {len(dets_by.get((k, stem), []))} boxes", 900)
                  for k, n in MODELS if (k, stem) in dets_by]
        if not panels: continue
        sheet = Image.new("RGB", (sum(p.width for p in panels) + 10 * (len(panels) - 1), max(p.height for p in panels)), (255, 255, 255))
        x = 0
        for pnl in panels:
            sheet.paste(pnl, (x, 0)); x += pnl.width + 10
        q, size = save_small(sheet, os.path.join(rd, "examples", stem + ".jpg"))
        ex.append(f"- `{stem}.jpg` ({size // 1024} KB): {m['title']}, {m['attribution']}, {m['date']}. "
                  f"{m['licence']} ({m['licence_url']}), {m['source_url']}")
    open(os.path.join(rd, "examples", "README.md"), "w").write("\n".join(ex) + "\n")
    print(open(os.path.join(rd, "table.md")).read())


if __name__ == "__main__":
    main()
