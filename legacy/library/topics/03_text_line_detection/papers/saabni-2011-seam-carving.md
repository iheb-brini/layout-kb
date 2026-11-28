---
type: paper
key: saabni-2011-seam-carving
title: "Language-Independent Text Lines Extraction Using Seam Carving"
authors: [Saabni, El-Sana]
year: 2011
venue: ICDAR
doi: ""
arxiv: ""
topics: [text_line]
introduces: [seam-carving]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Saabni & El-Sana (2011) — Seam Carving for Text Lines

## TL;DR
Adapts seam-carving (originally for image retargeting) to find minimum-energy separating paths between adjacent text lines, achieving 98.9% line extraction accuracy on Arabic handwritten manuscripts without script-specific heuristics.

## What it is / what it does
The algorithm computes a signed distance transform of the binarized document image: pixels far from any foreground receive high positive values, pixels within text receive negative values. Inter-line gaps form ridges of high energy. Dynamic programming then finds the minimum-energy left-to-right path (seam) through this energy map, representing the separating boundary between two adjacent text lines.

Seams are extracted iteratively: after each extraction, the text line region is identified and removed, and the process repeats. Touching components that span two lines are split using the separating seam as a guide. A follow-up paper (Saabni, Asi & El-Sana, Pattern Recognition Letters 2014) extended the approach to grayscale documents using geodesic distance transforms.

On Arabic handwritten manuscripts, the method extracted 98.9% of lines correctly, misclassifying only 1.25% of word-parts (312/24,876).

## When to use it
- Language-independent baseline (no script-specific tuning).
- Documents with moderate skew and variable line spacing.
- Arabic, Hebrew, English, and other script manuscripts.
- When binary or grayscale images are available (grayscale via geodesic extension).

## When NOT to use it
- Documents with very closely touching or heavily overlapping lines where energy map ridges collapse.
- When binarization quality is poor (energy map degrades with noisy binarization).
- Computational cost O(W×H) per seam may be prohibitive for very high-resolution images with many lines.

## How it connects
- Improves on: projection profile methods (handles skew and curved lines naturally)
- Related: asi-2014-astar (A* path planning by the same group, complementary approach)
- Used by: various pipeline systems for Arabic and Hebrew manuscript processing

## Notes
The El-Sana group at Ben-Gurion University produced several influential text line segmentation papers for Arabic/Hebrew manuscripts. This paper established seam carving as a practical, language-independent alternative to heuristic-based methods. The 2014 extension with geodesic distance transforms is particularly relevant for degraded historical documents.

## Sources
- Originally extracted from: `docs/02_classical_methods/text_line_methods.md` §3, `docs/01_original_prompt/literature_study.md` §1.2
- Last checked: 2026-05-12
