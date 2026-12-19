---
id: paper/arxiv-2407.17140
type: paper
title: "RT-DETRv2: Improved Baseline with Bag-of-Freebies for Real-Time Detection Transformer"
aliases: ["RT-DETRv2 technical report", "Lv et al. 2024"]
blocks: [B2]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s1: arXiv PDF v1 (24 Jul 2024, 4 pages, read in full 2026-12-19): title block and Abstract p. 1"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s2: Sec. 1 Introduction, p. 1"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s3: Sec. 2 Method, Sec. 2.1 Framework, p. 2"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s4: Sec. 2.2 Training Scheme, p. 2"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s5: Sec. 3.1 Implementation Details and Table 1, p. 2"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s6: Sec. 3.2 Evaluation, p. 2"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s7: Sec. 3.3 Results and Table 2 with caption, p. 3"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s8: Sec. 3.4 Ablations, Tables 3 and 4, p. 3"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s9: References, p. 4 (Zhao et al. 2024, 'Detrs beat yolos on real-time object detection', CVPR 2024; Zhu et al. 2020, Deformable DETR)"
  - url: https://export.arxiv.org/api/query?id_list=2407.17140
    where: "s10: arXiv API entry read 2026-12-19: title, six authors, published 2024-07-24T10:20:19Z"
  - url: https://api.github.com/repos/lyuwenyu/RT-DETR
    where: "s11: GitHub API read 2026-12-19: html_url https://github.com/lyuwenyu/RT-DETR, license.spdx_id Apache-2.0, language Python, pushed_at 2026-12-04T07:36:29Z"
  - url: https://github.com/lyuwenyu/RT-DETR/blob/df2a96c8c3a098567a1149bf0248da6efe6d495d/rtdetrv2_pytorch/README.md
    where: "s12: section 'Model Zoo', table 'Base models', lines 36-42 (config and checkpoint links per model)"
  - url: leads/inbox/L-000164-1.json
    where: "s13: proposal file written by lead L-000164"
  - url: leads/queue.jsonl
    where: "s14: lead L-000377, read_paper paper/arxiv-2304.08069 (RT-DETR), present 2026-12-19"
links: [method/rtdetrv2, metric/coco-map, metric/coco-ap50, paper/arxiv-1405.0312, paper/arxiv-2304.08069, code/lyuwenyu-rt-detr]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Technical report by Wenyu Lv, Yian Zhao, Qinyao Chang, Kui Huang, Guanzhong Wang and Yi Liu (Baidu Inc.; Peking University Shenzhen Graduate School), arXiv v1 24 Jul 2024. [s1] [s10]
- It presents RT-DETRv2, an improved version of the real-time detector RT-DETR, with a set of "bag-of-freebies" and an optimised training strategy. [s1]
- Changes: distinct numbers of deformable-attention sampling points per feature scale, an optional `discrete_sample` operator replacing `grid_sample`, dynamic data augmentation, and scale-adaptive learning rates. [s1]
- Trained on COCO train2017 and evaluated on COCO val2017; RT-DETRv2 gains 0.0 to 1.4 AP over RT-DETR at equal parameter count and FPS (Table 2). [s6] [s7]
- It is a general object detector; it does not mention documents or layout. [s1] [s6]

## Task(s) addressed
- General real-time object detection (B2 relevance: the detector is used as a page-layout region detector elsewhere in this knowledge base, see `method/rtdetrv2`). [s1] [s2]
- Evaluation is on natural images only (COCO val2017). [s6]

## Method
- `method/rtdetrv2`: framework unchanged from RT-DETR except the deformable attention module of the decoder. [s3]
- Distinct number of sampling points per scale in the decoder's deformable attention (RT-DETR uses the same number at every scale). [s3]
- Optional discrete sampling: sampling offsets are rounded, bilinear interpolation is dropped, gradients of the offset-prediction parameters are turned off; train with `grid_sample`, fine-tune and deploy with `discrete_sample`. [s3]
- Dynamic data augmentation: RT-DETR augmentation early; RandomPhotometricDistort, RandomZoomOut, RandomIoUCrop and MultiScaleInput turned off in the last two epochs. [s4]
- Scale-adaptive hyperparameters: higher backbone learning rate for light detectors, lower for large ones (Table 1). [s4] [s5]
- RT-DETR itself (Zhao et al., CVPR 2024) supplies the efficient hybrid encoder and uncertainty-minimal query selection. [s2] [s9]

## Datasets used
- COCO train2017 for training and COCO val2017 for evaluation; no `dataset/coco` card exists, because natural-image datasets are out of scope (HANDOVER section 2); see `paper/arxiv-1405.0312`. [s6]
- Backbones are ResNet models pre-trained on ImageNet. [s5]

## Reported results
- No rows were written to `results/inbox/L-000164.csv`: every number is on COCO val2017 (natural images), and this knowledge base keeps no COCO result rows (same choice as `paper/arxiv-1405.0312`). The numbers are listed here for reference. [s6] [s7]
- Table 2 (T4 GPU, TensorRT FP16, batch 1, input 640x640), metric AP val / AP50 val in pct: [s7]
  - RT-DETRv2-S, ResNet18, 20 M params, 217 FPS: 47.9 / 64.9 (RT-DETR-S: 46.5 / 63.8). [s7]
  - RT-DETRv2-M, ResNet34, 31 M params, 161 FPS: 49.9 / 67.5 (RT-DETR-M: 48.9 / 66.8). [s7]
  - RT-DETRv2-M*, ResNet50, 36 M params, 145 FPS: 51.9 / 69.9 (RT-DETR-M*: 51.3 / 69.6). [s7]
  - RT-DETRv2-L, ResNet50, 42 M params, 108 FPS: 53.4 / 71.6 (RT-DETR-L: 53.1 / 71.3). [s7]
  - RT-DETRv2-X, ResNet101, 76 M params, 74 FPS: 54.3 / 72.8 (RT-DETR-X: 54.3 / 72.7). [s7]
- Table 3 (RT-DETRv2-S, `grid_sample`): total sampling points 86,400 / 64,800 / 43,200 / 21,600 give AP val 47.9 / 47.8 / 47.7 / 47.3 and AP50 val 64.9 / 64.8 / 64.7 / 64.3. [s8]
- Table 4 (`discrete_sample`), AP val / AP50 val: S 47.4 / 64.8; M 49.2 / 67.1; M* 51.4 / 69.7; L 52.9 / 71.3. [s8]
- Total sampling points = num_head x num_point x num_query x num_decoder. [s8]

## Code and weights
- Official code: https://github.com/lyuwenyu/RT-DETR (stated in the Abstract), Apache-2.0 per the GitHub API. [s1] [s11]
- The `rtdetrv2_pytorch/README.md` Model Zoo links one config and one COCO checkpoint per model, e.g. RT-DETRv2-L `configs/rtdetrv2/rtdetrv2_r50vd_6x_coco.yml` and `rtdetrv2_r50vd_6x_coco_ema.pth`. [s12]
- The README labels differ from the paper: README "RT-DETRv2-M*" uses the r34vd config and README "RT-DETRv2-M" the r50vd_m config, the reverse of the paper's Table 2; README RT-DETRv2-S shows 48.1 AP (checkpoint `rtdetrv2_r18vd_120e_coco_rerun_48.1.pth`) against 47.9 in the paper. [s7] [s12]
- Weights licence: not stated separately from the repository licence; open question. [s11] [s12]

## Limitations stated by authors
- Discrete sampling costs up to 0.7 AP val (Table 4 vs Table 2), described as "not ... a noticeable reduction in AP50". [s7] [s8]
- Fewer sampling points cause no "significant degradation", which the authors say makes practical use "unlikely to be affected in most industrial scenarios". [s8]
- No other limitations are stated. [s1]

## Leads raised
- `leads/inbox/L-000164-1.json`: `check_code` `code/lyuwenyu-rt-detr`. [s13]
- Not proposed: `read_paper` `paper/arxiv-2304.08069` (RT-DETR), because lead L-000377 already targets it. [s14]
