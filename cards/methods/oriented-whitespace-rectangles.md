---
id: method/oriented-whitespace-rectangles
type: method
title: Maximal whitespace rectangles at arbitrary orientations (Breuel 2003)
aliases: ["non-axis aligned maximal whitespace rectangles", "rotated whitespace rectangle search", "interval branch-and-bound whitespace"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/1998_2003-breuel-icdar.pdf   # s1
    where: "paper/doi-10-1109-icdar-2003-1227629, author copy on DFKI site, 5 pages: Abstract p. 1, Sec. 2.1-2.4 pp. 1-3, Sec. 3 pp. 3-4, Sec. 4 pp. 4-5, Fig. 1 p. 4, Fig. 2 p. 5. Read 2026-12-19."
links: [paper/doi-10-1109-icdar-2003-1227629, method/whitespace-cover-branch-and-bound, method/constrained-line-finding, concept/whitespace-analysis, dataset/uw-iii]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- An algorithm that finds globally maximal whitespace rectangles at any orientation among foreground obstacles on a page image (Abstract, p. 1) [s1]
- Generalises the axis-aligned branch-and-bound search of `method/whitespace-cover-branch-and-bound` so that no deskewing is needed first (Sec. 1, p. 1) [s1]
- Returns the N largest non-overlapping maximal rectangles whose location, width, height and orientation lie in given parameter ranges (Abstract, p. 1) [s1]

## Paradigm

- Rule-based / geometric: branch-and-bound search with interval-arithmetic bounds; no learning (Sec. 2.2-2.4, pp. 2-3) [s1]

## Inputs / outputs

- Input: an outside bounding box, a set of obstacles (axis-aligned rectangles; stated to work unchanged for rotated rectangles or polygons), and parameter ranges (Sec. 2.1, pp. 1-2; Abstract, p. 1) [s1]
- Obstacles can be character or word bounding boxes; the method is stated to be resolution independent (Abstract, p. 1) [s1]
- Output: rectangles described by centre (sx, sy), width sw, height sh and orientation sα (Sec. 2.1, p. 2) [s1]

## Key idea (≤5 lines)

- Fix sx, sy, sw, sα; the largest height ŝh is the smallest distance from the minor axis among obstacles closer than sw to the major axis; Q = sw · ŝh (Sec. 2.1, p. 2) [s1]
- Replace the four parameters by intervals; interval arithmetic gives bounds on Q over a whole parameter box. Obstacles definitely farther than sw are dropped, indeterminate ones kept but not used to limit ŝh (Sec. 2.2-2.3, p. 2) [s1]
- Priority queue of parameter boxes ordered by the sw · ŝh bound; split intervals in half until numerically accurate; first accurate box dequeued is the optimum (Sec. 2.4, p. 3) [s1]
- Page-border limit by placing obstacle rectangles around the search region; spurious rectangles removed by requiring a minimum number of obstacles within a border β of the sides (Sec. 2.4, p. 3) [s1]
- Multiple non-overlapping solutions obtained as in ref. [3], Breuel's SPIE 2002 baseline finding paper (Sec. 2.4, p. 3) [s1]

## Reported results

- No accuracy metric; running times on UW3 only: median under 1 s with grouped boxes (≤ 1400 obstacles), under 8 s with raw boxes (≤ 11000 obstacles); see `results/inbox/L-000038.csv` (Sec. 4, p. 4; Fig. 2, p. 5) [s1]
- On skewed and bitmap-rotated pages, visually found the rotated counterpart of the axis-aligned optimum (Sec. 3, p. 3) [s1]

## Code / weights

- No code released in the paper; about 400 lines of C++ plus small interval-arithmetic and data-structure libraries (Sec. 2.4, p. 3) [s1]

## Compute

- Timed with the Unix "time" command on a 1 GHz PC running Debian Linux (Fig. 2 caption, p. 5) [s1]
- Running time stated as comparable to a high-quality skew detection algorithm (Sec. 4, p. 5) [s1]
