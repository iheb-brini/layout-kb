---
type: method
name: Voronoi Diagram-Based Segmentation
family: classical_bottom_up
task: [text_line, layout]
year_introduced: 1998
authors: [Kise, Sato, Iwata]
key_paper: kise-1998-voronoi
code: []
status: drafted
last_updated: 2026-05-12
---

# Voronoi Diagram-Based Segmentation

## TL;DR
Kise et al. (1998) construct an area Voronoi diagram from connected component boundaries, then classify Voronoi edges as inter-character, inter-line, or inter-block boundaries using only the statistical distribution of edge lengths — no domain-specific parameters required.

## What it is / what it does
The method computes the area Voronoi diagram using the shapes (not just centroids) of connected components as generators, so each Voronoi cell surrounds the full extent of a character or word. Voronoi edges represent loci of points equidistant from neighbouring components and form natural candidates for boundaries between document regions.

Edge classification uses three categories based on distance statistics: inter-character edges are short and roughly perpendicular to text direction; inter-line edges are longer and roughly parallel; inter-block edges are the longest. The classification thresholds are estimated automatically from the Voronoi edge length distribution — no prior knowledge of font size, resolution, or spacing conventions is needed.

By removing inter-character and inter-line edges while retaining inter-block edges, connected components are grouped into text blocks. The same framework applies at the text-line level by removing only inter-character edges.

Voronoi was among the top 3 performers in the Shafait et al. (2008) benchmark. Kise et al. (1998) tested on 128 images with non-Manhattan layout and skew 0–45°.

## When to use it
- Documents with arbitrary text orientations including non-Manhattan layouts.
- When skew detection as a preprocessing step should be avoided.
- Parameter-free gap estimation across varying fonts, sizes, and spacing.
- Bottom-up baseline for historical documents.

## When NOT to use it
- Documents with heavy noise or broken/touching characters (spurious or merged Voronoi cells).
- When inter-character and inter-line gaps are similar in size (edge classification fails).
- High-resolution scans with many small CCs (Voronoi computation is expensive).
- When text and non-text regions are intermixed without prior separation.

## How it connects
- Improves on: projection-profiles (handles skew and non-Manhattan layouts without preprocessing)
- Related: docstrum (another parameter-free bottom-up CC-based method), rlsa (complementary rectangular-block approach)
- Datasets: UW-III (Shafait 2008, top-3 performer); Kise et al. 128-image non-Manhattan test

## Notes
Area Voronoi (using component shapes) is more expensive than point Voronoi (using centroids) but more accurate for character-level boundary detection. For Arabic manuscripts, the method should handle RTL text since it is orientation-agnostic, but touching diacritics may merge characters causing classification errors.

## Sources
- Kise, K., Sato, A., & Iwata, M. (1998). "Segmentation of Page Images Using the Area Voronoi Diagram." Computer Vision and Image Understanding, 70(3), pp. 370–382.
- Kise, K., Sato, A., & Iwata, M. (1999/2000). "Document Image Segmentation as Selection of Voronoi Edges." ICDAR 1999.
- Shafait, F., Keysers, D., & Breuel, T.M. (2008). "Performance Evaluation and Benchmarking of Six-Page Segmentation Algorithms." IEEE Trans. PAMI, 30(6), pp. 941–954.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md`
