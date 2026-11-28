---
id: paper/arxiv-2508.19162
type: paper
title: "Few-Shot Connectivity-Aware Text Line Segmentation in Historical Documents"
aliases: [few-shot-tl-seg, acpr_few_shot_hist]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2508.19162v1
    where: "s1. arXiv v1 (only version), PDF https://arxiv.org/pdf/2508.19162v1, 15 pages, read in full; HTML https://arxiv.org/html/2508.19162v1 used to check the four tables. Section, table or figure and PDF page are given on each line."
  - url: https://arxiv.org/abs/2508.19162
    where: "s2. arXiv abstract page: Comments field, Related DOI field, Submission history ([v1] Tue, 26 Aug 2025), licence link under 'view license'. Fetched 2026-11-28."
  - url: https://api.crossref.org/works/10.1007/978-981-95-4395-3_8
    where: "s3. Crossref record of the related DOI: fields title, container-title, publisher, page, published, author. Fetched 2026-11-28."
  - url: https://github.com/RafaelSterzinger/few-shot-tl-seg
    where: "s4. Repository page reached by redirect from https://github.com/RafaelSterzinger/acpr_few_shot_hist (the URL printed in the paper): root file listing on branch main; README.md lines 1, 32 and 36-43; requirements.txt lines 1-3; supervoxel_loss/loss.py lines 1-5; commits feed commits/main.atom (latest entry). Fetched 2026-11-28."
links: [method/connectivity-aware-unetpp, dataset/u-diads-tl, dataset/diva-hisdb, dataset/u-diads-bib, metric/pixel-iou, metric/line-iou, metric/detection-rate, metric/recognition-accuracy, metric/line-f-measure, metric/cbad-f-value, paper/arxiv-2509.12965, paper/arxiv-2501.01022, paper/doi-10-1109-icdar-2017-223, code/rafaelsterzinger-few-shot-tl-seg]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)

- Trains a UNet++ with a ResNet34 encoder on 448 x 448 patches cut from three annotated pages per manuscript, then fine-tunes it with a connectivity-aware loss taken from neuron-morphology segmentation (Abstract, p. 1; Sec. 3.1, p. 4; Sec. 3.2, pp. 5-6) [s1]
- U-DIADS-TL, average over three manuscripts: Pixel IoU 70.64, Line IoU 77.38, DR 73.90, RA 52.96, F-Measure 61.40, against 49.0 / 44.3 / 29.1 / 17.7 / 21.7 for the baseline of Zottin et al. (ref. [31]) (Table 4, p. 12) [s1]
- DIVA-HisDB baseline detection with 3 training pages per manuscript: average F1 95.58 after post-processing, against 98.22 (System-8) and 97.68 (System-2) of the ICDAR 2017 competition, which used 20 pages (Table 3, p. 12) [s1]
- Authors: Rafael Sterzinger, Tingyu Lin, Robert Sablatnig, Computer Vision Lab, TU Wien (title block, p. 1) [s1]
- arXiv v1 submitted 26 Aug 2025, comment "15 pages, accepted at ACPR2025"; related DOI 10.1007/978-981-95-4395-3_8, registered as a chapter of "Pattern Recognition and Computer Vision" (Lecture Notes in Computer Science, Springer Nature Singapore), pp. 100-114, published online 2025-11-11; the arXiv page links the licence CC BY-NC-SA 4.0 for the preprint [s2] [s3]

## Task(s) addressed

- Block B3: text line segmentation of historical manuscripts as a binary pixel mask (text line vs background), in a few-shot setting of three annotated training pages per manuscript (Sec. 1, p. 2; Sec. 4.1, p. 7) [s1]
- Block B3: baseline detection on DIVA-HisDB (Task 2 of the ICDAR 2017 competition), used in place of line segmentation (Task 3) on that dataset (Sec. 4.2, p. 8) [s1]
- Text recognition is not part of the paper; no HTR experiment is reported (Secs. 3-5, pp. 4-12) [s1]

## Method

- `method/connectivity-aware-unetpp`: UNet++ with ResNet34 encoder, patch-level training, Dice pre-training followed by fine-tuning with the connectivity-aware loss (Sec. 3.1, p. 4; Sec. 3.2, pp. 5-6) [s1]
- The loss is not new in this paper: it is the supervoxel-based connectivity loss of Grim et al. (ref. [12], AAAI 2025), which the authors apply to text lines and combine with a Dice term (Sec. 1, p. 2; Sec. 3.2, pp. 5-6) [s1]
- Chosen loss settings: alpha = 1 (only the structure-level term) and beta = 0 (only false merges are penalised), for both datasets (Sec. 3.2, p. 6; Sec. 5.3, p. 11) [s1]
- Patch-level training is taken from earlier work (refs. [6, 23]), not introduced here (Sec. 1, p. 2; Sec. 3.1, p. 4) [s1]

## Datasets used

- `dataset/u-diads-tl`: described as 105 colour images from three manuscripts (Latin 2, Latin 14396, Syriaque 341), split per manuscript into 3 training, 10 validation and 22 test pages; ground truth is a binary mask with no overlap between line instances (Sec. 4.1, p. 7) [s1]
- The paper calls U-DIADS-TL the official benchmark of the FEST 2025 competition and a subset of `dataset/u-diads-bib` (Sec. 4.1, p. 7) [s1]
- `dataset/diva-hisdb`: described as 150 pages from three manuscripts (CB55, CSG18, CSG863), 600 dpi RGB scans, ground truth in PAGE XML; all images are downsampled by a factor of three for the experiments (Sec. 4.2, pp. 7-8) [s1]
- DIVA-HisDB training data: three pages per manuscript sampled at random for each experiment from the 20-page training partition (Sec. 4.2, p. 8) [s1]
- Reason given for using Task 2 (baselines) on DIVA-HisDB: the Task 3 line polygons overlap between adjacent lines, which a single non-overlapping binary mask cannot represent (Sec. 4.2, p. 8; Figure 3, p. 7) [s1]
- The split on which Tables 1-4 are computed is not named in the tables or their captions (Tables 1-4, pp. 9-12) [s1]

## Reported results

- Metrics on U-DIADS-TL: Pixel IoU and Line IoU with IoU = TP / (TP + FP + FN); for Line IoU, connected components are matched if pixel-level precision and recall exceed 75% (Sec. 5.1, Eq. 4, p. 8) [s1]
- DR = M / N1, RA = M / N2, FM = 2 DR RA / (DR + RA), where M is the number of one-to-one matches with MatchScore >= 0.75, N1 the number of ground-truth lines and N2 the number of detected lines (Sec. 5.1, Eqs. 5-6, pp. 8-9) [s1]
- Metric on DIVA-HisDB: F-Measure of baseline detection, following the protocol of the ICDAR 2017 competition report (ref. [22]), which is based on the cBAD competition (ref. [9]) (Sec. 5.1, p. 9) [s1]
- U-DIADS-TL numbers are averages over at least three random seeds; DIVA-HisDB numbers come from the single model with the highest validation performance (Sec. 5.2, p. 9) [s1]
- Eleven rows (the "Avg. Ours" column of Table 4, two Line IoU rows of Table 1, and the four UNet++ rows of Table 3) are in `results/inbox/L-000028.csv` [s1]

- Table 4, "Final Results U-DIADS-TL" (p. 12), values in % [s1]

| Metric | Latin 14396 | Latin 2 | Syriaque 341 | Avg. ours | Avg. ref. [31] | Rel. gain to [31] | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pixel IoU | 73.71 | 77.83 | 60.36 | 70.64 | 49.0 | +44.16 | [s1] |
| Line IoU | 79.78 | 86.28 | 66.09 | 77.38 | 44.3 | +74.67 | [s1] |
| DR | 79.45 | 84.37 | 57.89 | 73.90 | 29.1 | +153.95 | [s1] |
| RA | 51.20 | 65.40 | 42.27 | 52.96 | 17.7 | +199.21 | [s1] |
| F-Measure | 61.96 | 73.43 | 48.83 | 61.40 | 21.7 | +182.95 | [s1] |

- The comparison point on U-DIADS-TL is the baseline reported by Zottin et al. (ref. [31], CEUR Workshop Proceedings vol. 3937, 2025); no result of a FEST 2025 competition participant appears in the paper (Table 4, p. 12; Sec. 1, p. 2) [s1]
- The "Rel. gain" column is a relative change in percent, not a difference in points (Table 4, p. 12; Sec. 5.4, p. 12) [s1]

- Table 3, "Final Results DIVA-HisDB" (p. 12), baseline detection F1 in % [s1]

| Row | Training pages per manuscript | CB55 | CSG18 | CSG863 | Avg. F1 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| System-8 (ref. [22]) | 20 | 98.96 | 98.53 | 97.16 | 98.22 | [s1] |
| System-2 (ref. [22]) | 20 | 95.97 | 98.79 | 98.30 | 97.68 | [s1] |
| UNet++ | 20 | 99.66 | 94.31 | 92.24 | 95.40 | [s1] |
| UNet++ | 3 | 93.17 | 83.17 | 86.62 | 87.65 | [s1] |
| + Connectivity Loss | 3 | 96.07 | 87.27 | 86.02 | 89.79 | [s1] |
| + Post-Processing | 3 | 99.00 | 94.13 | 93.62 | 95.58 | [s1] |

- The comparison point on DIVA-HisDB is two systems of the ICDAR 2017 competition on layout analysis for medieval manuscripts, copied from ref. [22]; the table does not say which of them won (Table 3, p. 12) [s1]
- The final 3-page row is above both competition systems on CB55 (99.00 vs 98.96 and 95.97) and below both on CSG18 (94.13 vs 98.53 and 98.79), on CSG863 (93.62 vs 97.16 and 98.30) and on the average (95.58 vs 98.22 and 97.68) (Table 3, p. 12) [s1]
- From the 3-page UNet++ row (87.65), the connectivity loss adds 2.14 points of average F1 (to 89.79) and the post-processing a further 5.79 points (to 95.58); on CSG863 the connectivity loss row is lower than the row above it (86.02 vs 86.62) (differences computed from Table 3, p. 12) [s1]
- The paper's own wording for this comparison is "approaching or even outperforming the F1 scores of top competition systems" (Sec. 5.4, p. 12) and "competitive with top-performing systems while utilizing 85% less training data" (Sec. 6, p. 13) [s1]

- Table 1, "Ablation Study of the Proposed Method" (p. 9), U-DIADS-TL, values in % [s1]

| Row | Pixel IoU | Line IoU | DR | RA | FM | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Baseline (ref. [31]) | 49.0 | 44.3 | 29.1 | 17.7 | 21.7 | [s1] |
| DeepLabV3+ | 52.44 | 51.90 | 48.32 | 30.00 | 36.44 | [s1] |
| + UNet++ | 64.50 | 70.06 | 66.97 | 41.83 | 50.77 | [s1] |
| + Lighter Encoder | 65.29 | 71.24 | 68.30 | 42.39 | 51.94 | [s1] |
| + Connectivity Loss | 67.83 | 75.17 | 72.07 | 46.36 | 55.66 | [s1] |
| Final Model (Tuned) | 70.64 | 77.38 | 73.90 | 52.96 | 61.40 | [s1] |

- Table 2, "Ablating Architectures" (p. 10), U-DIADS-TL, patch-level training, values in % [s1]

| Architecture | Pixel IoU | Line IoU | DR | RA | FM | Source |
| --- | --- | --- | --- | --- | --- | --- |
| PSPNet | 42.22 | 44.08 | 37.31 | 33.33 | 34.18 | [s1] |
| SegFormer | 50.10 | 49.27 | 46.42 | 29.66 | 35.50 | [s1] |
| UNet++ | 64.50 | 70.06 | 66.97 | 41.83 | 50.77 | [s1] |
| DeepLabV3+ | 52.44 | 51.90 | 48.32 | 30.00 | 36.44 | [s1] |
| UNet | 64.34 | 69.56 | 66.71 | 39.92 | 49.31 | [s1] |

- Encoder depth (ResNet 18, 34, 50, 101, 152, pre-trained on ImageNet) and the loss parameters alpha and beta are ablated only as plots, with no printed values (Figure 4, p. 10; Figure 5, p. 11) [s1]

## Code and weights

- The paper gives https://github.com/RafaelSterzinger/acpr_few_shot_hist (Abstract, p. 1) [s1]
- That URL redirects to https://github.com/RafaelSterzinger/few-shot-tl-seg; default branch `main`; latest commit in the commits feed dated 2026-02-11 [s4]
- Licence: no LICENSE, LICENSE.md or LICENSE.txt file in the repository root, and the README contains no licence statement (root file listing; README.md lines 1-44) [s4]
- The folder `supervoxel_loss/` carries a header naming Anna Grim (Allen Institute) as author, i.e. it is third-party loss code included in the repository (supervoxel_loss/loss.py lines 1-5) [s4]
- Weights: none found; the README names no checkpoint or download link and points to the notebook `icdar_competition.ipynb` for experimental details (README.md line 32) [s4]
- `requirements.txt` lists three packages without versions: torch, numpy, doxapy (requirements.txt lines 1-3) [s4]
- Not cloned and not run by this lead; `check_code` proposed in `leads/inbox/L-000028-1.json`, with the missing licence flagged [s4]

## Limitations stated by authors

- The paper has no limitations section (Secs. 1-6, pp. 1-13) [s1]
- The connectivity loss is costly to compute (connected components and their matching), so it is used only to fine-tune a model pre-trained with Dice loss, and it is not used for model selection (Sec. 3.2, p. 6) [s1]
- Line segmentation (Task 3) on DIVA-HisDB is not evaluated, because overlapping line polygons make a pixel-level evaluation ambiguous for a single binary mask (Sec. 4.2, p. 8) [s1]
- The trend "performance increases with decreasing encoder depth" is described as not stable: ResNet18 is worse than ResNet34 (Sec. 5.3, p. 10) [s1]

## Leads raised

- `leads/inbox/L-000028-1.json`: check_code `code/rafaelsterzinger-few-shot-tl-seg` (official repository; no licence file) [s4]
- `leads/inbox/L-000028-2.json`: read_paper, by title, "Exploring few-shot text line segmentation approaches in challenging ancient manuscripts" (ref. [31]; source of the U-DIADS-TL baseline numbers and of the metric protocol) (References, p. 15) [s1]
- `leads/inbox/L-000028-3.json`: read_paper `paper/doi-10-1109-icdar-2017-223`, the ICDAR 2017 competition report (ref. [22]; source of the System-8 and System-2 rows) (References, p. 14) [s1]
- `leads/inbox/L-000028-4.json`: read_paper `paper/arxiv-2501.01022`, Grim et al., the supervoxel-based connectivity loss (ref. [12]); proposed at priority 3 with scope unsure (References, p. 14) [s1]

## Open questions

- Which split Tables 1-4 are computed on is not stated; Sec. 4.1 gives 22 test pages per manuscript for U-DIADS-TL, and Sec. 5.2 says DIVA-HisDB reporting is "consistent with its competition setting" (Sec. 4.1, p. 7; Sec. 5.2, p. 9) [s1]
- How baselines are obtained from the network output on DIVA-HisDB (training target, vectorisation of the mask into polygonal chains) is not described; only the post-processing thresholds are given (Sec. 4.2, p. 8; Sec. 5.2, p. 9) [s1]
- The tolerance settings of the cBAD-style F-Measure are not given (Sec. 5.1, p. 9) [s1]
- Which encoder the Table 2 architectures and the "+ UNet++" row of Table 1 use is not stated; "+ Lighter Encoder" is not tied to a named depth in Table 1 (Table 1, p. 9; Table 2, p. 10) [s1]
- What "Final Model (Tuned)" changes relative to "+ Connectivity Loss" is not itemised; the text describes tuning of alpha and beta (Table 1, p. 9; Sec. 5.3, p. 11) [s1]
- Parameter counts, GPU type, memory and training time are not reported, for this model or for the systems it is compared with (Secs. 3-5, pp. 4-12) [s1]
- In Eq. 3 the per-pixel term L(y_i, y^_i) is not defined; the text names binary cross-entropy only as an example of a pixel-level objective (Sec. 3.2, Eq. 3, p. 6) [s1]
- The early-stopping patience is given in "iterations" (10 for training, 30 for fine-tuning); whether these are epochs is not stated (Sec. 5.2, p. 9) [s1]
- The text cites ref. [30] for "the ICDAR 2025 FEST track", but ref. [30] in the reference list is the ICDAR 2024 SAM competition; the FEST competition appears as ref. [2], a web page (Sec. 4, p. 6; References, pp. 13 and 15) [s1]
- The arXiv comment says "accepted at ACPR2025" while Crossref lists the container title as "Pattern Recognition and Computer Vision"; the proceedings name was not checked on the publisher page [s2] [s3]
