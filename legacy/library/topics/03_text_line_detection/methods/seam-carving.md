---
type: method
name: Seam Carving for Text Line Segmentation
family: classical_bottom_up
task: [text_line]
year_introduced: 2011
authors: [Saabni, El-Sana]
key_paper: saabni-2011-seam-carving
code: []
status: drafted
last_updated: 2026-05-12
---

# Seam Carving for Text Line Segmentation

## TL;DR
Adapts the content-aware image retargeting technique (Avidan & Shamir 2007) to find minimum-energy left-to-right paths (seams) through inter-line gaps in historical documents; handles curved and skewed text lines naturally through dynamic programming.

## What it is / what it does
An energy map is computed from the binarised document image using a signed distance transform: pixels far from foreground receive high positive values while pixels within text regions receive negative values, making inter-line gaps into ridges of high energy. Dynamic programming finds the minimum-energy left-to-right path (seam) through this map; each seam represents a separating boundary between adjacent text lines.

The algorithm iteratively extracts seams: after each extraction, the corresponding text line region is identified and removed, and the process repeats for remaining lines. Touching components spanning two lines are split using the separating seam as a guide.

Saabni and El-Sana (2011) demonstrated the method on Arabic handwritten documents, reporting 98.9% line extraction accuracy with only 1.25% of word-parts misclassified (312/24,876). The 2014 extension uses a geodesic distance transform for better handling of grayscale documents where binarisation is unreliable.

Language-independence is a key property: the method uses no script-specific heuristics and has been demonstrated on Arabic, Hebrew, and English manuscripts.

## When to use it
- Curved and skewed text lines where straight-line assumptions fail.
- Historical manuscripts including Arabic, Hebrew, and Latin scripts.
- Documents where binarisation is available (or grayscale with geodesic variant).
- When touching components between adjacent lines need explicit splitting.

## When NOT to use it
- Documents with very large inter-word gaps within a single line (seam may cut through the line).
- Low-quality binarisation degrades the energy map and misdirects seams.
- Very closely packed lines where no clear energy ridge exists between them.
- Real-time processing (O(W×H) per seam; multiple seams needed).

## How it connects
- Related: astar-path-planning (similar path-finding approach with A* heuristic instead of DP), projection-profiles (much simpler but requires straight horizontal lines)
- Datasets: Arabic handwritten dataset (Saabni & El-Sana 2011, 98.9% accuracy)

## Notes
Seam carving is particularly relevant for the LTU Arabic manuscript project because it is language-independent and handles the curved/skewed text lines common in historical Arabic manuscripts. The geodesic variant is preferred when binarisation of manuscript images is uncertain.

## Sources
- Saabni, R. & El-Sana, J. (2011). "Language-independent text lines extraction using seam carving." ICDAR 2011, pp. 563–568.
- Saabni, R., Asi, T., & El-Sana, J. (2014). "Text line extraction for historical document images." Pattern Recognition Letters, 35, pp. 23–33.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/text_line_methods.md`
