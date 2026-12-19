---
id: concept/interval-region-representation
type: concept
title: Interval representation of regions (rectangular intervals spanning the region width)
aliases: ["intervals", "interval representation", "interval structure", "white tiles representation"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR1995_Antonacopoulos_WhiteTiles.pdf   # s1
    where: "paper/doi-10-1109-icdar-1995-602119, authors' copy on the PRImA site (sha256 7b48b87f...3920), printed pp. 1132-1135. Read 2026-12-19 (scout, L-000098)."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PerformanceAnalysis.pdf   # s2
    where: "paper/doi-10-1109-icdar-2007-4377117 (Antonacopoulos & Bridson, ICDAR2007), authors' copy: Sec. 4.1, p. 1259; Fig. 1-2, p. 1260. Checked 2026-12-19 (scout, L-000098)."
links: [paper/doi-10-1109-icdar-1995-602119, method/white-tile-region-classification, metric/prima-measure, paper/doi-10-1109-icdar-2007-4377117]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- A region's area is divided into rectangular intervals that span the whole width of the region, each of a different height set by the corners of the contour polygon (Sec. 3, p. 1134; Fig. 1) [s1]
- If the region has a bay at the top or bottom, the matching interval has more than one part (Sec. 3, p. 1134) [s1]
- Stored as a 1-D array with one entry per pixel row; the entry at the start of each interval holds the horizontal span of each part and the start of the next interval; all other entries hold only the y of the start of their interval (Sec. 3, p. 1134) [s1]
- Built from the contour description; only one end point per vertical contour segment is needed (Sec. 3, p. 1134) [s1]
- 2007 wording used in `metric/prima-measure`: an interval is "a maximal rectangle that can be fitted horizontally inside a region (starting at a given point on a vertical edge), spanning the whole width of the region", credited to the 1995 paper (ref. [14]) (Sec. 4.1, p. 1259) [s2]

## Why it matters for layout

- Describes non-rectangular and skewed regions where bounding boxes overlap and include parts of other regions (Sec. 3, p. 1133) [s1]
- Area and inclusion tests (e.g. is a tile inside the region?) are direct array look-ups, without pixel access as needed for polygons (Sec. 3, pp. 1133-1134) [s1]
- The polygon is still recoverable from the structure (Sec. 3, p. 1134) [s1]
- It is the region representation in the PRImA layout evaluation: GT and result intervals are combined, and overlaps are found by scanning interval lines (Sec. 4.1-4.2, pp. 1259-1260) [s2]

## Related methods / metrics

- `method/white-tile-region-classification` uses it for tile-in-region tests (Sec. 3, p. 1134) [s1]
- `metric/prima-measure` uses it for region correspondence (Sec. 4.1-4.2, pp. 1259-1260) [s2]

## Canonical sources

- Antonacopoulos & Ritchings, ICDAR 1995, Sec. 3 (origin) [s1]
- Antonacopoulos & Bridson, ICDAR 2007, Sec. 4.1 (use in evaluation) [s2]

## Open questions

- The 1995 text sets interval heights from contour corners but does not say how slanted (non-horizontal, non-vertical) edges are handled (Sec. 3, pp. 1133-1134) [s1]
- The 2007 paper accepts regions of "practically any shape" but calls isothetic polygons "more efficient"; it also gives no rule for slanted edges (Sec. 3 and 4.1, p. 1259) [s2]
