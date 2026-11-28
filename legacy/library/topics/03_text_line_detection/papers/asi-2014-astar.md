---
type: paper
key: asi-2014-astar
title: "A* Path Planning for Line Segmentation of Handwritten Documents"
authors: [Asi, Saabni, El-Sana]
year: 2014
venue: ICFHR
doi: ""
arxiv: ""
topics: [text_line]
introduces: [astar-path-planning]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Asi, Saabni & El-Sana (2014) — A* Path Planning for Text Line Segmentation

## TL;DR
Models text line segmentation as a graph search problem where A* finds minimum-cost separator paths between lines, with cost based on the distance transform so paths follow natural inter-line gaps.

## What it is / what it does
The approach models the document as a 2D grid graph where each pixel is a node. Foreground (text) pixels have high traversal cost; background pixels have low cost (derived from the distance transform of the binarized image). Seed points are identified on the left and right margins corresponding to inter-line gaps. A* search finds the minimum-cost path connecting seeds on opposite margins, using Euclidean distance as the admissible heuristic.

This path represents the separating boundary between two adjacent text lines. Connected components intersected by a path are split or assigned to the nearest line by overlap area. The method naturally handles curved separating paths since A* does not constrain the path to be straight. The approach is closely related to the seam carving method (Saabni & El-Sana 2011) from the same group but uses A* search rather than DP for more directed exploration.

## When to use it
- Curved or skewed text lines without explicit skew detection.
- Documents with varying inter-line spacing across the page.
- When seam carving is too slow and a directed search is preferred.
- Arabic, Hebrew, and other scripts processed by the El-Sana group pipeline.

## When NOT to use it
- When seed point selection is unreliable (e.g., no clear margin gaps).
- Very densely packed lines where paths may cut through text.
- When the cost function is poorly calibrated to the document type.

## How it connects
- Related: saabni-2011-seam-carving (complementary approach by same group)
- Improves on: projection profiles (handles curved paths, no Manhattan assumption)
- Used by: various ICFHR 2014 competition entries

## Notes
The cost per path is O(n log n) in the number of pixels, with multiple paths needed for all lines. The A* heuristic (Euclidean distance to goal) makes the search more directed than brute-force DP (seam carving). Both methods from the El-Sana group remain cited in the baseline literature for Arabic and Hebrew manuscript processing.

## Sources
- Originally extracted from: `docs/02_classical_methods/text_line_methods.md` §6, `docs/01_original_prompt/literature_study.md` §1.5
- Last checked: 2026-05-12
