---
id: metric/textline-accuracy
type: metric
title: Textline accuracy (Mao & Kanungo textline-based page segmentation metric)
aliases: ["average textline accuracy", "performance index (Mao & Kanungo)", "textline-based performance metric", "PSET textline metric"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2001008.pdf   # s1
    where: "paper/doi-10-1109-34-910877 (Mao & Kanungo, IEEE TPAMI 23(3) 2001, pp. 242-256), IEEE-typeset PDF on the NLM LHNCBC site, sha256 f7616b58...f294. Printed page = PDF page + 241. Read 2026-12-19."
links: [paper/doi-10-1109-34-910877, dataset/uw-iii]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- Inputs: a deskewed page image I, ground truth G with non-overlapping rectangular zones and textlines, and a segmentation R given as zones (Sec. 3, p. 244) [s1]
- Overlap tolerance: T_X = min(HPIX, (100 - HTOL)·h/100), T_Y = min(VPIX, (100 - VTOL)·v/100), where h, v are the minimum width and height of the two regions tested (Sec. 3, p. 244) [s1]
- E(T_X, T_Y) is a (2T_X+1) × (2T_Y+1) rectangle at the origin; ground-truth textlines are eroded by it before overlap tests (Sec. 3, p. 244) [s1]
- C_L (missed): ground-truth lines whose eroded box lies entirely outside all segmentation zones (Sec. 3, item 1, p. 244) [s1]
- S_L (split): ground-truth lines whose eroded box intersects some segmentation zone Z^R and also the complement of Z^R (Sec. 3, item 2, p. 244) [s1]
- M_L (horizontally merged): two ground-truth lines from different ground-truth zones both hit by one segmentation zone, with each line's horizontal extension reaching the other's ground-truth zone (Sec. 3, item 3, p. 244) [s1]
- F_L (false alarm): segmentation zones lying entirely outside all eroded ground-truth lines (Sec. 3, item 4, p. 244) [s1]
- Per-page metric: rho(I, G, R) = (#L - #(C_L ∪ S_L ∪ M_L)) / #L, with #L the number of ground-truth textlines; false alarms do not enter Eq. 1 (Eq. 1, p. 244) [s1]
- Weighted variant: rho = (#L - wErr) / #L with wErr = wC_L·#C_L + wS_L·#S_L + wM_L·#M_L + wF_L·#F_L, weights in [0, 1]; the paper uses Eq. 1 (Sec. 3, p. 244) [s1]
- Dataset score ("performance index"): mean of rho over test pages; training uses the mean of (1 - rho) as error rate (Sec. 4 step 4, p. 246; Eq. 2, p. 246; Sec. 8, p. 249) [s1]

## Reference implementation

- Computed with the PSET toolkit (refs. [24], [25]); the paper names http://www.cfar.umd.edu/~kanungo/software/software.html as the software location, not checked (Sec. 8.3, p. 250; refs., p. 256) [s1]
- Threshold values used in the paper: HTOL = 90, VTOL = 80, HPIX = 11, VPIX = 8 (Sec. 3, p. 244) [s1]

## Known pitfalls

- Covers text regions only and needs textline-level ground truth (Sec. 3, p. 244) [s1]
- Defined for deskewed pages with rectangular zones (Sec. 3, p. 244) [s1]
- Vertical merges are not counted as errors; the authors note that horizontally split zones cause reading-order errors while vertically split zones do not (Fig. 1 caption, p. 245) [s1]

## Datasets that use it

- `dataset/uw-iii` (978-page UW-I subset, 878 test pages) in Mao & Kanungo 2001 (Sec. 8.1, p. 250) [s1]
