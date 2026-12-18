"""E-B6-02 OmniDocBench report: metrics.json and table.md in the run folder. Standard library only.

Reads, in --run-dir: layout_metrics_<model>.json and conversion_stats_<model>.json (run.sh TARGET=odb-score), and
layout_metrics_eb601-<parser>.json (E-B6-01 parser predictions re-scored on the same pages, run.sh TARGET=odb-score-eb601).
Reads <work>/<model>/per_page.jsonl and timings.jsonl for runtime, and the E-B6-01 run folders for their full-set numbers.
"""
import argparse
import json
import os
import statistics

MODELS = [("qwen", "Qwen2.5-VL-7B-Instruct"), ("internvl", "InternVL3-8B")]
EB601 = [("paddleocrvl", "PaddleOCR-VL (PP-DocLayoutV2)", "20261128-experimenter-paddleocrvl-omnidocbench", "r-0393"),
         ("glmocr", "GLM-OCR (PP-DocLayoutV3)", "20261210-experimenter-glm-ocr-omnidocbench", "r-0395"),
         ("mineru", "MinerU2.5 Stage I", "20261210-experimenter-mineru2-5-omnidocbench", "r-0397"),
         ("dots", "dots.ocr layout prompt", "20261211-experimenter-dots-ocr-omnidocbench", "r-0399")]
CLASSES = ["title", "text", "abandon", "figure", "figure_caption", "table", "table_caption", "table_footnote",
           "isolate_formula", "formula_caption"]


def pick(d):
    o = {"pages": d["pages"], "coco-map": d.get("bbox_mAP"), "coco-map-50": d.get("bbox_mAP_50"),
         "coco-map-75": d.get("bbox_mAP_75")}
    o["ap-per-class"] = {k[5:-10]: v for k, v in d.items() if k.startswith("bbox_") and k.endswith("_precision")}
    return o


def f3(v):
    return "–" if v is None else f"{100 * v:.1f}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--run-dir", required=True)
    p.add_argument("--work", required=True)
    p.add_argument("--kb-root", required=True)
    a = p.parse_args()
    rd = a.run_dir
    out = {"experiment": "E-B6-02", "dataset": "OmniDocBench v1.5", "unit": "fraction (0-1)", "models": {},
           "e_b6_01_same_pages": {}, "e_b6_01_full_1355": {}}
    for key, name in MODELS:
        f = os.path.join(rd, f"layout_metrics_{key}.json")
        if not os.path.exists(f):
            continue
        lay = json.load(open(f))
        conv = json.load(open(os.path.join(rd, f"conversion_stats_{key}.json")))
        rows = [json.loads(l) for l in open(os.path.join(a.work, key, "per_page.jsonl"))]
        secs = [r["seconds"] for r in rows if r["seconds"] is not None]
        toks = [r["n_new_tokens"] for r in rows if r["n_new_tokens"] is not None]
        tl = os.path.join(a.work, key, "timings.jsonl")
        peak = max((json.loads(l).get("peak_mem_mib") or 0 for l in open(tl)), default=None) if os.path.exists(tl) else None
        gs = os.path.join(a.work, key, "gpu_mem_samples.txt")
        gpk = max((int(x) for x in open(gs).read().split() if x.isdigit()), default=None) if os.path.exists(gs) else None
        ps = conv["parse_status"]
        lab_total = conv["label_in_list"] + conv["label_synonym"] + sum(conv["unknown_labels"].values())
        out["models"][key] = {
            "model": name,
            "layout": {"all": pick(lay["all"]), "by_data_source": {k: pick(v) for k, v in lay.get("by_data_source", {}).items()}},
            "parse": {"pages": conv["pages"], "status": ps, "parse_rate_strict": round(ps.get("ok", 0) / conv["pages"], 4),
                      "pages_with_boxes": sum(1 for r in rows if r["dets"] > 0), "hit_token_cap": conv["hit_token_cap"],
                      "label_in_list_rate": round(conv["label_in_list"] / max(1, lab_total), 4),
                      "unknown_labels": conv["unknown_labels"], "synonyms": conv["synonym_counts"],
                      "box_fixes": conv["box_fixes"], "dropped_duplicate": conv["dropped_duplicate"]},
            "boxes_per_page": {"median": statistics.median([r["dets"] for r in rows]),
                               "mean": round(conv["boxes_out"] / conv["pages"], 2)},
            "runtime": {"gpu_seconds_total": round(sum(secs), 1), "s_per_page_mean": round(sum(secs) / len(secs), 2),
                        "s_per_page_median": round(statistics.median(secs), 2), "new_tokens_median": statistics.median(toks),
                        "peak_torch_reserved_mib": peak, "peak_gpu_used_mib_nvidia_smi": gpk},
            "conversion": {k: conv[k] for k in ("pages", "pages_without_raw", "size_equal", "size_swapped", "size_other",
                                                "boxes_parsed", "boxes_out")},
        }
    for key, name, run, rid in EB601:
        f = os.path.join(rd, f"layout_metrics_eb601-{key}.json")
        if os.path.exists(f):
            out["e_b6_01_same_pages"][key] = {"parser": name, **pick(json.load(open(f))["all"])}
        m = os.path.join(a.kb_root, "runs", run, "metrics.json")
        if os.path.exists(m):
            out["e_b6_01_full_1355"][key] = {"parser": name, "run": f"runs/{run}", "result_id_map": rid,
                                             **json.load(open(m))["layout"]["all"]}
    pages = next(iter(out["models"].values()))["layout"]["all"]["pages"] if out["models"] else None
    L = ["# E-B6-02: grounding prompt on general VLMs, OmniDocBench v1.5 layout", "",
         f"Official toolkit v1_5 (59b103c4) detection_eval, COCODet; values in % (fractions x 100). Pages scored: {pages}. "
         "VLM boxes all have score 1.0 (no confidence), like MinerU2.5 and dots.ocr; PaddleOCR-VL and GLM-OCR keep detector scores. "
         "'order score' rows: same boxes, score 1/(1+output index) (sensitivity only).", "",
         "## Layout mAP and per-class AP (same pages)", "",
         "| Method | mAP | AP50 | AP75 | " + " | ".join(CLASSES) + " |", "| --- |" + " ---: |" * (3 + len(CLASSES))]
    for key, name in MODELS:
        if key in out["models"]:
            m = out["models"][key]["layout"]["all"]
            L.append(f"| **{name}** (E-B6-02) | {f3(m['coco-map'])} | {f3(m['coco-map-50'])} | {f3(m['coco-map-75'])} | "
                     + " | ".join(f3(m["ap-per-class"].get(c)) for c in CLASSES) + " |")
    for key, name in MODELS:
        f = os.path.join(rd, f"layout_metrics_{key}-order.json")
        if os.path.exists(f):
            m = pick(json.load(open(f))["all"])
            out.setdefault("sensitivity_order_score", {})[key] = m
            L.append(f"| {name}, order score (sensitivity) | {f3(m['coco-map'])} | {f3(m['coco-map-50'])} | {f3(m['coco-map-75'])} | "
                     + " | ".join(f3(m["ap-per-class"].get(c)) for c in CLASSES) + " |")
    same = out["e_b6_01_same_pages"] or {}
    src = same if same else {k: v for k, v in out["e_b6_01_full_1355"].items()}
    for key, name, run, rid in EB601:
        if key in src:
            m = src[key]
            tag = "E-B6-01, same pages" if same else "E-B6-01, all 1355 pages"
            L.append(f"| {name} ({tag}) | {f3(m['coco-map'])} | {f3(m['coco-map-50'])} | {f3(m['coco-map-75'])} | "
                     + " | ".join(f3(m["ap-per-class"].get(c)) for c in CLASSES) + " |")
    if same:
        L += ["", "E-B6-01 parsers on all 1355 pages (results.csv rows r-0393 to r-0400), for reference:", "",
              "| Parser | mAP | AP50 |", "| --- | ---: | ---: |"]
        for key, name, run, rid in EB601:
            if key in out["e_b6_01_full_1355"]:
                m = out["e_b6_01_full_1355"][key]
                L.append(f"| {name} | {f3(m['coco-map'])} | {f3(m['coco-map-50'])} |")
    L += ["", "## Parsing and runtime", "",
          "| Model | Pages | ok | salvaged | empty | unparsable / error | Hit token cap | Labels in list | Boxes / page (median) | mean | s / page (mean) | GPU-s total | Peak MiB |",
          "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for key, name in MODELS:
        if key in out["models"]:
            m = out["models"][key]; ps = m["parse"]["status"]
            L.append(f"| {name} | {m['parse']['pages']} | {ps.get('ok', 0)} | {ps.get('salvaged', 0)} | {ps.get('empty', 0)} | "
                     f"{ps.get('unparsable', 0) + ps.get('error', 0)} | {m['parse']['hit_token_cap']} | "
                     f"{m['parse']['label_in_list_rate']:.1%} | {m['boxes_per_page']['median']} | {m['boxes_per_page']['mean']} | "
                     f"{m['runtime']['s_per_page_mean']} | {m['runtime']['gpu_seconds_total']} | {m['runtime']['peak_gpu_used_mib_nvidia_smi']} |")
    L += ["", "## mAP by data_source", "", "| Model | " + " | ".join(
        sorted(next(iter(out["models"].values()))["layout"]["by_data_source"])) + " |" if out["models"] else ""]
    if out["models"]:
        srcs = sorted(next(iter(out["models"].values()))["layout"]["by_data_source"])
        L.append("| --- |" + " ---: |" * len(srcs))
        for key, name in MODELS:
            if key in out["models"]:
                b = out["models"][key]["layout"]["by_data_source"]
                L.append(f"| {name} | " + " | ".join(f"{f3(b[s]['coco-map'])} ({b[s]['pages']})" for s in srcs) + " |")
    open(os.path.join(rd, "table.md"), "w").write("\n".join(L) + "\n")
    json.dump(out, open(os.path.join(rd, "metrics.json"), "w"), indent=2, ensure_ascii=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
