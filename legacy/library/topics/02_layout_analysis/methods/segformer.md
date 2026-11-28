---
type: method
name: SegFormer
family: transformer
task: [layout, text_line]
year_introduced: 2021
authors: [Xie, Wang, Yu, Anandkumar, Alvarez, Luo]
key_paper: ""
code: []
status: stub
last_updated: 2026-07-05
---

# SegFormer

## TL;DR
An efficient semantic-segmentation transformer with a hierarchical encoder and a lightweight all-MLP decoder, used as a backbone for historical document layout and text-line segmentation; drops positional encoding so it tolerates variable input resolution.

## What it is / what it does
SegFormer pairs a hierarchically-structured Transformer encoder (no positional encoding, so resolution-flexible) with a minimal MLP decoder, achieving strong precision at low computational cost. In HDIA it serves as a semantic backbone alongside Swin Transformers, which instead compute self-attention in shifted local windows.

## How it connects
- Related: dit, mask2former, hookformer (transformer layout backbones)
- Datasets: diva-hisdb, u-diads-bib

## Sources
- Originally extracted from: `docs/deep-research-gemini/Historical Text Line Detection Research.md` §SegFormer and Swin Transformers
