#!/usr/bin/env python3
"""Data and scoring helpers for E-B7-04 (few-page adaptation on DIVA-HisDB).

Runs in the kraken venv of E-B3-02 ($DATA_ROOT/_envs/kraken): it needs numpy, Pillow,
scikit-image, shapely and lxml, which are all kraken 7.2 dependencies (PyPI requires_dist).
Nothing is installed into that venv by this pack.

Subcommands
  unzip       extract nested .zip files found under the extracted Zenodo archive
  index       find every page (image, pixel-level GT PNG, PAGE XML line GT) and its
              manuscript and split; write index.json and an inventory; check counts
  subsets     write the fixed seeded training subsets (3, 10, all pages) per manuscript
  kraken-xml  write one PAGE XML per page for `ketos segtrain`: region polygons traced
              from the pixel-level GT (one class per bit), baselines from the line GT
  imgdir      symlink the images of one manuscript/split into a folder (for kraken -I)
  rasterize   kraken JSON (regions) -> DIVA pixel-label PNG (classes in the blue bits)
  score       run the official LayoutAnalysisEvaluator jar on every page of a split,
              cross-check with the numpy port (diva_metric.py), aggregate
  lines       baselines: GT line XML and kraken JSON -> Transkribus evaluator txt + lists
  makebg      write an all-background prediction for a GT image (evaluator self-test)
  portcheck   port score of one GT/prediction pair (prints mean IU)
  summarize   collect metrics.json of all E-B7-04 run folders into one table

Facts used here and where they were read are listed in README.md.
"""
import argparse
import concurrent.futures as cf
import json
import math
import os
import random
import re
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import diva_metric as dm  # noqa: E402

MANUSCRIPTS = ["CB55", "CSG18", "CSG863"]
SPLITS = ["train", "val", "public_test", "test"]
# Counts per manuscript. Source: ICDAR2017 competition page (Wayback 20240420140356),
# "Description of the Data Set": "30 pages/manuscript for training including 10
# public-test pages 10 pages/manuscript for validation and 10 pages/manuscript for testing".
EXPECTED = {"train": 20, "val": 10, "public_test": 10, "test": 10}
IMG_EXT = {".jpg", ".jpeg", ".tif", ".tiff"}
REGION_BITS = {"comment": 0x02, "decoration": 0x04, "maintext": 0x08}
PAGE_NS = "http://schema.primaresearch.org/PAGE/gts/pagecontent/2019-07-15"


def die(msg, code=1):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(code)


def local(tag):
    return tag.rsplit("}", 1)[-1]


# ------------------------------------------------------------------ unzip
def cmd_unzip(a):
    """Extract nested zips (the lab site distributed img-*.zip, pixel-level-gt-*.zip,
    PAGE-gt-*.zip inside all.zip; whether the Zenodo tarball keeps them is UNVERIFIED)."""
    root = Path(a.root)
    for depth in range(3):
        zips = [p for p in root.rglob("*") if p.suffix.lower() == ".zip" and p.is_file()
                and not (p.parent / (p.name + ".d") / ".ok").exists()]
        if not zips:
            break
        for z in sorted(zips):
            dest = z.parent / (z.name + ".d")
            dest.mkdir(exist_ok=True)
            with zipfile.ZipFile(z) as zf:
                for m in zf.namelist():
                    if m.startswith("/") or ".." in Path(m).parts:
                        die(f"unsafe member {m!r} in {z}")
                zf.extractall(dest)
            (dest / ".ok").touch()
            print(f"unzipped {z.relative_to(root)} -> {dest.relative_to(root)}")


# ------------------------------------------------------------------ index
def manuscript_of(path_lc):
    stem = Path(path_lc).name
    for txt in (stem, path_lc):
        if re.search(r"cb-?0*55(?!\d)", txt):
            return "CB55"
        if re.search(r"cs(?:g)?-?0*863(?!\d)", txt):
            return "CSG863"
        if re.search(r"cs(?:g)?-?0*18(?!\d)", txt):
            return "CSG18"
    return None


def split_of(rel_lc):
    parts = Path(rel_lc).parts[:-1]
    for p in parts:
        if "private" in p:
            return "test"
    for p in parts:
        if "public" in p:
            return "public_test"
    for p in parts:
        if "valid" in p or p in ("val", "validation-s"):
            return "val"
    for p in parts:
        if "train" in p:
            return "train"
    for p in parts:
        if p.startswith("test"):
            return "test"
    return None


def page_key(stem):
    s = stem
    for suf in ("_gt", "-gt", ".gt", "_output"):
        if s.lower().endswith(suf):
            s = s[: -len(suf)]
    return s


def xml_kind(rel_lc):
    if "page-input" in rel_lc or "/input" in rel_lc:
        return "input"
    if "task-2" in rel_lc or "task2" in rel_lc or "task_2" in rel_lc:
        return "line"
    if "private" in rel_lc and "page-gt" in rel_lc:
        return "line"   # private test: one PAGE XML GT set "for Task 2 & Task 3" (lab page)
    return "layout"


def xml_stats(path):
    from lxml import etree
    try:
        root = etree.parse(str(path)).getroot()
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)}
    n_reg = n_line = n_bl = 0
    rtypes = {}
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        t = local(el.tag)
        if t.endswith("Region"):
            n_reg += 1
            key = f"{t}:{el.get('type') or ''}:{re.sub(r'[0-9_]+$', '', el.get('id') or '')}"
            rtypes[key] = rtypes.get(key, 0) + 1
        elif t == "TextLine":
            n_line += 1
        elif t == "Baseline" and el.get("points"):
            n_bl += 1
    return {"ns": root.tag.split("}")[0].strip("{") if "}" in root.tag else "",
            "regions": n_reg, "lines": n_line, "baselines": n_bl, "region_kinds": rtypes}


def image_size(path):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    with Image.open(path) as im:
        return im.size


def cmd_index(a):
    root = Path(a.root).resolve()
    pages = {}
    inventory = {}
    unknown = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.name.startswith("."):
            continue
        rel = str(p.relative_to(root))
        rel_lc = rel.lower()
        ext = p.suffix.lower()
        d = str(Path(rel).parent)
        inventory.setdefault(d, {}).setdefault(ext, 0)
        inventory[d][ext] += 1
        if ext not in IMG_EXT | {".png", ".xml"}:
            continue
        ms, sp = manuscript_of(rel_lc), split_of(rel_lc)
        if ms is None or sp is None:
            unknown.append(rel)
            continue
        key = page_key(p.stem)
        rec = pages.setdefault((ms, sp, key), {"manuscript": ms, "split": sp, "key": key,
                                               "image": [], "pixel_gt": [], "xml": []})
        if ext in IMG_EXT:
            rec["image"].append(str(p))
        elif ext == ".png":
            rec["pixel_gt"].append(str(p))
        else:
            rec["xml"].append({"path": str(p), "kind": xml_kind(rel_lc)})

    out, problems = [], []
    for (ms, sp, key), r in sorted(pages.items()):
        if not r["image"] and not r["pixel_gt"]:
            # an XML whose key has no image (e.g. "input" XML of the private test) - keep note only
            problems.append(f"{ms}/{sp}/{key}: XML only ({[x['kind'] for x in r['xml']]})")
            continue
        if len(r["image"]) != 1 or len(r["pixel_gt"]) != 1:
            problems.append(f"{ms}/{sp}/{key}: {len(r['image'])} images, {len(r['pixel_gt'])} pixel GT PNGs")
            if not r["image"] or not r["pixel_gt"]:
                continue
        line_cands = []
        layout_cands = []
        for x in r["xml"]:
            st = xml_stats(x["path"])
            x.update(st)
            if x["kind"] == "line" or (x["kind"] == "layout" and st.get("baselines", 0) > 0):
                line_cands.append(x)
            if x["kind"] == "layout":
                layout_cands.append(x)
        line_cands.sort(key=lambda x: (x["kind"] != "line", -x.get("baselines", 0)))
        line = line_cands[0] if line_cands and line_cands[0].get("baselines", 0) > 0 else None
        img, gt = sorted(r["image"])[0], sorted(r["pixel_gt"])[0]
        isz, gsz = image_size(img), image_size(gt)
        if isz != gsz:
            problems.append(f"{ms}/{sp}/{key}: image {isz} != pixel GT {gsz}")
        out.append({"manuscript": ms, "split": sp, "key": key, "image": img, "pixel_gt": gt,
                    "width": isz[0], "height": isz[1], "size_match": isz == gsz,
                    "line_xml": line["path"] if line else None,
                    "line_xml_stats": {k: line[k] for k in ("kind", "ns", "regions", "lines", "baselines", "region_kinds")} if line else None,
                    "layout_xml": [x["path"] for x in layout_cands],
                    "xml_all": r["xml"]})

    counts = {ms: {sp: sum(1 for e in out if e["manuscript"] == ms and e["split"] == sp) for sp in SPLITS}
              for ms in MANUSCRIPTS}
    lines_ok = {ms: {sp: sum(1 for e in out if e["manuscript"] == ms and e["split"] == sp and e["line_xml"])
                     for sp in SPLITS} for ms in MANUSCRIPTS}
    with open(a.inventory, "w") as fp:
        fp.write("# directories and file extensions under the extracted archive\n")
        for d, exts in sorted(inventory.items()):
            fp.write(f"{d}\t" + " ".join(f"{k or '<none>'}:{v}" for k, v in sorted(exts.items())) + "\n")
        fp.write("\n# pages per manuscript and split (images with pixel GT)\n")
        fp.write(json.dumps(counts, indent=1) + "\n")
        fp.write("\n# pages with a line GT XML (TextLine/Baseline)\n")
        fp.write(json.dumps(lines_ok, indent=1) + "\n")
        fp.write("\n# files whose manuscript or split could not be read from the path\n")
        fp.write("\n".join(unknown[:500]) + "\n")
        fp.write("\n# problems\n" + "\n".join(problems) + "\n")
    Path(a.out).write_text(json.dumps({"pages": out, "counts": counts, "line_counts": lines_ok,
                                       "problems": problems}, indent=1))
    print(json.dumps({"counts": counts, "line_counts": lines_ok}, indent=1))
    print(f"{len(problems)} problems, {len(unknown)} unclassified files (see {a.inventory})")
    bad = []
    for ms in MANUSCRIPTS:
        for sp in ("train", "val"):
            if counts[ms][sp] != EXPECTED[sp]:
                bad.append(f"{ms} {sp}: {counts[ms][sp]} pages, expected {EXPECTED[sp]}")
    if any(not e["size_match"] for e in out):
        bad.append("some image / pixel GT sizes differ (see problems)")
    if bad:
        die("; ".join(bad) + f". Inspect {a.inventory}; the archive layout differs from the "
            "lab-site layout this indexer expects (README, 'Data layout').")
    for ms in MANUSCRIPTS:
        for sp in ("public_test", "test"):
            if counts[ms][sp] != EXPECTED[sp]:
                print(f"WARNING: {ms} {sp}: {counts[ms][sp]} pages, expected {EXPECTED[sp]}")


def load_index(path):
    return json.loads(Path(path).read_text())["pages"]


def select(pages, ms, split, limit=0):
    sel = sorted([p for p in pages if p["manuscript"] == ms and p["split"] == split], key=lambda p: p["key"])
    return sel[:limit] if limit else sel


# ------------------------------------------------------------------ subsets
def cmd_subsets(a):
    """Seeded subsets. seed 0 is nested (3 within 10 within all); seeds 1.. draw 3 pages anew.
    random.Random(str) is deterministic across Python 3 versions (seed version 2)."""
    pages = load_index(a.index)
    od = Path(a.out_dir)
    od.mkdir(parents=True, exist_ok=True)
    written = {}
    for ms in MANUSCRIPTS:
        keys = [p["key"] for p in select(pages, ms, "train")]
        subsets = {f"{ms}_nall_s0": keys}
        for seed in a.seeds:
            perm = list(keys)
            random.Random(f"E-B7-04/{ms}/seed{seed}").shuffle(perm)
            for n in a.sizes:
                if n > len(keys):
                    die(f"{ms}: subset size {n} > {len(keys)} training pages")
                if seed == 0 or n == 3:
                    subsets[f"{ms}_n{n}_s{seed}"] = sorted(perm[:n])
        for name, ks in subsets.items():
            f = od / f"{name}.txt"
            txt = "\n".join(ks) + "\n"
            if f.exists() and f.read_text() != txt:
                die(f"{f} exists with different content; delete it only if you mean to redraw subsets")
            f.write_text(txt)
            written[name] = ks
    (od / "subsets.json").write_text(json.dumps(written, indent=1))
    print(f"wrote {len(written)} subsets to {od}")


# ------------------------------------------------------------------ kraken XML
def class_bits_rgb(path):
    import numpy as np
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    with Image.open(path) as im:
        return np.asarray(im.convert("RGB"))


def trace_regions(gt_rgb, factor=1, min_area=400, tol=1.0):
    """Region polygons per class from the pixel GT. A class mask is the class bit in the
    blue channel; it includes boundary pixels (background inside a GT polygon), so its
    connected components are the rasterised GT polygons (competition page: "Our ground
    truth is based on polygons"). Traced at 1/factor resolution (default: full resolution).
    Holes are not kept (a PAGE Coords element is one outer ring). On the evaluator's own test
    page (test/ICDAR2017/e-codices_csg-0863_004_max_gt.png) the traced polygons, filled back,
    score mean IU 0.971 with the numpy port (factor 2: 0.948, factor 4: 0.898): this is the
    ceiling of the polygon representation kraken is trained on."""
    import numpy as np
    from skimage import measure
    h, w = gt_rgb.shape[:2]
    H, W = (h + factor - 1) // factor, (w + factor - 1) // factor
    blue = gt_rgb[..., 2]
    out = {}
    for name, bit in REGION_BITS.items():
        m = (blue & bit) != 0
        pad = np.zeros((H * factor, W * factor), dtype=bool)
        pad[:h, :w] = m
        small = pad.reshape(H, factor, W, factor).any(axis=(1, 3))
        lab = measure.label(small, connectivity=2)
        polys = []
        for rp in measure.regionprops(lab):
            if rp.area * factor * factor < min_area:
                continue
            r0, c0, r1, c1 = rp.bbox
            crop = np.pad(rp.image, 1)
            cs = measure.find_contours(crop.astype(float), 0.5)
            if not cs:
                continue
            c = max(cs, key=len)
            c = measure.approximate_polygon(c, tolerance=tol)
            pts = []
            for rr, cc in c:
                x = int(round((cc - 1 + c0 + 0.5) * factor))
                y = int(round((rr - 1 + r0 + 0.5) * factor))
                pts.append((min(max(x, 0), w - 1), min(max(y, 0), h - 1)))
            dedup = [p for i, p in enumerate(pts) if i == 0 or p != pts[i - 1]]
            if len(dedup) >= 4:
                polys.append(dedup)
        out[name] = polys
    return out


def parse_points(s):
    pts = []
    for tok in (s or "").replace(";", " ").split():
        if "," in tok:
            x, y = tok.split(",")[:2]
            pts.append((int(round(float(x))), int(round(float(y)))))
    return pts


def gt_lines(xml_path):
    """[(baseline pts, boundary pts or None)] and text-region polygons from a line GT XML."""
    from lxml import etree
    root = etree.parse(str(xml_path)).getroot()
    lines, regions = [], []
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        t = local(el.tag)
        if t == "TextRegion":
            for ch in el:
                if isinstance(ch.tag, str) and local(ch.tag) == "Coords":
                    pts = parse_points(ch.get("points"))
                    if len(pts) >= 3:
                        regions.append(pts)
        if t == "TextLine":
            bl, bd = None, None
            for ch in el:
                if not isinstance(ch.tag, str):
                    continue
                if local(ch.tag) == "Baseline":
                    bl = parse_points(ch.get("points"))
                elif local(ch.tag) == "Coords":
                    bd = parse_points(ch.get("points"))
            if bl and len(bl) >= 2:
                lines.append((bl, bd if bd and len(bd) >= 3 else None))
    return lines, regions


def _pts(pts):
    return " ".join(f"{x},{y}" for x, y in pts)


def cmd_kraken_xml(a):
    from shapely.geometry import LineString, Polygon
    pages = load_index(a.index)
    od = Path(a.out_dir)
    stats = []
    for p in pages:
        f = od / p["manuscript"] / p["split"] / f"{p['key']}.xml"
        if f.exists() and not a.force:
            continue
        f.parent.mkdir(parents=True, exist_ok=True)
        gt = class_bits_rgb(p["pixel_gt"])
        regs = trace_regions(gt)
        lines = gt_lines(p["line_xml"])[0] if p["line_xml"] else []
        shp = []
        for name, polys in regs.items():
            for i, poly in enumerate(polys):
                try:
                    shp.append((name, i, Polygon(poly).buffer(0)))
                except Exception:  # noqa: BLE001
                    shp.append((name, i, None))
        assign = {}
        n_unassigned = 0
        for li, (bl, bd) in enumerate(lines):
            mid = LineString(bl).interpolate(0.5, normalized=True)
            best = None
            for name, i, poly in shp:
                if poly is None or poly.is_empty:
                    continue
                if poly.contains(mid):
                    if best is None or (name == "maintext" and best[0] != "maintext"):
                        best = (name, i)
            if best is None:
                n_unassigned += 1
                cands = [(poly.distance(mid), name, i) for name, i, poly in shp if poly is not None and not poly.is_empty]
                if cands:
                    _, name, i = min(cands)
                    best = (name, i)
            if best is not None:
                assign.setdefault(best, []).append(li)
        body = []
        for name, polys in regs.items():
            for i, poly in enumerate(polys):
                rid = f"r_{name}_{i}"
                body.append(f'    <TextRegion id="{rid}" type="{name}">\n      <Coords points="{_pts(poly)}"/>')
                for li in assign.get((name, i), []):
                    bl, bd = lines[li]
                    coords = f'<Coords points="{_pts(bd)}"/>' if bd else ""
                    body.append(f'      <TextLine id="l_{li}">{coords}<Baseline points="{_pts(bl)}"/></TextLine>')
                body.append("    </TextRegion>")
        xml = (f'<?xml version="1.0" encoding="UTF-8"?>\n<PcGts xmlns="{PAGE_NS}">\n'
               f'  <Metadata><Creator>layout-kb E-B7-04 diva_data.py kraken-xml</Creator>'
               f'<Created>2026-11-28T00:00:00</Created><LastChange>2026-11-28T00:00:00</LastChange></Metadata>\n'
               f'  <Page imageFilename="{p["image"]}" imageWidth="{p["width"]}" imageHeight="{p["height"]}">\n'
               + "\n".join(body) + "\n  </Page>\n</PcGts>\n")
        f.write_text(xml)
        stats.append({"key": p["key"], "ms": p["manuscript"], "split": p["split"],
                      "regions": {k: len(v) for k, v in regs.items()}, "lines": len(lines),
                      "lines_outside_regions": n_unassigned})
        print(f"{p['manuscript']}/{p['split']}/{p['key']}: regions {stats[-1]['regions']}, "
              f"lines {len(lines)} ({n_unassigned} outside every region, attached to the nearest)")
    if stats:
        sf = od / "kraken_xml_stats.json"
        old = json.loads(sf.read_text()) if sf.exists() else []
        sf.write_text(json.dumps(old + stats, indent=1))


# ------------------------------------------------------------------ imgdir
def cmd_imgdir(a):
    pages = select(load_index(a.index), a.ms, a.split, a.limit)
    od = Path(a.out)
    od.mkdir(parents=True, exist_ok=True)
    for p in pages:
        ext = Path(p["image"]).suffix.lower()
        link = od / f"{p['key']}{'.jpg' if ext in ('.jpg', '.jpeg') else ext}"
        if not link.exists():
            link.symlink_to(p["image"])
    print(f"{len(pages)} images linked in {od}")


# ------------------------------------------------------------------ rasterize
def cmd_rasterize(a):
    """kraken JSON regions -> pixel-label PNG. Region types are the class names used in
    the kraken training XML (maintext, comment, decoration); other types are ignored."""
    import numpy as np
    from PIL import Image, ImageDraw
    pages = select(load_index(a.index), a.ms, a.split, a.limit)
    od = Path(a.out)
    od.mkdir(parents=True, exist_ok=True)
    seen = {}
    for p in pages:
        j = Path(a.pred) / f"{p['key']}.json"
        bits = np.zeros((p["height"], p["width"]), dtype=np.uint8)
        if j.exists():
            d = json.loads(j.read_text())
            for rtype, regs in (d.get("regions") or {}).items():
                seen[rtype] = seen.get(rtype, 0) + len(regs)
                bit = REGION_BITS.get(rtype)
                if bit is None:
                    continue
                m = Image.new("L", (p["width"], p["height"]), 0)
                dr = ImageDraw.Draw(m)
                for r in regs:
                    pts = [tuple(map(float, q)) for q in (r.get("boundary") or [])]
                    if len(pts) >= 3:
                        dr.polygon(pts, fill=1)
                bits |= (np.asarray(m, dtype=np.uint8) * bit)
        else:
            print(f"WARNING: no prediction for {p['key']}; writing all background")
        Image.fromarray(dm.bits_to_rgb(bits)).save(od / f"{p['key']}.png")
    Path(a.out, "region_types_seen.json").write_text(json.dumps(seen, indent=1))
    print(f"rasterized {len(pages)} pages; region types in predictions: {seen}")


# ------------------------------------------------------------------ score
MEANIU_RE = re.compile(r"Mean IU \(Jaccard index\) = ([0-9.]+|NaN)")
PRETTY_RE = re.compile(r"EM=(\S+) HS=(\S+) IU=(\S+),(\S+)\[([^\]]*)\] F1=(\S+),(\S+)\[([^\]]*)\] "
                       r"P=(\S+),(\S+)\[([^\]]*)\] R=(\S+),(\S+)\[([^\]]*)\]Freq:\[([^\]]*)\]")


def _num(s):
    s = s.strip().replace(",", ".")
    try:
        v = float(s)
        return None if math.isnan(v) else v
    except ValueError:
        return None


def parse_tool(txt):
    m = MEANIU_RE.search(txt)
    res = {"mean_iu": _num(m.group(1)) if m else None, "parsed": bool(m)}
    q = PRETTY_RE.search(txt)
    if q:
        g = q.groups()
        vec = lambda s: [_num(x) for x in s.split("|")]  # noqa: E731
        res.update(EM=_num(g[0]), HS=_num(g[1]), IU_mean=_num(g[2]), IU_fw=_num(g[3]), IU=vec(g[4]),
                   F1_mean=_num(g[5]), F1_fw=_num(g[6]), F1=vec(g[7]), P_mean=_num(g[8]), P_fw=_num(g[9]),
                   P=vec(g[10]), R_mean=_num(g[11]), R_fw=_num(g[12]), R=vec(g[13]), Freq=vec(g[14]))
    return res


def cmd_score(a):
    import numpy as np
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    pages = select(load_index(a.index), a.ms, a.split, a.limit)
    ev = Path(a.eval_dir)
    ev.mkdir(parents=True, exist_ok=True)
    cmdlog = []

    def one(p):
        pred = Path(a.pred) / f"{p['key']}.png"
        if not pred.exists():
            return p, None, f"missing prediction {pred}"
        cmd = [a.java, f"-Xmx{a.xmx}", "-Djava.awt.headless=true", "-Duser.language=en", "-Duser.country=US", "-jar", a.jar,
               "-gt", p["pixel_gt"], "-p", str(pred), "-dv"]
        cmdlog.append(" ".join(cmd))
        r = subprocess.run(cmd, capture_output=True, text=True)
        out = r.stdout + r.stderr
        (ev / f"{p['key']}.txt").write_text(out)
        return p, out, None if r.returncode == 0 else f"exit {r.returncode}"

    with cf.ThreadPoolExecutor(max_workers=a.jobs) as pool:
        results = list(pool.map(one, pages))
    per_page, pooled, errors = [], None, []
    for p, out, err in results:
        rec = {"key": p["key"], "error": err}
        if out is not None:
            rec["tool"] = parse_tool(out)
            gt = class_bits_rgb(p["pixel_gt"])
            pr = np.asarray(Image.open(Path(a.pred) / f"{p['key']}.png").convert("RGB"))
            cm = dm.confusion(gt, pr)
            sc = dm.scores(cm)
            rec["port"] = {"mean_iu": sc["mean_iu"], "per_class_iu": {k: v["iu"] for k, v in sc["per_class"].items()}}
            t, q = rec["tool"]["mean_iu"], sc["mean_iu"]
            rec["port_matches_tool"] = (t is None and q is None) or (t is not None and q is not None and abs(t - q) <= 1e-4)
            pooled = dm.add(pooled, cm)
        if err:
            errors.append(f"{p['key']}: {err}")
        per_page.append(rec)
    tool_vals = [r["tool"]["mean_iu"] for r in per_page if r.get("tool") and r["tool"]["mean_iu"] is not None]
    summary = {
        "split": a.split, "manuscript": a.ms, "pages_total": len(pages),
        "pages_scored_by_tool": len(tool_vals),
        "official_mean_iu_avg_over_pages": float(np.mean(tool_vals)) if tool_vals else None,
        "official_mean_iu_per_page": {r["key"]: (r.get("tool") or {}).get("mean_iu") for r in per_page},
        "official_per_class_iu_avg_over_pages_2dp": None,
        "port_pooled": dm.scores(pooled) if pooled else None,
        "port_mismatches": [r["key"] for r in per_page if r.get("port_matches_tool") is False],
        "errors": errors,
        "class_order": dm.CLASS_NAMES,
    }
    ius = [r["tool"].get("IU") for r in per_page if r.get("tool") and r["tool"].get("IU")]
    if ius:
        n = max(len(v) for v in ius)
        cols = [[v[c] for v in ius if c < len(v) and v[c] is not None] for c in range(n)]
        summary["official_per_class_iu_avg_over_pages_2dp"] = {
            dm.CLASS_NAMES[c] if c < 4 else f"bit{c}": (float(np.mean(col)) if col else None) for c, col in enumerate(cols)}
    Path(a.out).write_text(json.dumps({"summary": summary, "pages": per_page}, indent=1))
    Path(ev / "commands.txt").write_text("\n".join(cmdlog) + "\n")
    print(json.dumps({k: summary[k] for k in ("split", "manuscript", "pages_total", "pages_scored_by_tool",
                                              "official_mean_iu_avg_over_pages", "port_mismatches", "errors")}))
    if summary["port_mismatches"]:
        print("WARNING: numpy port and the official tool disagree on some pages; the official numbers stand")
    if errors and not tool_vals:
        die("the evaluator scored no page")


# ------------------------------------------------------------------ lines
def write_txt(path, lines):
    with open(path, "w", encoding="utf-8") as fp:
        for pts in lines:
            fp.write(";".join(f"{x},{y}" for x, y in pts) + "\n")


def cmd_lines(a):
    """Baseline lists for the Transkribus evaluator (E-B3-02's jar). Txt format from the
    tool's help text (Metric_BL_run.java): one baseline per line, "x1,y1;x2,y2;...".
    reco_region keeps predicted baselines whose midpoint lies in a GT TextRegion polygon
    (competition Task 2: "detect the baselines inside a defined TextRegion")."""
    from shapely.geometry import LineString, Polygon
    from shapely.ops import unary_union
    pages = [p for p in select(load_index(a.index), a.ms, a.split, a.limit) if p["line_xml"]]
    w = Path(a.work)
    for sub in ("gt_txt", "reco_txt", "reco_region_txt"):
        (w / sub).mkdir(parents=True, exist_ok=True)
    truth, reco, recor = [], [], []
    n_pred = n_kept = 0
    no_region = 0
    for p in pages:
        lines, regs = gt_lines(p["line_xml"])
        g = w / "gt_txt" / f"{p['key']}.txt"
        write_txt(g, [bl for bl, _ in lines])
        pj = Path(a.pred) / f"{p['key']}.json"
        pred = []
        if pj.exists():
            d = json.loads(pj.read_text())
            for ln in d.get("lines") or []:
                bl = ln.get("baseline")
                if bl and len(bl) >= 2:
                    pred.append([(int(round(q[0])), int(round(q[1]))) for q in bl])
        n_pred += len(pred)
        r1 = w / "reco_txt" / f"{p['key']}.txt"
        write_txt(r1, pred)
        if regs:
            area = unary_union([Polygon(r).buffer(0) for r in regs])
            kept = [bl for bl in pred if area.contains(LineString(bl).interpolate(0.5, normalized=True))]
        else:
            no_region += 1
            kept = pred
        n_kept += len(kept)
        r2 = w / "reco_region_txt" / f"{p['key']}.txt"
        write_txt(r2, kept)
        truth.append(str(g)); reco.append(str(r1)); recor.append(str(r2))
    (w / "truth.lst").write_text("\n".join(truth) + "\n")
    (w / "reco.lst").write_text("\n".join(reco) + "\n")
    (w / "reco_region.lst").write_text("\n".join(recor) + "\n")
    info = {"pages_with_line_gt": len(pages), "pred_baselines": n_pred,
            "pred_baselines_in_gt_regions": n_kept, "pages_without_gt_region": no_region}
    (w / "lines_summary.json").write_text(json.dumps(info, indent=1))
    print(json.dumps(info))
    if not pages:
        die("no page of this split has a line GT XML")


# ------------------------------------------------------------------ small tools
def cmd_makebg(a):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    with Image.open(a.gt) as im:
        w, h = im.size
    Image.new("RGB", (w, h), (0, 0, 1)).save(a.out)


def cmd_portcheck(a):
    import numpy as np
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    gt = np.asarray(Image.open(a.gt).convert("RGB"))
    pr = np.asarray(Image.open(a.pred).convert("RGB"))
    sc = dm.scores(dm.confusion(gt, pr))
    print(f"port Mean IU = {sc['mean_iu']:.5f}")
    print(json.dumps(sc["per_class"]))


def cmd_example(a):
    """Downscale the tool's overlap/visualisation image for the run folder."""
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    with Image.open(a.src) as im:
        im = im.convert("RGB")
        s = a.max_side / max(im.size)
        if s < 1:
            im = im.resize((int(im.size[0] * s), int(im.size[1] * s)), Image.BILINEAR)
        im.save(a.out, quality=85)


def cmd_summarize(a):
    rows = []
    for m in sorted(Path(a.runs).glob(f"{a.prefix}*/metrics.json")):
        d = json.loads(m.read_text())
        if d.get("kind") != "run" or d["run_id"].endswith("-smoke") != a.smoke:
            continue
        rows.append(d)
    import statistics as st
    groups = {}
    for d in rows:
        k = (d["manuscript"], d["method"], d["train_pages"])
        groups.setdefault(k, []).append(d)
    table = []
    for (ms, meth, n), ds in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1], 999 if kv[0][2] == "all" else int(kv[0][2]))):
        def vals(path):
            out = []
            for d in ds:
                v = d
                for part in path:
                    v = v.get(part) if isinstance(v, dict) else None
                if isinstance(v, (int, float)):
                    out.append(v)
            return out
        def ms_(v):
            if not v:
                return None
            return {"mean": st.mean(v), "std": st.pstdev(v) if len(v) > 1 else 0.0, "n": len(v)}
        table.append({"manuscript": ms, "method": meth, "train_pages": n, "seeds": sorted(d["seed"] for d in ds),
                      "test_official_mean_iu": ms_(vals(["regions", "test", "official_mean_iu_avg_over_pages"])),
                      "test_port_pooled_mean_iu": ms_(vals(["regions", "test", "port_pooled_mean_iu"])),
                      "public_test_official_mean_iu": ms_(vals(["regions", "public_test", "official_mean_iu_avg_over_pages"])),
                      "test_baseline_F_region": ms_(vals(["lines", "test", "region_filtered", "F"])),
                      "test_baseline_F_all": ms_(vals(["lines", "test", "all", "F"])),
                      "train_gpu_hours": ms_(vals(["timing", "train_gpu_hours"])),
                      "runs": [d["run_id"] for d in ds]})
    Path(a.out).write_text(json.dumps({"kind": "summary", "rows": table}, indent=1))
    def f(x):
        if not x:
            return ""
        return f"{x['mean']:.4f}" + (f" ± {x['std']:.4f} (n={x['n']})" if x["n"] > 1 else "")
    md = ["| manuscript | method | train pages | test mean IU (official, avg over pages) | test mean IU (port, pooled) "
          "| public-test mean IU | test baseline F (in GT region) | test baseline F (all) | train GPU-h |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in table:
        md.append(f"| {r['manuscript']} | {r['method']} | {r['train_pages']} | {f(r['test_official_mean_iu'])} | "
                  f"{f(r['test_port_pooled_mean_iu'])} | {f(r['public_test_official_mean_iu'])} | "
                  f"{f(r['test_baseline_F_region'])} | {f(r['test_baseline_F_all'])} | {f(r['train_gpu_hours'])} |")
    Path(a.md).write_text("\n".join(md) + "\n")
    print("\n".join(md))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("unzip"); p.add_argument("--root", required=True)
    p = sp.add_parser("index"); p.add_argument("--root", required=True); p.add_argument("--out", required=True)
    p.add_argument("--inventory", required=True)
    p = sp.add_parser("subsets"); p.add_argument("--index", required=True); p.add_argument("--out-dir", required=True)
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2]); p.add_argument("--sizes", type=int, nargs="+", default=[3, 10])
    p = sp.add_parser("kraken-xml"); p.add_argument("--index", required=True); p.add_argument("--out-dir", required=True)
    p.add_argument("--force", action="store_true")
    for name in ("imgdir", "rasterize", "score", "lines"):
        p = sp.add_parser(name)
        p.add_argument("--index", required=True); p.add_argument("--ms", required=True, choices=MANUSCRIPTS)
        p.add_argument("--split", required=True, choices=SPLITS); p.add_argument("--limit", type=int, default=0)
        if name == "imgdir":
            p.add_argument("--out", required=True)
        if name == "rasterize":
            p.add_argument("--pred", required=True); p.add_argument("--out", required=True)
        if name == "score":
            p.add_argument("--pred", required=True); p.add_argument("--eval-dir", required=True)
            p.add_argument("--out", required=True); p.add_argument("--jar", required=True)
            p.add_argument("--java", required=True); p.add_argument("--jobs", type=int, default=8)
            p.add_argument("--xmx", default="6g")
        if name == "lines":
            p.add_argument("--pred", required=True); p.add_argument("--work", required=True)
    p = sp.add_parser("makebg"); p.add_argument("--gt", required=True); p.add_argument("--out", required=True)
    p = sp.add_parser("portcheck"); p.add_argument("--gt", required=True); p.add_argument("--pred", required=True)
    p = sp.add_parser("example"); p.add_argument("--src", required=True); p.add_argument("--out", required=True)
    p.add_argument("--max-side", type=int, default=1400)
    p = sp.add_parser("summarize"); p.add_argument("--runs", required=True); p.add_argument("--prefix", required=True)
    p.add_argument("--out", required=True); p.add_argument("--md", required=True)
    p.add_argument("--smoke", action="store_true", help="collect smoke runs instead of full runs")
    a = ap.parse_args()
    {"unzip": cmd_unzip, "index": cmd_index, "subsets": cmd_subsets, "kraken-xml": cmd_kraken_xml,
     "imgdir": cmd_imgdir, "rasterize": cmd_rasterize, "score": cmd_score, "lines": cmd_lines,
     "makebg": cmd_makebg, "portcheck": cmd_portcheck, "example": cmd_example,
     "summarize": cmd_summarize}[a.cmd](a)


if __name__ == "__main__":
    main()
