---
id: paper/arxiv-2511.19919
type: paper
title: "HybriDLA: Hybrid Generation for Document Layout Analysis"
aliases: ["HybriDLA", "doi:10.1609/aaai.v40i4.37308"]
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2511.19919v1
    where: "s1 - arXiv abstract page: title, author list, submission history ([v1] 25 Nov 2025), Comments field, licence link"
  - url: https://arxiv.org/pdf/2511.19919v1
    where: "s2 - PDF v1, 15 pages: Abstract and Figure 1 p. 1; Introduction pp. 1-2; Related Work pp. 2-3; HybriDLA Framework pp. 3-4; Experiment Setup pp. 4-5; Table 1 p. 5; Tables 2-3 p. 6; Tables 4-5 and Conclusion p. 7; References pp. 8-9; Appendix A-B pp. 10-12; Table 6 p. 12; Table 7 and Appendix D p. 13; Figures 3-4 pp. 14-15"
  - url: https://arxiv.org/html/2511.19919v1
    where: "s3 - HTML v1, Tables 1-7 (element ids Sx4.T1 to Sx4.T5, A3.T6, A3.T7); used to cross-check every table value read from the PDF"
  - url: https://api.crossref.org/works/10.1609/aaai.v40i4.37308
    where: "s4 - Crossref record: title, author, container-title, volume, issue, page, issued"
  - url: https://yufanchen96.github.io/projects/HybriDLA
    where: "s5 - project page named in the abstract; returned HTTP 404 on 2026-11-28"
  - url: https://yufanchen96.github.io/
    where: "s6 - first author's homepage, publication entry 'HybriDLA: Hybrid Generation for Document Layout Analysis'; read 2026-11-28"
  - url: https://api.github.com/users/yufanchen96/repos?per_page=100&sort=pushed
    where: "s7 - public repository list of the first author's GitHub account; read 2026-11-28"
  - url: results/results.csv
    where: "s8 - rows r-0019..r-0028 (method/hybridla, kind reported), read 2026-12-19"
  - url: leads/queue.jsonl
    where: "s9 - leads with from = paper/arxiv-2511.19919 in leads/queue.jsonl (L-000372, L-000374, L-000378, L-000392) and leads/done.jsonl (L-000323), read 2026-12-19"
links: [method/hybridla, dataset/doclaynet, dataset/m6doc, metric/coco-map, method/dlaformer, method/rodla]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Authors: Yufan Chen, Omar Moured, Ruiping Liu, Junwei Zheng, Kunyu Peng, Jiaming Zhang, Rainer Stiefelhagen; arXiv v1 submitted 25 Nov 2025; Comments field: "Accepted by AAAI 2026 (Oral). Project page at https://yufanchen96.github.io/projects/HybriDLA". [s1]
- Published in Proceedings of the AAAI Conference on Artificial Intelligence, vol. 40, issue 4, pp. 3147-3155, issued 2026-03-14, DOI 10.1609/aaai.v40i4.37308. [s4]
- Proposes HybriDLA, a vision-only layout detector with a multi-scale feature fusion encoder and a decoder that combines autoregressive query expansion with diffusion-style box refinement (Abstract p. 1; HybriDLA Framework pp. 3-4). [s2]
- Best reported numbers: 83.5 mAP on DocLayNet (Table 1, p. 5) and 71.4 mAP on M6Doc (Table 2, p. 6), both with an InternImage backbone, 392M parameters. [s2]
- The paper's "state-of-the-art" claim is for vision-only models: Table 1 lists the multimodal DLAFormer at 83.8 mAP on DocLayNet, above HybriDLA's 83.5, and the text says 83.5 "nearly matches" it (Table 1 and "Experiment Results on DocLayNet", p. 5). [s2]

## Task(s) addressed
- Block B2, region detection: predicting axis-aligned bounding boxes with class labels for layout elements on a page image ("Experiment Setup", Dataset paragraph, p. 4). [s2]
- Input modality is the page image only; no text or OCR input is used (Table 1 modality columns V/L/T, p. 5; Appendix A "Limitations", p. 10). [s2]
- Problem targeted: the number of layout elements per page varies (the paper says "from 2 to 200"), which fixed-size query sets handle poorly (Introduction, p. 1). [s2]

## Method
- `method/hybridla`: feature fusion encoder (FFE) plus hybrid generative decoder; full description in the method card (HybriDLA Framework, pp. 3-4; Figure 2, p. 3). [s2]
- FFE: per-scale local feature encoding (self-attention and convolution), then attention-based cross-scale fusion with lateral convolutions, giving one representation G ("Feature Fusion Encoder", p. 3). [s2]
- Autoregressive query expansion (AQE): the query set is generated step by step, each query conditioned on the image feature and earlier queries, ending with an EOS token; the number of queries is not fixed in advance (Eq. 1, "Hybrid Generative Decoder", p. 4). [s2]
- Diffusion-based refinement (DR): each decoder layer treats its input prediction as a noisy estimate and adds a predicted residual, y(t+1) = y(t) + delta(t), "without any forward noise injection" ("Hybrid Generative Decoder", p. 4). [s2]
- Training aids: denoising queries initialised from perturbed ground truth, an auxiliary loss at each decoder layer, auxiliary heads ("Hybrid Generative Decoder", p. 4). [s2]
- Training recipe for all models: 36 epochs, AdamW, initial learning rate 2e-4 for a base batch size of 40, weight decay 1e-4, learning rate divided by 10 at epoch 30, gradient clipping at max norm 0.5, EMA of weights with decay 0.9999, Nvidia A100 GPUs (Appendix B "Implementation Details", p. 12). [s2]
- Backbones are "initialized from the official weights" and the detectors are trained from scratch; which pre-training data each backbone used is not stated for HybriDLA ("Experiment Setup", Implementation Details, p. 5). [s2]
- Not stated anywhere in the paper: input image size, data augmentation, number of GPUs, training time, inference speed, GPU memory (full text, pp. 1-15). [s2]

## Datasets used
- `dataset/doclaynet`: described by this paper as 80,863 page images with bounding boxes for 11 classes (Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title) ("Experiment Setup", Dataset, p. 4). [s2]
- `dataset/m6doc`: described by this paper as 9,080 pages, 74 categories, 237,116 annotated instances ("Experiment Setup", Dataset, p. 4). [s2]
- Split used: not named for either dataset; the only statement is "All results are reported on the respective official setting of each dataset" ("Experiment Setup", Evaluation Protocol, pp. 4-5). [s2]
- Metric: `metric/coco-map`, AP averaged over all classes and the 10 IoU thresholds 0.50 to 0.95 in steps of 0.05, with 101-point interpolation, computed with the official COCO evaluation script (Appendix B "Evaluation Metric Details", Eq. 2-4, p. 10). [s2]
- The paper introduces no dataset; the abstract's "All data and models will be made publicly available" names no new data set (Abstract, p. 1). [s2]

## Reported results
- All HybriDLA rows in the table below are rows r-0019..r-0028 of `results/results.csv` [s8]; values are mAP in percent, vision-only, with 300 initial + 300 AQE queries on DocLayNet (Tables 1-2, pp. 5-6; Table 5, p. 7). [s2]

| Dataset | Backbone | #Params | mAP | Where | Source |
| --- | --- | --- | --- | --- | --- |
| DocLayNet | ResNet-50 | 95M | 74.4 | Table 1, p. 5 | [s2] |
| DocLayNet | ResNet-101 | 114M | 76.9 | Table 1, p. 5 | [s2] |
| DocLayNet | ViT-L | 385M | 78.8 | Table 1, p. 5 | [s2] |
| DocLayNet | Swin-L | 270M | 80.4 | Table 1, p. 5 | [s2] |
| DocLayNet | InternImage | 392M | 83.5 | Table 1, p. 5 | [s2] |
| M6Doc | ResNet-50 | 95M | 62.1 | Table 2, p. 6 | [s2] |
| M6Doc | ResNet-101 | 114M | 64.7 | Table 2, p. 6 | [s2] |
| M6Doc | ViT-L | 385M | 68.6 | Table 2, p. 6 | [s2] |
| M6Doc | Swin-L | 270M | 68.1 | Table 2, p. 6 | [s2] |
| M6Doc | InternImage | 392M | 71.4 | Table 2, p. 6 | [s2] |

- The ten values above are identical in the HTML rendering of Tables 1 and 2; the ablation values quoted below were checked the same way against Tables 3-7. [s3]
- Baselines in Tables 1-2 were retrained by the authors under the same setting, except DLAFormer, whose number is taken from its own paper because its code is not released ("Experiment Setup", p. 5; Appendix B, DLAFormer item, p. 11). [s2]
- The p. 5 sentence reads "Every model is optimized with a batch size of 40, except for DLAFormer, retrained in the same setting to ensure comparability"; Appendix B (p. 11) says DLAFormer's code was not open-sourced and only its published results are compared. The appendix is the clearer statement (curator L-000457). [s2]
- Nearest baselines on DocLayNet: RoDLA with InternImage 80.5 mAP (vision-only), DLAFormer with ResNet-50 83.8 mAP (vision + layout + text) (Table 1, p. 5). [s2]
- Nearest baselines on M6Doc: DiT with Cascade R-CNN 70.2 mAP, RoDLA with InternImage 70.0 mAP; Table 2 has no DLAFormer or Co-DINO row (Table 2, p. 6). [s2]
- Ablations (all on DocLayNet): AQE added to a ResNet-50 DETR+Deformable+DINO model, 75.3 to 76.8 mAP (Table 3, p. 6). [s2]
- Ablations: FFE vs deformable encoder (DE), both with DR and AQE: Swin-L 78.1 (DE) vs 80.4 (FFE); InternImage 82.4 vs 83.5; ResNet-101 76.6 vs 76.9; ResNet-50 76.2 vs 74.4; ViT-L 79.0 vs 78.8 (Table 4, p. 7). [s2]
- Ablations: DR off vs on, with FFE and AQE: ResNet-50 74.4 vs 74.4; ResNet-101 76.1 vs 76.9; ViT-L 77.2 vs 78.8; Swin-L 79.1 vs 80.4; InternImage 81.3 vs 83.5 (Table 4, p. 7). [s2]
- Ablations: decoder depth 1 / 3 / 6 layers with DR: ResNet-50 72.80 / 73.10 / 74.40; Swin-L 76.60 / 78.20 / 80.40 (Table 6, p. 12). [s2]

- The next five lines list numbers inside the paper that do not line up; they are recorded as printed, not corrected (Tables 1, 3, 4, 5 and 7). [s2]
- ResNet-50: the headline HybriDLA value is 74.4 (Table 1, p. 5), while other ResNet-50 configurations in the same paper score higher: 76.8 for DETR+Deformable+DINO+AQE (Table 3, p. 6), 76.2 for DE+DR+AQE (Table 4, p. 7), 77.4 for FFE+DR+AQE with 300 initial and 30 AQE queries (Table 5, p. 7). [s2]
- ViT-L: the headline value is 78.8 (Table 1, p. 5), while DE+DR+AQE gives 79.0 (Table 4, p. 7) and 900 initial + 30 AQE queries gives 79.0 (Table 5, p. 7). [s2]
- Swin-L with 900 initial and 30 AQE queries: Table 5 (p. 7) prints 75.7, Table 7 (p. 13) prints 77.3 for FFE+DR+AQE and 75.7 for FFE without DR; the two tables differ by 1.6 points for what reads as the same configuration. [s2]
- The abstract's "83.5% mean Average Precision" names no dataset; Table 1 shows it is the DocLayNet value with InternImage (Abstract, p. 1; Table 1, p. 5). [s2]
- The InternImage variant (size) is not named; only the total parameter count, 392M, is given (Table 1, p. 5). [s2]

## Code and weights
- None found as of 2026-11-28. [s5]
- Re-checked by curator L-000457 on 2026-12-19: project page still HTTP 404; the GitHub account still lists VL-DocIR, RPD, GraphDoc and RoDLA only; the homepage entry still links only "Paper" (ojs.aaai.org article 37308) and "arXiv". [s5] [s6] [s7]
- The abstract says "All data and models will be made publicly available at https://yufanchen96.github.io/projects/HybriDLA" (Abstract, p. 1). [s2]
- That project page returned HTTP 404 on 2026-11-28 (also with a trailing slash and in lower case). [s5]
- The first author's homepage lists the paper with two links only, "Paper" (AAAI proceedings) and "arXiv"; no code link. [s6]
- The first author's GitHub account lists four public repositories (VL-DocIR, RPD, GraphDoc, RoDLA); none is named HybriDLA. [s7]
- No licence can be recorded for code or weights, because none is released. [s5]
- Licence of the arXiv paper itself: arXiv.org perpetual, non-exclusive licence 1.0 (link "http://arxiv.org/licenses/nonexclusive-distrib/1.0/" on the abstract page). [s1]

## Limitations stated by authors
- Uses visual input only, without text or OCR, so it "might miss semantic cues", for example telling figure captions from body text (Appendix A "Limitations", p. 10; also Conclusion, p. 7). [s2]
- High inference cost: the hybrid generation mechanism is "computationally intensive and less practical for real-time or large-scale processing" (Appendix A "Limitations", p. 10). [s2]
- Failure pattern: several overlapping or over-divided boxes for one element, around dense text blocks and pictures containing text (Appendix D "Failure Case", item ii, p. 13). [s2]
- Failure pattern: full-bleed photographs with embedded text, code snippets and dense marginalia, overlapping translucent layers or cross-page elements (Appendix D "Failure Case", item iii, p. 13). [s2]
- The authors attribute some false positives to elements missing from the DocLayNet ground truth, such as small page-header banners (Appendix D "Failure Case", item i, p. 13). [s2]
- Planned future work: multimodal features to guide generation, and architecture optimisation or distillation to cut inference cost (Conclusion, p. 7; Appendix A, p. 10). [s2]

## Leads raised
- `leads/inbox/L-000014-1.json`: `chase_refs` on this paper (B2 seed). [s2]
- Queue ids after `apply` (curator L-000457, 2026-12-19): L-000014-1 → L-000372 (open), -2 → L-000374 (open), -3 → L-000378 (open), -4 → L-000323 (dead), -5 → L-000392 (open). [s9]
- `leads/inbox/L-000014-2.json`: `read_paper` DLAFormer, arXiv:2405.11757, cited as Wang, Hu and Huo 2024 (References, p. 9). [s2]
- `leads/inbox/L-000014-3.json`: `read_paper` RoDLA, cited as Chen et al. 2024, CVPR (References, p. 8). [s2]
- `leads/inbox/L-000014-4.json`: `read_paper` M6Doc, cited as Cheng et al. 2023, CVPR (References, p. 8). [s2]
- `leads/inbox/L-000014-5.json`: `read_paper` SwinDocSegmenter, cited as Banerjee et al. 2023, ICDAR (References, p. 8). [s2]
- No `check_code` lead: no repository or weights exist to check. [s5]
- No `download_dataset` lead: the paper introduces no dataset (Abstract, p. 1; "Experiment Setup", p. 4). [s2]

## Curator notes
- Curator L-000457 (2026-12-19): every claim line checked against the arXiv abstract page and API (authors, v1 25 Nov 2025, comment, licence), the v1 PDF (pp. 1-13, all tables), Crossref 10.1609/aaai.v40i4.37308 (vol. 40, issue 4, pp. 3147-3155, issued 2026-03-14), the project page, homepage and GitHub list. All hold. Pointers to the merged rows and queue ids are added. Status set to verified. [s1] [s2] [s4] [s5] [s6] [s7] [s8] [s9]
