---
type: dataset
name: VML-MOC
year: 2019
pages: unknown
scripts: [arabic]
languages: [Arabic]
annotation_type: [lines]
format: custom
license: open
url: https://github.com/beratkurar/segmenting_multiply_oriented_and_curved_handwritten_textlines
url_status: verified
last_checked: 2026-07-05
topics: [text_line]
priority: high
status: drafted
last_updated: 2026-07-05
---

# VML-MOC

## TL;DR
An Arabic handwritten benchmark of Multiply-Oriented and Curved (MOC) text lines from the VML lab (Ben-Gurion University), designed specifically to stress-test text line segmentation on skewed, rotated, and curved reading paths.

## What it is / what it does
VML-MOC is a challenging Arabic historical/handwritten dataset in which text lines are written at multiple orientations and along curved paths — the exact failure case for horizontal-biased projection-profile and standard U-Net methods. Pages contain highly skewed, curved, and overlapping characters, heavy diacritics, and marginal notes. It is the go-to benchmark for demonstrating that a method handles non-horizontal, non-straight baselines rather than only clean horizontal lines.

## When to use it
- Evaluating robustness to **multi-orientation and curved baselines** — directly relevant to data samples 4.jpeg and 6.jpeg (fanning/cascading text).
- Benchmarking instance/segmentation methods on Arabic script with dense diacritics.
- Stress-testing seam-carving, GAN-based, or energy-map line extractors that claim orientation invariance.

## When NOT to use it
- Baseline (polyline) detection benchmarking — annotations are line masks/regions, not the cBAD polyline protocol; use badam or cbad-2019 for that.
- Large-scale pretraining — the set is small and curated for difficulty, not volume.

## How it connects
- Used by: GAN-based text line segmentation (see gan-tls), SeamFormer-style curved-line methods (see seamformer)
- Improves on: horizontal-only benchmarks that cannot expose orientation failures
- Datasets: complements vml-ahte (diacritic-heavy but less curved), badam (Arabic baselines)
- Related: seam-carving, gnn-text-lines

## Notes
This is arguably the single most on-target public dataset for the project's stated core problem (handwritten + multi-orientation + noisy Arabic). Year and exact page count to confirm during M2 URL verification.

## Sources
- Primary URL: https://github.com/beratkurar/segmenting_multiply_oriented_and_curved_handwritten_textlines (method repo referencing the dataset)
- Note: original host www.cs.bgu.ac.il/~berat/ is dead (404 via beratkurar.github.io as of 2026-07-05); dataset zip may need author contact
- Reported in: "GAN-based text line segmentation method for challenging handwritten documents," IJDAR 2025
- Last checked: 2026-07-05
- Originally extracted from: `docs/deep-research-gemini/document_analysis_papers_extraction.md` §9
