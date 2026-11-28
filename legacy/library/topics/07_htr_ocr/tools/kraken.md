---
type: tool
name: kraken
license: Apache-2.0
language: Python
capabilities: [layout, text_line, htr, ocr]
last_release: "5.x"
last_release_date: 2025-01
active: true
url: https://github.com/mittagessen/kraken
docker: false
status: drafted
last_updated: 2026-05-12
---

# kraken

## TL;DR
Purpose-built OCR system for historical and non-Latin documents; the most mature fully open-source tool for historical document processing, and the backend powering eScriptorium.

## What it is / what it does
Kraken is a turn-key document analysis system created by Benjamin Kiessling (EPFL/PSL Paris). It covers the full pipeline from binarization through baseline detection, text-line polygon extraction, layout region segmentation, and HTR/OCR recognition.

The segmentation engine uses a learned superpixel approach with a neural network backbone to produce baselines and their polygonal envelopes rather than simple bounding boxes. This makes it especially suitable for curved or slanted historical baselines. A configurable VGSL-specified recognition network (ResNet or LSTM/Transformer variants) handles the recognition step. Models are distributed via a Zenodo community model zoo.

Right-to-left and bidirectional script support is built in, making kraken one of the few tools that handles Arabic, Hebrew, and other non-Latin historical scripts natively.

## When to use it
- Full historical document pipeline from segmentation through recognition.
- Right-to-left or non-Latin historical manuscripts.
- When you need PAGE XML or ALTO XML output throughout.
- When annotation and training iteration is done in eScriptorium (kraken is its backend).
- When you want an actively maintained, citable, community-supported tool.

## When NOT to use it
- Modern printed documents — Tesseract or docTR may suffice with less setup.
- When GPU-free inference on large batches is needed — kraken recognition benefits significantly from GPU.
- When instance-level layout regions must be in COCO format — kraken outputs PAGE/ALTO, not COCO.

## How it connects
- Used by: eScriptorium (frontend), OCR-D (as a processor module)
- Improves on: ocropus (forked from, adds RTL support and baseline detection)
- Datasets: cBAD, BADAM, DIVA-HisDB
- Related: eScriptorium, calamari, ocr-d

## Notes
Created by Benjamin Kiessling, who also produced the BADAM Arabic-script dataset. Strong LTU relevance: the Marcus Liwicki group likely uses kraken/eScriptorium for production historical HTR. Model zoo at `https://zenodo.org/communities/ocr_models/`.

## Sources
- Repo: https://github.com/mittagessen/kraken
- Docs: https://kraken.re/
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
