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
