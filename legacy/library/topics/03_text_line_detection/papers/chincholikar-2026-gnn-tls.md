---
type: paper
key: chincholikar-2026-gnn-tls
title: "Towards Text-Line Segmentation of Historical Documents Using Graph Neural Networks"
authors: [Chincholikar, Gopalan, Hasabnis]
year: 2026
venue: GRaM Workshop (PMLR 326)
doi: ""
arxiv: ""
topics: [text_line]
introduces: []
uses_datasets: [diva-hisdb]
status: stub
last_updated: 2026-10-15
---

# GNN text-line segmentation (GRaM 2026)

## TL;DR
Characters (frozen CRAFT detections) become graph nodes and line reconstruction becomes binary edge classification by a GNN pre-trainable on synthetic layouts; competitive with Doc-UFCN and SeamFormer on a new 15-manuscript Sanskrit benchmark and DIVA-HisDB.

## Sources
- https://proceedings.mlr.press/v326/chincholikar26a.html · OpenReview: https://openreview.net/forum?id=0GoutqIh3l
- Code/data: https://github.com/flame-cai/gnn-synthetic-layout-historical
- Authors confirmed via PMLR page 2026-10-15. Gemini report cited it as an undated OpenReview submission; published at the GRaM workshop (ICLR 2026).
- Originally extracted from: `library/topics/03_text_line_detection/surveys/recent-2024-2025.md` (Gemini deep-research reports)
