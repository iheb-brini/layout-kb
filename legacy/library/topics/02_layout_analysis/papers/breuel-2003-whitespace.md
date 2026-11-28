---
type: paper
key: breuel-2003-whitespace
title: "An Algorithm for Finding Maximal Whitespace Rectangles at Arbitrary Orientations for Document Layout Analysis"
authors: [Breuel]
year: 2003
venue: ICDAR
doi: ""
arxiv: ""
topics: [layout_analysis]
introduces: [whitespace-rectangles]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Breuel (2003) — Whitespace Rectangle Analysis

## TL;DR
Finds maximal whitespace rectangles at arbitrary orientations to identify column gutters and block separators, generalizing the 2002 two-geometric-algorithms paper to handle skewed documents without prior deskewing.

## What it is / what it does
Breuel's whitespace analysis represents document layout through the identification of maximal empty (white) rectangles on the page. The core insight is that major structural features — column gutters, paragraph separations, margins — correspond to large contiguous regions of whitespace. By finding the globally maximal whitespace rectangles, the algorithm identifies the separators that partition the page into content blocks.

The algorithm takes as input a set of foreground shapes (character or word bounding boxes) and outputs the N largest non-overlapping maximal whitespace rectangles whose parameters fall within specified ranges. The 2003 ICDAR paper extended the 2002 DAS paper by supporting arbitrary orientations, enabling analysis of skewed documents. A companion 2003 SDIUT paper demonstrated high-performance layout analysis using the method.

## When to use it
- When documents have clear whitespace between columns and paragraphs.
- When skew correction is not feasible as a preprocessing step (arbitrary-orientation variant).
- As a globally optimal, heuristic-free baseline for top-down layout analysis.
- For language- and script-independent layout analysis.

## When NOT to use it
- Documents with tight interlinear glosses or no clear whitespace separators.
- Very noisy or degraded historical documents where whitespace detection is unreliable.
- When computational cost of optimal search is prohibitive and approximate methods suffice.

## How it connects
- Improves on: xy-cut (handles non-Manhattan layouts better since whitespace rectangles need not span full rows/columns)
- Used by: hocr-tools, various OCR pipelines; constrained text-line finding variant in Shafait et al. (2008) evaluation
- Related: breuel-2002-das (Two Geometric Algorithms, the companion paper), ha-1995-xy-cut

## Notes
In the Shafait et al. (2008) benchmarking study on UW-III, the whitespace-based constrained text-line finding variant was among the top three performers. Despite being a top-down approach, it handles non-rectangular block arrangements better than XY-cut because whitespace rectangles need not span the full page width or height.

## Sources
- DOI: 10.1109/ICDAR.2003.1227641 (verify)
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md` §3.2
- Last checked: 2026-05-12
