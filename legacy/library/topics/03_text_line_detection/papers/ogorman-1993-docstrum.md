---
type: paper
key: ogorman-1993-docstrum
title: "The Document Spectrum for Page Layout Analysis"
authors: [O'Gorman]
year: 1993
venue: "IEEE Transactions on Pattern Analysis and Machine Intelligence"
doi: "10.1109/34.244675"
arxiv: ""
topics: [text_line, layout_analysis]
introduces: [docstrum]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# O'Gorman (1993) — Docstrum

## TL;DR
Introduces the Document Spectrum (Docstrum), a bottom-up method that uses k-nearest-neighbour relationships among connected components to estimate text line orientation and group components into lines and blocks without Manhattan layout assumptions.

## What it is / what it does
The Docstrum method analyses the spatial distribution of connected components (CCs) using k-NN relationships (typically k=5). For each CC, vectors to its k nearest neighbours are computed and plotted in angle-distance space to form the "document spectrum" — a 2D histogram revealing dominant within-line spacing (primary peak) and between-line spacing (secondary peak at ~90 degrees offset). This spectrum provides a robust skew estimate as a natural by-product.

Text-line formation uses transitive closure: components are grouped when their angle and distance are consistent with the estimated within-line spacing. Lines are then merged into blocks based on between-line spacing.

O'Gorman recommends k=5 because two or three nearest neighbours of a character are typically adjacent characters on the same line, while the fourth or fifth is usually on an adjacent line, capturing both within-line and between-line relationships.

## When to use it
- As a classical baseline for bottom-up layout analysis.
- When documents have multiple text orientations on the same page.
- When skew is unknown and needs to be estimated from the document itself.
- For non-Manhattan layouts where top-down methods fail.

## When NOT to use it
- Dense pages with many small CCs where O(n^2) k-NN cost is prohibitive without spatial indexing.
- Heavily noisy documents with many spurious CCs (speckles, border noise) that distort the spectrum.
- Documents where text and non-text elements are intermixed without prior separation.

## How it connects
- Improves on: RLSA, projection profile methods (handles skew and non-Manhattan layouts)
- Used by: Shafait et al. (2008) benchmarking study (top-3 performer on UW-III)
- Related: kise-1998-voronoi (fellow bottom-up competitor), ha-1995-xy-cut (top-down counterpart)

## Notes
Docstrum was among the top three performers in the Shafait et al. (2008) benchmarking of six classical algorithms on UW-III. It showed particular strength on multi-column documents and documents with moderate skew. The method remains a standard baseline in historical document layout analysis surveys.

## Sources
- DOI: 10.1109/34.244675
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md` §4.1, `docs/02_classical_methods/text_line_methods.md` §4
- Last checked: 2026-05-12
