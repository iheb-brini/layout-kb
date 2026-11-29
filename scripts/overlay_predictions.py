#!/usr/bin/env python3
"""Draw saved predictions next to the ground truth on the original page images.

Qualitative check for the DGX run packs, using only what each pack saved under $DATA_ROOT.
Needs Pillow (and numpy for `diva`). Ground truth is green, predictions red.

  # E-B6-01: PaddleOCR-VL layout boxes on OmniDocBench
  python3 scripts/overlay_predictions.py odb \\
      --pred $DATA_ROOT/omnidocbench/preds/20261128-experimenter-paddleocrvl-omnidocbench/paddleocrvl_layout_omnidocbench.json \\
      --gt $DATA_ROOT/omnidocbench/raw/v1_5/OmniDocBench.json --images $DATA_ROOT/omnidocbench/raw/v1_5/images --out /tmp/ov

  # COCO detections (E-B2-02 DocLayNet, E-B5-03 GloSAT, E-B7-03 if rerun): ids are resolved through the GT json
  python3 scripts/overlay_predictions.py coco --gt test.json --pred pred_test.json --images <image dir> --out /tmp/ov

  # E-B4-03 reading order: GT order (green numbers) against one method's order (red path and numbers)
  python3 scripts/overlay_predictions.py ro --pages pages_ocrd-dta.jsonl --pred rules_ocrd-dta.jsonl --method xycut --out /tmp/ov

  # E-B7-04: DIVA pixel labels, GT | prediction side by side (the run's vis/ folder also holds the official tool's images)
  python3 scripts/overlay_predictions.py diva --index $DATA_ROOT/diva-hisdb/index.json \\
      --pred-dir $DATA_ROOT/diva-hisdb/work/runs/<run>/pred_png/test --out /tmp/ov

Common options: --n (pages to draw, default 10), --ids (only these image names / page ids),
--remap OLD=NEW (rewrite an image path prefix, e.g. after moving the data), --max-side (output size).
"""
import argparse, json, os, sys

from PIL import Image, ImageDraw, ImageFont

GREEN, RED = (0, 160, 0), (215, 0, 0)


def remap(path, rules):
    for old, new in rules:
        if path.startswith(old):
            return new + path[len(old):]
    return path


def save(im, out_dir, name, max_side):
    os.makedirs(out_dir, exist_ok=True)
    im.thumbnail((max_side, max_side))
    dst = os.path.join(out_dir, name.replace("/", "__").rsplit(".", 1)[0] + ".jpg")
    im.convert("RGB").save(dst, quality=85)
    return dst


def font_for(im):
    """A font about 1/60 of the page width, so labels stay readable after the thumbnail step."""
    size = max(14, im.size[0] // 60)
    try:
        return ImageFont.load_default(size=size)        # Pillow >= 10.1
    except TypeError:
        return ImageFont.load_default()


def text(d, xy, s, color):
    d.text(xy, s, fill=color, font=d.font_obj, stroke_width=max(1, d.font_obj.size // 12) if hasattr(d.font_obj, "size") else 0,
           stroke_fill=(255, 255, 255))


def draw_on(im):
    d = ImageDraw.Draw(im)
    d.font_obj = font_for(im)
    return d


def rect(d, box, color, width, label=None):
    d.rectangle(box, outline=color, width=width)
    if label:
        text(d, (box[0] + 4, box[1] + 3), label, color)


def poly_box(q):
    return [min(q[0::2]), min(q[1::2]), max(q[0::2]), max(q[1::2])]


def pick(names, a):
    if a.ids:
        want = set(a.ids)
        return [n for n in names if n in want or os.path.basename(n) in want]
    return names[: a.n]


def cmd_odb(a):
    pred = {p["page_info"]["image_path"]: p for p in json.load(open(a.pred))}
    gt = {p["page_info"]["image_path"]: p for p in json.load(open(a.gt))}
    for name in pick(sorted(pred), a):
        im = Image.open(remap(os.path.join(a.images, name), a.remap)).convert("RGB")
        d = draw_on(im)
        for g in gt.get(name, {}).get("layout_dets", []):
            rect(d, poly_box(g["poly"]), GREEN, 4)
        for b in pred[name]["layout_dets"]:
            rect(d, poly_box(b["poly"]), RED, 3, b.get("category_type"))
        print(save(im, a.out, name, a.max_side))


def cmd_coco(a):
    gt = json.load(open(a.gt))
    imgs = {i["id"]: i for i in gt["images"]}
    cats = {c["id"]: c["name"] for c in gt.get("categories", [])}
    by_img = {}
    for x in gt.get("annotations", []):
        by_img.setdefault(x["image_id"], [[], []])[0].append(x)
    for x in json.load(open(a.pred)):
        if x.get("score", 1.0) >= a.min_score:
            by_img.setdefault(x["image_id"], [[], []])[1].append(x)
    names = {imgs[i]["file_name"]: i for i in by_img if i in imgs}
    for name in pick(sorted(names), a):
        iid = names[name]
        im = Image.open(remap(os.path.join(a.images, name), a.remap)).convert("RGB")
        d = draw_on(im)
        g, p = by_img[iid]
        for x in g:
            bx, by, bw, bh = x["bbox"]; rect(d, [bx, by, bx + bw, by + bh], GREEN, 4)
        for x in p:
            bx, by, bw, bh = x["bbox"]
            rect(d, [bx, by, bx + bw, by + bh], RED, 3, f"{cats.get(x['category_id'], x['category_id'])} {x.get('score', 1):.2f}")
        print(save(im, a.out, name, a.max_side))


def gt_chain(gt):
    """The GT's totally ordered chains, through E-B4-03's own parser (tree, edges and sequence GT)."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "experiments", "E-B4-03"))
    import ro_metrics
    return [list(c) for c in ro_metrics.from_json(gt).chains]


def cmd_ro(a):
    preds = {}
    for line in open(a.pred):
        r = json.loads(line)
        if r.get("method") == a.method:
            preds[r["page_id"]] = r
    pages = {}
    for line in open(a.pages):
        p = json.loads(line)
        if p["page_id"] in preds:
            pages[p["page_id"]] = p
    for pid in pick(sorted(pages), a):
        p = pages[pid]
        im = Image.open(remap(p["image"], a.remap)).convert("RGB")
        d = draw_on(im)
        box = {it["id"]: it["bbox"] for it in p["items"]}
        ctr = {k: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) for k, b in box.items()}
        for k, b in box.items():
            d.rectangle(b, outline=GREEN, width=3)
        for chain in gt_chain(p.get("gt", {})):
            for n, k in enumerate(chain, 1):
                if k in box:
                    text(d, (box[k][0] + 5, box[k][1] + 4), f"g{n}", GREEN)
        order = [k for k in preds[pid]["order"] if k in ctr]
        for n, k in enumerate(order, 1):
            text(d, (ctr[k][0], ctr[k][1]), f"p{n}", RED)
        if len(order) > 1:
            d.line([ctr[k] for k in order], fill=RED, width=3)
        print(save(im, a.out, f"{a.method}__{pid}", a.max_side))


DIVA_COLORS = {1: (255, 255, 255), 2: (230, 140, 0), 4: (200, 0, 200), 8: (0, 90, 220)}  # background, comment, decoration, text


def diva_color(arr):
    import numpy as np
    blue = arr[..., 2] if arr.ndim == 3 else arr
    rgb = np.full(blue.shape + (3,), 255, dtype=np.uint8)
    for bit in (2, 4, 8):                      # later bits win where a pixel has several classes
        rgb[(blue & bit) > 0] = DIVA_COLORS[bit]
    return rgb


def cmd_diva(a):
    import numpy as np
    index = json.load(open(a.index))["pages"]
    pages = {}
    for p in index:
        f = os.path.join(a.pred_dir, p["key"] + ".png")
        if os.path.exists(f) and p["key"] not in pages:
            pages[p["key"]] = (p, f)
    for key in pick(sorted(pages), a):
        p, f = pages[key]
        img = Image.open(remap(p["image"], a.remap)).convert("RGB")
        panels = [img]
        for src in (remap(p["pixel_gt"], a.remap), f):
            lab = diva_color(np.array(Image.open(src).convert("RGB")))
            panels.append(Image.blend(img, Image.fromarray(lab).resize(img.size, Image.NEAREST), 0.55))
        w, h = img.size
        sheet = Image.new("RGB", (w * 3, h), "white")
        for i, pan in enumerate(panels):
            sheet.paste(pan, (i * w, 0))
        print(save(sheet, a.out, key, a.max_side * 2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    def common(s):
        s.add_argument("--out", required=True)
        s.add_argument("--n", type=int, default=10)
        s.add_argument("--ids", nargs="*")
        s.add_argument("--remap", nargs="*", default=[], help="OLD=NEW image path prefix rewrites")
        s.add_argument("--max-side", type=int, default=1600)
    s = sub.add_parser("odb"); common(s); s.add_argument("--pred", required=True); s.add_argument("--gt", required=True); s.add_argument("--images", required=True)
    s = sub.add_parser("coco"); common(s); s.add_argument("--pred", required=True); s.add_argument("--gt", required=True); s.add_argument("--images", required=True); s.add_argument("--min-score", type=float, default=0.3)
    s = sub.add_parser("ro"); common(s); s.add_argument("--pages", required=True); s.add_argument("--pred", required=True); s.add_argument("--method", required=True)
    s = sub.add_parser("diva"); common(s); s.add_argument("--index", required=True); s.add_argument("--pred-dir", required=True)
    a = ap.parse_args()
    a.remap = [tuple(r.split("=", 1)) for r in a.remap]
    {"odb": cmd_odb, "coco": cmd_coco, "ro": cmd_ro, "diva": cmd_diva}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
