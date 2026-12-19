---
id: method/constrained-line-finding
type: method
title: Constrained text line finding with obstacles (Breuel 2002)
aliases: ["constrained line finder", "find_constrained_lines", "branch-and-bound text line finding with obstacles"]
blocks: [B0, B3]
status: found
scope: in
sources:
  - url: https://static.aminer.org/pdf/PDF/000/140/219/two_geometric_algorithms_for_layout_analysis.pdf   # s1
    where: "paper/doi-10-1007-3-540-45869-7-23, author preprint, 12 pages: Sec. 3 pp. 5-9, Eq. 3-6, Fig. 3-6, Sec. 4 p. 11. Read 2026-12-19."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s2
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19 (added by L-000097)."
links: [paper/doi-10-1007-3-540-45869-7-23, method/whitespace-cover-branch-and-bound, concept/whitespace-analysis, dataset/uw-iii, paper/doi-10-1109-icpr-2006-934, metric/pixel-correspondence-errors]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- Finds globally optimal maximum-likelihood text line matches among character boxes, subject to the constraint that no text line crosses an obstacle (Sec. 1, p. 1; Sec. 3.1, p. 5) [s1]
- Obstacles are mainly gutters from `method/whitespace-cover-branch-and-bound`, plus figures or thin vertical lines (Sec. 3.1, p. 5) [s1]
- Purpose: line finding in multi-column pages and pages with several orientations without a prior complete region segmentation (Sec. 3.1, p. 5) [s1]

## Paradigm

- Rule-based / geometric (branch-and-bound search over line parameters) (Sec. 3.2, p. 7) [s1]

## Inputs / outputs

- Input: alignment points (bottom centre of each character bounding box) and obstacle rectangles (Sec. 3.1, p. 6; Fig. 6, p. 8) [s1]
- Output: text line segments, defined implicitly by a line (r, θ, d), the alignment points on its matchlist and the obstacles (Sec. 3.2, p. 9) [s1]

## Key idea (≤5 lines)

- Line model (r, θ, d): baseline distance from origin, normal orientation, and distance d of the descender line from the baseline (Sec. 3.1, p. 6; Fig. 4) [s1]
- Quality Q(r,θ,d) = Σ_i φ_ε(dist(l_{r,θ,d}, p_i)) with φ_ε(x) = max(0, 1 − x²/ε²), a robust least-squares score equal to a maximum-likelihood match under Gaussian location error and uniform background noise (Eq. 3-4, p. 6; checked on the rendered page) [s1]
- Branch-and-bound over boxes of line parameters with an upper bound from the distance of each point to the bow-tie region swept by the lines in the box, plus matchlists of points that still contribute (Sec. 3.2, pp. 7-8, Eq. 5-6) [s1]
- Obstacles: when all lines of a box miss an obstacle it is dropped; when all lines hit it, the matchlist is split into points left and right of the obstacle and search continues on both (Sec. 3.2, pp. 8-9; Fig. 5-6) [s1]
- This keeps the search in the 3-D parameter space instead of a 5-D line-segment space (Sec. 3.2, p. 9) [s1]

## Reported results

- Used with gutter detection: no segmentation errors by visual inspection on 221 UW3 "A"/"C" pages; see `results/inbox/L-000034.csv` (Sec. 4, p. 11) [s1]

## Code / weights

- None released in the paper; pseudo-code in Fig. 6 (Fig. 6, p. 8) [s1]
- The unconstrained version is ref. [5] (Breuel, SPIE 2002), built on ref. [4] (Breuel, "Finding Lines under Bounded Error", Pattern Recognition 1996) (Sec. 3.2, p. 7; refs, p. 12) [s1]

## Compute

- Runs in approximately the same time as unconstrained line finding on problems usually met in practice; no timing number given (Sec. 3.2, pp. 8-9) [s1]

## Note from paper/doi-10-1109-icpr-2006-934 (scout, L-000097, 2026-12-19)

- Evaluated at text-line level on all 1600 UW-III pages with `metric/pixel-correspondence-errors`, citing Breuel DAS 2002 (ref. [4]) (Sec. 4, pp. 2-3; refs, p. 4) [s2]
- Text-line ground truth (105379 lines): 102979 segmented lines, To = 1125, Tu = 1433, Cm = 2145, Cf = 29535 (Table 2, p. 3) [s2]
- Authors' reading: most errors are misses; single-digit page numbers are missed because a line needs at least two connected components; merged characters of consecutive lines cause both over- and undersegmentation (Sec. 4, pp. 3-4) [s2]
