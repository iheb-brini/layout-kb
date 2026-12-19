---
id: paper/arxiv-2010.04159
type: paper
title: "Deformable DETR: Deformable Transformers for End-to-End Object Detection"
aliases: ["Deformable DETR", "Zhu et al. 2021", "Zhu et al. 2020"]
blocks: [B2]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s1: arXiv PDF v4 (18 Mar 2021, 16 pages, read in full 2026-12-19): title block and Abstract p. 1"
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s2: Sec. 1 Introduction pp. 1-2 and Fig. 1 p. 2"
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s3: Sec. 3 Revisiting Transformers and DETR, pp. 3-5"
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s4: Sec. 4.1 Deformable Transformers, Eq. 2 and Eq. 3, Fig. 2, pp. 5-7"
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s5: Sec. 4.2 Additional improvements and variants, p. 7; Appendix A.3 and A.4, pp. 12-13"
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s6: Sec. 5 Experiment, Dataset and Implementation Details, p. 7"
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s7: Sec. 5.1 and Table 1, pp. 7-8"
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s8: Sec. 5.2 and Table 2, pp. 8-9"
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s9: Sec. 5.3 and Table 3, pp. 8-9"
  - url: https://export.arxiv.org/api/query?id_list=2010.04159
    where: "s10: arXiv API entry read 2026-12-19: title, six authors, published 2020-10-08T17:59:21Z, updated v4 2021-03-18, comment 'ICLR 2021 Oral'"
  - url: https://api.github.com/repos/fundamentalvision/Deformable-DETR
    where: "s11: GitHub API read 2026-12-19: html_url https://github.com/fundamentalvision/Deformable-DETR, license.spdx_id Apache-2.0, language Python, pushed_at 2024-05-16T03:54:39Z"
  - url: https://huggingface.co/Aryn/deformable-detr-DocLayNet/blob/d5503a90ae08dd43565de6984a5dd7924cad2400/README.md
    where: "s12: model card section 'BibTeX entry and citation info' lines 83-96 (cites this paper); see method/aryn-deformable-detr"
  - url: leads/inbox/L-000181-1.json
    where: "s13: proposal file written by lead L-000181"
  - url: leads/queue.jsonl
    where: "s14: lead L-000391, read_paper paper/arxiv-2005.12872 (DETR), present 2026-12-19"
links: [method/aryn-deformable-detr, metric/coco-map, metric/coco-ap50, paper/arxiv-1405.0312, paper/arxiv-2005.12872, paper/arxiv-2407.17140, code/fundamentalvision-deformable-detr]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Paper by Xizhou Zhu, Weijie Su, Lewei Lu, Bin Li, Xiaogang Wang and Jifeng Dai (SenseTime Research; USTC; CUHK), arXiv v1 8 Oct 2020, published at ICLR 2021 (Oral). [s1] [s10]
- It proposes Deformable DETR, whose attention modules attend only to a small set of key sampling points around a reference point, to fix DETR's slow convergence and low small-object accuracy. [s1] [s2]
- On COCO 2017 val it reaches 43.8 AP at 50 epochs against DETR's 42.0 AP at 500 epochs (Table 1). [s7]
- Two variants are added: iterative bounding-box refinement and a two-stage version. [s2] [s5]
- It is a general object detector; it does not mention documents or layout. Its B2 relevance is through `method/aryn-deformable-detr`, a Deformable DETR checkpoint trained on DocLayNet, whose model card cites this paper. [s1] [s12]

## Task(s) addressed
- General end-to-end object detection on natural images (COCO 2017). [s6]
- B2 relevance only as the architecture of a page-layout region detector used in this knowledge base. [s12]

## Method
- Deformable attention (Eq. 2): for each query, M heads each sample K points at learned offsets from a reference point, with bilinear interpolation; offsets and weights come from a linear projection of the query feature (3MK channels), weights normalised by softmax. [s4]
- Multi-scale deformable attention (Eq. 3) samples LK points across L feature levels using normalised reference coordinates; it degenerates to deformable convolution when L = 1, K = 1 and the value projection is the identity. [s4]
- Encoder: deformable self-attention over 4 levels built from ResNet C3-C5 (1x1 conv) plus a 3x3 stride-2 conv on C5, all 256 channels, with a learned scale-level embedding and no FPN. [s4]
- Decoder: only cross-attention is replaced by multi-scale deformable attention; self-attention between object queries is unchanged; reference points come from the query embedding via a linear layer and sigmoid; boxes are predicted as offsets from the reference point. [s4] [s5]
- Iterative bounding-box refinement: each of the D = 6 decoder layers refines the previous layer's box, with gradients blocked at the previous box. [s5]
- Two-stage: an encoder-only Deformable DETR predicts a box per feature-map pixel; top-scoring boxes (no NMS) become the decoder's object queries. [s5]
- Encoder complexity is linear in feature-map size, O(HWC^2); decoder cross-attention O(NKC^2) is independent of HW. [s4]
- Card for the document-trained checkpoint: `method/aryn-deformable-detr`. No generic `method/deformable-detr` card was created (natural-image detector; see log). [s12]

## Datasets used
- COCO 2017: train on train, evaluate on val and test-dev; no `dataset/coco` card exists, because natural-image datasets are out of scope (HANDOVER section 2); see `paper/arxiv-1405.0312`. [s6]
- Backbone pre-trained on ImageNet (ResNet-50 for ablations). [s6]

## Reported results
- No rows were written to `results/inbox/L-000181.csv` from this paper: every number is on COCO (natural images), and this knowledge base keeps no COCO result rows (same choice as `paper/arxiv-2407.17140`). The numbers are listed here for reference. [s6] [s7]
- Training setup: 50 epochs, lr decay x0.1 at epoch 40, Adam lr 2e-4, weight decay 1e-4, Focal Loss weight 2, 300 object queries, M = 8, K = 4; run time on a V100. [s6]
- Table 1 (COCO 2017 val, ResNet-50), AP / AP50 / APS in pct, params, FLOPs, training GPU-hours, inference FPS: [s7]
  - DETR, 500 epochs: 42.0 / 62.4 / 20.5; 41 M; 86 G; 2000; 28. [s7]
  - DETR-DC5, 500 epochs: 43.3 / 63.1 / 22.5; 41 M; 187 G; 7000; 12. [s7]
  - Deformable DETR, 50 epochs: 43.8 / 62.6 / 26.4; 40 M; 173 G; 325; 19. [s7]
  - + iterative box refinement: 45.4 / 64.7 / 26.8; 40 M; 173 G; 325; 19. [s7]
  - ++ two-stage: 46.2 / 65.2 / 28.8; 40 M; 173 G; 340; 19. [s7]
- Table 2 ablation (COCO val): single-scale K = 1 39.7 AP; multi-scale inputs K = 1 41.4; K = 4 42.3; multi-scale attention K = 4 43.8; adding FPN 43.8, BiFPN 43.9. [s8]
- Table 3 (COCO test-dev, refinement + two-stage): ResNet-50 46.9 AP; ResNet-101 48.7; ResNeXt-101 49.0; ResNeXt-101 + DCN 50.1; with test-time augmentation 52.3. [s9]

## Code and weights
- Official code: https://github.com/fundamentalvision/Deformable-DETR (stated in the Abstract), Apache-2.0 per the GitHub API, last push 2024-05-16. [s1] [s11]
- Document-layout weights based on this architecture: `Aryn/deformable-detr-DocLayNet` on Hugging Face, carded as `method/aryn-deformable-detr`. [s12]

## Limitations stated by authors
- Deformable attention causes unordered memory access, so it is still slightly slower than traditional convolution; Deformable DETR is about 25% slower than Faster R-CNN + FPN at similar FLOPs. [s7]
- No other limitations are stated. [s1]

## Leads raised
- `leads/inbox/L-000181-1.json`: `check_code` `code/fundamentalvision-deformable-detr`. [s13]
- Not proposed: `read_paper` `paper/arxiv-2005.12872` (DETR), because lead L-000391 already targets it. [s14]
