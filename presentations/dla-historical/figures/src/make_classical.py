"""Generates classical.svg: four schematic panels of classical text-line methods.
Schematic only (synthetic handwriting blobs); each panel is drawn from the method
description in the paper cited in ../../sources.md."""
import math, random

random.seed(7)
W, H = 1600, 760
INK, BLUE, RUB, SOFT, MUTE = "#16202A", "#1F5C99", "#B04418", "#3C4752", "#5F6A75"
out = []
add = out.append


def words(x0, x1, ybase, slope=0.0, wave=0.0, seed=0, asc=None, desc=None, gap=10):
    """Draw a handwritten-looking line as word blobs; returns list of word boxes."""
    rnd = random.Random(seed)
    x = x0
    boxes = []
    while x < x1 - 30:
        w = rnd.randint(30, 70)
        w = min(w, x1 - x)
        y = ybase + slope * (x - x0) + wave * math.sin((x - x0) / 60.0)
        add(f'<rect x="{x:.0f}" y="{y-12:.0f}" width="{w}" height="12" rx="6" fill="#5A4B36"/>')
        # ascenders / descenders
        if rnd.random() < 0.45:
            ax = x + rnd.randint(4, max(5, w - 6))
            add(f'<rect x="{ax}" y="{y-26:.0f}" width="4" height="16" rx="2" fill="#5A4B36"/>')
        if rnd.random() < 0.35:
            dx = x + rnd.randint(4, max(5, w - 6))
            add(f'<rect x="{dx}" y="{y-2:.0f}" width="4" height="15" rx="2" fill="#5A4B36"/>')
        boxes.append((x, y, w))
        x += w + rnd.randint(gap, gap + 12)
    return boxes


def panel(px, py, pw, ph, title, sub):
    add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="#FBFBF8" stroke="#C6CBC3" stroke-width="2"/>')
    add(f'<text x="{px+20}" y="{py+36}" font-size="27" font-weight="600" fill="{INK}">{title}</text>')
    add(f'<text class="m" x="{px+20}" y="{py+62}" font-size="19" fill="{MUTE}">{sub}</text>')


add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add('<defs><marker id="a" orient="auto" markerWidth="8" markerHeight="8" refX="7" refY="4" markerUnits="userSpaceOnUse">'
    f'<path d="M0 0 L8 4 L0 8 Z" fill="{SOFT}"/></marker></defs>')
add(f'<rect width="{W}" height="{H}" fill="#F2F3EF"/>')

PW, PH = 780, 360
# ---------- (a) piece-wise projection profiles ----------
px, py = 10, 10
panel(px, py, PW, PH, "a · piece-wise projection profiles", "vertical chunks · profile per chunk · join valleys")
page_x0, page_x1, top = px + 30, px + 560, py + 90
add(f'<rect x="{page_x0-10}" y="{top-10}" width="{page_x1-page_x0+20}" height="220" fill="#EFE6D2"/>')
bases = [top + 35, top + 85, top + 135, top + 185]
for i, b in enumerate(bases):
    words(page_x0, page_x1, b, slope=0.035 * (1 if i % 2 else 0.6), seed=i)
nchunk = 5
cw = (page_x1 - page_x0) / nchunk
for c in range(1, nchunk):
    xx = page_x0 + c * cw
    add(f'<line x1="{xx:.0f}" y1="{top-10}" x2="{xx:.0f}" y2="{top+210}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 5"/>')
# separating polylines through valleys (between lines), drift with slope
for k in range(3):
    pts = []
    for c in range(nchunk + 1):
        xx = page_x0 + c * cw
        y = (bases[k] + bases[k + 1]) / 2 + 0.035 * (xx - page_x0) * 0.8 + 6
        pts.append((xx, y))
    add('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + f'" fill="none" stroke="{RUB}" stroke-width="3"/>')
    for x, y in pts:
        add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{RUB}"/>')
# a profile beside first chunk
prof_x = page_x1 + 40
add(f'<line x1="{prof_x}" y1="{top-10}" x2="{prof_x}" y2="{top+210}" stroke="{SOFT}" stroke-width="2"/>')
d = []
for yy in range(int(top - 10), int(top + 211), 4):
    v = sum(math.exp(-((yy - (b - 6)) ** 2) / 120.0) for b in bases)
    d.append((prof_x + 150 * v, yy))
add('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in d) + f'" fill="none" stroke="{BLUE}" stroke-width="3"/>')
add(f'<text class="m" x="{prof_x+10}" y="{top+238}" font-size="19" fill="{MUTE}">ink per row</text>')
add(f'<text class="m" x="{page_x0}" y="{top+238}" font-size="19" fill="{RUB}">valleys = cuts between lines</text>')

# ---------- (b) Hough ----------
px, py = 810, 10
panel(px, py, PW, PH, "b · Hough transform on components", "component points vote in (ρ, θ) · peaks = line hypotheses")
top = py + 90
add(f'<rect x="{px+20}" y="{top-10}" width="380" height="220" fill="#EFE6D2"/>')
pts_lines = [(top + 45, -0.08), (top + 110, -0.05), (top + 175, -0.11)]
for i, (b, s) in enumerate(pts_lines):
    bx = words(px + 30, px + 390, b, slope=s, seed=10 + i, gap=16)
    for (x, y, w) in bx:
        nb = max(1, round(w / 22))
        for j in range(nb):
            cx = x + (j + 0.5) * w / nb
            add(f'<circle cx="{cx:.0f}" cy="{y-6:.0f}" r="4.5" fill="{RUB}"/>')
add(f'<path d="M{px+410} {top+115} H{px+446}" stroke="{SOFT}" stroke-width="2.5" marker-end="url(#a)"/>')
# accumulator
ax0, ay0, aw, ah = px + 455, top - 10, 300, 220
add(f'<rect x="{ax0}" y="{ay0}" width="{aw}" height="{ah}" fill="#16202A"/>')
rnd = random.Random(3)
for i in range(15):
    for j in range(12):
        v = rnd.random() * 0.18
        for (cx, cy) in [(4, 3), (5, 6), (4, 9)]:
            v += 0.85 * math.exp(-((i - cx) ** 2 + (j - cy) ** 2) / 1.2)
        v = min(v, 1)
        if v > 0.12:
            add(f'<rect x="{ax0 + i*20}" y="{ay0 + j*18.33:.0f}" width="20" height="19" fill="#F0A27F" opacity="{v:.2f}"/>')
add(f'<text class="m" x="{ax0+aw/2}" y="{ay0+ah+24}" font-size="19" text-anchor="middle" fill="{MUTE}">θ →   accumulator   ↓ ρ</text>')
add(f'<text class="m" x="{px+30}" y="{top+238}" font-size="19" fill="{RUB}">block centres, not one centroid</text>')

# ---------- (c) seam carving ----------
px, py = 10, 390
panel(px, py, PW, PH, "c · seam carving", "medial seams through lines · min-energy seams between them")
top = py + 90
add(f'<rect x="{px+20}" y="{top-10}" width="740" height="220" fill="#EFE6D2"/>')
bases = [top + 40, top + 100, top + 160, top + 220]
for i, b in enumerate(bases[:3]):
    words(px + 30, px + 750, b, wave=6, seed=20 + i)
for i, b in enumerate(bases[:3]):
    pts = [(x, b - 6 + 6 * math.sin((x - px - 30) / 60.0)) for x in range(px + 30, px + 751, 120)]
    add('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + f'" fill="none" stroke="{BLUE}" stroke-width="3"/>')
rnd = random.Random(5)
for i in range(2):
    mid = (bases[i] + bases[i + 1]) / 2 + 2
    pts = []
    y = mid
    for x in range(px + 30, px + 751, 8):
        y = mid + 6 * math.sin((x - px - 30) / 60.0) + rnd.uniform(-3, 3)
        pts.append((x, y))
    add('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + f'" fill="none" stroke="{RUB}" stroke-width="3"/>')
add(f'<text class="m" x="{px+30}" y="{top+238}" font-size="19" fill="{BLUE}">blue: medial seam (profile maxima matched across slices)</text>')
add(f'<text class="m" x="{px+30}" y="{top+260}" font-size="19" fill="{RUB}">orange: separating seam (dynamic programming)</text>')

# ---------- (d) A* path planning ----------
px, py = 810, 390
panel(px, py, PW, PH, "d · A* path planning", "path from left to right edge · may cross ink at a cost")
top = py + 90
add(f'<rect x="{px+20}" y="{top-10}" width="740" height="220" fill="#EFE6D2"/>')
b1, b2 = top + 60, top + 160
words(px + 30, px + 750, b1, seed=31)
words(px + 30, px + 750, b2, seed=32)
# touching descender/ascender crossing the gap
add(f'<rect x="{px+420}" y="{b1-4}" width="5" height="90" rx="2" fill="#5A4B36"/>')
pts = []
mid = (b1 + b2) / 2 + 4
for x in range(px + 30, px + 751, 6):
    y = mid
    pts.append((x, y))
add('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + f'" fill="none" stroke="{RUB}" stroke-width="3.5"/>')
add(f'<circle cx="{px+30}" cy="{mid}" r="8" fill="{BLUE}"/><circle cx="{px+750}" cy="{mid}" r="8" fill="{BLUE}"/>')
add(f'<text class="m" x="{px+40}" y="{mid-14}" font-size="19" fill="{BLUE}">start</text>')
add(f'<text class="m" x="{px+745}" y="{mid-14}" font-size="19" text-anchor="end" fill="{BLUE}">goal</text>')
add(f'<text class="m" x="{px+434}" y="{mid-14}" font-size="19" fill="{RUB}">crosses the stroke</text>')
add(f'<text class="m" x="{px+30}" y="{top+238}" font-size="19" fill="{MUTE}">cost = distance-to-ink terms + on-ink penalty</text>')
add(f'<text class="m" x="{px+30}" y="{top+260}" font-size="19" fill="{MUTE}">+ vertical drift + step length</text>')

add('</svg>')
open(__file__.replace("make_classical.py", "classical.svg"), "w").write("\n".join(out))
