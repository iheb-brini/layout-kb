---
type: paper
key: kise-1998-voronoi
title: "Segmentation of Page Images Using the Area Voronoi Diagram"
authors: [Kise, Sato, Iwata]
year: 1998
venue: "Computer Vision and Image Understanding"
doi: "10.1006/cviu.1998.0650"
arxiv: ""
topics: [text_line, layout_analysis]
introduces: [voronoi]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Kise, Sato & Iwata (1998) — Voronoi-Based Segmentation

## TL;DR
Segments document pages using the Area Voronoi Diagram built from connected-component boundaries, classifying edges by length statistics into inter-character, inter-line, and inter-block boundaries — with no domain-specific parameters required.

## What it is / what it does
The area Voronoi diagram uses full CC boundary shapes (rather than just centroids) as generators, so each Voronoi cell surrounds the entire extent of a character or word. Voronoi edges are then classified by the distances between adjacent components: inter-character edges are short and perpendicular to text direction; inter-line edges are longer and parallel; inter-block edges are longest.

The classification relies on statistical analysis of the edge-length distribution estimated directly from the data, making the method adaptive to different fonts, languages, and spacing conventions with no domain-specific parameters. Removing inter-character and inter-line edges groups CCs into text blocks. A follow-up DAS/ICDAR 2000 paper extended this to "document image segmentation as selection of Voronoi edges."

## When to use it
- Non-Manhattan and skewed document layouts where top-down methods fail.
- Mixed-script or variable font-size documents where fixed spacing thresholds are unreliable.
- When a parameter-free gap estimation is desired.

## When NOT to use it
- Heavily noisy documents with many spurious CCs that create spurious Voronoi cells.
- When inter-character and inter-line gaps are similar in size (ambiguous classification).
- Touching components span multiple Voronoi cells hiding inter-line boundaries.

## How it connects
- Improves on: RLSA, projection profiles (no Manhattan assumption, no tuned thresholds)
- Related: ogorman-1993-docstrum (fellow top-3 performer in Shafait 2008), ha-1995-xy-cut
- Used by: Shafait et al. (2008) benchmarking study (top-3 performer on UW-III)

## Notes
Kise et al. tested on 128 images with non-Manhattan layout and skew angles 0–45 degrees, plus 98 Manhattan images. The method was confirmed competitive with other CC-based methods for body text extraction. A 2009 hybrid extension (Agrawal & Doermann, "Voronoi++") combined Voronoi and Docstrum features.

## Sources
- DOI: 10.1006/cviu.1998.0650
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md` §4.2, `docs/02_classical_methods/text_line_methods.md` §9
- Last checked: 2026-05-12
