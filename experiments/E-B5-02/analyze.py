"""E-B5-02 analysis: agreement between TEDS and GriTS per table (per_table.jsonl from teds_vs_grits.py).

Writes metrics.json and table.md into the run folder, and disagreements.jsonl (top cases, ids only).
Correlations: scipy.stats spearmanr and kendalltau (tau-b, handles the many ties at 1.0); 95% CIs from
1,000 bootstrap resamples of tables (seed 0) for Spearman, and for Kendall on a 5,000-table resample.
"""
import argparse
import json
import os

import numpy as np
from scipy import stats

PAIRS = [("teds", "grits_con"), ("teds_struct", "grits_top"), ("teds", "grits_top"),
         ("teds_struct", "grits_con"), ("teds", "grits_loc"), ("teds_struct", "grits_loc"),
         ("teds", "teds_struct"), ("grits_top", "grits_con")]


def boot_ci(x, y, fn, n_boot=1000, sub=None, seed=0):
    rng = np.random.default_rng(seed)
    n = len(x)
    vals = []
    for _ in range(n_boot):
        idx = rng.integers(0, n, size=sub or n)
        vals.append(fn(x[idx], y[idx])[0])
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-table", required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--top", type=int, default=8)
    a = ap.parse_args()
    rows = [json.loads(l) for l in open(a.per_table)]
    n = len(rows)
    col = lambda k: np.array([r[k] for r in rows], dtype=float)
    M = {"experiment": "E-B5-02", "num_tables": n}
    groups = {"all": np.ones(n, bool), "simple": col("num_spanning_cells") == 0, "complex": col("num_spanning_cells") > 0}
    M["means"] = {g: {k: float(col(k)[m].mean()) for k in ["teds", "teds_struct", "grits_top", "grits_con", "grits_loc", "acc_con"]}
                  | {"num_tables": int(m.sum())} for g, m in groups.items()}
    M["share_equal_1"] = {k: float((col(k) >= 1 - 1e-12).mean()) for k in ["teds", "teds_struct", "grits_top", "grits_con"]}
    corr = {}
    for x, y in PAIRS:
        for g, m in groups.items():
            xv, yv = col(x)[m], col(y)[m]
            s = stats.spearmanr(xv, yv)
            k = stats.kendalltau(xv, yv)
            p = stats.pearsonr(xv, yv)
            d = {"spearman": float(s.statistic), "kendall_tau_b": float(k.statistic), "pearson": float(p.statistic),
                 "n": int(m.sum())}
            if g == "all" and (x, y) in PAIRS[:2]:
                d["spearman_ci95"] = boot_ci(xv, yv, lambda u, v: (stats.spearmanr(u, v).statistic,))
                d["kendall_ci95"] = boot_ci(xv, yv, lambda u, v: (stats.kendalltau(u, v).statistic,), n_boot=200, sub=5000)
            # same on tables where at least one of the two is below 1 (drops the shared ceiling)
            mm = m & ((col(x) < 1 - 1e-12) | (col(y) < 1 - 1e-12))
            if mm.sum() > 10:
                d["excluding_both_perfect"] = {"n": int(mm.sum()),
                                               "spearman": float(stats.spearmanr(col(x)[mm], col(y)[mm]).statistic),
                                               "kendall_tau_b": float(stats.kendalltau(col(x)[mm], col(y)[mm]).statistic)}
            corr[f"{x}~{y}|{g}"] = d
    M["correlations"] = corr

    # Disagreement: difference of the two scores and of their percentile ranks.
    def rank_pct(v):
        return stats.rankdata(v) / len(v)
    dis = {}
    gt_hdr_err = np.array([0.0] * n)
    for x, y in [("teds", "grits_con"), ("teds_struct", "grits_top")]:
        diff = col(x) - col(y)
        rdiff = rank_pct(col(x)) - rank_pct(col(y))
        dis[f"{x}-{y}"] = {"mean_diff": float(diff.mean()), "share_abs_diff_gt_0.05": float((abs(diff) > 0.05).mean()),
                           "share_abs_diff_gt_0.10": float((abs(diff) > 0.10).mean()),
                           "share_rank_diff_gt_0.25": float((abs(rdiff) > 0.25).mean())}
    # Error types (from grid shapes): row count wrong only, column count wrong only, both, neither
    rows_wrong = col("pred_rows") != col("gt_rows")
    cols_wrong = col("pred_cols") != col("gt_cols")
    hdr_wrong = col("pred_header_rows") != col("gt_header_rows")
    types = {"rows_only": rows_wrong & ~cols_wrong, "cols_only": cols_wrong & ~rows_wrong,
             "rows_and_cols": rows_wrong & cols_wrong, "same_shape": ~rows_wrong & ~cols_wrong,
             "same_shape_header_rows_differ": ~rows_wrong & ~cols_wrong & hdr_wrong,
             "same_shape_same_header_rows": ~rows_wrong & ~cols_wrong & ~hdr_wrong}
    by_type = {}
    for t, m in types.items():
        if m.sum() == 0:
            continue
        by_type[t] = {"n": int(m.sum()), **{k: float(col(k)[m].mean()) for k in ["teds", "teds_struct", "grits_top", "grits_con"]},
                      "mean_teds_minus_grits_con": float((col("teds") - col("grits_con"))[m].mean()),
                      "mean_teds_struct_minus_grits_top": float((col("teds_struct") - col("grits_top"))[m].mean())}
    # one missing/extra row vs one missing/extra column, same everything else: the GriTS paper's row/column asymmetry
    one_row = (abs(col("pred_rows") - col("gt_rows")) == 1) & ~cols_wrong
    one_col = (abs(col("pred_cols") - col("gt_cols")) == 1) & ~rows_wrong
    for t, m in {"exactly_one_row_off": one_row, "exactly_one_col_off": one_col}.items():
        if m.sum():
            rel_loss = lambda k: float(np.mean(1 - col(k)[m]))
            by_type[t] = {"n": int(m.sum()), "mean_loss_teds_struct": rel_loss("teds_struct"),
                          "mean_loss_grits_top": rel_loss("grits_top"), "mean_loss_teds": rel_loss("teds"),
                          "mean_loss_grits_con": rel_loss("grits_con"),
                          "loss_ratio_teds_struct_over_grits_top": rel_loss("teds_struct") / max(rel_loss("grits_top"), 1e-12)}
    dis["by_error_type"] = by_type
    # perfect under one metric, not under the other
    eq1 = lambda k: col(k) >= 1 - 1e-12
    dis["grits_top_1_teds_struct_lt_1"] = int((eq1("grits_top") & ~eq1("teds_struct")).sum())
    dis["teds_struct_1_grits_top_lt_1"] = int((eq1("teds_struct") & ~eq1("grits_top")).sum())
    dis["grits_con_1_teds_lt_1"] = int((eq1("grits_con") & ~eq1("teds")).sum())
    dis["teds_1_grits_con_lt_1"] = int((eq1("teds") & ~eq1("grits_con")).sum())
    M["disagreement"] = dis

    # Examples: largest TEDS - GriTS_Con gaps in both directions, and largest struct gaps
    keep = ["id", "teds", "grits_con", "teds_struct", "grits_top", "grits_loc", "gt_rows", "gt_cols", "pred_rows",
            "pred_cols", "gt_cells", "pred_cells", "num_spanning_cells", "gt_header_rows", "pred_header_rows"]
    ex = {}
    for x, y in [("teds", "grits_con"), ("teds_struct", "grits_top")]:
        diff = col(x) - col(y)
        order = np.argsort(diff)
        ex[f"{x}_much_lower_than_{y}"] = [{k: rows[i][k] for k in keep} for i in order[:a.top] if diff[i] < 0]
        ex[f"{x}_much_higher_than_{y}"] = [{k: rows[i][k] for k in keep} for i in order[::-1][:a.top] if diff[i] > 0]
    M["examples"] = ex
    json.dump(M, open(os.path.join(a.run, "metrics.json"), "w"), indent=1)

    L = [f"# E-B5-02: TEDS vs GriTS per table, E-B5-01 structure predictions ({n} PubTables-1M test tables)", "",
         "| Tables | n | TEDS | TEDS-Struct | GriTS_Top | GriTS_Con | GriTS_Loc | AccCon |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for g in ["simple", "complex", "all"]:
        mm = M["means"][g]
        L.append(f"| {g} | {mm['num_tables']} | {mm['teds']:.4f} | {mm['teds_struct']:.4f} | {mm['grits_top']:.4f} | "
                 f"{mm['grits_con']:.4f} | {mm['grits_loc']:.4f} | {mm['acc_con']:.4f} |")
    L += ["", "| Pair | Tables | Spearman | Kendall tau-b | Pearson | Spearman / Kendall without tables perfect on both |",
          "| --- | --- | --- | --- | --- | --- |"]
    for key, d in corr.items():
        pair, g = key.split("|")
        e = d.get("excluding_both_perfect")
        ci = f" [{d['spearman_ci95'][0]:.3f}, {d['spearman_ci95'][1]:.3f}]" if "spearman_ci95" in d else ""
        ex_txt = "" if not e else "{:.3f} / {:.3f} (n={})".format(e["spearman"], e["kendall_tau_b"], e["n"])
        L.append(f"| {pair.replace('~', ' vs ')} | {g} ({d['n']}) | {d['spearman']:.3f}{ci} | {d['kendall_tau_b']:.3f} | "
                 f"{d['pearson']:.3f} | {ex_txt} |")
    L += ["", "| Error type (predicted grid shape vs GT) | n | TEDS | GriTS_Con | TEDS-Struct | GriTS_Top |", "| --- | --- | --- | --- | --- | --- |"]
    for t, d in by_type.items():
        if "teds" in d:
            L.append(f"| {t} | {d['n']} | {d['teds']:.4f} | {d['grits_con']:.4f} | {d['teds_struct']:.4f} | {d['grits_top']:.4f} |")
    for t in ["exactly_one_row_off", "exactly_one_col_off"]:
        if t in by_type:
            d = by_type[t]
            L.append(f"| {t}: mean loss (1 - score) | {d['n']} | {d['mean_loss_teds']:.4f} | {d['mean_loss_grits_con']:.4f} | "
                     f"{d['mean_loss_teds_struct']:.4f} | {d['mean_loss_grits_top']:.4f} |")
    L += ["", "Largest disagreements (table id, no content):", "",
          "| Case | Table id | TEDS | GriTS_Con | TEDS-Struct | GriTS_Top | GT rows x cols | Pred rows x cols | GT cells | Pred cells | GT spanning | Header rows GT / pred |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for case, lst in ex.items():
        for r in lst[:4]:
            L.append(f"| {case} | {r['id']} | {r['teds']:.3f} | {r['grits_con']:.3f} | {r['teds_struct']:.3f} | {r['grits_top']:.3f} | "
                     f"{r['gt_rows']}x{r['gt_cols']} | {r['pred_rows']}x{r['pred_cols']} | {r['gt_cells']} | {r['pred_cells']} | {int(r['num_spanning_cells'])} | {r['gt_header_rows']} / {r['pred_header_rows']} |")
    open(os.path.join(a.run, "table.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
