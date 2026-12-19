---
id: metric/area-overlap-match-cost
type: metric
title: Area-overlap match classification and weighted layout cost (Liang, Phillips & Haralick)
aliases: ["f_layout", "layout analysis performance measure", "correct/split/merge/miss/false/spurious rates", "UW layout evaluation metric"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://www.haralick.org/journals/Liang_2001_Computer-Vision-and-Image-Understanding.pdf   # s1
    where: "paper/doi-10-1006-cviu-2001-0933 (Liang, Phillips & Haralick, CVIU 84, 2001), publisher-typeset PDF on Haralick's site, sha256 95b0db7b...c5f1; printed pp. 144-159 (PDF p. = printed p. - 143). Read 2026-12-19."
links: [paper/doi-10-1006-cviu-2001-0933, dataset/uw-iii, metric/ocr-zoning-cost]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- Inputs: ground-truth entities G = {G_1..G_M} and detected entities D = {D_1..D_N} of one level (zones, lines, blocks) (Sec. 3.1, p. 148) [s1]
- Overlap matrices: σ_ij = Area(G_i ∩ D_j) / Area(G_i) and τ_ij = Area(G_i ∩ D_j) / Area(D_j) (Eq. 3, p. 148) [s1]
- one-to-one: σ_ij ≈ 1 and τ_ij ≈ 1 → correct (Sec. 3.1, p. 149; Sec. 3.2, p. 149) [s1]
- one-to-zero: σ_ij ≈ 0 for all j → miss (misdetection) (Sec. 3.1-3.2, p. 149) [s1]
- zero-to-one: τ_ij ≈ 0 for all i → false alarm (Sec. 3.1-3.2, p. 149) [s1]
- one-to-many: σ_ij < 1 for all j and Σ_j σ_ij ≈ 1 → splitting (Sec. 3.1, p. 149; Sec. 3.2, p. 150) [s1]
- many-to-one: τ_ij < 1 for all i and Σ_i τ_ij ≈ 1 → merging (Sec. 3.1, p. 149; Sec. 3.2, p. 150) [s1]
- many-to-many (all other cases) → spurious (Sec. 3.1, p. 149; Sec. 3.2, p. 150) [s1]
- Share of a match type m: P_m(G, D) = (|G_m| + |D_m|) / (|G| + |D|), counting entities on both sides (Eq. 4, p. 150) [s1]
- Cost: f_layout = Σ_{m ∈ {correct, miss, false, merging, splitting, spurious}} W_m · P_m(G, D) (Eq. 5, p. 150) [s1]
- Weights used in the paper: correct 0.0, merge 0.5, split 0.5, miss 1.0, false 1.0, spurious 1.0 (Table 2, p. 150) [s1]
- Worked example: (0.0·(1+1) + 0.5·(1+2) + 1.0·1 + 1.0·(3+2)) / (6+5) = 0.68 (Sec. 3.2, p. 150) [s1]
- The authors read the weighted cost as the cost of converting the detected layout into the ground truth (Sec. 4.3, p. 156) [s1]
- Results tables also give, per match type, counts and percentages relative to the ground-truth total and to the detected total separately (Tables 7, 9, 11, p. 158) [s1]

## Reference implementation

- None named; the paper gives no code or tool (pp. 144-159) [s1]

## Known pitfalls

- The "≈ 1" and "≈ 0" conditions have no numeric thresholds in the paper; any reimplementation must choose them (Sec. 3.1, p. 149) [s1]
- Merge errors can be subdivided (text with nontext, across columns, different reading directions, adjacent homogeneous text) and weighted differently; the paper proposes this but does not give the weights (Sec. 3.2, p. 150) [s1]
- In the page-segmentation experiment, merging adjacent text within the same column is not counted as an error, so numbers depend on such task-specific rules (Sec. 4.4, p. 157) [s1]
- Area-based: entities are polygons or boxes, not pixels; the paper contrasts this with the bitmap-level Randriamasy and Vincent method and the text-based Kanai et al. method (`metric/ocr-zoning-cost`) (Sec. 1, p. 145) [s1]

## Datasets that use it

- UW-III, 1600 pages, for zones, text lines and text blocks; see `dataset/uw-iii` (Tables 7, 9, 11, p. 158) [s1]
