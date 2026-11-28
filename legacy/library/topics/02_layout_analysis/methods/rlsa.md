---
type: method
name: Run-Length Smoothing Algorithm (RLSA)
family: classical_bottom_up
task: [layout]
year_introduced: 1982
authors: [Wong, Casey, Wahl]
key_paper: ""
code: []
status: drafted
last_updated: 2026-05-12
---

# Run-Length Smoothing Algorithm (RLSA)

## TL;DR
One of the earliest document block segmentation methods (Wong et al., 1982): fills short white-pixel runs horizontally and vertically to "smear" nearby characters into blocks, then takes the logical AND of both smoothed images to yield rectangular text regions.

## What it is / what it does
RLSA operates on a binary document image (0 = white, 1 = black). In horizontal smoothing, each row is scanned and runs of consecutive white pixels shorter than or equal to threshold C_h are changed to black, connecting characters within a line. Vertical smoothing with threshold C_v similarly merges vertically adjacent lines. Taking the logical AND of both smoothed images retains only regions connected in both directions, producing rectangular text blocks.

Typical values for 300 dpi scans: C_h ≈ 300, C_v ≈ 500 (C_h < C_v because inter-character spacing is smaller than inter-line spacing). An adaptive variant (Nikolaou et al., 2010) estimates thresholds automatically from document content, improving robustness for historical machine-printed documents.

RLSA is effectively a "smearing" method; the Shafait et al. (2008) benchmark includes it under this label.

## When to use it
- Clean, well-structured printed documents with uniform spacing.
- Fast block-level segmentation as a preprocessing step for OCR.
- When extreme computational simplicity is required (linear time, trivial to implement).
- As a baseline to compare against more sophisticated methods.

## When NOT to use it
- Skewed pages — horizontal and vertical smoothing lose meaning.
- Variable-spacing documents (mixed font sizes, tables with irregular cells).
- Handwritten or historical documents with noise artifacts.
- When individual text line boundaries (not just blocks) are needed.

## How it connects
- Improves on: (foundational; no earlier simple block segmentation method to improve on)
- Related: projection-profiles (both use 1D aggregation of pixel data), whitespace-rectangles (complementary separator-based approach)
- Datasets: UW-III (Shafait 2008 benchmark); RLSA performed lower than Docstrum and Voronoi

## Notes
RLSA was included in the classic Shafait et al. (2008) six-algorithm benchmark where it ranked lower on complex layouts. For Arabic manuscripts it fails due to dense diacritics, touching characters, and non-Manhattan layout assumptions. The adaptive variant is a significant improvement for printed historical documents.

## Sources
- Wong, K.Y., Casey, R.G., & Wahl, F.M. (1982). "Document Analysis System." IBM Journal of Research and Development, 26(6), pp. 647–657.
- Nikolaou, N., Makridis, M., Gatos, B., Stamatopoulos, N., & Papamarkos, N. (2010). "Segmentation of historical machine-printed documents using Adaptive Run Length Smoothing." Image and Vision Computing, 28(4), pp. 590–604.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md`
