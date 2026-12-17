"""Region-level scoring of a page segmentation against reference regions, on foreground pixels.

Used by E-B0-02 (PRImA ground truth) and E-B0-04 (PDF vector text blocks as reference).

Inputs per page:
  fg        bool H x W, the foreground (ink) pixels; all pixel counts below are counts of fg pixels
  refs      list of reference polygons ([[x, y], ...]), the regions to find
  dontcare  bool H x W or None: a prediction with at least IGNORE_SHARE of its fg pixels in here and
            no significant overlap with any reference is ignored (neither true nor false), e.g. a
            block on a picture when only text is scored
  preds     list of predicted polygons

Definitions (README of E-B0-02 has the reasoning and sources):
  C[j, i]   fg pixels in prediction j and reference i          (also A[j, i]: all pixels, for area IoU)
  (a) pixel view  P_pix = sum_j max_i C[j,i] / sum_j |P_j|,  R_pix = sum_i max_j C[j,i] / sum_i |G_i|
                  (each prediction credited with its best reference and vice versa, so merges cost
                  precision and splits cost recall), F1 of the two; mIoU = mean over references of
                  the best fg IoU; coverage = share of reference fg inside any kept prediction
  (b) object view one-to-one greedy matching on fg IoU >= 0.5 (also area IoU >= 0.5): TP, P, R, F1
  (c) significant overlap  C[j,i] >= SIG_SHARE * min(|P_j|, |G_i|)
      split  = reference with significant overlap with >= 2 predictions (over-segmentation)
      merge  = prediction with significant overlap with >= 2 references (under-segmentation);
               merged_refs = references in at least one merge;
               side_merge = a merge that joins two references lying side by side (their y ranges
               overlap and their x ranges overlap by under half the narrower width), our stand-in
               for Clausner et al.'s non-allowable merge across columns
      missed = reference with under SIG_SHARE of its fg inside kept predictions
      false  = kept prediction with no significant overlap with any reference
"""
from __future__ import annotations

import cv2
import numpy as np

IGNORE_SHARE = 0.5
SIG_SHARE = 0.1
IOU_MATCH = 0.5


def _bbox(poly, W, H):
    p = np.asarray(poly, np.int64).reshape(-1, 2)
    x0, y0 = np.maximum(p.min(0), 0)
    x1, y1 = np.minimum(p.max(0) + 1, [W, H])
    return int(x0), int(y0), int(x1), int(y1)


def _mask(poly, box):
    x0, y0, x1, y1 = box
    m = np.zeros((max(y1 - y0, 0), max(x1 - x0, 0)), np.uint8)
    if m.size:
        p = np.asarray(poly, np.int32).reshape(-1, 1, 2) - np.array([x0, y0], np.int32)
        cv2.fillPoly(m, [p], 1)
    return m.astype(bool)


def ref_labels(refs, H, W):
    """Label map of the references (index + 1, 0 = none); later polygons win where they overlap.
    Returns labels, number of pixels covered by two or more references."""
    lab = np.zeros((H, W), np.int32)
    cnt = np.zeros((H, W), np.uint8)
    for i, poly in enumerate(refs):
        box = _bbox(poly, W, H)
        m = _mask(poly, box)
        if not m.size:
            continue
        x0, y0, x1, y1 = box
        lab[y0:y1, x0:x1][m] = i + 1
        cnt[y0:y1, x0:x1][m] += 1
    return lab, int((cnt > 1).sum())


def score_page(fg: np.ndarray, refs: list, preds: list, dontcare: np.ndarray | None = None) -> dict:
    H, W = fg.shape
    n, m = len(refs), len(preds)
    lab, ref_overlap_px = ref_labels(refs, H, W)
    g_fg = np.bincount(lab[fg], minlength=n + 1)[1:].astype(np.int64)
    g_area = np.bincount(lab.ravel(), minlength=n + 1)[1:].astype(np.int64)
    C = np.zeros((m, n), np.int64)
    A = np.zeros((m, n), np.int64)
    p_fg = np.zeros(m, np.int64)
    p_area = np.zeros(m, np.int64)
    ignored = np.zeros(m, bool)
    dc_heavy = np.zeros(m, bool)
    crops = {}
    for j, poly in enumerate(preds):
        box = _bbox(poly, W, H)
        msk = _mask(poly, box)
        x0, y0, x1, y1 = box
        if not msk.size:
            ignored[j] = True
            continue
        f = msk & fg[y0:y1, x0:x1]
        p_fg[j] = f.sum()
        p_area[j] = msk.sum()
        if p_fg[j] == 0:
            ignored[j] = True
            continue
        if dontcare is not None and dontcare[y0:y1, x0:x1][f].sum() >= IGNORE_SHARE * p_fg[j]:
            dc_heavy[j] = True
        L = lab[y0:y1, x0:x1]
        C[j] = np.bincount(L[f], minlength=n + 1)[1:]
        A[j] = np.bincount(L[msk], minlength=n + 1)[1:]
        crops[j] = (box, f)
    # a prediction mostly on don't-care ink is ignored only if it holds no significant part of a
    # reference: a block on a picture is ignored, a whole-page block over pictures and text is a merge
    sig_any = ((C > 0) & (C >= SIG_SHARE * np.minimum(p_fg[:, None], np.where(g_fg > 0, g_fg, -1)[None, :]))).any(1)
    ignored |= dc_heavy & ~sig_any
    covered = np.zeros((H, W), bool)
    for j, ((x0, y0, x1, y1), f) in crops.items():
        if not ignored[j]:
            covered[y0:y1, x0:x1] |= f
    keep = ~ignored
    Ck, Ak = C[keep], A[keep]
    pk_fg, pk_area = p_fg[keep], p_area[keep]
    k = int(keep.sum())
    valid = g_fg > 0                      # references with no fg pixel cannot be scored on fg
    nv = int(valid.sum())
    out = {"n_ref": n, "n_ref_scored": nv, "n_ref_empty": int(n - nv), "ref_overlap_px": ref_overlap_px,
           "n_pred": m, "n_pred_kept": k, "n_pred_ignored": int(ignored.sum()),
           "ref_fg": int(g_fg[valid].sum()), "pred_fg": int(pk_fg.sum())}
    # (a) pixel view
    out["pix_tp_p"] = int(Ck.max(1).sum()) if k and n else 0
    out["pix_tp_r"] = int(Ck[:, valid].max(0).sum()) if k and nv else 0
    out["covered_ref_fg"] = int((covered & (lab > 0) & fg).sum())
    iou_fg = Ck / np.maximum(pk_fg[:, None] + g_fg[None, :] - Ck, 1) if k and n else np.zeros((k, n))
    iou_ar = Ak / np.maximum(pk_area[:, None] + g_area[None, :] - Ak, 1) if k and n else np.zeros((k, n))
    best = iou_fg[:, valid].max(0) if k and nv else np.zeros(nv)
    out["sum_best_iou"] = float(best.sum())
    # (b) object view
    out["tp_fg"] = _greedy(iou_fg[:, valid] if nv else np.zeros((k, 0)))
    out["tp_area"] = _greedy(iou_ar[:, valid] if nv else np.zeros((k, 0)))
    # (c) splits, merges, misses, false detections
    sig = (Ck > 0) & (Ck >= SIG_SHARE * np.minimum(pk_fg[:, None], g_fg[None, :]))
    sig[:, ~valid] = False
    split = sig.sum(0) >= 2
    merge = sig.sum(1) >= 2
    rb = np.array([_bbox(p, W, H) for p in refs]).reshape(-1, 4)
    side = 0
    for j in np.flatnonzero(merge):
        ii = np.flatnonzero(sig[j])
        if any(_side_by_side(rb[a], rb[b]) for x, a in enumerate(ii) for b in ii[x + 1:]):
            side += 1
    out.update({"split_refs": int(split.sum()), "split_pieces": int(sig.sum(0)[split].sum()),
                "merge_preds": int(merge.sum()), "merged_refs": int(sig[merge].any(0).sum()),
                "side_merges": side,
                "missed_refs": int(((Ck.sum(0) < SIG_SHARE * g_fg) & valid).sum()),
                "false_preds": int((~sig.any(1)).sum())})
    out["one_region"] = int(m == 1)
    return out


def _side_by_side(a, b):
    ya = min(a[3], b[3]) - max(a[1], b[1])
    xa = min(a[2], b[2]) - max(a[0], b[0])
    return ya > 0 and xa < 0.5 * min(a[2] - a[0], b[2] - b[0])


def _greedy(iou: np.ndarray, thr: float = IOU_MATCH) -> int:
    if iou.size == 0:
        return 0
    js, is_ = np.nonzero(iou >= thr)
    order = np.argsort(-iou[js, is_], kind="stable")
    used_j, used_i, tp = set(), set(), 0
    for t in order:
        j, i = js[t], is_[t]
        if j in used_j or i in used_i:
            continue
        used_j.add(j)
        used_i.add(i)
        tp += 1
    return tp


SUM_KEYS = ["n_ref", "n_ref_scored", "n_ref_empty", "n_pred", "n_pred_kept", "n_pred_ignored", "ref_fg", "pred_fg",
            "pix_tp_p", "pix_tp_r", "covered_ref_fg", "sum_best_iou", "tp_fg", "tp_area", "split_refs",
            "split_pieces", "merge_preds", "merged_refs", "side_merges", "missed_refs", "false_preds", "one_region"]


def _f1(p, r):
    return 2 * p * r / (p + r) if p + r else 0.0


def aggregate(rows: list[dict]) -> dict:
    """Pool page rows: sums of counts, then rates from the sums (micro average); also the mean per-page
    pixel F1 and object F1 (macro)."""
    s = {k: sum(float(r[k]) for r in rows) for k in SUM_KEYS}
    P = s["pix_tp_p"] / s["pred_fg"] if s["pred_fg"] else 0.0
    R = s["pix_tp_r"] / s["ref_fg"] if s["ref_fg"] else 0.0
    out = {"pages": len(rows), **{k: (round(v, 3) if k == "sum_best_iou" else int(v)) for k, v in s.items()}}
    out.update({"pix_P": P, "pix_R": R, "pix_F1": _f1(P, R),
                "mIoU": s["sum_best_iou"] / s["n_ref_scored"] if s["n_ref_scored"] else 0.0,
                "coverage": s["covered_ref_fg"] / s["ref_fg"] if s["ref_fg"] else 0.0})
    for v in ("fg", "area"):
        p = s[f"tp_{v}"] / s["n_pred_kept"] if s["n_pred_kept"] else 0.0
        r = s[f"tp_{v}"] / s["n_ref_scored"] if s["n_ref_scored"] else 0.0
        out.update({f"obj_P_{v}": p, f"obj_R_{v}": r, f"obj_F1_{v}": _f1(p, r)})
    pf, of = [], []
    for r in rows:
        p = float(r["pix_tp_p"]) / float(r["pred_fg"]) if float(r["pred_fg"]) else 0.0
        q = float(r["pix_tp_r"]) / float(r["ref_fg"]) if float(r["ref_fg"]) else 0.0
        pf.append(_f1(p, q))
        p = float(r["tp_fg"]) / float(r["n_pred_kept"]) if float(r["n_pred_kept"]) else 0.0
        q = float(r["tp_fg"]) / float(r["n_ref_scored"]) if float(r["n_ref_scored"]) else 0.0
        of.append(_f1(p, q))
    out["pix_F1_page_mean"] = float(np.mean(pf)) if pf else 0.0
    out["obj_F1_fg_page_mean"] = float(np.mean(of)) if of else 0.0
    for k in ("split_refs", "merge_preds", "merged_refs", "side_merges", "missed_refs", "false_preds"):
        out[f"{k}_per_page"] = s[k] / len(rows) if rows else 0.0
    out["split_ref_share"] = s["split_refs"] / s["n_ref_scored"] if s["n_ref_scored"] else 0.0
    out["merged_ref_share"] = s["merged_refs"] / s["n_ref_scored"] if s["n_ref_scored"] else 0.0
    out["missed_ref_share"] = s["missed_refs"] / s["n_ref_scored"] if s["n_ref_scored"] else 0.0
    out["false_pred_share"] = s["false_preds"] / s["n_pred_kept"] if s["n_pred_kept"] else 0.0
    return out
