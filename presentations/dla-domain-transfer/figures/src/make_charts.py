"""Charts for the domain-transfer deck, drawn from numbers recorded in ../../sources.md.
Each chart is an SVG sized to its slot on the slide (1 svg px = 1 slide px).
Blue circle = in-domain or easier case, orange square = cross-domain or harder case.

Run:  python3 make_charts.py && for each chart: bash render.sh chart-x.svg ../chart-x.png W H
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, MUTE, GRID = "#16202A", "#3C4752", "#5F6A75", "#D9DCD5"
BLUE, RUB, GRAY = "#1F5C99", "#B04418", "#8C98A6"
BG = "#FBFBF8"


def svg(name, w, h, body):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
         f'<rect width="{w}" height="{h}" fill="{BG}"/>' + "".join(body) + "</svg>")
    open(os.path.join(HERE, name), "w").write(s)
    print(name, w, h)


def t(x, y, s, size=22, fill=SOFT, anchor="start", weight=400, mono=False, halo=False):
    cls = ' class="m"' if mono else ""
    h = f' paint-order="stroke" stroke="{BG}" stroke-width="7" stroke-linejoin="round"' if halo else ""
    return (f'<text{cls} x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{fill}"{h}>{s}</text>')


def dumbbell(name, W, H, rows, legend, lo, hi, ticks, fmt, x0, step=64, ref=None, sub=None, tick_fmt=None):
    """rows: (label, blue value or None, orange value, optional second label line).
    legend: (blue text, orange text). ref: (value, text) draws a vertical reference line."""
    x1 = W - 90
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    top, bottom = 70, H - 56
    b = []
    for v in ticks:
        x = sx(v)
        b.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bottom}" stroke="{GRID}" stroke-width="1.5"/>')
        b.append(t(x, bottom + 32, (tick_fmt or fmt)(v), 22, MUTE, "middle", mono=True))
    need = 30 + len(legend[0]) * 12.5 + 30 + 32 + len(legend[1]) * 12.5
    g0 = max(24, min(x0, W - need - 24))      # legend start: keep it inside the frame
    b.append(f'<circle cx="{g0 + 11}" cy="30" r="11" fill="{BLUE}"/>')
    b.append(t(g0 + 30, 38, legend[0], 22, INK))
    lx = g0 + 60 + len(legend[0]) * 12.5
    b.append(f'<rect x="{lx:.1f}" y="19" width="22" height="22" rx="4" fill="{RUB}"/>')
    b.append(t(lx + 32, 38, legend[1], 22, INK))
    if ref:
        x = sx(ref[0])
        b.append(f'<line x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{bottom}" stroke="{SOFT}" stroke-width="2" stroke-dasharray="none"/>')
        b.append(t(x - 10, top - 14, ref[1], 22, INK, "end"))
    y = top + step / 2 + 4
    for row in rows:
        label, a, c = row[0], row[1], row[2]
        second = row[3] if len(row) > 3 else None
        if second:
            b.append(t(x0 - 18, y - 4, label, 22, INK, "end", 600))
            b.append(t(x0 - 18, y + 22, second, 20, MUTE, "end"))
        else:
            b.append(t(x0 - 18, y + 8, label, 22, INK, "end", 600))
        if a is not None:
            b.append(f'<line x1="{sx(a):.1f}" y1="{y}" x2="{sx(c):.1f}" y2="{y}" stroke="{GRAY}" stroke-width="3"/>')
            b.append(f'<circle cx="{sx(a):.1f}" cy="{y}" r="11" fill="{BLUE}" stroke="{BG}" stroke-width="2"/>')
        b.append(f'<rect x="{sx(c) - 11:.1f}" y="{y - 11}" width="22" height="22" rx="4" fill="{RUB}" stroke="{BG}" stroke-width="2"/>')
        pts = [(c, RUB)] + ([(a, BLUE)] if a is not None else [])
        pts.sort(key=lambda p: p[0])
        left, right = pts[0], pts[-1]
        lw = len(fmt(left[0])) * 13.4
        if len(pts) == 1:
            b.append(t(sx(c) + 20, y + 8, fmt(c), 22, RUB, "start", 500, mono=True, halo=True))
        elif sx(left[0]) - 20 - lw >= x0 + 6:          # room on the left of the left mark
            b.append(t(sx(left[0]) - 20, y + 8, fmt(left[0]), 22, left[1], "end", 500, mono=True, halo=True))
            b.append(t(sx(right[0]) + 20, y + 8, fmt(right[0]), 22, right[1], "start", 500, mono=True, halo=True))
        elif sx(right[0]) - sx(left[0]) > lw + 70:     # marks far apart: left label sits just right of its mark
            b.append(t(sx(left[0]) + 20, y + 8, fmt(left[0]), 22, left[1], "start", 500, mono=True, halo=True))
            b.append(t(sx(right[0]) + 20, y + 8, fmt(right[0]), 22, right[1], "start", 500, mono=True, halo=True))
        else:                                          # marks close to the axis: both labels on the right
            xr = sx(right[0]) + 20
            b.append(t(xr, y + 8, fmt(left[0]), 22, left[1], "start", 500, mono=True, halo=True))
            b.append(t(xr + lw + 18, y + 8, fmt(right[0]), 22, right[1], "start", 500, mono=True, halo=True))
        y += step
    if sub:
        b.append(t(x0, H - 4, sub, 20, MUTE))
    svg(name, W, H, b)


f0 = lambda v: f"{v:.0f}" if abs(v - round(v)) < 1e-9 else f"{v:.2f}"
fi = lambda v: f"{v:.0f}"
f1 = lambda v: f"{v:.1f}"
f2 = lambda v: f"{v:.2f}"
f3 = lambda v: f"{v:.3f}"

# A. Cross-dataset detection: in-domain vs unseen dataset.
#    Pfitzmann 2022 Table 5 (Mask R-CNN R50); Cheng 2023 App. C Tables 5-6 (TransDLANet). mAP@.5:.95, common labels.
dumbbell("chart-cross-dataset.svg", 1000, 540, [
    ("PubLayNet → DocLayNet", 93, 30, "Mask R-CNN"),
    ("DocLayNet → PubLayNet", 78, 59, "Mask R-CNN"),
    ("PubLayNet → M6Doc", 94.49, 12.43, "TransDLANet"),
    ("M6Doc → PubLayNet", 64.81, 62.94, "TransDLANet"),
    ("DocLayNet → M6Doc", 71.37, 16.20, "TransDLANet"),
    ("M6Doc → DocLayNet", 69.96, 13.45, "TransDLANet"),
], ("tested on its own dataset", "tested on the other dataset"), 0, 100, [0, 20, 40, 60, 80, 100], f0, 300, step=68, tick_fmt=fi)

# B. cBAD 2017 baseline F, simple vs complex track.
#    Grüning 2019 Table 4.3; Diem 2017 Tables I-II; Monnier 2020 Tables I-II; this repository's run.
dumbbell("chart-cbad-tracks.svg", 1000, 480, [
    ("ARU-Net", 0.9781, 0.9223),
    ("DMRZ", 0.971, 0.859, "2017 winner"),
    ("docExtractor", 0.963, 0.914, "fine-tuned on cBAD"),
    ("Kraken default model", 0.9545, 0.8677, "our DGX run"),
    ("docExtractor", 0.900, 0.812, "synthetic print only"),
], ("simple track", "complex track"), 0.75, 1.0, [0.75, 0.80, 0.85, 0.90, 0.95, 1.00], f3, 300, step=70)

# C. IndicDLP cross-language detection (YOLOv10x), Nath 2025 Table 5. mAP as printed (IoU range not stated in the table).
dumbbell("chart-languages.svg", 1000, 540, [
    ("Hindi pages", 0.45, 0.18, "trained on English"),
    ("Tamil pages", 0.49, 0.18, "trained on English"),
    ("English pages", 0.39, 0.18, "trained on Hindi"),
    ("Gujarati pages", 0.42, 0.19, "trained on Hindi"),
    ("Marathi pages", 0.55, 0.27, "trained on Hindi, same script"),
    ("Assamese pages", 0.55, 0.26, "trained on Bengali, same script"),
], ("trained on that language", "trained on another language"), 0, 0.6, [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], f2, 360, step=68)

# E. Reading order by column count on OmniDocBench, Liu 2025 (XY-Cut++) Table 5. BLEU-4.
dumbbell("chart-reading-order.svg", 900, 330, [
    ("LayoutReader-type model", 0.988, 0.595),
    ("XY-cut", 0.895, 0.702),
    ("XY-Cut++", 0.993, 0.967),
], ("single-column pages", "three-column pages"), 0.5, 1.0, [0.5, 0.6, 0.7, 0.8, 0.9, 1.0], f3, 310, step=66)

# F. RoDLA: DINO (InternImage) trained on clean PubLayNet, mAP under each perturbation. Chen 2024 Table 11.
dumbbell("chart-degradation.svg", 1000, 640, [
    ("Illumination", 92.0, 91.6),
    ("Ink bleeding", 94.4, 91.5),
    ("Defocus blur", 95.1, 83.8),
    ("Keystoning", 89.2, 74.9),
    ("Warping", 89.5, 74.3),
    ("Background", 59.8, 59.2),
    ("Vibration blur", 93.5, 25.8),
    ("Speckle", 80.4, 22.0),
    ("Paper texture", 1.3, 1.6),
], ("severity level 1", "severity level 3"), 0, 100, [0, 20, 40, 60, 80, 100], f1, 230, step=56,
    ref=(95.4, "clean 95.4"), tick_fmt=fi)


# D. Layout boxes vs end-to-end parsing by language, MinerU-2.5-VLM on MDPBench. Li 2026 Tables 2 and 4.
def boxes_vs_reading():
    rows = [("English", 84.8, 78.4), ("Arabic", 89.2, 1.3), ("Hindi", 87.2, 9.0), ("Russian", 88.8, 8.6)]
    W, H = 900, 520
    x0, x1 = 170, 820
    b = []
    for v in [0, 25, 50, 75, 100]:
        x = x0 + v / 100 * (x1 - x0)
        b.append(f'<line x1="{x}" y1="70" x2="{x}" y2="464" stroke="{GRID}" stroke-width="1.5"/>')
        b.append(t(x, 496, f"{v}", 22, MUTE, "middle", mono=True))
    b.append(f'<rect x="{x0}" y="18" width="22" height="22" rx="4" fill="{BLUE}"/>')
    b.append(t(x0 + 32, 37, "layout boxes (PageIoU)", 22, INK))
    b.append(f'<rect x="{x0 + 330}" y="18" width="22" height="22" rx="4" fill="{RUB}"/>')
    b.append(t(x0 + 362, 37, "end-to-end score", 22, INK))
    y = 84
    for name, box, e2e in rows:
        b.append(t(x0 - 16, y + 46, name, 24, INK, "end", 600))
        for k, (v, c) in enumerate([(box, BLUE), (e2e, RUB)]):
            yy = y + k * 40
            wbar = max(v / 100 * (x1 - x0), 3)
            b.append(f'<rect x="{x0}" y="{yy}" width="{wbar:.1f}" height="34" rx="4" fill="{c}"/>')
            b.append(t(x0 + wbar + 10, yy + 26, f"{v:.1f}", 22, INK, weight=500, mono=True))
        y += 96
    b.append(f'<line x1="{x0}" y1="70" x2="{x0}" y2="464" stroke="{SOFT}" stroke-width="2"/>')
    svg("chart-boxes-vs-reading.svg", W, H, b)


boxes_vs_reading()


# G. Our DGX run E-B7-03: detectors trained on modern documents, scored on historical pages,
#    then DocLayout-YOLO fine-tuned on 10, 50 and all training pages (three draws at 10 and 50).
#    COCO mAP, "mapped" view. Numbers: runs/2026112*-experimenter-*-{horae-lsv2,textbite}-*/metrics.json.
def historical_fewshot():
    panels = [
        ("HORAE-LSv2 · 109 test pages",
         [6.50, 6.82, 7.60, 11.96], {10: [24.08, 38.71, 30.48], 50: [46.68, 49.88, 45.79]}, 60.38, "378", 6.50),
        ("TextBite · 964 test pages",
         [8.07, 10.19, 10.58], {10: [23.78, 29.22, 25.24], 50: [40.57, 38.21, 43.82]}, 61.94, "6,485", 10.19),
    ]
    W, H = 1000, 540
    top, bottom = 118, H - 74
    sy = lambda v: bottom - v / 70 * (bottom - top)
    b = []
    b.append(f'<rect x="60" y="14" width="22" height="22" rx="4" fill="{RUB}"/>')
    b.append(t(92, 33, "released weights, no target pages", 22, INK))
    b.append(f'<circle cx="531" cy="25" r="11" fill="{BLUE}"/>')
    b.append(t(552, 33, "fine-tuned on target pages", 22, INK))
    for p, (title, zero, draws, full, nfull, yolo0) in enumerate(panels):
        px0 = 70 + p * 490
        px1 = px0 + 400
        xs = [px0 + 40 + k * (px1 - px0 - 80) / 3 for k in range(4)]
        b.append(t(px0 - 10, 78, title, 22, INK, weight=600))
        for v in [0, 20, 40, 60]:
            b.append(f'<line x1="{px0}" y1="{sy(v):.1f}" x2="{px1}" y2="{sy(v):.1f}" stroke="{GRID}" stroke-width="1.5"/>')
            if p == 0:
                b.append(t(px0 - 12, sy(v) + 8, f"{v}", 22, MUTE, "end", mono=True))
        for x, lab in zip(xs, ["0", "10", "50", nfull]):
            b.append(t(x, bottom + 32, lab, 22, MUTE, "middle", mono=True))
        b.append(t((px0 + px1) / 2, bottom + 62, "labelled target pages used for training", 20, MUTE, "middle"))
        means = {n: sum(v) / len(v) for n, v in draws.items()}
        line = [(xs[0], yolo0), (xs[1], means[10]), (xs[2], means[50]), (xs[3], full)]
        b.append('<polyline fill="none" stroke="%s" stroke-width="3" points="%s"/>' % (
            GRAY, " ".join(f"{x:.1f},{sy(v):.1f}" for x, v in line)))
        for k, n in enumerate([10, 50]):
            for v in draws[n]:
                b.append(f'<circle cx="{xs[k + 1]:.1f}" cy="{sy(v):.1f}" r="7" fill="{BG}" stroke="{BLUE}" stroke-width="2.5"/>')
            b.append(f'<circle cx="{xs[k + 1]:.1f}" cy="{sy(means[n]):.1f}" r="11" fill="{BLUE}" stroke="{BG}" stroke-width="2"/>')
            b.append(t(xs[k + 1] + 20, sy(means[n]) + 22, f"{means[n]:.2f}", 22, BLUE, "start", 500, mono=True, halo=True))
        b.append(f'<circle cx="{xs[3]:.1f}" cy="{sy(full):.1f}" r="11" fill="{BLUE}" stroke="{BG}" stroke-width="2"/>')
        b.append(t(xs[3] - 20, sy(full) + 4, f"{full:.2f}", 22, BLUE, "end", 500, mono=True, halo=True))
        for v in zero:
            b.append(f'<rect x="{xs[0] - 10:.1f}" y="{sy(v) - 10:.1f}" width="20" height="20" rx="4" fill="{RUB}" fill-opacity="0.8" stroke="{BG}" stroke-width="1.5"/>')
        b.append(t(xs[0] + 24, sy(2.2), f"{min(zero):.1f} to {max(zero):.1f}", 22, RUB, "start", 500, mono=True, halo=True))
    svg("chart-historical-fewshot.svg", W, H, b)


historical_fewshot()


# H. Our DGX run E-B6-01: layout stage of PaddleOCR-VL (PP-DocLayoutV2) on OmniDocBench v1.5, by page source.
#    COCO mAP x 100, our class map. Numbers: runs/20261128-experimenter-paddleocrvl-omnidocbench/metrics.json.
def parser_by_source():
    rows = [("Research reports", 81, 70.0), ("Academic papers", 129, 62.5), ("Magazines", 139, 55.9),
            ("Exam papers", 184, 50.1), ("Books", 176, 50.0), ("Slides", 241, 49.9),
            ("Colourful textbooks", 138, 44.6), ("Newspapers", 151, 41.7), ("Notes", 116, 37.5)]
    W, H = 940, 540
    x0, x1 = 300, 860
    top, bottom = 58, H - 56
    sx = lambda v: x0 + v / 80 * (x1 - x0)
    b = []
    for v in [0, 20, 40, 60, 80]:
        b.append(f'<line x1="{sx(v):.1f}" y1="{top}" x2="{sx(v):.1f}" y2="{bottom}" stroke="{GRID}" stroke-width="1.5"/>')
        b.append(t(sx(v), bottom + 32, f"{v}", 22, MUTE, "middle", mono=True))
    xr = sx(49.9)
    b.append(f'<line x1="{xr:.1f}" y1="{top - 10}" x2="{xr:.1f}" y2="{bottom}" stroke="{SOFT}" stroke-width="2"/>')
    b.append(t(xr + 10, top - 16, "all 1,355 pages: 49.9", 22, INK))
    step = (bottom - top) / len(rows)
    for k, (name, pages, v) in enumerate(rows):
        y = top + k * step + 7
        c = RUB if k >= len(rows) - 2 else BLUE
        b.append(t(x0 - 16, y + 24, name, 22, INK, "end", 600))
        b.append(f'<rect x="{x0}" y="{y:.1f}" width="{sx(v) - x0:.1f}" height="{step - 14:.1f}" rx="4" fill="{c}"/>')
        b.append(t(sx(v) - 12, y + 24, f"{v:.1f}", 22, BG, "end", 500, mono=True))
        b.append(t(18, y + 24, f"{pages}", 20, MUTE, mono=True))
    b.append(t(18, 34, "pages", 20, MUTE))
    b.append(f'<line x1="{x0}" y1="{top}" x2="{x0}" y2="{bottom}" stroke="{SOFT}" stroke-width="2"/>')
    svg("chart-parser-by-source.svg", W, H, b)


parser_by_source()


# I. Our DGX run E-B7-04: Kraken 7.2 on DIVA-HisDB, default model, then fine-tuned on 3 (three draws),
#    10 and all 20 training pages of each manuscript. cBAD baseline F on the 10 test pages, every
#    predicted line counted. Numbers: runs/20261129-experimenter-e-b7-04-kraken*/metrics.json (lines.test.all.F).
def diva_fewshot():
    panels = [("CB55", 0.5638, [0.9714, 0.9096, 0.9665], 0.9882, 0.9844),
              ("CSG18", 0.5083, [0.9116, 0.9027, 0.8077], 0.9543, 0.9510),
              ("CSG863", 0.7208, [0.7123, 0.6887, 0.6928], 0.9410, 0.9600)]
    W, H = 1000, 540
    top, bottom = 120, H - 74
    sy = lambda v: bottom - (v - 0.4) / 0.6 * (bottom - top)
    d3 = lambda v: f"{v:.3f}"[1:]
    b = []
    b.append(f'<rect x="60" y="14" width="22" height="22" rx="4" fill="{RUB}"/>')
    b.append(t(92, 33, "default model, no training", 22, INK))
    b.append(f'<circle cx="451" cy="25" r="11" fill="{BLUE}"/>')
    b.append(t(472, 33, "fine-tuned on pages of the manuscript", 22, INK))
    for p, (name, zero, draws, ten, full) in enumerate(panels):
        px0 = 70 + p * 316
        px1 = px0 + 270
        xs = [px0 + 30 + k * (px1 - px0 - 60) / 3 for k in range(4)]
        b.append(t(px0 - 10, 80, name, 22, INK, weight=600))
        for v in [0.4, 0.6, 0.8, 1.0]:
            b.append(f'<line x1="{px0}" y1="{sy(v):.1f}" x2="{px1}" y2="{sy(v):.1f}" stroke="{GRID}" stroke-width="1.5"/>')
            if p == 0:
                b.append(t(px0 - 12, sy(v) + 8, f"{v:.1f}", 22, MUTE, "end", mono=True))
        for x, lab in zip(xs, ["0", "3", "10", "20"]):
            b.append(t(x, bottom + 32, lab, 22, MUTE, "middle", mono=True))
        if p == 1:
            b.append(t((px0 + px1) / 2, bottom + 62, "labelled pages of the manuscript used for training", 20, MUTE, "middle"))
        mean = sum(draws) / 3
        line = [(xs[0], zero), (xs[1], mean), (xs[2], ten), (xs[3], full)]
        b.append('<polyline fill="none" stroke="%s" stroke-width="3" points="%s"/>' % (
            GRAY, " ".join(f"{x:.1f},{sy(v):.1f}" for x, v in line)))
        for v in draws:
            b.append(f'<circle cx="{xs[1]:.1f}" cy="{sy(v):.1f}" r="7" fill="{BG}" stroke="{BLUE}" stroke-width="2.5"/>')
        for x, v in line[1:]:
            b.append(f'<circle cx="{x:.1f}" cy="{sy(v):.1f}" r="11" fill="{BLUE}" stroke="{BG}" stroke-width="2"/>')
        b.append(t(xs[1] + 16, sy(mean) + 34, d3(mean), 22, BLUE, "start", 500, mono=True, halo=True))
        b.append(t(xs[2], sy(ten) - 20, d3(ten), 22, BLUE, "middle", 500, mono=True, halo=True))
        b.append(t(xs[3], sy(full) + 40, d3(full), 22, BLUE, "middle", 500, mono=True, halo=True))
        b.append(f'<rect x="{xs[0] - 10:.1f}" y="{sy(zero) - 10:.1f}" width="20" height="20" rx="4" fill="{RUB}" stroke="{BG}" stroke-width="1.5"/>')
        if mean < zero + 0.05:      # flat start: the label goes above the square, clear of the next point
            b.append(t(xs[0] - 12, sy(zero) - 20, d3(zero), 22, RUB, "start", 500, mono=True, halo=True))
        else:
            b.append(t(xs[0] + 18, sy(zero) + 30, d3(zero), 22, RUB, "start", 500, mono=True, halo=True))
    svg("chart-diva-fewshot.svg", W, H, b)


diva_fewshot()


# J. Our DGX run E-B4-03: reading order on TextBite test pages, ground-truth boxes given.
#    Kendall tau (macro over pages) of three ordering rules, printed against handwritten pages.
#    Numbers: runs/20261129-experimenter-reading-order-historical/metrics_textbite.json (by_group).
def order_printed_handwritten():
    rows = [("Top to bottom", "then left to right", 0.405, 0.219),
            ("XY-cut", "recursive gaps", 0.822, 0.717),
            ("Column-aware", "columns, then bands", 0.887, 0.754)]
    W, H = 940, 500
    x0, x1 = 270, 860
    top, bottom = 70, H - 56
    sx = lambda v: x0 + v * (x1 - x0)
    b = []
    for v in [0, 0.25, 0.5, 0.75, 1.0]:
        b.append(f'<line x1="{sx(v):.1f}" y1="{top}" x2="{sx(v):.1f}" y2="{bottom}" stroke="{GRID}" stroke-width="1.5"/>')
        b.append(t(sx(v), bottom + 32, f"{v:g}", 22, MUTE, "middle", mono=True))
    b.append(f'<rect x="{x0}" y="18" width="22" height="22" rx="4" fill="{BLUE}"/>')
    b.append(t(x0 + 32, 37, "printed, 677 pages", 22, INK))
    b.append(f'<rect x="{x0 + 290}" y="18" width="22" height="22" rx="4" fill="{RUB}"/>')
    b.append(t(x0 + 322, 37, "handwritten, 163 pages", 22, INK))
    step = (bottom - top) / len(rows)
    for k, (name, sub, pr, hw) in enumerate(rows):
        y = top + k * step + 18
        b.append(t(x0 - 16, y + 34, name, 24, INK, "end", 600))
        b.append(t(x0 - 16, y + 62, sub, 20, MUTE, "end"))
        for j, (v, c) in enumerate([(pr, BLUE), (hw, RUB)]):
            yy = y + j * 44
            b.append(f'<rect x="{x0}" y="{yy:.1f}" width="{sx(v) - x0:.1f}" height="38" rx="4" fill="{c}"/>')
            b.append(t(sx(v) + 10, yy + 28, f"{v:.3f}", 22, INK, weight=500, mono=True))
    b.append(f'<line x1="{x0}" y1="{top}" x2="{x0}" y2="{bottom}" stroke="{SOFT}" stroke-width="2"/>')
    svg("chart-order-printed-handwritten.svg", W, H, b)


order_printed_handwritten()
