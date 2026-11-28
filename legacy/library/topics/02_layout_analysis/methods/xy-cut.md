---
type: method
name: XY-cut
family: classical_top_down
task: [layout]
year_introduced: 1995
authors: [Ha, Haralick, Phillips]
key_paper: ha-1995-xy-cut
code: [tesseract, gamera]
status: drafted
last_updated: 2026-05-11
---

# XY-cut

## TL;DR
Recursive top-down layout decomposition: split the page along horizontal then vertical projection valleys until atomic blocks remain; the resulting binary tree implicitly encodes reading order.

## What it is / what it does
XY-cut, introduced by Ha, Haralick, and Phillips in 1995, computes the horizontal projection profile of foreground pixels (or CC bounding boxes), finds the deepest valley above a threshold, and cuts the page there. Each resulting strip is recursively cut along its vertical projection. The recursion terminates when no valley exceeds the threshold, producing atomic blocks.

The tree of cuts implicitly encodes reading order: a depth-first traversal yields top-to-bottom, left-to-right ordering, which is correct for clean Manhattan layouts.

## When to use it
- Clean, columnar, modern documents (newspaper, two-column journal).
- Fast preprocessing — O(n) in CC count.
- As a strong baseline before measuring DL gains.
- When reading order matters and a tree structure is desired.

## When NOT to use it
- Skewed pages — the projection valleys disappear.
- Non-Manhattan layouts (curved baselines, marginalia, fanning text).
- Touching column gutters — the deepest valley may not be the right one.
- Historical manuscripts in general — the assumptions rarely hold.

## How it connects
- Used by: tesseract (page segmentation mode), gamera, parts of OCRopus
- Improves on: pure projection-profile methods (which give 1D output, not a tree)
- Datasets: works well on Shafait et al. (2008) benchmark; poorly on DIVA-HisDB
- Related: whitespace-rectangles (Breuel 2002-2003) is a globally optimal generalization

## Notes
For our Arabic samples, XY-cut is a useful sanity baseline for sample 1.jpeg (clean single column), but fails on samples 3, 4, 6. The Breuel whitespace generalization handles skew via arbitrary-orientation rectangles and is a stronger classical baseline.

## Sources
- Key paper: ha-1995-xy-cut
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md`
- Last checked: 2026-05-11
