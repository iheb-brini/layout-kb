---
type: method
name: SeamFormer
family: hybrid_dl
task: [text_line]
year_introduced: 2023
authors: [Vadlamudi, Krishna, Sarvadevabhatla]
key_paper: vadlamudi-2023-seamformer
code: []
status: drafted
last_updated: 2026-10-15
---

# SeamFormer

## TL;DR
A two-stage hybrid method that fuses a multi-task Vision Transformer (binarization + "scribble"/strike-through map) with classical seam-carving over a learned energy map, producing tight polygonal text lines that route around diacritics on dense, high-aspect-ratio manuscripts.

## What it is / what it does
Stage 1 is an encoder-decoder multi-task ViT that simultaneously predicts a binarized text map and a coarse "scribble map" identifying each line's core. Stage 2 builds a custom energy map from these outputs — a Gradient Map raises energy barriers at character edges, a Smoothing Map blurs inter-character gaps to prevent cutting through words — then runs dynamic-programming seam generation to produce minimum-energy seams between lines. The result is precise polygonal line delineations that elegantly avoid complex diacritics and overlapping ascenders/descenders.

## When to use it
- **Curved, dense, high-aspect-ratio handwriting** — palm-leaf, Arabic diacritic-heavy, and other unstructured flows.
- When you need tight polygons (for downstream HTR) rather than just baselines.
- When touching/overlapping lines defeat semantic U-Nets.

## When NOT to use it
- Clean horizontal print where projection profiles already suffice.
- When only a coarse baseline polyline is required (heavier than needed).

## How it connects
- Improves on: seam-carving (adds learned energy map), unet (adds instance/topology awareness)
- Related: linetr (also DETR/energy-map hybrid), hi-sam-method
- Datasets: evaluated on dense handwritten manuscripts; relevant to vml-moc, vml-ahte

## Notes
The hybrid deep+heuristic recipe is a strong candidate for the project's curved-baseline cases (samples 4.jpeg, 6.jpeg). The seam-carving stage is inherently orientation-tolerant. Confirm authors/venue and add key_paper slug in M2.

## Sources
- Project page: https://ihdia.iiit.ac.in/seamformer/ (IIIT Hyderabad)
- Originally extracted from: `docs/deep-research-gemini/Historical Text Line Detection Research.md` §Multi-Task Hybrid Architectures
