---
type: paper
key: ares-oliveira-2018-dhsegment
title: "dhSegment: A Deep Learning Approach to Historical Document Processing"
authors: [Ares Oliveira, Seguin, Kaplan]
year: 2018
venue: ICFHR
doi: "10.1109/ICFHR-2018.2018.00011"
arxiv: ""
topics: [layout_analysis, text_line]
introduces: [dhsegment]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Ares Oliveira, Seguin & Kaplan (2018) — dhSegment

## TL;DR
Introduces dhSegment, a general-purpose ResNet-50 + U-Net decoder architecture for pixel-level historical document segmentation that transfers ImageNet features for any labeling task — from baselines to region types to ornament detection.

## What it is / what it does
dhSegment uses a pretrained ResNet-50 as encoder (ImageNet initialization) with a U-Net-style decoder for pixel-level segmentation. The key insight is that transfer learning from ImageNet through the ResNet encoder dramatically improves performance even though ImageNet images are very different from historical documents. The architecture is task-agnostic: the same model backbone can be trained for baseline detection, region segmentation, ornament detection, page border extraction, or any other pixel-labeling task.

Results on DIVA-HisDB: pixel-level F1 above 0.90 for main text regions. Results on cBAD 2017: competitive with ARU-Net. The tool became one of the most widely used in the digital humanities community.

Code: TensorFlow original (`github.com/dhlab-epfl/dhSegment`); PyTorch rewrite (`github.com/dhlab-epfl/dhSegment-torch`, GPL-3.0, actively maintained with PyTorch Lightning).

## When to use it
- Any pixel-level annotation task on historical documents (not just baselines — also regions, ornaments, borders).
- When strong transfer learning from ImageNet is desired.
- Digital humanities labs without large GPU budgets (efficient fine-tuning from pretrained weights).
- When a production-ready tool with community support is needed.

## When NOT to use it
- Instance-level segmentation tasks where individual baselines must be distinguished (requires post-processing).
- When Apache 2.0 license is required (dhSegment-torch is GPL-3.0).
- As a current SOTA baseline — newer methods (kraken, HI-SAM) have surpassed it on benchmark metrics.

## How it connects
- Improves on: earlier FCN approaches without ImageNet transfer learning
- Related: gruning-2019-arunet (contemporaneous; ARU-Net uses attention + residual U-Net)
- Used by: many DH labs for historical document analysis; eScriptorium ecosystem
- Datasets: diva-hisdb (primary evaluation), cbad-2017

## Notes
EPFL DHLAB (Frederic Kaplan, Sofia Ares Oliveira, Benoit Seguin). One of the most cited tools in the DH community. The PyTorch rewrite (dhSegment-torch) is the practical choice for current use. The paper demonstrates that a generic pixel-classification approach outperforms many task-specific classical methods.

## Sources
- DOI: 10.1109/ICFHR-2018.2018.00011
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §2.4, `docs/01_original_prompt/comprehensive_literature_review.md` §3.1
- Last checked: 2026-05-12
