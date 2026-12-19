---
id: method/hybridla
type: method
title: HybriDLA
aliases: ["HybriDLA: Hybrid Generation for Document Layout Analysis", "Hybrid Method (ours)"]
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2511.19919v1
    where: "s1 - PDF v1: Abstract and Figure 1 p. 1; Introduction pp. 1-2; Figure 2 and 'Feature Fusion Encoder' p. 3; 'Hybrid Generative Decoder' (Eq. 1) p. 4; 'Experiment Setup' pp. 4-5; Table 1 p. 5; Tables 2-3 p. 6; Tables 4-5 p. 7; Appendix A p. 10; Appendix B pp. 10-12; Table 6 p. 12; Table 7 p. 13"
  - url: https://arxiv.org/html/2511.19919v1
    where: "s2 - HTML v1, Tables 1-7 (element ids Sx4.T1 to Sx4.T5, A3.T6, A3.T7); cross-check of table values"
  - url: https://yufanchen96.github.io/projects/HybriDLA
    where: "s3 - project page named in the abstract; returned HTTP 404 on 2026-11-28"
  - url: https://api.github.com/users/yufanchen96/repos?per_page=100&sort=pushed
    where: "s4 - public repository list of the first author's GitHub account; read 2026-11-28"
  - url: results/results.csv
    where: "s5 - rows r-0019..r-0028 (method/hybridla, kind reported), read 2026-12-19"
links: [paper/arxiv-2511.19919, dataset/doclaynet, dataset/m6doc, metric/coco-map]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A layout detector for document page images, introduced in `paper/arxiv-2511.19919` (Abstract, p. 1; AAAI 2026 copyright footnote, p. 1). [s1]
- Two parts: a multi-scale feature fusion encoder (FFE) and a "hybrid generative decoder" that joins autoregressive query expansion (AQE) with diffusion-based refinement (DR) (Figure 2, p. 3; "Pipeline Overview", p. 3). [s1]
- Works with interchangeable backbones; the paper tests ResNet-50, ResNet-101, ViT-L, Swin-L and InternImage (Table 1, p. 5). [s1]
- Vision-only: no text or layout-token input (Table 1 modality columns, p. 5; Appendix A "Limitations", p. 10). [s1]

## Paradigm
- detection: a DETR-family set-prediction detector; the ablation builds it up from DETR, deformable attention and DINO denoising, then adds AQE (Table 3 and its caption, p. 6). [s1]
- The authors label it a "generative framework" and group it as "Hybrid Method", separate from region-based, DETR-based, diffusion-based and autoregressive detectors (Abstract, p. 1; Table 1 group headers, p. 5). [s1]

## Inputs / outputs
- Input: a document page image, passed through a backbone that yields multi-scale feature maps F_1..F_L ("Pipeline Overview" and "Feature Fusion Encoder", p. 3). [s1]
- Output: a set of layout elements, each an axis-aligned bounding box with a class label; the set size is not fixed in advance ("Pipeline Overview", p. 3; "Experiment Setup", Dataset, p. 4; "Hybrid Generative Decoder", p. 4). [s1]
- The paper describes and evaluates box outputs only; it reports no mask, polygon or reading-order results (Tables 1-7, pp. 5-7 and 12-13). [s1]
- Input image size is not stated (full text, pp. 1-15). [s1]

## Key idea (≤5 lines)
- Coarse to fine: start from a small set of queries covering broad regions, then refine boxes and add queries layer by layer; the authors motivate this by how people read a page (Introduction, pp. 1-2; Figure 1a, p. 1). [s1]
- FFE: each scale is first encoded locally (self-attention plus convolution), then scales are merged by cross-scale attention and lateral convolutions into one representation G, which also supplies the initial coarse proposals ("Feature Fusion Encoder", p. 3). [s1]
- AQE: queries are generated autoregressively, P(Q|X) = prod_t P(q_t | X, q_1:t-1) x P(EOS | X, q_1:N); a learned EOS criterion stops the expansion, so the number of queries depends on the page (Eq. 1, "Hybrid Generative Decoder", p. 4). [s1]
- DR: every decoder layer treats its input boxes as a noisy estimate and predicts a residual, y(t+1) = y(t) + delta(t); there is no forward noising process ("Hybrid Generative Decoder", p. 4). [s1]
- Training uses denoising queries built from perturbed ground truth, an auxiliary loss on every decoder layer, and auxiliary heads ("Hybrid Generative Decoder", p. 4). [s1]

## Reported results
- Rows r-0019..r-0028 of `results/results.csv` (DocLayNet r-0019..r-0023, M6Doc r-0024..r-0028); all are `reported`, metric `metric/coco-map`, in percent (Tables 1-2, pp. 5-6). [s1] [s5]

- `dataset/doclaynet`, rows 1-5: 74.4 (ResNet-50), 76.9 (ResNet-101), 78.8 (ViT-L), 80.4 (Swin-L), 83.5 (InternImage) (Table 1, p. 5). [s1]
- `dataset/m6doc`, rows 6-10: 62.1 (ResNet-50), 64.7 (ResNet-101), 68.6 (ViT-L), 68.1 (Swin-L), 71.4 (InternImage) (Table 2, p. 6). [s1]
- The same ten values appear in the HTML rendering of Tables 1 and 2. [s2]
- Split is not named in the paper ("official setting of each dataset") and input size is not stated; both are recorded as `unstated` in the rows ("Experiment Setup", Evaluation Protocol, pp. 4-5). [s1]
- The headline rows use 300 initial and 300 AQE queries on DocLayNet (Table 5, p. 7), and 6 decoder layers for ResNet-50 and Swin-L (Table 6, p. 12); decoder depth for the other three backbones is not stated. [s1]
- Settings in the same paper that score above the headline row for the same backbone on DocLayNet: ResNet-50 with 300 initial and 30 AQE queries, 77.4 (Table 5, p. 7); ResNet-50 with a deformable encoder instead of FFE, 76.2 (Table 4, p. 7); ViT-L with a deformable encoder, 79.0 (Table 4, p. 7). [s1]
- Table 5 (p. 7) and Table 7 (p. 13) print different values for Swin-L with 900 initial and 30 AQE queries: 75.7 and 77.3 (FFE+DR+AQE). [s1]
- No reproduced result exists: there is no released code or checkpoint to run. [s3]

## Code / weights
- None found as of 2026-11-28; no `code/` card exists for this method. [s3]
- Re-checked by curator L-000457 on 2026-12-19: the project page still returns HTTP 404 (also with a trailing slash and in lower case), and the GitHub account still lists the same four repositories. [s3] [s4]
- The abstract promises data and models at https://yufanchen96.github.io/projects/HybriDLA (Abstract, p. 1). [s1]
- That page returned HTTP 404 on 2026-11-28. [s3]
- The first author's GitHub account has no repository named HybriDLA (four public repositories: VL-DocIR, RPD, GraphDoc, RoDLA). [s4]

## Compute
- Parameters (`#Params` column, one value per backbone-detector pair): 95M (ResNet-50), 114M (ResNet-101), 385M (ViT-L), 270M (Swin-L), 392M (InternImage) (Table 1, p. 5). [s1]
- Training: 36 epochs, base batch size 40, AdamW, learning rate 2e-4, weight decay 1e-4, step drop by 10x at epoch 30, gradient clipping 0.5, EMA 0.9999, on Nvidia A100 GPUs; the number of GPUs and the wall-clock time are not stated (Appendix B "Implementation Details", p. 12). [s1]
- Inference speed, GPU memory and FLOPs: not stated (full text, pp. 1-15). [s1]
- The authors state that the method "comes with a high inference cost" and is "less practical for real-time or large-scale processing" (Appendix A "Limitations", p. 10). [s1]

## Curator notes
- Curator L-000457 (2026-12-19): every claim line checked against arXiv 2511.19919v1 (PDF, 15 pages: p. 1 abstract and copyright footnote, p. 3 Pipeline Overview / FFE / Figure 2, p. 4 Experiment Setup and Hybrid Generative Decoder with Eq. 1, p. 5 Table 1, p. 6 Tables 2-3, p. 7 Tables 4-5, p. 10 Limitations, p. 12 Implementation Details and Table 6, p. 13 Table 7), the project page and the GitHub repo list. All hold; the results pointer now names r-0019..r-0028. Status set to verified. [s1] [s3] [s4] [s5]
