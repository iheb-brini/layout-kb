"""Figures for the lecture deck "Recovering layout structure".

Usage: python3 build_figures.py <download-dir>
The download dir holds the source images fetched as listed in ../../README.md (Images).
Every overlay drawn here is either the dataset's own ground truth (PubLayNet) or a
teaching annotation made for the lecture; captions on the slides say which.
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC = sys.argv[1]
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLUE, RUB, INK, PAPER = (31, 92, 153), (176, 68, 24), (22, 32, 42), (251, 251, 248)


def font(size, bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def save(im, name, q=88):
    path = os.path.join(OUT, name)
    if name.endswith(".png"):
        im.save(path, optimize=True)
    else:
        im.convert("RGB").save(path, quality=q, optimize=True)
    print(name, im.size, os.path.getsize(path) // 1024, "KB")


def tag(d, xy, text, fill, size=34, pad=10):
    f = font(size)
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    x, y = xy
    d.rounded_rectangle([x, y, x + r - l + 2 * pad, y + b - t + 2 * pad], radius=8, fill=fill)
    d.text((x + pad - l, y + pad - t), text, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- PubLayNet page (CC BY 3.0 page, CDLA labels)
def publaynet():
    raw = Image.open(os.path.join(SRC, "PMC3976938_00002.jpg")).convert("RGB")
    S = 2
    big = raw.resize((raw.width * S, raw.height * S), Image.LANCZOS)
    save(big, "publaynet-page.jpg")
    d = json.load(open(os.path.join(SRC, "samples.json")))
    img = next(i for i in d["images"] if i["file_name"] == "PMC3976938_00002.jpg")
    cats = {c["id"]: c["name"] for c in d["categories"]}
    anns = [a for a in d["annotations"] if a["image_id"] == img["id"]]
    regs = []
    for a in anns:
        x, y, w, h = a["bbox"]
        regs.append(dict(c=cats[a["category_id"]], x=x * S, y=y * S, w=w * S, h=h * S))
    gutter = 299 * S                      # measured: blank columns 291-307 px at 1x
    for r in regs:
        r["col"] = 0 if r["x"] + r["w"] / 2 < gutter else 1
    regs.sort(key=lambda r: (r["col"], r["y"]))
    # reading order: column by column, top to bottom (teaching annotation)
    im = big.copy()
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d2 = ImageDraw.Draw(ov)
    for r in regs:
        d2.rectangle([r["x"], r["y"], r["x"] + r["w"], r["y"] + r["h"]], outline=BLUE + (255,), width=4,
                     fill=BLUE + (28,))
    im = Image.alpha_composite(im.convert("RGBA"), ov)
    d = ImageDraw.Draw(im)
    centres = [(r["x"] + 46, r["y"] + 30) for r in regs]
    for (x0, y0), (x1, y1) in zip(centres, centres[1:]):
        d.line([(x0, y0), (x1, y1)], fill=RUB, width=6)
    for k, ((x, y), r) in enumerate(zip(centres, regs), 1):
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=RUB)
        f = font(30)
        l, t, rr, b = d.textbbox((0, 0), str(k), font=f)
        d.text((x - (rr - l) / 2 - l, y - (b - t) / 2 - t), str(k), font=f, fill=(255, 255, 255))
    save(im, "publaynet-order.jpg")
    print("publaynet regions in order:", [(k, r["c"], r["col"]) for k, r in enumerate(regs, 1)])
    # whitespace rule: vertical ink profile, gutter shaded
    arr = np.array(raw.convert("L"))
    prof = (arr < 160).sum(axis=0)
    W, H = big.size
    strip = 180
    canvas = Image.new("RGB", (W, H + strip), PAPER)
    canvas.paste(big, (0, 0))
    d = ImageDraw.Draw(canvas, "RGBA")
    mx = prof.max()
    for x in range(raw.width):
        v = prof[x] / mx * (strip - 30)
        d.rectangle([x * S, H + strip - 10 - v, x * S + S - 1, H + strip - 10], fill=INK + (255,))
    d.rectangle([291 * S, 0, 307 * S, H + strip], fill=BLUE + (90,))
    save(canvas, "publaynet-whitespace.jpg")


# ---------------------------------------------------------------- 1906 front page (public domain, LoC)
def newspaper():
    im = Image.open(os.path.join(SRC, "cce-1906.jpg")).convert("RGB")
    save(im.resize((1500, int(im.height * 1500 / im.width)), Image.LANCZOS), "cce-page.jpg", 85)
    bottom = im.crop((0, 1860, 2200, 2953))
    save(bottom, "cce-columns.jpg", 85)
    # teaching annotation: article groups
    cols = [(50, 648), (650, 945), (950, 1247), (1250, 1548), (1550, 2150)]
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rectangle([40, 340, 2160, 1875], outline=RUB + (255,), width=10, fill=RUB + (30,))
    for k, (x0, x1) in enumerate(cols):
        d.rectangle([x0 + 6, 1900, x1 - 6, 2940], outline=BLUE + (255,), width=10, fill=BLUE + (26,))
    g = Image.alpha_composite(im.convert("RGBA"), ov)
    d = ImageDraw.Draw(g)
    tag(d, (60, 360), "1 headline + lead", RUB, 46)
    for k, (x0, x1) in enumerate(cols, 2):
        tag(d, (x0 + 18, 2870), str(k), BLUE, 46)
    save(g.resize((1500, int(g.height * 1500 / g.width)), Image.LANCZOS), "cce-groups.jpg", 85)
    # whitespace rule on the bottom block: ink profile with rules and gaps
    arr = np.array(bottom.convert("L"))[50:1070]
    ink = (arr < 110).mean(axis=0)
    W, H = bottom.size
    strip = 200
    canvas = Image.new("RGB", (W, H + strip), PAPER)
    canvas.paste(bottom, (0, 0))
    d = ImageDraw.Draw(canvas, "RGBA")
    mx = ink.max()
    for x in range(W):
        v = ink[x] / mx * (strip - 30)
        d.line([(x, H + strip - 10 - v), (x, H + strip - 10)], fill=INK + (255,))
    for x0, x1 in [(1249, 1253)]:                        # the only blank gutter inside the block (measured)
        d.rectangle([x0 - 3, 0, x1 + 3, H + strip], fill=BLUE + (120,))
    for x in [648, 948, 1247, 1548]:                     # printed column rules
        d.rectangle([x - 3, 0, x + 3, H], fill=RUB + (110,))
    save(canvas, "cce-whitespace.jpg", 85)


# ---------------------------------------------------------------- American Stories (CC BY 4.0, arXiv 2308.12477)
def american_stories():
    im = Image.open(os.path.join(SRC, "3.webp")).convert("RGB")
    page = im.crop((26, 40, 470, 660))
    save(page.resize((page.width * 2, page.height * 2), Image.LANCZOS), "as-evening-star.jpg", 90)
    legend = im.crop((1645, 415, 1866, 665))
    save(legend.resize((legend.width * 2, legend.height * 2), Image.LANCZOS), "as-legend.png")


# ---------------------------------------------------------------- Cod. Sang. 18, p. 116 (e-codices, CC BY-NC 4.0)
def manuscript():
    page = Image.open(os.path.join(SRC, "csg18-116-1664.jpg")).convert("RGB")
    save(page.resize((1200, 1800), Image.LANCZOS), "csg18-p116.jpg", 86)
    save(Image.open(os.path.join(SRC, "crop-main-interlinear.jpg")), "csg18-interlinear.jpg", 88)
    save(Image.open(os.path.join(SRC, "crop-left-gloss.jpg")), "csg18-left-gloss.jpg", 88)
    save(Image.open(os.path.join(SRC, "crop-initial.jpg")), "csg18-initial.jpg", 88)
    key = Image.open(os.path.join(SRC, "csg18-116-key-region.jpg")).convert("RGB")
    save(key, "csg18-key-plain.jpg", 88)
    # region (380,1680)-(3328,2980) of the 3328 px master, scaled to 2000 px wide
    f = key.width / 2948

    def p(x, y):
        return ((x - 380) * f, (y - 1680) * f)

    pairs = {"A": ((1242, 2075), (605, 1781)), "B": ((1799, 2099), (2640, 2168)),
             "C": ((1176, 2203), (601, 2367)), "D": ((2200, 2803), (2620, 2719))}
    ov = Image.new("RGBA", key.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for k, (t, g) in pairs.items():
        (tx, ty), (gx, gy) = p(*t), p(*g)
        d.line([(tx, ty), (gx, gy)], fill=RUB + (230,), width=6)
        d.ellipse([tx - 30, ty - 30, tx + 30, ty + 30], outline=RUB + (255,), width=6)
        d.ellipse([gx - 30, gy - 30, gx + 30, gy + 30], outline=BLUE + (255,), width=6)
    out = Image.alpha_composite(key.convert("RGBA"), ov)
    save(out, "csg18-key.jpg", 88)


# ---------------------------------------------------------------- other figures
def others():
    q = Image.open(os.path.join(SRC, "qv-fig1-full.png")).convert("RGB")
    save(q, "qv-fig1.png")
    t = Image.open(os.path.join(SRC, "6.jpg")).convert("RGB")
    save(t, "tusi-or11209-32v.jpg", 88)


if __name__ == "__main__":
    publaynet()
    newspaper()
    american_stories()
    manuscript()
    others()
