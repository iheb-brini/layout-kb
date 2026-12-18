---
id: concept/whitespace-analysis
type: concept
title: Whitespace (background structure) analysis
aliases: ["background structure analysis", "whitespace cover", "white streams", "maximal empty rectangles"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://static.aminer.org/pdf/PDF/000/140/219/two_geometric_algorithms_for_layout_analysis.pdf   # s1
    where: "paper/doi-10-1007-3-540-45869-7-23, author preprint: Sec. 1 p. 1, Sec. 2 pp. 2-4, Sec. 4 pp. 10-11, refs p. 12. Read 2026-12-19."
links: [paper/doi-10-1007-3-540-45869-7-23, method/whitespace-cover-branch-and-bound, method/constrained-line-finding]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from one paper (scout, L-000034); other whitespace papers should append their own definitions and sources [s1]

## Definition

- Layout analysis by analysing the background (whitespace) of a page rather than its foreground content; listed by Breuel as one family of geometric layout analysis next to smearing, projection profiles (recursive X-Y cuts) and texture-based analysis (Sec. 1, p. 1) [s1]
- A common representation is a rectangular cover: a set of maximal empty rectangles among the connected-component boxes, which Breuel calls computationally convenient and compact (Sec. 1, p. 1) [s1]
- Earlier work named there: Trincklin 1984, Baird et al. 1990 (shape-directed covers), Pavlidis & Zhou 1991 (white streams), Ittner & Baird 1993, Baird 1994, Kise et al. 1998 (area Voronoi diagram) (Sec. 1, p. 1; refs [1], [2], [8], [9], [12], [13], p. 12) [s1]

## Why it matters for layout

- Column separators (gutters) can be found as tall whitespace rectangles, and may be enough to drive text line finding without a full region segmentation (Sec. 1, p. 2; Sec. 4, p. 11) [s1]
- Pitfall stated by Breuel: wide whitespace rectangles between paragraphs are unreliable; shape-only evaluation functions fail on heterogeneous collections (Sec. 4, p. 10) [s1]

## Related methods / metrics

- `method/whitespace-cover-branch-and-bound` (Sec. 2, pp. 2-4) [s1]
- `method/constrained-line-finding` uses whitespace rectangles as obstacles (Sec. 3.1, p. 5) [s1]

## Canonical sources

- Breuel 2002, Two Geometric Algorithms for Layout Analysis, DAS 2002 (title, p. 1) [s1]
