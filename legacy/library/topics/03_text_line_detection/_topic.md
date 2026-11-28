---
name: Text line detection
type: topic
topic_slug: text_line
status: stub
last_updated: 2026-05-11
---

# Topic 03 — Text line detection

## Scope

Detection of individual text lines — represented as baselines, polygonal regions, or pixel masks. Covers horizontal/straight lines, curved baselines, and fanning/non-linear text. Reading-order inference is a separate topic (06).

## Key questions

- How well do current methods handle extreme curved baselines (samples 4.jpeg, 6.jpeg) without manuscript-specific fine-tuning?
- Mask R-CNN-style instance segmentation vs. semantic + clustering (ARU-Net, dhSegment) — which is more robust for our use case?
- How few annotated pages does it take to adapt to a new manuscript style (HookFormer's 3-image regime)?

## Open gaps

- GNN-based methods after Mechi et al. (2023) — no follow-up.
- DETR / RT-DETR applied to text-line detection (used for regions only).
- Mask2Former for text lines — zero published work.
- SAM 2 / SAM 3 adaptation beyond Hi-SAM / CHSAM.

## Local notes

cBAD is the canonical benchmark; complex track scores plateau around 0.85–0.92. Samples 4.jpeg and 6.jpeg likely require novel methods.
