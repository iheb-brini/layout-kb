---
type: method
name: LineTR
family: transformer
task: [text_line]
year_introduced: 2024
authors: [Agrawal, Vadlamudi, Waseem, Joseph, Chitluri, Sarvadevabhatla]
key_paper: agrawal-2024-linetr
code: []
status: stub
last_updated: 2026-10-15
---

# LineTR

## TL;DR
A DETR-style transformer that predicts parametric strike-through line representations, paired with a CNN-Transformer text energy map and seam generation for final polygonal lines.

## What it is / what it does
LineTR uses a DEtection TRansformer to generate parametric representations of text strike-through lines, then computes a text energy map (CNN-Transformer) refined by a seam-generation step similar to SeamFormer. It is part of the family of hybrid deep + energy-map line extractors. A related counting-based alternative, LineCounter, formulates line segmentation as a counting task rather than direct polygon prediction.

## How it connects
- Related: seamformer (shared energy-map/seam idea), gnn-text-lines
- Datasets: dense handwritten manuscripts

## Sources
- Originally extracted from: `docs/deep-research-gemini/Historical Text Line Detection Research.md` §Multi-Task Hybrid Architectures
