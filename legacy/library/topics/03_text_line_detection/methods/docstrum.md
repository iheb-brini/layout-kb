---
type: method
name: Docstrum (Document Spectrum)
family: classical_bottom_up
task: [text_line, layout]
year_introduced: 1993
authors: [O'Gorman]
key_paper: ogorman-1993-docstrum
code: []
status: drafted
last_updated: 2026-05-12
---

# Docstrum (Document Spectrum)

## TL;DR
O'Gorman's (1993) bottom-up method that builds a k-nearest-neighbour graph of connected component centroids, reads off within-line and between-line spacing from a 2D distance-angle histogram (the "document spectrum"), and groups components into text lines and blocks by transitive closure.

## What it is / what it does
Docstrum analyses the spatial distribution of connected components (CCs) using k-nearest-neighbour (k-NN) relationships (typically k=5). For each CC, the k nearest neighbours are identified by Euclidean distance between centroids. For each neighbour pair, a vector from one centroid to the other is computed; the collection of all such vectors plotted in angle-distance space forms the document spectrum — a 2D histogram.

The spectrum reveals two characteristic clusters: one at small distance and near-zero angle (within-line spacing) and one at larger distance and ~90° (between-line spacing). The dominant within-line peak also provides a robust skew estimate. Components are then grouped into text lines via transitive closure on neighbour pairs whose angle and distance are consistent with estimated within-line spacing. Lines are merged into blocks using between-line spacing.

O'Gorman recommends k=5 because the 2–3 nearest neighbours are typically adjacent characters on the same line while the 4th–5th neighbour is on an adjacent line, capturing both relationships.

Docstrum was among the top 3 performers in the Shafait et al. (2008) six-algorithm benchmark on the UW-III dataset.

## When to use it
- Documents with multiple text orientations on the same page.
- Documents with moderate skew (skew estimation is a built-in by-product).
- Non-Manhattan layouts where top-down methods fail.
- As a classical bottom-up baseline for comparison with DL methods.

## When NOT to use it
- Very noisy images where spurious CCs distort the spectrum.
- Dense historical manuscripts where touching/merged characters create irregular CC shapes.
- Very large documents with many CCs (k-NN is O(n²) without spatial indexing).
- When only block-level output is sufficient (Docstrum produces fine-grained text line groupings).

## How it connects
- Improves on: projection-profiles (handles skew and non-Manhattan layouts)
- Related: voronoi (another bottom-up CC-based method; complementary), rlsa (simpler block-level alternative)
- Datasets: UW-III (Shafait 2008, top-3 performer); ICDAR 2007/2013 handwriting segmentation contests

## Notes
For Arabic manuscripts, Docstrum can handle right-to-left text since the document spectrum is orientation-agnostic. The main risk is with heavily overlapping diacritics and inter-word spaces that are similar in size to inter-line spaces, confusing the spectrum peaks. Docstrum remains an important baseline in our project.

## Sources
- O'Gorman, L. (1993). "The Document Spectrum for Page Layout Analysis." IEEE Trans. PAMI, 15(11), pp. 1162–1173.
- Shafait, F., Keysers, D., & Breuel, T.M. (2008). "Performance Evaluation and Benchmarking of Six-Page Segmentation Algorithms." IEEE Trans. PAMI, 30(6), pp. 941–954.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md`
