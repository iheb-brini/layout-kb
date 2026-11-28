---
type: tool
name: SAM (Segment Anything Model)
license: Apache-2.0
language: Python
capabilities: [layout, text_line]
last_release: "1.0"
last_release_date: 2023-04
active: true
url: https://github.com/facebookresearch/segment-anything
docker: false
status: drafted
last_updated: 2026-05-12
---

# SAM (Segment Anything Model)

## TL;DR
Meta's foundation segmentation model trained on 1 billion masks that enables zero-shot promptable segmentation; a promising but not yet mature tool for document layout analysis requiring fine-tuning or prompt engineering for document domains.

## What it is / what it does
SAM (Segment Anything Model) is a foundation model from Meta AI Research trained on SA-1B, a dataset of over 1 billion segmentation masks across 11 million images. It accepts point, bounding box, or mask prompts and returns high-quality segmentation masks interactively.

SAM 2 (`https://github.com/facebookresearch/sam2`) extends SAM to video, with an improved architecture that also improves static image segmentation. For document analysis, SAM's broad pre-training gives it strong zero-shot generalization, but it was trained on natural images and requires either fine-tuning or careful prompt engineering to handle document-specific objects (text regions, tables, illustrations).

Derivative works include Grounded-SAM (combining Grounding DINO with SAM for text-prompted segmentation) and HI-SAM (hierarchical text segmentation).

## When to use it
- Interactive annotation workflows where human point/box prompts guide region delineation.
- Zero-shot layout segmentation prototyping when no training data is available.
- As a component in annotation tools to accelerate ground truth creation.
- Research on foundation model adaptation to document domains.

## When NOT to use it
- Fully automatic document layout analysis pipelines — SAM requires prompts; use Detectron2/YOLOv8 for fully automated detection.
- Production historical document processing — better-tuned tools (kraken, dhSegment-torch) exist.
- When PAGE XML output is required — SAM outputs masks only.

## How it connects
- Improves on: general segmentation methods (masks without prompts)
- Related: hi-sam, detectron2, dhsegment-torch
- Datasets: SA-1B (training); evaluated on document datasets via derivative works

## Notes
The adaptation of SAM to historical handwritten documents is an open research area at LTU. Key challenges: SAM was trained on natural images, document textures are very different; Arabic/Gothic script layouts have no pre-trained SAM variants. Interactive segmentation via SAM+eScriptorium integration is a speculated future direction.

## Sources
- SAM repo: https://github.com/facebookresearch/segment-anything
- SAM 2 repo: https://github.com/facebookresearch/sam2
- Grounded-SAM: https://github.com/IDEA-Research/Grounded-Segment-Anything
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
