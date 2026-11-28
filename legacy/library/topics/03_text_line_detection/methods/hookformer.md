---
type: method
name: HookFormer
family: transformer
task: [text_line]
year_introduced: 2025
authors: []
key_paper: zottin-2025-fest
code: []
status: drafted
last_updated: 2026-07-05
---

# HookFormer

## TL;DR
A two-branch multiscale transformer with a "feature hooking" mechanism and Cross-Attention Swin blocks that fuses global context with fine-grained detail; a top performer at the ICDAR 2025 FEST few-shot text-line-segmentation competition.

## What it is / what it does
HookFormer runs a **Context Branch** (coarse, low-resolution features modeling global layout semantics) and a **Target Branch** (high-resolution, fine-grained features for precise character-boundary pixels). A feature-hooking mechanism aligns the two, and Cross-Attention Swin-Transformer blocks in a Cross-Interaction module exchange global/local information. In FEST 2025, adding a full-image-sized instance-segmentation model on top of HookFormer's patch-level predictions improved component connectivity and produced top-tier results on complex layouts. (The architecture originates from remote-sensing / glacier calving-front segmentation and was adapted to documents.)

## When to use it
- **Few-shot** line segmentation on complex layouts (FEST 3-page regime).
- When you need both global structure and crisp per-line boundaries in one model.

## When NOT to use it
- Simple horizontal print (over-engineered).
- When a lightweight UNet++ + connectivity-aware loss already matches it at lower cost (see sterzinger-2025-fewshot).

## How it connects
- Related: segformer, seamformer, arunet
- Datasets: u-diads-tl (FEST 2025 benchmark)
- Improves on: single-scale semantic segmentation for touching lines

## Notes
Directly relevant to the project's few-shot adaptation question. Note the counterpoint: Sterzinger et al. (2025) show a tiny UNet++ with topology-aware loss can match FEST winners — so HookFormer is a strong but not obviously necessary choice. Confirm authors/venue in M2.

## Sources
- FEST competition report: arXiv:2509.12965 (see zottin-2025-fest)
- HookFormer origin: "Contextual HookFormer for Glacier Calving Front Segmentation" (2024)
- Originally extracted from: `docs/01_original_prompt/text_line_detection_2024_2025.md`; `docs/deep-research-gemini/Historical Text Line Detection Research.md` §HookFormer
