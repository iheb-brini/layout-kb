#!/usr/bin/env python3
"""Connectivity-aware loss for the UNet++ method of E-B3-07 (Sterzinger et al. 2025, Sec. 3.2).

Written from the paper (arXiv 2508.19162v1, Sec. 3.2, Eqs. 1-3) and from the description of
critical components in Grim et al. 2025 (arXiv 2501.01022), whose MIT-licensed reference code is
github.com/AllenNeuralDynamics/supervoxel-loss. Nothing is copied from the UNet++ authors'
repository (it has no licence); see README "Method 2".

Definitions (8-connectivity everywhere; deviation: the reference code labels with scipy's
default 4-connectivity and walks mistakes with 8-neighbours):
  * split candidates: false-negative pixels (GT line pixel, predicted background). A connected
    component C of them, inside GT line G, is *critical* if the pixels of G that were predicted
    correctly and touch C belong to != 1 connected component of (G and prediction), i.e. C cuts G
    in two or more pieces, or C is the whole of G.
  * merge candidates: the same with prediction and GT swapped: a component of false-positive
    pixels inside predicted line P is critical if it joins two or more correct parts of P (a
    bridge between two GT lines) or P has no correct pixel at all.
  * critical mask = beta * split_critical + (1 - beta) * merge_critical (reference code's
    `get_critical_mask` scaling; paper Eq. 1 with beta weighting the split term)
  * loss_cc = mean over pixels of [(1 - alpha) * BCE + alpha * critical * BCE]
  * stage-2 objective (paper Eq. 3, authors' choice alpha = 1, beta = 0):
        Dice(sigmoid(logits), y) + 10 * loss_cc
The prediction is binarised at probability 0.5 (logit 0).
"""
import numpy as np

from postprocess import label

OFFSETS8 = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def _shift(a, dy, dx):
    """out[y, x] = a[y + dy, x + dx], zero outside."""
    H, W = a.shape
    out = np.zeros_like(a)
    ys0, ys1 = max(0, -dy), min(H, H - dy)
    xs0, xs1 = max(0, -dx), min(W, W - dx)
    out[ys0:ys1, xs0:xs1] = a[ys0 + dy:ys1 + dy, xs0 + dx:xs1 + dx]
    return out


def critical_components(obj, other):
    """obj, other: 2-D bool. Mistakes = obj & ~other. Returns a bool mask of the critical
    mistake components (see module docstring)."""
    obj = np.asarray(obj, bool)
    other = np.asarray(other, bool)
    mist = obj & ~other
    if not mist.any():
        return np.zeros(obj.shape, bool)
    correct, nc = label(obj & other, 8)
    ml, n = label(mist, 8)
    keys = []
    big = np.int64(nc + 1)
    for dy, dx in OFFSETS8:
        nb = _shift(correct, dy, dx)
        cond = (ml > 0) & (nb > 0)
        if cond.any():
            keys.append(ml[cond].astype(np.int64) * big + nb[cond])
    cnt = np.zeros(n + 1, np.int64)
    if keys:
        u = np.unique(np.concatenate(keys))
        cnt = np.bincount(u // big, minlength=n + 1)
    crit = cnt != 1
    crit[0] = False
    return crit[ml]


def critical_mask(pred_bin, target_bin, beta=0.0):
    """float32 weight map: beta * split-critical + (1 - beta) * merge-critical."""
    out = np.zeros(np.shape(target_bin), np.float32)
    if beta > 0:
        out += np.float32(beta) * critical_components(target_bin, pred_bin)
    if beta < 1:
        out += np.float32(1.0 - beta) * critical_components(pred_bin, target_bin)
    return out


def _crit_job(args):
    p, t, beta = args
    return critical_mask(p, t, beta)


def critical_batch(pred_bin, target_bin, beta=0.0, pool=None):
    """pred_bin, target_bin: (B, H, W) bool arrays. Returns (B, H, W) float32."""
    jobs = [(pred_bin[i], target_bin[i], beta) for i in range(pred_bin.shape[0])]
    res = pool.map(_crit_job, jobs) if pool is not None else [_crit_job(j) for j in jobs]
    return np.stack(res)


def dice_loss(prob, target, eps=1e-6):
    """1 - (2 sum(p y) + eps) / (sum(p) + sum(y) + eps) over the whole batch (paper Eq. 3, Dice term)."""
    inter = (prob * target).sum()
    return 1 - (2 * inter + eps) / (prob.sum() + target.sum() + eps)


def connectivity_loss(logits, target, crit, alpha=1.0):
    """mean[(1 - alpha) * BCE + alpha * crit * BCE]; logits/target/crit: (B, 1, H, W) tensors."""
    import torch.nn.functional as F
    bce = F.binary_cross_entropy_with_logits(logits, target, reduction="none")
    return ((1 - alpha) * bce + alpha * crit * bce).mean()
