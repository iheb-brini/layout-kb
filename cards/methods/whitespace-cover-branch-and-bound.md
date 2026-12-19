---
id: method/whitespace-cover-branch-and-bound
type: method
title: Branch-and-bound maximal whitespace rectangle cover (Breuel 2002)
aliases: ["Breuel whitespace cover", "maximal empty rectangle algorithm", "find_whitespace", "whitespace cover algorithm"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://static.aminer.org/pdf/PDF/000/140/219/two_geometric_algorithms_for_layout_analysis.pdf   # s1
    where: "paper/doi-10-1007-3-540-45869-7-23, author preprint, 12 pages: Sec. 2 pp. 2-4, Fig. 1-2, Sec. 4 pp. 10-11, Fig. 7 p. 9. Read 2026-12-19."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/1998_2003-breuel-icdar.pdf   # s2
    where: "paper/doi-10-1109-icdar-2003-1227629 (Breuel ICDAR 2003, follow-up), author copy on DFKI site: Sec. 1 p. 1, Sec. 2.4 p. 3. Read 2026-12-19."
links: [paper/doi-10-1007-3-540-45869-7-23, concept/whitespace-analysis, method/constrained-line-finding, dataset/uw-iii, paper/doi-10-1109-icdar-2003-1227629, method/oriented-whitespace-rectangles]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- An algorithm that finds the maximal empty rectangle among rectangular (or point) obstacles inside a bounding rectangle, under any quality function that is monotone in rectangle inclusion (Sec. 2.1-2.2, pp. 2-3) [s1]
- In layout analysis the obstacles are connected-component bounding boxes and the bound is the page (Sec. 2.1, p. 2) [s1]
- Repeated greedily it yields a cover of the page background with maximal white rectangles, in order of decreasing quality (Sec. 1, p. 1; Sec. 2.2, p. 4) [s1]

## Paradigm

- Rule-based / geometric (branch-and-bound search; no learning in the core algorithm) (Sec. 2.2, p. 3) [s1]

## Inputs / outputs

- Input: bounding rectangle, set of obstacle rectangles, quality function Q: R^4 -> R with r ⊆ r' ⇒ Q(r) ≤ Q(r') (Eq. 1, p. 2) [s1]
- Output: the globally optimal empty rectangle, or the n best in decreasing quality (Sec. 2.2, pp. 3-4) [s1]

## Key idea (≤5 lines)

- Pick an obstacle inside the current bound as pivot (a central one is a good choice); the solution cannot contain it, so it lies left, right, above or below it: four sub-rectangles (Sec. 2.2, p. 3; Fig. 1) [s1]
- Each sub-rectangle keeps only the obstacles that overlap it; Q of the sub-rectangle itself is an upper bound, by monotonicity (Sec. 2.2, p. 3) [s1]
- Sub-rectangles go in a priority queue; the first obstacle-free rectangle dequeued is the global optimum (Sec. 2.2, p. 3; Fig. 2, p. 4) [s1]
- Greedy cover: add each found rectangle to the obstacles and continue, re-scoring dequeued states whose obstacle list changed; partial overlap between results is handled by rejecting new solutions that overlap too much (Sec. 2.2, p. 4) [s1]
- Quality functions discussed: area (as in Ittner & Baird) and a gutter evaluation (aspect ratio ≥ 1:3, width ≥ 1.5 × mode of inter-word space, ≥ 4 adjacent character-sized components on one side) (Sec. 2.1, p. 2; Sec. 4, p. 11) [s1]

## Reported results

- Combined with `method/constrained-line-finding`: no segmentation errors by visual inspection on 221 UW3 "A"/"C" pages; see `results/inbox/L-000034.csv` (Sec. 4, p. 11) [s1]

## Code / weights

- No code released in the paper; the pseudo-code in Fig. 2 is given, and a complete Java version is stated as about 200 lines of statements (Fig. 2, p. 4) [s1]

## Compute

- Under one second per page for common parameter settings, C++ implementation, 400 MHz laptop (Sec. 2.2, p. 4) [s1]
- No geometric data structures and no special cases are needed, in contrast to earlier sweep-based algorithms (Sec. 1, p. 1) [s1]

## Note from paper/doi-10-1109-icdar-2003-1227629 (scout, L-000038, 2026-12-19)

- The 2003 follow-up describes this algorithm as very easy to implement, returning results in best-to-worst order, unlike Baird's line-sweep methods (ref. [1]) (Sec. 1, p. 1) [s2]
- It notes that axis-aligned searches fail on rotated pages and extends the search to arbitrary orientations: `method/oriented-whitespace-rectangles` (Sec. 1, p. 1) [s2]
- The 2003 reference list titles the 2002 paper "Two algorithms for geometric layout analysis", a wording that differs from the published title (p. 5, ref. [2]) [s2]
