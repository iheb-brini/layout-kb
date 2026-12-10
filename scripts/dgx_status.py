#!/usr/bin/env python3
"""Collect the DGX experiment packs' progress and headline results into one JSON snapshot.

Feeds the "DGX Run Sheet" artifact: the page reads the snapshot from its database, and this
script is what Claude runs to refresh it. Reads only: run folders under runs/, logs and
predictions under $DATA_ROOT, `ps` and `nvidia-smi`. Writes the JSON to stdout or --out.

  python3 scripts/dgx_status.py --out /path/status.json
"""
import argparse, datetime as dt, glob, json, os, re, subprocess

KB = os.environ.get("KB_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.environ.get("DATA_ROOT", "/home/ihebri/data/layout-kb")
RUNS = os.path.join(KB, "runs")
OUR_GPUS = {0, 1, 2, 3, 4, 5}  # 0-5 allowed by the owner on 2026-12-10 (not 6 or 7)


def jload(p):
    try:
        with open(p) as f:
            return json.load(f)
    except Exception:
        return None


def get(d, path, default=None):
    for k in path.split("|"):
        if not isinstance(d, dict) or k not in d:
            return default
        d = d[k]
    return d


def runs(pattern):
    out = []
    for r in sorted(glob.glob(os.path.join(RUNS, pattern))):
        n = os.path.basename(r)
        if "smoke" in n or n.endswith("-summary"):
            continue
        out.append((n, jload(os.path.join(r, "metrics.json"))))
    return out


def sh(cmd):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30).stdout
    except Exception:
        return ""


# ------------------------------------------------------------------ processes and GPUs
PACK_KEYS = [  # (pack, regex on a process's command line); first match wins
    # E-B3-05 first: its lanes work under the same dataset folders as E-B4-03 (cbad-2019) and
    # E-B7-04 (diva-hisdb), so a dataset path alone must not name a pack.
    ("E-B3-05", r"E-B3-05|e-b3-05"),
    ("E-B4-03", r"E-B4-03|pvl_infer"),
    ("E-B7-04", r"E-B7-04|e-b7-04"),
    ("E-B5-03", r"E-B5-03|glosat"),
    ("E-B7-03", r"E-B7-03"),
    ("E-B2-04", r"E-B2-04"),
    ("E-B6-01", r"E-B6-01|omnidocbench"),
]


def proc_table():
    procs = {}
    for line in sh("ps -eo pid=,ppid=,user=,etimes=,args=").splitlines():
        parts = line.split(None, 4)
        if len(parts) < 5:
            continue
        pid, ppid, user, et, args = parts
        procs[int(pid)] = (int(ppid), user, int(et), args)
    return procs


def pack_of(pid, procs):
    seen = 0
    while pid in procs and seen < 30:
        ppid, user, et, args = procs[pid]
        if "dgx_status.py" in args:
            return None
        for pack, rx in PACK_KEYS:
            if re.search(rx, args):
                return pack
        pid, seen = ppid, seen + 1
    return None


def live_packs(procs):
    live = {}
    for pid, (ppid, user, et, args) in procs.items():
        if user != "ihebri" or "dgx_status.py" in args or args.startswith(("ps ", "tail ", "sleep ")):
            continue
        for pack, rx in PACK_KEYS:
            if re.search(rx, args):
                live[pack] = max(live.get(pack, 0), et)
    return live


def gpu_table(procs):
    gpus = []
    uuid2idx = {}
    for line in sh("nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu "
                   "--format=csv,noheader,nounits").splitlines():
        p = [x.strip() for x in line.split(",")]
        if len(p) < 5:
            continue
        i = int(p[0])
        uuid2idx[p[1]] = i
        gpus.append({"index": i, "memMiB": int(p[2]), "totalMiB": int(p[3]), "util": int(p[4]),
                     "ours": i in OUR_GPUS, "users": []})
    by = {g["index"]: g for g in gpus}
    for line in sh("nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory "
                   "--format=csv,noheader,nounits").splitlines():
        p = [x.strip() for x in line.split(",")]
        if len(p) < 3 or p[1] not in uuid2idx:
            continue
        pid = int(p[0])
        user = procs.get(pid, (0, "?", 0, ""))[1]
        pack = pack_of(pid, procs)
        label = pack or ("other job (" + user + ")" if user != "ihebri" else "other job (yours)")
        g = by[uuid2idx[p[1]]]
        if label not in g["users"]:
            g["users"].append(label)
    return gpus


# ------------------------------------------------------------------ helpers for tables
def num(v, fmt="{:.2f}"):
    if v is None:
        return "—"
    try:
        return fmt.format(v)
    except Exception:
        return str(v)


def col(label, n=False):
    return {"label": label, "num": n}


def table(columns, rows, caption=None):
    return {"columns": columns, "rows": rows, "caption": caption}


def row(cells, best=False):
    return {"cells": cells, "best": best}


def hours_label(h):
    return None if h is None else round(h, 2)


# ------------------------------------------------------------------ per-pack collectors
def eb3_02():
    rs = runs("*-kraken-cbad2017")
    m = rs[0][1] if rs else None
    res = None
    if m:
        ctx = {"simple": "ARU-Net 0.978", "complex": "Jia et al. 2021: 0.938"}
        rows = []
        for k, lab in (("simple", "Simple (A)"), ("complex", "Complex (B)")):
            t = get(m, "results|" + k) or {}
            rows.append(row([lab, "{:,}".format(t.get("pages_total", 0)),
                             num(t.get("metric/cbad-baseline-p"), "{:.3f}"),
                             num(t.get("metric/cbad-baseline-r"), "{:.3f}"),
                             num(t.get("metric/cbad-baseline-f"), "{:.3f}"), ctx[k]]))
        res = {"title": "Kraken baseline segmentation on cBAD 2017",
               "tables": [table([col("Track"), col("Pages", 1), col("P", 1), col("R", 1), col("F", 1), col("For context")], rows)]}
    gh = get(m, "timing_presegment|gpu_hours_total") if m else None
    return dict(status="done" if m else "idle", gpuHours=gh, progress="1,549 pages scored." if m else "Not run."), res


def eb2_02():
    rs = [(n, m) for n, m in runs("*-doclaynet") if "-ft-" not in n]
    rep = {"doclayout-yolo": "Val {val} vs 79.7 in the README (different validator)",
           "aryn-deformable-detr": "Model card says 57.1, split not stated",
           "docling-heron": "69.9 reported, {d:+.1f} point"}
    names = {"doclayout-yolo": "DocLayout-YOLO", "aryn-deformable-detr": "Aryn Deformable-DETR", "docling-heron": "Docling Heron"}
    rows = []
    best = max((m.get("coco-map", 0) for _, m in rs if m), default=None)
    for n, m in rs:
        if not m:
            continue
        key = n.split("experimenter-", 1)[1].replace("-doclaynet", "")
        val = get(m, "splits|val|coco-map")
        note = rep.get(key, "").format(val=num(val), d=(m.get("coco-map", 0) - 69.9))
        rows.append(row([names.get(key, key), num(m.get("coco-map")), num(m.get("coco-map-50")), note],
                        best=m.get("coco-map") == best))
    rows.sort(key=lambda r: -float(r["cells"][1]) if r["cells"][1] != "—" else 0)
    gh = None
    t = os.path.join(DATA, "timing-E-B2-02.txt")
    if os.path.exists(t):
        gh = sum(int(x) for x in re.findall(r"wall_s=(\d+)", open(t).read())) / 3600
    res = {"title": "Released detectors on DocLayNet",
           "tables": [table([col("Model"), col("Test mAP", 1), col("Test AP50", 1), col("Against reported")], rows)]} if rows else None
    return dict(status="done" if rows else "idle", gpuHours=gh, progress="Test and val scored." if rows else "Not run."), res


def eb6_01():
    rs = runs("*-paddleocrvl-omnidocbench")
    m = None
    for n, mm in rs:
        if mm and get(mm, "end2end"):
            m = mm
    if not m:
        return dict(status="idle", gpuHours=None, progress="Not run."), None
    e = m["end2end"]
    rows = [
        row(["Reading-order edit distance ↓", num(e.get("reading-order-edit-distance"), "{:.3f}"), "0.043", "Reported in the paper"]),
        row(["Text edit distance ↓", num(e.get("text-edit-distance"), "{:.3f}"), "—", ""]),
        row(["Table TEDS ↑", num(e.get("table-teds"), "{:.3f}"), "—", "Structure only " + num(e.get("table-teds-structure-only"), "{:.3f}")]),
        row(["Formula edit distance ↓", num(e.get("formula-edit-distance"), "{:.3f}"), "—", "Overall score needs CDM, not installed"]),
        row(["Layout mAP (PP-DocLayoutV2)", num((get(m, "layout|all|coco-map") or 0) * 100, "{:.1f}"), "—", "Depends on our class map"]),
        row(["Speed", num(get(m, "runtime|s_per_page_mean"), "{:.1f} s/page"), "—",
             "Peak GPU memory " + num((get(m, "gpu_memory_mib|peak_used_during_inference") or 0) / 1024, "{:.1f} GB")]),
    ]
    res = {"title": "PaddleOCR-VL on OmniDocBench v1.5 ({:,} pages)".format(get(m, "runtime|pages_predicted") or 1355),
           "tables": [table([col("Metric"), col("Ours", 1), col("Reported", 1), col("Note")], rows)]}
    return dict(status="done", gpuHours=18.5,
                progress="1,355 pages. 13.5 h prediction plus ~5 h lost to a mis-dated rescore."), res


def eb7_03():
    ms = []
    for p in glob.glob(os.path.join(RUNS, "*", "metrics.json")):
        m = jload(p)
        if m and m.get("experiment") == "E-B7-03" and not m.get("smoke"):
            ms.append(m)
    if not ms:
        return dict(status="idle", gpuHours=None, progress="Not run."), None
    gh = sum(m.get("gpu_hours") or 0 for m in ms)
    mp = lambda m: get(m, "scores|mapped|coco-map")
    zs_names = {"docling-heron": "Docling Heron", "paddleocr-vl": "PaddleOCR-VL",
                "aryn-deformable-detr": "Aryn Deformable-DETR", "doclayout-yolo": "DocLayout-YOLO"}
    rows = []
    for meth, lab in zs_names.items():
        cells = ["Zero-shot: " + lab]
        for ds in ("horae-lsv2", "textbite"):
            v = [mp(m) for m in ms if m.get("kind") == "zeroshot" and m.get("method") == meth and m.get("dataset") == ds]
            v = [x for x in v if x is not None]
            st = [m.get("status") for m in ms if m.get("kind") == "zeroshot" and m.get("method") == meth and m.get("dataset") == ds]
            cells.append(num(v[0], "{:.1f}") if v else ("dropped" if "failed" in st else "—"))
        rows.append(row(cells))
    pages = {}
    for size, lab in (("n10", "10 pages (3 draws)"), ("n50", "50 pages (3 draws)"), ("all", "all pages")):
        cells = ["Fine-tuned DocLayout-YOLO, " + lab]
        for ds in ("horae-lsv2", "textbite"):
            sel = [m for m in ms if m.get("kind") == "finetune" and m.get("train_size") == size and m.get("dataset") == ds and mp(m) is not None]
            v = [mp(m) for m in sel]
            if size == "all" and sel:
                pages[ds] = sel[0].get("train_pages")
            if not v:
                cells.append("—")
            elif len(v) == 1:
                cells.append(num(v[0], "{:.1f}"))
            else:
                cells.append("{:.1f} [{:.1f}–{:.1f}]".format(sum(v) / len(v), min(v), max(v)))
        rows.append(row(cells, best=size == "all"))
    done = sum(1 for m in ms if m.get("status") == "done")
    res = {"title": "Modern detectors on historical pages (mapped-class mAP, %)",
           "tables": [table([col("Model"), col("HORAE-LSv2", 1), col("TextBite", 1)], rows)],
           "note": "No published number exists for this setting. Training ran at ~18 img/s, a third of the 55 img/s the pack assumed."}
    return dict(status="done", gpuHours=gh,
                progress="{} of 22 runs. PaddleOCR-VL on TextBite dropped (too slow).".format(done)), res


def eb5_03():
    rs = dict(runs("*-tatr-*"))
    if not any(rs.values()):
        return dict(status="idle", gpuHours=None, progress="Not run."), None
    gh = sum((m or {}).get("gpu_hours") or 0 for m in rs.values())
    det = []
    for n, lab in (("tatr-det-pub1m-glosat", "Zero-shot (PubTables-1M)"), ("tatr-det-ft-glosat", "Fine-tuned on GloSAT")):
        m = next((v for k, v in rs.items() if k.endswith(n)), None)
        if m:
            det.append(row([lab, num(m.get("coco-map"), "{:.1f}"), num(m.get("coco-map-50"), "{:.1f}"),
                            num(get(m, "glosat_protocol|table_iou0.5|table|f1"), "{:.3f}")], best="ft" in n))
    st = []
    for n, lab in (("tatr-str-v1.0-glosat", "v1.0 zero-shot"), ("tatr-str-v1.1-all-glosat", "v1.1-all zero-shot"),
                   ("tatr-str-v1.1-pub-glosat", "v1.1-pub zero-shot"), ("tatr-str-v1.1-fin-glosat", "v1.1-fin zero-shot"),
                   ("tatr-str-ft-v1.1-all-glosat", "v1.1-all fine-tuned")):
        m = next((v for k, v in rs.items() if k.endswith(n)), None)
        if m:
            c = m.get("coarse") or {}
            st.append(row([lab, num(m.get("grits-top"), "{:.3f}"), num(m.get("grits-loc"), "{:.3f}"),
                           num(c.get("grits-top"), "{:.3f}"), num(c.get("grits-loc"), "{:.3f}")], best="ft" in n))
    tables = []
    if det:
        tables.append(table([col("Detection (129 pages, 177 tables)"), col("COCO mAP", 1), col("mAP@.5", 1), col("GloSAT F1 @ IoU .5", 1)], det))
    if st:
        tables.append(table([col("Structure (GT crops)"), col("Fine: Top", 1), col("Fine: Loc", 1), col("Coarse: Top", 1), col("Coarse: Loc", 1)], st))
    res = {"title": "Table Transformer on GloSAT", "tables": tables,
           "note": "GriTS, 1.0 is perfect. Train and test share the same 9 archives, so the fine-tuned scores likely overstate transfer to unseen archives."}
    return dict(status="done", gpuHours=gh, progress="{} runs scored.".format(sum(1 for v in rs.values() if v))), res


def eb7_04(live, procs):
    rs = [(n, m) for n, m in runs("*-e-b7-04-*")]
    done = [(n, m) for n, m in rs if m]
    # jobs_all.tsv = run.sh's jobs.tsv plus the U-Net claim lanes (jobs_unet_gpu*.tsv); jobs.tsv alone
    # holds only the kraken lane, so it undercounts GPU hours once the U-Net lanes ran.
    summ = os.path.join(RUNS, "20261129-experimenter-e-b7-04-summary")
    jobs = os.path.join(summ, "jobs_all.tsv")
    if not os.path.exists(jobs):
        jobs = os.path.join(summ, "jobs.tsv")
    secs = []
    if os.path.exists(jobs):
        for line in open(jobs).read().splitlines()[1:]:
            p = line.split("\t")
            if len(p) >= 5 and p[3] == "ok" and p[4].isdigit():
                secs.append(int(p[4]))
    kr_done = sum(1 for n, _ in done if "-kraken" in n)
    un_done = sum(1 for n, _ in done if "-unet" in n)
    running = [n for n, m in rs if not m]
    gh = sum(secs) / 3600 if secs else None
    kr_secs = [s for s in secs if s > 600]
    eta = None
    if "E-B7-04" in live and kr_secs:
        left = max(0, 15 - sum(1 for n, _ in done if "-kraken-" in n))
        eta = (dt.datetime.now() + dt.timedelta(seconds=left * sum(kr_secs) / len(kr_secs))).strftime("%H:%M")
    weights = os.path.exists(os.path.join(DATA, "_weights", "smp-resnet34-imagenet", "model.safetensors"))
    prog = "Kraken: {} of 18 jobs done".format(kr_done)
    if running:
        prog += ", {} running".format(len(running))
    if eta:
        prog += ", finish ~" + eta
    prog += ". U-Net: {} of 15 done".format(un_done)
    if not weights and un_done == 0:
        prog += "; waiting for the ImageNet weights file."
    else:
        prog += "."
    rows = []
    for n, m in done:
        mm = re.search(r"e-b7-04-(kraken0|kraken|unet)-([a-z0-9]+)-n(\d+)-s(\d+)", n)
        if not mm:
            continue
        meth, ms_, pg, sd = mm.groups()
        lab = {"kraken0": "Kraken, no training", "kraken": "Kraken", "unet": "U-Net"}[meth]
        if meth != "kraken0":
            lab += ", {} pages, seed {}".format(pg, sd)
        rows.append(row([ms_.upper(), lab, num(get(m, "regions|test|official_mean_iu_avg_over_pages"), "{:.3f}"),
                         num(get(m, "lines|test|region_filtered|F"), "{:.3f}"),
                         num(get(m, "timing|train_gpu_hours"), "{:.2f}")]))
    for n in running:
        mm = re.search(r"e-b7-04-(kraken0|kraken|unet)-([a-z0-9]+)-n(\d+)-s(\d+)", n)
        if mm:
            meth, ms_, pg, sd = mm.groups()
            rows.append(row([ms_.upper(), "{}, {} pages, seed {}".format(meth.capitalize(), pg, sd), "running", "", ""]))
    status = "running" if "E-B7-04" in live else ("done" if kr_done + un_done >= 33 else ("waiting" if done else "idle"))
    res = {"title": "Few-page adaptation on DIVA-HisDB", "live": status == "running",
           "tables": [table([col("Manuscript"), col("Run"), col("Region mean IU", 1), col("Baseline F (in GT regions)", 1), col("Train GPU-h", 1)], rows)],
           "note": "Partial until all 33 runs finish. The U-Net runs start from ImageNet weights once the file is on disk."} if rows else None
    return dict(status=status, sub="waiting" if (not weights and un_done == 0) else None, gpuHours=gh, progress=prog,
                pct=round(100 * (kr_done + un_done) / 33)), res


def eb4_03(live):
    run = os.path.join(RUNS, "20261129-experimenter-reading-order-historical")
    m = jload(os.path.join(run, "metrics.json"))
    smoke = False
    if not m:
        sm = glob.glob(os.path.join(DATA, "_smoke_runs", "E-B4-03", "*", "metrics.json"))
        m = jload(sm[0]) if sm else None
        smoke = True
    log = os.path.join(DATA, "_preds", "E-B4-03", "20261129-experimenter-reading-order-historical", "pvl_shard0.log")
    n = tot = spp = None
    if os.path.exists(log):
        hits = re.findall(r"(\d+)/(\d+) pages, ([\d.]+) s/page", open(log, errors="ignore").read())
        if hits:
            n, tot, spp = int(hits[-1][0]), int(hits[-1][1]), float(hits[-1][2])
    running = "E-B4-03" in live
    gh = None
    if running:
        gh = live["E-B4-03"] / 3600 + 0.48
    elif m and not smoke:
        gh = (get(m, "runtime_s|paddleocr_vl_all_shards_wall") or 0) / 3600 + 0.48
    if running and n is not None:
        eta = (dt.datetime.now() + dt.timedelta(seconds=(tot - n) * spp)).strftime("%H:%M")
        prog = "PaddleOCR-VL page {} of {}, ~{:.0f} s/page. Finish ~{} (approved over 6 h).".format(n, tot, spp, eta)
        pct = round(100 * n / tot)
    elif not smoke:
        prog, pct = "Full run scored.", 100
    else:
        prog, pct = "Smoke test only.", None
    prog += " OCR-D and cBAD 2019 not downloaded yet." if not (os.path.isdir(os.path.join(DATA, "ocrd-layout-gt-dta", "raw")) and os.listdir(os.path.join(DATA, "ocrd-layout-gt-dta", "raw"))) else ""
    res = None
    if m:
        names = {"columns": "Columns rule", "xycut": "XY-cut", "naive": "Naive top-to-bottom",
                 "paddleocr-vl": "PaddleOCR-VL", "columns@pvl-matched": "Columns rule, PaddleOCR-VL's pages",
                 "naive@pvl-matched": "Naive, PaddleOCR-VL's pages"}
        tables = []
        for ds, d in (m.get("datasets") or {}).items():
            rows = []
            for k, lab in names.items():
                t = (d.get("methods") or {}).get(k)
                if t:
                    rows.append(row([lab, str(t.get("pages_scored", "")), num(t.get("kendall-tau"), "{:.3f}"),
                                     num(t.get("ro-edit-distance"), "{:.3f}"), num(t.get("exact-order-rate"), "{:.2f}")]))
            if rows:
                tables.append(table([col("Method"), col("Pages", 1), col("Kendall tau", 1), col("Order edit dist.", 1), col("Exact order", 1)], rows,
                                    caption=ds))
        res = {"title": "Reading order on historical pages" + (", smoke test only (20 pages)" if smoke else ""),
               "live": running, "tables": tables,
               "note": "PaddleOCR-VL matched only part of the ground-truth items, so compare it with the same-pages rows."
               + (" Full-run numbers replace this table when the 225-page run finishes." if smoke else "")}
    return dict(status="running" if running else ("done" if not smoke else "waiting"), gpuHours=gh, progress=prog, pct=pct), res


STATIC = {
    "E-B3-02": ("Kraken line segmentation, cBAD 2017", "0, 1, 3"),
    "E-B2-02": ("3 released detectors on DocLayNet", "0, 1, 3"),
    "E-B6-01": ("PaddleOCR-VL on OmniDocBench", "0, 1, 3"),
    "E-B7-03": ("Modern detectors on HORAE and TextBite", "0, 1, 6"),
    "E-B5-03": ("Table Transformer on GloSAT", "1"),
    "E-B4-03": ("Reading order on historical pages", "0"),
    "E-B7-04": ("Few-page adaptation, DIVA-HisDB", "3"),
    "E-B2-04": ("Fine-tune YOLO and RT-DETRv2 on DocLayNet", "—"),
    "E-B3-05": ("Kraken text lines, 4 historical datasets", "—"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    a = ap.parse_args()
    procs = proc_table()
    live = live_packs(procs)
    now = dt.datetime.now().astimezone()
    packs, results = [], []
    collected = [
        ("E-B3-02", eb3_02()), ("E-B2-02", eb2_02()), ("E-B6-01", eb6_01()), ("E-B7-03", eb7_03()),
        ("E-B5-03", eb5_03()), ("E-B4-03", eb4_03(live)), ("E-B7-04", eb7_04(live, procs)),
    ]
    for pid, (p, r) in collected:
        what, g = STATIC[pid]
        p.update(id=pid, what=what, gpus=g)
        p["gpuHours"] = hours_label(p.get("gpuHours"))
        packs.append(p)
        if r:
            r["id"] = pid
            results.append(r)
    for pid, status, prog in (
        ("E-B2-04", "blocked", "Needs 30 GB DocLayNet and the RT-DETRv2 weights decision. Measured YOLO speed puts the 40-epoch run near 43 GPU-h, over the 40 h cap."),
        ("E-B3-05", "idle", "15–39 GPU-h estimated; cBAD 2019 and Muharaf runs need your OK (over 6 h each). Up to 38 GB disk."),
    ):
        what, g = STATIC[pid]
        if pid in live:
            status, prog = "running", "Running (started outside this snapshot's plan)."
        packs.append(dict(id=pid, what=what, gpus=g, status=status, gpuHours=0, progress=prog))
    total = sum(p["gpuHours"] or 0 for p in packs)
    snap = {
        "asOf": now.isoformat(timespec="seconds"),
        "asOfLabel": now.strftime("%a %d %b %Y, %H:%M %Z"),
        "packs": packs,
        "totals": {"gpuHours": round(total, 1),
                   "done": sum(1 for p in packs if p["status"] == "done"),
                   "running": sum(1 for p in packs if p["status"] == "running"),
                   "blocked": sum(1 for p in packs if p["status"] in ("blocked", "idle", "waiting")),
                   "count": len(packs)},
        "gpus": gpu_table(procs),
        "results": results,
    }
    s = json.dumps(snap, ensure_ascii=False, indent=1)
    if a.out:
        with open(a.out, "w") as f:
            f.write(s)
    else:
        print(s)


if __name__ == "__main__":
    main()
