#!/usr/bin/env python3
"""PAGE XML and kraken-JSON helpers for E-B3-07 (standard library only, plus PIL for `overlay`).

Every method of this pack writes its predictions through `write_page`, so the scorer sees one
format: PAGE 2019-07-15, one full-page TextRegion, one TextLine per line with `Coords`
(polygon) and `Baseline`, points as "x,y x,y ...", integer pixel coordinates of the full-size
image.

Subcommands
  fix-image    copy GT PAGE files with an absolute imageFilename (ketos resolves it relative to
               the XML file), optionally several copies of each page (`--repeat`)
  kraken2page  kraken native JSON (`lines[].baseline`, `lines[].boundary`) -> PAGE XML
  overlay      draw GT (blue) and predicted (red) lines on a downscaled copy of a page
"""
import argparse
import datetime
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PAGE_NS = "http://schema.primaresearch.org/PAGE/gts/pagecontent/2019-07-15"
IMG_EXT = (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".JPG", ".PNG", ".JPEG", ".TIF")


def local(tag):
    return tag.rsplit("}", 1)[-1]


def parse_points(s):
    pts = []
    for tok in (s or "").replace(";", " ").split():
        if "," not in tok:
            continue
        x, y = tok.split(",", 1)
        try:
            pts.append((float(x), float(y)))
        except ValueError:
            continue
    return pts


def format_points(pts):
    return " ".join(f"{int(round(x))},{int(round(y))}" for x, y in pts)


def read_page(path):
    """Return {'image': imageFilename, 'width', 'height', 'lines': [{'id', 'polygon', 'baseline'}]}."""
    root = ET.parse(str(path)).getroot()
    page = next((e for e in root.iter() if local(e.tag) == "Page"), None)
    if page is None:
        raise ValueError(f"{path}: no Page element")
    out = {"image": page.get("imageFilename", ""), "width": int(float(page.get("imageWidth", 0) or 0)),
           "height": int(float(page.get("imageHeight", 0) or 0)), "lines": []}
    for i, tl in enumerate(e for e in page.iter() if local(e.tag) == "TextLine"):
        poly, base = [], []
        for ch in tl:
            if local(ch.tag) == "Coords":
                poly = parse_points(ch.get("points"))
            elif local(ch.tag) == "Baseline":
                base = parse_points(ch.get("points"))
        out["lines"].append({"id": tl.get("id") or f"l{i}", "polygon": poly, "baseline": base})
    return out


def write_page(path, image_filename, width, height, lines, creator="E-B3-07"):
    """lines: iterable of {'polygon': [(x,y)...], 'baseline': [(x,y)...]} in full-image pixels."""
    ET.register_namespace("", PAGE_NS)
    q = lambda t: f"{{{PAGE_NS}}}{t}"  # noqa: E731
    root = ET.Element(q("PcGts"))
    md = ET.SubElement(root, q("Metadata"))
    ET.SubElement(md, q("Creator")).text = creator
    now = datetime.datetime.now().replace(microsecond=0).isoformat()
    ET.SubElement(md, q("Created")).text = now
    ET.SubElement(md, q("LastChange")).text = now
    page = ET.SubElement(root, q("Page"), imageFilename=str(image_filename),
                         imageWidth=str(int(width)), imageHeight=str(int(height)))
    reg = ET.SubElement(page, q("TextRegion"), id="r0")
    ET.SubElement(reg, q("Coords"), points=format_points(
        [(0, 0), (width - 1, 0), (width - 1, height - 1), (0, height - 1)]))
    n = 0
    for ln in lines:
        poly, base = list(ln.get("polygon") or []), list(ln.get("baseline") or [])
        if len(base) < 2:
            continue
        if len(poly) < 3:
            poly = band_polygon(base, 4.0)
        tl = ET.SubElement(reg, q("TextLine"), id=f"r0_l{n}")
        ET.SubElement(tl, q("Coords"), points=format_points(poly))
        ET.SubElement(tl, q("Baseline"), points=format_points(base))
        n += 1
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(str(path), encoding="utf-8", xml_declaration=True)
    return n


def band_polygon(baseline, half):
    """Thin closed band of +-half pixels around a polyline (used when a line has no polygon)."""
    if len(baseline) < 2:
        return []
    up, down = [], []
    for i, (x, y) in enumerate(baseline):
        x0, y0 = baseline[max(0, i - 1)]
        x1, y1 = baseline[min(len(baseline) - 1, i + 1)]
        dx, dy = x1 - x0, y1 - y0
        L = (dx * dx + dy * dy) ** 0.5 or 1.0
        nx, ny = -dy / L, dx / L
        up.append((x + nx * half, y + ny * half))
        down.append((x - nx * half, y - ny * half))
    return up + down[::-1]


def find_image(images_dir, page_id):
    d = Path(images_dir)
    for ext in IMG_EXT:
        p = d / f"{page_id}{ext}"
        if p.exists():
            return p
    hits = sorted(p for p in d.glob(f"{page_id}.*") if p.suffix in IMG_EXT)
    return hits[0] if hits else None


def read_ids(path):
    return [s.strip() for s in Path(path).read_text().splitlines() if s.strip()]


# ---------------------------------------------------------------- kraken JSON
def kraken_json_lines(path):
    """kraken native JSON (Segmentation container as dict). Keys read: lines[].baseline,
    lines[].boundary (kraken.containers.BaselineLine fields; E-B3-02's reader uses `baseline`)."""
    d = json.loads(Path(path).read_text())
    lines = []
    for ln in d.get("lines", []) or []:
        bl = [(float(p[0]), float(p[1])) for p in (ln.get("baseline") or [])]
        bd = [(float(p[0]), float(p[1])) for p in (ln.get("boundary") or [])]
        if len(bl) >= 2:
            lines.append({"polygon": bd, "baseline": bl})
    return lines


def cmd_kraken2page(a):
    ids = read_ids(a.ids)
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    n_ok, missing, no_boundary = 0, [], 0
    from PIL import Image
    for pid in ids:
        js = Path(a.json_dir) / f"{pid}.json"
        if not js.is_file():
            missing.append(pid)
            continue
        img = find_image(a.images_dir, pid)
        with Image.open(img) as im:
            W, H = im.size
        lines = kraken_json_lines(js)
        no_boundary += sum(1 for ln in lines if len(ln["polygon"]) < 3)
        write_page(out / f"{pid}.xml", img.resolve(), W, H, lines, creator="kraken (E-B3-07 kraken2page)")
        n_ok += 1
    summary = {"pages_written": n_ok, "pages_missing_json": missing, "lines_without_boundary": no_boundary}
    print(json.dumps(summary))
    return 0 if not missing else 1


# ---------------------------------------------------------------- training copies for ketos
def cmd_fix_image(a):
    ids = read_ids(a.ids)
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    manifest = []
    for pid in ids:
        src = Path(a.gt_dir) / f"{pid}.xml"
        img = find_image(a.images_dir, pid)
        if not src.is_file() or img is None:
            print(f"ERROR: missing GT or image for {pid}", file=sys.stderr)
            return 1
        text = src.read_text(encoding="utf-8")
        new, n = re.subn(r'imageFilename="[^"]*"', f'imageFilename="{img.resolve()}"', text, count=1)
        if n != 1:
            print(f"ERROR: no imageFilename attribute in {src}", file=sys.stderr)
            return 1
        for r in range(max(1, a.repeat)):
            dst = out / (f"{pid}.xml" if a.repeat <= 1 else f"{pid}__r{r:02d}.xml")
            dst.write_text(new, encoding="utf-8")
            manifest.append(str(dst.resolve()))
    Path(a.manifest).write_text("\n".join(manifest) + "\n")
    print(json.dumps({"pages": len(ids), "repeat": a.repeat, "manifest_entries": len(manifest)}))
    return 0


# ---------------------------------------------------------------- overlay
def cmd_overlay(a):
    from PIL import Image, ImageDraw
    img = find_image(a.images_dir, a.page_id)
    gt = read_page(Path(a.gt_dir) / f"{a.page_id}.xml")["lines"]
    pr = read_page(Path(a.pred_dir) / f"{a.page_id}.xml")["lines"]
    with Image.open(img) as im:
        im = im.convert("RGB")
        s = min(1.0, a.max_side / max(im.size))
        im = im.resize((max(1, round(im.size[0] * s)), max(1, round(im.size[1] * s))))
    d = ImageDraw.Draw(im)
    for lines, col in ((gt, (0, 90, 255)), (pr, (230, 20, 20))):
        for ln in lines:
            if len(ln["polygon"]) >= 3:
                d.line([(x * s, y * s) for x, y in ln["polygon"] + ln["polygon"][:1]], fill=col, width=1)
            if len(ln["baseline"]) >= 2:
                d.line([(x * s, y * s) for x, y in ln["baseline"]], fill=col, width=3)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    im.save(a.out, quality=85)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("fix-image")
    p.add_argument("--ids", required=True); p.add_argument("--gt-dir", required=True)
    p.add_argument("--images-dir", required=True); p.add_argument("--out-dir", required=True)
    p.add_argument("--manifest", required=True); p.add_argument("--repeat", type=int, default=1)
    p = sp.add_parser("kraken2page")
    p.add_argument("--ids", required=True); p.add_argument("--json-dir", required=True)
    p.add_argument("--images-dir", required=True); p.add_argument("--out-dir", required=True)
    p = sp.add_parser("overlay")
    p.add_argument("--page-id", required=True); p.add_argument("--images-dir", required=True)
    p.add_argument("--gt-dir", required=True); p.add_argument("--pred-dir", required=True)
    p.add_argument("--out", required=True); p.add_argument("--max-side", type=int, default=1400)
    a = ap.parse_args()
    return {"fix-image": cmd_fix_image, "kraken2page": cmd_kraken2page, "overlay": cmd_overlay}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
