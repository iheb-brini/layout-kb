---
type: tool
name: P2PaLA
license: GPL-3.0
language: Python
capabilities: [layout, text_line]
last_release: "unknown"
last_release_date: 2019-01
active: false
url: https://github.com/lquirosd/P2PaLA
docker: false
status: drafted
last_updated: 2026-05-12
---

# P2PaLA

## TL;DR
CNN-based pixel-to-PAGE layout analysis tool that was one of the first systems to output PAGE XML directly from neural segmentation; now low-maintenance with its functionality partly absorbed into Transkribus.

## What it is / what it does
P2PaLA (Page to PAGE Layout Analysis) was created by Lorenzo Quiros and adopts an end-to-end CNN approach for document layout analysis: it takes a document image and produces PAGE XML output directly, without intermediate format conversion. It handles both region segmentation and baseline detection.

The architecture uses a convolutional encoder-decoder trained on PAGE XML ground truth. The tool competed at ICDAR 2017 cBAD as the UPVLC submission, achieving 3rd place on the simple baseline track and competitive results on complex baselines.

## When to use it
- Historical/archival documents where PAGE XML ground truth already exists for training.
- As a baseline for comparing CNN-based page layout methods.
- Research settings where direct PAGE XML output from a neural network is required.

## When NOT to use it
- New projects — kraken or dhSegment-torch offer better maintenance and community support.
- Production workflows — low activity means bugs may go unfixed.
- When GPU memory is constrained — full-image CNN inference can be demanding.

## How it connects
- Used by: Transkribus (design influenced its layout detection component)
- Improves on: classical rule-based layout methods
- Datasets: cBAD (ICDAR 2017 competition)
- Related: dhsegment-torch, kraken, transkribus

## Notes
Historical significance: one of the first tools to directly output PAGE XML from neural segmentation, predating the widespread adoption of dhSegment. Functionality largely superseded by kraken's segmentation module and Transkribus's proprietary engine.

## Sources
- Repo: https://github.com/lquirosd/P2PaLA
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
