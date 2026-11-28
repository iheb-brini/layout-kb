---
type: method
name: GAN-based Text Line Segmentation
family: hybrid_dl
task: [text_line]
year_introduced: 2025
authors: [Özşeker, Demir, Özkaya]
key_paper: ozseker-2025-gan-tls
code: []
status: drafted
last_updated: 2026-10-15
---

# GAN-based Text Line Segmentation

## TL;DR
Frames text line segmentation as image-to-image translation: a U-Net generator + PatchGAN discriminator (pix2pix) learns to produce per-line segmentation masks, reaching SOTA on curved/overlapping Arabic lines (VML-MOC).

## What it is / what it does
This approach treats TLS as a pix2pix translation problem — the generator maps the document image to a line-mask image, and a PatchGAN discriminator enforces realistic, sharp masks via an adversarial loss combined with a pixel-level translation loss. It was shown to isolate highly curved and overlapping Arabic text lines where semantic U-Nets fail.

Separately, GANs (CycleGAN, Pix2Pix) are also used for **data augmentation / restoration** of damaged manuscripts: synthesizing training pages or inpainting fire/water damage. In one study, adding 100 GAN-synthesized pages lifted line-detection precision from 3%→72% and recall 8%→77% on a fire-damaged corpus.

## When to use it
- **Curved/overlapping Arabic lines** (VML-MOC-style) — on-target for the project's multi-orientation problem.
- Severely **damaged/degraded** corpora where augmentation is needed to bootstrap a detector.

## When NOT to use it
- When abundant clean training data exists (simpler segmentation models suffice).
- When stable, reproducible training matters more than peak accuracy (GAN training is finicky).

## How it connects
- Improves on: unet (adversarial refinement of masks)
- Related: seamformer, sdadds-guelma (synthetic degradation), gan augmentation
- Datasets: vml-moc, vml-ahte

## Notes
Doubly relevant to the project: the segmentation variant targets multi-orientation Arabic, and the augmentation variant targets noise/damage — both halves of the stated problem.

## Sources
- Segmentation: "GAN-based text line segmentation method for challenging handwritten documents," IJDAR 2025 (VML-AHTE, VML-MOC)
- Augmentation: "Traiter des manuscrits endommagés par le feu…," Studi francesi 2025 (CycleGAN/Pix2Pix)
- Originally extracted from: `docs/deep-research-gemini/document_analysis_papers_extraction.md` §3, §9
