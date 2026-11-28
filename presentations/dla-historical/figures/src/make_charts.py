"""Charts for the deck, drawn from numbers recorded in ../../sources.md.
Each chart is written as an SVG sized to its slot on the slide (1 svg px = 1 slide px)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, MUTE, GRID = "#16202A", "#3C4752", "#5F6A75", "#D9DCD5"
BLUE, RUB, GRAY = "#1F5C99", "#B04418", "#8C98A6"
BG = "#FBFBF8"


def svg(name, w, h, body):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
         f'<rect width="{w}" height="{h}" fill="{BG}"/>' + "".join(body) + "</svg>")
    open(os.path.join(HERE, name), "w").write(s)


def t(x, y, s, size=22, fill=SOFT, anchor="start", weight=400, mono=False):
    cls = ' class="m"' if mono else ""
    return (f'<text{cls} x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{fill}">{s}</text>')


# 1. Pixel F1 vs object AP@.5 (Boillet et al., IJDAR 2022, Tables 4 and 5; mean of 10 test sets)
def pixel_vs_object():
    rows = [("Doc-UFCN", 0.80, 0.82), ("dhSegment", 0.76, 0.72), ("ARU-Net", 0.90, 0.34)]
    W, H = 900, 520
    x0, x1 = 200, 840
    b = []
    for v in [0, 0.25, 0.5, 0.75, 1.0]:
        x = x0 + v * (x1 - x0)
        b.append(f'<line x1="{x}" y1="70" x2="{x}" y2="450" stroke="{GRID}" stroke-width="1.5"/>')
        b.append(t(x, 482, f"{v:.2f}", 20, MUTE, "middle", mono=True))
    # legend
    b.append(f'<rect x="{x0}" y="18" width="22" height="22" rx="4" fill="{BLUE}"/>')
    b.append(t(x0 + 32, 37, "pixel F1", 22, INK))
    b.append(f'<rect x="{x0+180}" y="18" width="22" height="22" rx="4" fill="{RUB}"/>')
    b.append(t(x0 + 212, 37, "line AP @ IoU 0.5", 22, INK))
    y = 90
    for name, pf, ap in rows:
        b.append(t(x0 - 16, y + 42, name, 24, INK, "end", 600))
        for k, (v, c) in enumerate([(pf, BLUE), (ap, RUB)]):
            yy = y + k * 40
            wbar = v * (x1 - x0)
            b.append(f'<rect x="{x0}" y="{yy}" width="{wbar:.1f}" height="34" rx="4" fill="{c}"/>')
            b.append(t(x0 + wbar + 10, yy + 26, f"{v:.2f}", 22, INK, mono=True))
        y += 125
    b.append(f'<line x1="{x0}" y1="70" x2="{x0}" y2="450" stroke="{SOFT}" stroke-width="2"/>')
    svg("chart-pixel-vs-object.svg", W, H, b)


# 2. cBAD 2017 baseline F, simple vs complex track (dumbbell)
def cbad2017():
    # (label, simple F, complex F, source tag)
    rows = [
        ("ARU-Net + stage II", 0.978, 0.922),
        ("dhSegment", 0.92, 0.86),
        ("DMRZ (2017 winner)", 0.971, 0.859),
        ("P2PaLA", None, 0.851),
        ("BYU (2017 entry)", 0.892, 0.796),
        ("IRISA (2017 entry)", 0.880, 0.730),
        ("UPVLC (2017 entry)", 0.894, 0.702),
    ]
    W, H = 1000, 560
    x0, x1, lo, hi = 290, 960, 0.65, 1.00
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    b = []
    for v in [0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00]:
        x = sx(v)
        b.append(f'<line x1="{x:.1f}" y1="64" x2="{x:.1f}" y2="500" stroke="{GRID}" stroke-width="1.5"/>')
        b.append(t(x, 532, f"{v:.2f}", 20, MUTE, "middle", mono=True))
    b.append(f'<circle cx="{x0+11}" cy="28" r="11" fill="{BLUE}"/>')
    b.append(t(x0 + 30, 36, "simple track", 22, INK))
    b.append(f'<rect x="{x0+200}" y="17" width="22" height="22" rx="4" fill="{RUB}"/>')
    b.append(t(x0 + 232, 36, "complex track", 22, INK))
    y = 92
    for name, s, c in rows:
        b.append(t(x0 - 16, y + 8, name, 22, INK, "end", 600 if name.startswith("ARU") else 400))
        if s is not None:
            b.append(f'<line x1="{sx(c):.1f}" y1="{y}" x2="{sx(s):.1f}" y2="{y}" stroke="{GRAY}" stroke-width="3"/>')
            b.append(f'<circle cx="{sx(s):.1f}" cy="{y}" r="11" fill="{BLUE}" stroke="{BG}" stroke-width="2"/>')
        b.append(f'<rect x="{sx(c)-11:.1f}" y="{y-11}" width="22" height="22" rx="4" fill="{RUB}" stroke="{BG}" stroke-width="2"/>')
        lab = f"{c:.3f}" if s is None else f"{c:.3f} · {s:.3f}"
        if s is None:
            lab += "  (complex only)"
        b.append(t(sx(c) - 20, y + 8, f"{c:.3f}", 20, RUB, "end", mono=True))
        if s is not None:
            b.append(t(sx(s) + 18, y + 8, f"{s:.3f}", 20, BLUE, "start", mono=True) if s < 0.95
                     else t(sx(s) - 18, y - 16, f"{s:.3f}", 20, BLUE, "middle", mono=True))
        y += 64
    svg("chart-cbad2017.svg", W, H, b)


# 3. FEST 2025 final ranking, mean Line IU over 3 manuscripts (Zottin et al., arXiv 2509.12965, Table 2)
def fest():
    rows = [("PERO", 0.961, "nn"), ("SRCB", 0.924, "nn"), ("CV-Group", 0.897, "nn"), ("GPI", 0.856, "cl"),
            ("CV-Lab", 0.792, "nn"), ("TAU-CH", 0.790, "cl"), ("VAI-OCR", 0.747, "nn"), ("DIA-Group", 0.572, "nn"),
            ("BBA", 0.219, "nn"), ("Codecrackers", 0.203, "nn"), ("LDLD", 0.000, "nn")]
    W, H = 900, 640
    x0, x1 = 190, 800
    b = []
    for v in [0, 0.25, 0.5, 0.75, 1.0]:
        x = x0 + v * (x1 - x0)
        b.append(f'<line x1="{x}" y1="60" x2="{x}" y2="598" stroke="{GRID}" stroke-width="1.5"/>')
        b.append(t(x, 628, f"{v:.2f}", 20, MUTE, "middle", mono=True))
    b.append(f'<rect x="{x0}" y="14" width="22" height="22" rx="4" fill="{BLUE}"/>')
    b.append(t(x0 + 32, 33, "neural network", 22, INK))
    b.append(f'<rect x="{x0+230}" y="14" width="22" height="22" rx="4" fill="{RUB}"/>')
    b.append(t(x0 + 262, 33, "no neural network", 22, INK))
    y = 66
    for name, v, kind in rows:
        c = BLUE if kind == "nn" else RUB
        wbar = max(v * (x1 - x0), 0)
        b.append(t(x0 - 14, y + 27, name, 22, INK, "end", 600 if kind == "cl" else 400))
        if wbar > 0:
            b.append(f'<rect x="{x0}" y="{y+6}" width="{wbar:.1f}" height="30" rx="4" fill="{c}"/>')
        b.append(t(x0 + wbar + 10, y + 29, f"{v:.3f}", 20, INK, mono=True))
        y += 48
    b.append(f'<line x1="{x0}" y1="60" x2="{x0}" y2="598" stroke="{SOFT}" stroke-width="2"/>')
    svg("chart-fest.svg", W, H, b)


pixel_vs_object()
cbad2017()
fest()
