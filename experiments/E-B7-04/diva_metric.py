#!/usr/bin/env python3
"""Numpy port of the DIVA LayoutAnalysisEvaluator pixel metric (E-B7-04).

Ported from https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator at commit
87a11ede232f8fb490401a382b8764697b65ea8d, file src/main/java/ch/unifr/LayoutAnalysisEvaluator.java:
  * classes are the bits of the BLUE channel; the number of classes is the position of
    the most significant bit of the largest blue value in the GT, plus one
    (getLargestClassLocation / findPositionOfMSB);
  * a GT pixel is a boundary pixel when bit 7 of the RED channel is set (isBoundary:
    (rgb >> 23) & 1);
  * on a boundary pixel the GT background bit is forced on, and if the prediction shares
    at least one label with the GT, all GT labels are pasted onto the prediction
    (evaluateImages, "Pre-process the vectors to account for boundaries");
  * per class: IU = TP/(TP+FN+FP), P = TP/(TP+FP), R = TP/(TP+FN), F1 = 2TP/(2TP+FN+FP);
    "Mean IU" is the mean over classes (evaluation[2]); mean() calls weightedMean(),
    which SKIPS classes whose value is NaN (0/0, e.g. no decoration in GT or prediction);
    class frequencies are (TP+FN)/sum(TP+FN) (classFrequencies).
  * Java builds the class vectors from getRGB(x, y) >> c for c < n_classes, i.e. from
    the low bits of the BLUE byte, after drawing both images into TYPE_3BYTE_BGR.

The OFFICIAL numbers of this pack always come from the Java tool. This port exists to
(a) give per-class values with more than the two decimals the tool prints,
(b) pool confusion counts over all test pages, and (c) score the low-resolution
validation pass inside unet_train.py. run.sh cross-checks the port against the tool on
every page (|port - tool| <= 1e-4 on "Mean IU").

Class index order (bit position): 0 background, 1 comment, 2 decoration, 3 main text
(DIVA_Layout_Analysis_Evaluator README.md, "Ground Truth Format").

Only numpy is required, so both the kraken venv and the U-Net venv can import it.
"""
import math

import numpy as np

CLASS_NAMES = ["background", "comment", "decoration", "maintext"]
BITS = {"background": 0x01, "comment": 0x02, "decoration": 0x04, "maintext": 0x08}


def n_classes_from_gt(gt_rgb):
    """findPositionOfMSB(max blue) + 1, as in getLargestClassLocation."""
    mx = int(gt_rgb[..., 2].max())
    if mx <= 0:
        return 1  # Java: findPositionOfMSB(0) returns 0 -> 1 class
    return mx.bit_length()


def confusion(gt_rgb, pred_rgb, n_classes=None):
    """Return dict with tp, fn, fp, tn (arrays over classes), hamming loss sum, exact matches, N."""
    assert gt_rgb.shape == pred_rgb.shape, f"size mismatch {gt_rgb.shape} vs {pred_rgb.shape}"
    nb = n_classes if n_classes is not None else n_classes_from_gt(gt_rgb)
    gb = gt_rgb[..., 2].astype(np.uint16)
    pb = pred_rgb[..., 2].astype(np.uint16)
    boundary = ((gt_rgb[..., 0].astype(np.uint16) >> 7) & 1).astype(bool)
    g = np.stack([((gb >> c) & 1).astype(bool) for c in range(nb)], axis=0)
    p = np.stack([((pb >> c) & 1).astype(bool) for c in range(nb)], axis=0)
    # boundary rule
    g[0] |= boundary
    share = (g & p).any(axis=0) & boundary
    p = np.where(share[None], p | g, p)
    tp = (g & p).reshape(nb, -1).sum(1).astype(np.float64)
    fn = (g & ~p).reshape(nb, -1).sum(1).astype(np.float64)
    fp = (~g & p).reshape(nb, -1).sum(1).astype(np.float64)
    tn = (~g & ~p).reshape(nb, -1).sum(1).astype(np.float64)
    diff = (g != p).sum(0)
    return {"tp": tp, "fn": fn, "fp": fp, "tn": tn,
            "hamming_sum": float((diff / nb).sum()), "exact": float((diff == 0).sum()),
            "N": float(g.shape[1] * g.shape[2]), "n_classes": nb}


def _div(a, b):
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(b > 0, a / np.where(b > 0, b, 1), np.nan)


def scores(cm):
    """Per-class and summary scores from a confusion dict (one page or pooled)."""
    tp, fn, fp = cm["tp"], cm["fn"], cm["fp"]
    iu = _div(tp, tp + fn + fp)
    pr = _div(tp, tp + fp)
    rc = _div(tp, tp + fn)
    f1 = _div(2 * tp, 2 * tp + fn + fp)
    freq = _div(tp + fn, np.full_like(tp, (tp + fn).sum()))
    def wmean(x, w):  # Java weightedMean(): classes whose value is NaN are skipped
        ok = ~np.isnan(x) & ~np.isnan(w)
        tw = float(np.sum(w[ok]))
        return float(np.sum(x[ok] * w[ok]) / tw) if tw > 0 else float("nan")
    def mean(x):  # Java mean() = weightedMean with weights 1
        return wmean(x, np.ones_like(x))
    def fwmean(x):
        return wmean(x, freq)
    out = {
        "exact_match": cm["exact"] / cm["N"],
        "hamming_score": 1.0 - cm["hamming_sum"] / cm["N"],
        "mean_iu": mean(iu), "freq_weighted_iu": fwmean(iu),
        "mean_f1": mean(f1), "mean_precision": mean(pr), "mean_recall": mean(rc),
        "per_class": {},
    }
    for c in range(len(tp)):
        name = CLASS_NAMES[c] if c < len(CLASS_NAMES) else f"bit{c}"
        out["per_class"][name] = {"iu": _f(iu[c]), "f1": _f(f1[c]), "precision": _f(pr[c]),
                                  "recall": _f(rc[c]), "freq": _f(freq[c]),
                                  "tp": int(tp[c]), "fn": int(fn[c]), "fp": int(fp[c])}
    out.update(freq_weighted_f1=fwmean(f1), freq_weighted_precision=fwmean(pr), freq_weighted_recall=fwmean(rc))
    for k in ("mean_iu", "freq_weighted_iu", "mean_f1", "mean_precision", "mean_recall",
              "freq_weighted_f1", "freq_weighted_precision", "freq_weighted_recall"):
        out[k] = _f(out[k])
    return out


def _f(x):
    x = float(x)
    return None if math.isnan(x) else x


def add(a, b):
    """Pool two confusion dicts (same number of classes required)."""
    if a is None:
        return {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in b.items()}
    if a["n_classes"] != b["n_classes"]:
        nb = max(a["n_classes"], b["n_classes"])
        for d in (a, b):
            for k in ("tp", "fn", "fp", "tn"):
                if len(d[k]) < nb:
                    d[k] = np.concatenate([d[k], np.zeros(nb - len(d[k]))])
            d["n_classes"] = nb
    out = {k: a[k] + b[k] for k in ("tp", "fn", "fp", "tn")}
    out.update(hamming_sum=a["hamming_sum"] + b["hamming_sum"], exact=a["exact"] + b["exact"],
               N=a["N"] + b["N"], n_classes=a["n_classes"])
    return out


def bits_to_rgb(bits):
    """uint8 class-bit map (H, W) -> RGB array with the bits in BLUE, background 0x01 where empty."""
    b = bits.astype(np.uint8).copy()
    b[b == 0] = BITS["background"]
    rgb = np.zeros(b.shape + (3,), dtype=np.uint8)
    rgb[..., 2] = b
    return rgb
