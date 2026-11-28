---
type: paper
key: ha-1995-xy-cut
title: Recursive X-Y Cut using Bounding Boxes of Connected Components
authors: [Ha, Haralick, Phillips]
year: 1995
venue: ICDAR
doi: 10.1109/ICDAR.1995.602059
arxiv: ""
topics: [layout_analysis]
introduces: [xy-cut]
uses_datasets: []
status: drafted
last_updated: 2026-05-11
---

# Ha, Haralick & Phillips (1995) — Recursive X-Y Cut

## TL;DR
Introduces the XY-cut algorithm operating on CC bounding boxes rather than raw pixels; the canonical top-down classical layout method.

## What it is / what it does
Proposes the recursive XY-cut: alternate horizontal and vertical projection-based splits on connected-component bounding boxes (not raw pixels — a key efficiency win). The recursion produces a binary tree whose leaves are atomic blocks and whose depth-first traversal yields reading order. The bounding-box variant is significantly faster than pixel-projection equivalents.

## When to use it
- As the historical anchor citation for top-down layout methods.
- When teaching classical layout analysis.

## When NOT to use it
- As a current state-of-the-art reference — it's a 1995 baseline.
- For non-Manhattan layouts (the method assumes column structures).

## How it connects
- Used by: tesseract, gamera, OCRopus (variants)
- Improves on: pixel-level projection profile splits (Wong, Casey, Wahl 1982)
- Datasets: pre-dates DIVA-HisDB / cBAD; evaluated on synthetic and clean printed pages
- Related: Breuel's whitespace-rectangles work (2002-2003) generalizes XY-cut to arbitrary orientations

## Notes
This paper is a methodological cornerstone — XY-cut still appears as a classical baseline in essentially every modern layout-analysis paper.

## Sources
- DOI: 10.1109/ICDAR.1995.602059
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md` §3.1
- Last checked: 2026-05-11
