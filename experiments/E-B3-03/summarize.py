#!/usr/bin/env python3
"""metrics.json and table.md for an E-B3-03 run folder (reads eval/orli_metric.json,
eval/orli_metric_sanity.json, eval/cbad_jar.json, eval/sanity.json, eval/timing.txt, eval/orli_metric_pages.tsv)."""
import argparse
import json
import re
from pathlib import Path

REPORTED = {"row": "r-0084", "P": 0.9378, "R": 0.9302, "F": 0.9340, "cov": 0.9406,
            "source": "https://arxiv.org/abs/2606.04166v1#Table 3 (Sec. 5.2, p. 13), row high-res base"}
ORLI_ROWS = {"Pages evaluated": "pages", "Avg predicted lines/page": "avg_pred_lines", "Avg GT lines/page": "avg_gt_lines",
             "Pages truncated (no EOS)": "truncated", "Detection Precision": "P", "Detection Recall": "R",
             "Detection F1": "F", "Spearman Footrule (norm)": "footrule", "Kendall Tau": "kendall_tau",
             "GT coverage (matched / GT)": "gt_coverage", "Pred coverage (matched / pred)": "pred_coverage"}


def parse_orli(path):
    if not path.is_file():
        return None
    txt = re.sub(r"\x1b\[[0-9;]*m", "", path.read_text(errors="replace"))
    out = {}
    for label, key in ORLI_ROWS.items():
        m = re.search(re.escape(label) + r"\s*[│|]\s*([^│|\n]+?)\s*[│|]", txt)
        if m:
            v = m.group(1).strip()
            try:
                out[key] = float(v) if "/" not in v else v
            except ValueError:
                out[key] = v
    return out or {"status": "no result table found"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--pages", type=int, required=True)
    a = ap.parse_args()
    R = Path(a.run)
    ev = R / "eval"
    om = json.loads((ev / "orli_metric.json").read_text()) if (ev / "orli_metric.json").is_file() else None
    orli = None
    if om:
        orli = {"P": om["precision"], "R": om["recall"], "F": om["f1"], "gt_coverage": om["gt_coverage"],
                "pred_coverage": om["pred_coverage"], "footrule": om["spearman_footrule"], "kendall_tau": om["kendall_tau"],
                "avg_pred_lines": om["avg_num_pred"], "avg_gt_lines": om["avg_num_gt"], "pages": om["num_pages"],
                "truncated": f"{om['truncated_pages']} / {om['num_pages']}"}
    otest = parse_orli(ev / "orli_test.txt")
    osan = json.loads((ev / "orli_metric_sanity.json").read_text()) if (ev / "orli_metric_sanity.json").is_file() else None
    jar = json.loads((ev / "cbad_jar.json").read_text()) if (ev / "cbad_jar.json").is_file() else None
    san = json.loads((ev / "sanity.json").read_text()) if (ev / "sanity.json").is_file() else None
    timing = {}
    if (ev / "timing.txt").is_file():
        for line in (ev / "timing.txt").read_text().split("\n"):
            for k, v in re.findall(r"(\w+)=([0-9.]+)(?=\s|$)", line):
                timing[k] = float(v)
    out = {"experiment": "E-B3-03", "method": "method/orli", "dataset": "dataset/cbad-2019", "split": "test",
           "pages": a.pages, "unit": "fraction", "reported": REPORTED,
           "orli_test_protocol": otest, "orli_metric_on_infer_predictions": orli, "orli_metric_sanity_gt_vs_gt_20_pages": osan, "transkribus_jar": jar, "sanity_gt_vs_gt_20_pages": san, "timing_seconds": timing}
    (R / "metrics.json").write_text(json.dumps(out, indent=2))
    t = ["# E-B3-03 — Orli base model on cBAD 2019 test, reproduced from released weights", "",
         f"Pages: {a.pages}.", "",
         "| scorer | P | R | F | note |", "| --- | ---: | ---: | ---: | --- |",
         f"| reported (paper, {REPORTED['row']}) | {REPORTED['P']:.4f} | {REPORTED['R']:.4f} | {REPORTED['F']:.4f} | `orli test` metric per README |"]
    if otest and "F" in otest:
        t.append(f"| **ours, `orli test` (paper protocol, README command)** | **{otest['P']:.4f}** | **{otest['R']:.4f}** | **{otest['F']:.4f}** | "
                 f"cov. {otest.get('gt_coverage', float('nan')):.4f} (reported {REPORTED['cov']:.4f}); pages without EOS {otest.get('truncated')}; "
                 f"{otest.get('avg_pred_lines', float('nan')):.1f} pred vs {otest.get('avg_gt_lines', float('nan')):.1f} GT lines/page |")
    if orli and "F" in orli:
        t.append(f"| ours, infer.py predictions, orli/metrics.py (1440x1920 frame, tol 10) | {orli['P']:.4f} | {orli['R']:.4f} | {orli['F']:.4f} | "
                 f"cov. {orli['gt_coverage']:.4f} (reported {REPORTED['cov']:.4f}); pages without EOS {orli['truncated']}; "
                 f"{orli['avg_pred_lines']:.1f} pred vs {orli['avg_gt_lines']:.1f} GT lines/page |")
    if jar and jar.get("F") is not None:
        t.append(f"| ours, Transkribus jar v0.1.3 (same predictions) | {jar['P']:.4f} | {jar['R']:.4f} | {jar['F']:.4f} | "
                 f"{jar['pages_loaded']}/{jar['pages_total']} pages, {jar['hypo_lines']} hyp. vs {jar['gt_lines']} GT lines |")
    t += ["", "For comparison, same pages and jar: kraken 7.2 blla stock model F 0.9181 (r-0205), fine-tuned on cBAD 2019 F 0.9152 (r-0203)."]
    (R / "table.md").write_text("\n".join(t) + "\n")
    print("\n".join(t))


if __name__ == "__main__":
    main()
