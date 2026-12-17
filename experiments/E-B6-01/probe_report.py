"""Summarise the probe run of the four VLM parsers (no ground truth, nothing is scored).

Reads <work>/<parser>/<stem>.json written by probe_infer.py and writes
  <work>/summary.csv                 page, category, parser, status, n_boxes, labels histogram, seconds, peak VRAM
  <work>/<parser>/overlays/<stem>.jpg  boxes coloured by label, reading-order rank at the top-left of each box
and, with --run-dir, in the run folder:
  per-page.csv (= summary.csv), metrics.json, table.md, examples/<stem>.jpg (2x2 sheets) + examples/README.md
Needs only Pillow.
"""
import argparse
import collections
import csv
import hashlib
import io
import json
import os
import statistics

from PIL import Image, ImageDraw, ImageFont

PARSERS = [("paddleocrvl", "PaddleOCR-VL"), ("mineru", "MinerU2.5"), ("glmocr", "GLM-OCR"), ("dots", "dots.ocr")]
CATS = ["paper", "report", "form", "print", "handwriting", "drawing"]
PALETTE = [(230, 25, 75), (60, 180, 75), (0, 130, 200), (245, 130, 48), (145, 30, 180), (70, 190, 190),
           (240, 50, 230), (128, 128, 0), (0, 128, 128), (170, 110, 40), (128, 0, 0), (0, 0, 128),
           (210, 160, 0), (100, 100, 100)]


def colour(label):
    return PALETTE[int(hashlib.md5(label.lower().encode()).hexdigest(), 16) % len(PALETTE)]


def font(size):
    try:
        return ImageFont.load_default(size=size)  # Pillow >= 10.1
    except TypeError:
        return ImageFont.load_default()


def draw_page(img_path, rec, max_side):
    im = Image.open(img_path).convert("RGB")
    s = min(1.0, max_side / max(im.size))
    if s < 1:
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d, do = ImageDraw.Draw(im), ImageDraw.Draw(ov)
    f = font(max(11, im.width // 70))
    lw = max(2, im.width // 350)
    for b in rec["boxes"]:
        x1, y1, x2, y2 = [v * s for v in b["bbox"]]
        c = colour(b["label"])
        do.rectangle([x1, y1, x2, y2], fill=c + (40,))
        d.rectangle([x1, y1, x2, y2], outline=c, width=lw)
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(im)
    for b in rec["boxes"]:
        x1, y1 = b["bbox"][0] * s, b["bbox"][1] * s
        tag = (f"{b['order']} " if b.get("order") is not None else "") + b["label"]
        tb = d.textbbox((x1 + 2, y1 + 1), tag, font=f)
        d.rectangle(tb, fill=(255, 255, 255))
        d.text((x1 + 2, y1 + 1), tag, fill=colour(b["label"]), font=f)
    return im


def label_hist(rec):
    c = collections.Counter(b["label"] for b in rec["boxes"])
    return ";".join(f"{k}:{v}" for k, v in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])))


def med(xs):
    return round(statistics.median(xs), 2) if xs else None


def save_jpeg_under(im, path, max_bytes):
    for q in (85, 80, 75, 70, 65, 60, 55, 50, 45, 40):
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q, optimize=True)
        if buf.tell() <= max_bytes:
            break
    else:  # still too big: shrink
        while buf.tell() > max_bytes:
            im = im.resize((int(im.width * 0.9), int(im.height * 0.9)), Image.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=60, optimize=True)
    open(path, "wb").write(buf.getvalue())
    return buf.tell(), q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--probe-dir", required=True)
    ap.add_argument("--run-dir", default="")
    ap.add_argument("--examples", default="", help="page stems for the side-by-side sheets")
    ap.add_argument("--no-overlays", action="store_true")
    a = ap.parse_args()

    man = {os.path.splitext(os.path.basename(r["file"]))[0]: r for r in csv.DictReader(open(a.manifest, encoding="utf-8"))}
    recs = {}
    for key, _ in PARSERS:
        d = os.path.join(a.work, key)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".json") and fn != "load.json":
                r = json.load(open(os.path.join(d, fn), encoding="utf-8"))
                recs[(key, os.path.splitext(fn)[0])] = r

    rows = []
    for stem in man:
        for key, _ in PARSERS:
            r = recs.get((key, stem))
            if r is None:
                continue
            rows.append({"page": stem, "category": man[stem]["category"], "parser": key, "status": r["status"],
                         "n_boxes": len(r["boxes"]), "labels": label_hist(r),
                         "reading_order": int(bool(r.get("reading_order"))), "seconds": r["seconds"],
                         "peak_vram_mib": r["peak_vram_mib"], "torch_peak_alloc_mib": r.get("torch_peak_alloc_mib"),
                         "extra": ";".join(f"{k}={r[k]}" for k in ("parse", "new_tokens", "hit_token_cap",
                                                                    "n_parsing_blocks", "n_boxes_matched_to_blocks") if k in r),
                         "error": r.get("error") or ""})
    out_csv = os.path.join(a.work, "summary.csv")
    with open(out_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("wrote", out_csv, len(rows), "rows")

    if not a.no_overlays:
        for (key, stem), r in recs.items():
            od = os.path.join(a.work, key, "overlays")
            os.makedirs(od, exist_ok=True)
            draw_page(os.path.join(a.probe_dir, man[stem]["file"]), r, 1600).save(os.path.join(od, stem + ".jpg"), quality=80)
        print("overlays written")

    # ---------------------------------------------------------------- metrics
    metrics = {}
    for key, name in PARSERS:
        rs = [r for r in rows if r["parser"] == key]
        if not rs:
            continue
        ok = [r for r in rs if r["status"] == "ok"]
        load = os.path.join(a.work, key, "load.json")
        labels = collections.Counter()
        for (k, _), rec in recs.items():
            if k == key and rec["status"] == "ok":
                labels.update(b["label"] for b in rec["boxes"])
        metrics[key] = {
            "name": name, "pages_ok": len(ok), "pages_failed": len(rs) - len(ok),
            "failed": [r["page"] for r in rs if r["status"] != "ok"],
            "pages_zero_boxes": [r["page"] for r in ok if r["n_boxes"] == 0],
            "seconds_median": med([r["seconds"] for r in ok]),
            "seconds_max": max((r["seconds"] for r in ok), default=None),
            "seconds_total": round(sum(r["seconds"] for r in rs), 1),
            "peak_vram_mib": max((r["peak_vram_mib"] for r in rs), default=None),
            "peak_vram_mib_median_page": med([r["peak_vram_mib"] for r in ok]),
            "torch_peak_alloc_mib": max((r["torch_peak_alloc_mib"] for r in rs if r["torch_peak_alloc_mib"] is not None), default=None),
            "boxes_median": med([r["n_boxes"] for r in ok]),
            "boxes_min": min((r["n_boxes"] for r in ok), default=None),
            "boxes_max": max((r["n_boxes"] for r in ok), default=None),
            "boxes_median_by_category": {c: med([r["n_boxes"] for r in ok if r["category"] == c]) for c in CATS},
            "seconds_median_by_category": {c: med([r["seconds"] for r in ok if r["category"] == c]) for c in CATS},
            "pages_with_reading_order": sum(r["reading_order"] for r in ok),
            "label_totals": dict(labels.most_common()),
            "load": json.load(open(load)) if os.path.exists(load) else None,
        }
        if key == "dots":
            metrics[key]["pages_regex_salvaged"] = [r["page"] for r in ok if "parse=regex" in r["extra"]]
            metrics[key]["pages_hit_token_cap"] = [r["page"] for r in ok if "hit_token_cap=True" in r["extra"]]
    print(json.dumps({k: {kk: v[kk] for kk in ("pages_ok", "pages_failed", "seconds_median", "peak_vram_mib", "boxes_median")}
                      for k, v in metrics.items()}, indent=1))
    if not a.run_dir:
        return

    rd = a.run_dir
    os.makedirs(os.path.join(rd, "examples"), exist_ok=True)
    import shutil
    shutil.copy(out_csv, os.path.join(rd, "per-page.csv"))
    json.dump(metrics, open(os.path.join(rd, "metrics.json"), "w"), indent=1)

    T = ["# E-B6-01 probe: four VLM parsers on the 60 probe pages", "",
         "No ground truth: counts and times only, nothing is scored. Batch size 1, one A100-SXM4 40 GB per parser (GPU 1 for PaddleOCR-VL, MinerU2.5, GLM-OCR; GPU 5 for dots.ocr, same model). "
         "Seconds = wall time of one page excluding model load. Peak VRAM = highest GPU memory of the parser process "
         "(nvidia-smi, sampled every ~0.1 s; includes CUDA context and allocator cache).", "",
         "| Parser | Pages ok | Failed | 0 boxes | s / page (median) | s / page (max) | Total s | Peak VRAM MiB | Boxes (median) | Min | Max | Reading order |",
         "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for key, m in metrics.items():
        T.append(f"| {m['name']} | {m['pages_ok']} | {m['pages_failed']} | {len(m['pages_zero_boxes'])} | {m['seconds_median']} | "
                 f"{m['seconds_max']} | {m['seconds_total']} | {m['peak_vram_mib']} | {m['boxes_median']} | {m['boxes_min']} | "
                 f"{m['boxes_max']} | {m['pages_with_reading_order']} pages |")
    T += ["", "Median boxes per page by category:", "", "| Parser | " + " | ".join(CATS) + " |",
          "| --- |" + " ---: |" * len(CATS)]
    for key, m in metrics.items():
        T.append(f"| {m['name']} | " + " | ".join(str(m["boxes_median_by_category"][c]) for c in CATS) + " |")
    T += ["", "Median seconds per page by category:", "", "| Parser | " + " | ".join(CATS) + " |",
          "| --- |" + " ---: |" * len(CATS)]
    for key, m in metrics.items():
        T.append(f"| {m['name']} | " + " | ".join(str(m["seconds_median_by_category"][c]) for c in CATS) + " |")
    T += ["", "Label totals over all pages (raw parser labels):", ""]
    for key, m in metrics.items():
        T.append(f"- **{m['name']}**: " + ", ".join(f"{k} {v}" for k, v in m["label_totals"].items()))
    T += ["", "Pages with 0 boxes or failed:", ""]
    for key, m in metrics.items():
        T.append(f"- {m['name']}: 0 boxes: {', '.join(m['pages_zero_boxes']) or 'none'}; failed: {', '.join(m['failed']) or 'none'}")
        if key == "dots":
            T.append(f"  - dots.ocr answers salvaged by regex (malformed or truncated JSON): {', '.join(m['pages_regex_salvaged']) or 'none'}; "
                     f"hit the {8192}-token cap: {', '.join(m['pages_hit_token_cap']) or 'none'}")
    open(os.path.join(rd, "table.md"), "w").write("\n".join(T) + "\n")

    # ---------------------------------------------------------------- side-by-side sheets
    credits = ["# Examples", "", "Each sheet shows one probe page with the boxes of the four parsers (2x2: PaddleOCR-VL, "
               "MinerU2.5 / GLM-OCR, dots.ocr). Colour = label; the number before a label is the reading-order rank "
               "given by the parser (no number = no rank). Page credits (from probe/manifest.csv):", ""]
    for stem in a.examples.split():
        panels = []
        for key, name in PARSERS:
            r = recs.get((key, stem))
            if r is None:
                continue
            im = draw_page(os.path.join(a.probe_dir, man[stem]["file"]), r, 900)
            hdr = Image.new("RGB", (im.width, 34), (255, 255, 255))
            ImageDraw.Draw(hdr).text((6, 6), f"{name}: {len(r['boxes'])} boxes, {r['seconds']:.1f} s", fill=(0, 0, 0), font=font(20))
            pan = Image.new("RGB", (im.width, im.height + 34), (255, 255, 255))
            pan.paste(hdr, (0, 0)); pan.paste(im, (0, 34))
            panels.append(pan)
        if not panels:
            continue
        pw, ph = max(p.width for p in panels), max(p.height for p in panels)
        m = man[stem]
        foot = f"{m['title']} | {m['attribution']}, {m['date']} | {m['licence']} | {m['source_url']}"
        sheet = Image.new("RGB", (2 * pw + 10, 2 * ph + 10 + 30), (255, 255, 255))
        for i, pan in enumerate(panels):
            sheet.paste(pan, ((i % 2) * (pw + 10), (i // 2) * (ph + 10)))
        ImageDraw.Draw(sheet).text((6, 2 * ph + 16), foot[:230], fill=(60, 60, 60), font=font(14))
        n, q = save_jpeg_under(sheet, os.path.join(rd, "examples", stem + ".jpg"), 300_000)
        print(f"sheet {stem}: {n} bytes (quality {q})")
        credits.append(f"- `{stem}.jpg`: {m['title']}, {m['attribution']}, {m['date']}. {m['licence']} "
                       f"({m['licence_url']}), {m['source_url']}")
    open(os.path.join(rd, "examples", "README.md"), "w").write("\n".join(credits) + "\n")


if __name__ == "__main__":
    main()
