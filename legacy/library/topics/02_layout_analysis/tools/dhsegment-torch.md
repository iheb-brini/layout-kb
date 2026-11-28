---
type: tool
name: dhSegment-torch
license: GPL-3.0
language: Python
capabilities: [layout, text_line]
last_release: "0.x"
last_release_date: 2022-09
active: false
url: https://github.com/dhlab-epfl/dhSegment-torch
docker: false
status: drafted
last_updated: 2026-05-11
---

# dhSegment-torch

## TL;DR
PyTorch port of dhSegment, EPFL DHLAB's encoder-decoder for historical document segmentation; the most widely-cited historical-doc layout tool, though development has been quiet since 2022.

## What it is / what it does
dhSegment is a U-Net-style encoder-decoder built on a ResNet-50 backbone, originally introduced by Ares Oliveira, Seguin, and Kaplan at ICFHR 2018. It treats historical document segmentation as a pixel-level multi-class problem: each pixel gets a label (e.g., main text / marginalia / decoration / background). The PyTorch port (`dhSegment-torch`) is the current canonical implementation.

Training is straightforward: provide PAGE XML annotations, the package handles class extraction and loss weighting. Output is pixel masks, which require a post-processing step (CC extraction + polygon fitting) to produce PAGE XML predictions.

## When to use it
- Pixel-level layout segmentation on historical documents with PAGE XML training data.
- When you want a well-understood, citable baseline.
- For DIVA-HisDB and similar manuscript datasets.

## When NOT to use it
- Modern documents — use DiT or LayoutLMv3.
- Instance-level outputs needed — dhSegment is semantic-only; post-process to instances.
- When you need active maintenance — last meaningful release was 2022; bugs may sit unfixed.
- For text-line-only tasks — kraken or ARU-Net are more focused.

## How it connects
- Used by: many historical-doc pipelines as a baseline
- Improves on: nothing direct (early DL baseline for layout)
- Datasets: DIVA-HisDB, cBAD, custom historical collections
- Related: dhSegment (TensorFlow original, archived); ARU-Net (parallel work for lines)

## Notes
LTU connection: developed at EPFL DHLAB; complements the DIVA/Fribourg/Liwicki lineage. Less active since 2022 — Marcus's team likely uses kraken/eScriptorium for production and dhSegment-torch for benchmarks only.

## Sources
- Repo: https://github.com/dhlab-epfl/dhSegment-torch
- Paper: Ares Oliveira et al., "dhSegment: A Deep Learning Approach to Historical Document Processing," ICFHR 2018.
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-11
