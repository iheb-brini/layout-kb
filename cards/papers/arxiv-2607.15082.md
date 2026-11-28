---
id: paper/arxiv-2607.15082
type: paper
title: "Towards Hierarchical Structure Understanding of Newspaper Images"
aliases: ["Tiramisu paper", "Finlam La Liberté paper"]
blocks: [B7, B4]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2607.15082v1
    where: "s1: arXiv abstract page (title, authors, submission history: v1 only, 16 Jul 2026; comments field; licence link CC BY 4.0); read 2026-11-28"
  - url: https://arxiv.org/pdf/2607.15082v1
    where: "s2: PDF v1, 17 pages; section, table, figure and page given on each line (same text as https://arxiv.org/html/2607.15082v1)"
  - url: https://huggingface.co/datasets/Teklia/Newspapers-finlam-La-Liberte
    where: "s3: dataset card README.md on main (repository sha c3d69ca) and Hub API record api/datasets/Teklia/Newspapers-finlam-La-Liberte (license, gated, createdAt, lastModified, usedStorage, file list); read 2026-11-28"
  - url: https://gitlab.teklia.com/adr/newspaper/evaluation
    where: "s4: GitLab API project record api/v4/projects/386 (visibility, license, last_activity_at), README.md, LICENSE and file tree at commit 3016ea1 (2026-07-06) on master; read 2026-11-28"
  - url: https://git.litislab.fr/tiramisu/tiramisu-newspaper-articles-extractor
    where: "s5: HTTP GET on 2026-11-28 ended on https://git.litislab.fr/users/sign_in (GitLab sign-in page); API api/v4/projects/tiramisu%2Ftiramisu-newspaper-articles-extractor returned HTTP 404 '404 Project Not Found'"
  - url: https://huggingface.co/api/models?author=Teklia
    where: "s6: Hub API listing of the 27 models of the account Teklia; read 2026-11-28"
  - url: https://export.arxiv.org/api/query?id_list=2509.25164
    where: "s7: arXiv API record of 2509.25164 (title field); read 2026-11-28"
links:
  - method/tiramisu
  - method/finlam-bottom-up-pipeline
  - dataset/finlam-la-liberte
  - metric/article-separation-f1
  - metric/count-jaccard-index
  - metric/reading-order-bleu
  - metric/map-50
  - metric/coco-map
  - method/layoutreader
  - method/yolo26
  - method/arcanum-newspaper-segmentation
  - code/teklia-newspaper-evaluation
  - code/litislab-tiramisu-newspaper-articles-extractor
  - paper/arxiv-2108.11591
  - paper/arxiv-2509.25164
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)
- Authors: William Mocaër, Solène Tarride, Thomas Constum, Merveilles Agbeti-Messan, Tom Simon, Clément Chatelain, Stéphane Nicolas, Pierrick Tranouez, Sébastien Cretin, Thierry Paquet; arXiv v1 of 16 Jul 2026; comments field: "Accepted at ICDAR 2026 Workshop on Historical Document Imaging and Processing (HIP)". [s1]
- Affiliations printed on p. 1: LITIS (University of Rouen Normandy; INSA of Rouen Normandy), Teklia (Paris), Bibliothèque nationale de France (Paris). [s2]
- Compares two systems for recovering the section > article > block structure of a newspaper page with reading order: a bottom-up pipeline (YOLO26 + LSD separators + LayoutReader + a title-driven cut) and Tiramisu, an end-to-end Swin encoder / transformer decoder model decoded in four hierarchical passes (Sec. 4, p. 6-7; Sec. 5, p. 8-10). [s2]
- Uses the Finlam La Liberté dataset (1,500 issues of the French newspaper La Liberté) and an evaluation framework with mAP, Article Separation F1 / mIoU, Count Jaccard Index and BLEU for reading order (Sec. 6, p. 11-12; Sec. 7.1, p. 13-14). [s2]
- Reported: the pipeline scores higher on block detection (mAP@50 72.27 % against 39.14 %), article F1 (80.39 % against 70.69 %) and block reading order (BLEU_block 87.20 % against 73.31 %); Tiramisu scores higher on the count metrics (Jaccard_article 89.00 % against 86.19 %) (Tables 1-3, p. 14-15). [s2]

## Are the newspapers historical, and from which period
- The paper calls the material historical throughout: "historical newspapers" (Abstract, p. 1; Sec. 1, p. 2), "historical newspaper analysis" (Sec. 6, p. 11), "complex historical print media" (Sec. 6, p. 12). [s2]
- The only period statement in the paper is that the dataset "addresses the complex visual and semantic challenges found in 19th- and 20th-century newspapers" (Sec. 6, p. 11); the paper gives no first or last year for the 1,500 issues. [s2]
- The only dated page in the paper is the example issue of La Liberté "dated February 11, 1927" (Fig. 4 caption, p. 11). [s2]
- The dataset card states the range the paper omits: "1500 issues from La Liberté, a French newspaper, from 1925 to 1928" (README, "Dataset Summary"). [s3]
- The paper also describes "typographic degradation typical of the printed press of that period" without naming the period (Sec. 6, p. 12). [s2]

## Task(s) addressed
- B7 domain layouts (historical newspapers): block detection and classification on digitised newspaper pages (Sec. 4.1, p. 7; Table 1, p. 14). [s2]
- B7 / logical layout: grouping blocks into articles and articles into sections ("article and section separation") (Sec. 3, p. 5-6; Sec. 4.3, p. 7; Table 2, p. 15). [s2]
- B4 reading order: order of sections, of articles inside a section and of blocks inside an article (Fig. 1 caption, p. 3; Table 3, p. 15). [s2]
- Hierarchy levels in the target representation: newspaper N = (Title Section, Content Section); Content Section = sequence of sections; section = sequence of articles; article = (class, HEAD block sequence, BODY block sequence); block = (token sequence, class, box x, y, w, h) (Sec. 3, p. 5-6). [s2]
- No text-line level is predicted or scored: the lowest layout unit is the block; lines appear only as content of the source ALTO files ("bounding boxes of zones and lines") and as graphical separator lines found by LSD (Sec. 3, p. 5; Sec. 4.2, p. 7). [s2]
- Below the block, Tiramisu's pass 4 outputs the tokens of each block, which is text recognition (out of scope here); the paper reports no text recognition score (Sec. 5.2, p. 8; Tables 1-4, p. 14-16). [s2]

## Method
- method/finlam-bottom-up-pipeline: YOLO26 detects and classifies blocks; OpenCV LSD finds vertical and horizontal separators; LayoutReader orders the blocks; a "hierarchy updater" opens a new article or section at each ARTICLE-TITLE or SECTION-TITLE zone (Fig. 2, p. 6; Sec. 4.1-4.3, p. 7). [s2]
- method/tiramisu: "Tiered Transformers for Hierarchical Structure Understanding"; Swin transformer encoder plus one transformer decoder with heads for article class, block class, block box regression and token prediction (Sec. 5.1, p. 8; Fig. 3, p. 9). [s2]
- Tiramisu decoding: pass 1 sections, pass 2 articles per section, pass 3 blocks per article, pass 4 tokens per block; each pass is prompted with `<lvl1>` to `<lvl4>` plus the element predicted by the previous pass (Sec. 5.2, p. 8; Sec. 5.3, p. 10). [s2]
- Tiramisu training mixes real pages with pages from a synthetic newspaper generator; the share of real data starts at 1 %, rises by 1 % per epoch and is capped at about 40 % (Sec. 5.4, p. 10-11; Sec. 6.1, p. 12). [s2]
- Baseline compared: Arcanum, a commercial newspaper digitisation service used as a black box, not fine-tuned on this dataset, with its classes mapped to the paper's schema (Sec. 2.3, p. 5; Sec. 7.2, p. 14). [s2]
- Both own systems exclude zones of type ADVERTISEMENT and FREEAD from training; the paper states they are excluded "from the training and evaluation experiments reported in this paper" (Sec. 4.1, p. 7; Sec. 5.4, p. 10). [s2]

## Datasets used
- dataset/finlam-la-liberte: "official split released with the dataset": 1,350 issues (7,957 pages) train, 75 issues (446 pages) validation, 75 issues (433 pages) test; split at issue level (Sec. 6.1, p. 12). [s2]
- YOLO26 is trained on the training pages; LayoutReader is fine-tuned on the same training issues from box coordinates, predicted YOLO classes and LSD separators, without page images (Sec. 6.1, p. 12). [s2]
- Synthetic pages (not a released dataset): generated on the fly, articles from French Wikipedia entries, images and advertisements from "a dedicated dataset of synthetic visuals", simulated blur, transparency, smudges and stains (Sec. 5.4, p. 11). [s2]
- Tables 1-4 do not name the split they are computed on; the text of Sec. 7 never says "test" (searched full PDF text; the word occurs only in the split description, Sec. 6.1, p. 12). [s2]
- The abstract says the authors "release" the dataset as "new"; the Hugging Face repository it points to was created on 2025-02-11 and last modified on 2025-02-12 (Hub API `createdAt`, `lastModified`). [s2] [s3]

## Reported results
Rows marked "row" are in `results/inbox/L-000023.csv`. All values are percentages as printed, except Table 4 (seconds). Evaluation split unstated (see above). [s2]

| System | Metric | Value | Where | In CSV | Source |
| --- | --- | --- | --- | --- | --- |
| Pipeline (bottom-up) | mAP@50 | 72.27 | Table 1, p. 14 | row | [s2] |
| Pipeline (bottom-up) | mAP@50-95 | 59.08 | Table 1, p. 14 | row | [s2] |
| Tiramisu (top-down) | mAP@50 | 39.14 | Table 1, p. 14 | row | [s2] |
| Tiramisu (top-down) | mAP@50-95 | 22.05 | Table 1, p. 14 | row | [s2] |
| Arcanum | mAP@50 / mAP@50-95 | 11.12 / 6.48 | Table 1, p. 14 | no | [s2] |
| Pipeline (bottom-up) | AS@0.5 F1 / mIOU | 80.39 / 88.82 | Table 2, p. 15 | F1 row | [s2] |
| Tiramisu (top-down) | AS@0.5 F1 / mIOU | 70.69 / 77.83 | Table 2, p. 15 | F1 row | [s2] |
| Arcanum | AS@0.5 F1 / mIOU | 59.42 / 82.37 | Table 2, p. 15 | no | [s2] |
| Pipeline (bottom-up) | Jaccard_article / Jaccard_section | 86.19 / 74.26 | Table 2, p. 15 | article row | [s2] |
| Tiramisu (top-down) | Jaccard_article / Jaccard_section | 89.00 / 83.78 | Table 2, p. 15 | article row | [s2] |
| Arcanum | Jaccard_article / Jaccard_section | 57.28 / 50.22 | Table 2, p. 15 | no | [s2] |
| Pipeline (bottom-up) | BLEU_block / BLEU_article | 87.20 / 97.08 | Table 3, p. 15 | both rows | [s2] |
| Tiramisu (top-down) | BLEU_block / BLEU_article | 73.31 / 97.43 | Table 3, p. 15 | both rows | [s2] |
| Arcanum | BLEU_block / BLEU_article | 55.58 / 81.32 | Table 3, p. 15 | no | [s2] |
| Pipeline (bottom-up) | inference time per image, GPU A100 / CPU i5-12450H | 0.83 s / 1.66 s | Table 4, p. 16 | no | [s2] |
| Tiramisu (top-down) | inference time per image, GPU A100 / CPU i5-12450H | 1.46 s / 57.03 s | Table 4, p. 16 | no | [s2] |

- The authors attribute Tiramisu's lower block mAP to cascading misses: a section or article missed in an early pass loses all its child blocks (Sec. 7.2, p. 14). [s2]
- The authors attribute Arcanum's low block scores to schema and granularity differences (larger zones, class mapping), not to failed detections, and call its segmentations visually "acceptable" (Sec. 7.2, p. 14). [s2]
- No per-class AP, no precision / recall for article separation, no section-level F1 and no ablation are printed in the paper (Tables 1-4, p. 14-16). [s2]

## How hierarchy and reading order are scored
- Blocks: mAP@50 and mAP@50-95 (IoU thresholds 0.50 to 0.95 in steps of 0.05), class APs averaged (Sec. 7.1, p. 13). [s2]
- Articles (metric/article-separation-f1): each article is the union mask of its blocks; predicted and ground-truth masks are matched one-to-one with the Hungarian algorithm; a match is valid above an IoU threshold (0.5 for AS@0.5); precision, recall and F1 come from TP / FP / FN, and mIoU is the mean IoU over matched pairs (Sec. 7.1, p. 13). [s2]
- Counts (metric/count-jaccard-index): Jaccard(c_true, c_pred) = min(c_true, c_pred) / max(c_true, c_pred), computed at page level on the number of elements; Table 2 prints it for articles and for sections (Sec. 7.1, p. 14; Table 2, p. 15). [s2]
- Reading order (metric/reading-order-bleu): BLEU over the indices of elements matched with the AS matching; unmatched elements are ignored, so the authors say it must be read together with AS (Sec. 7.1, p. 13). [s2]
- Block-level reading order: all blocks of the hierarchy are flattened into one sequence and BLEU is computed "over the class labels, independent of spatial position" (Sec. 7.1, p. 14). [s2]
- All metrics are computed with the authors' evaluation framework at https://gitlab.teklia.com/adr/newspaper/evaluation (Sec. 7.1, p. 13). [s2]

## Code and weights
- Evaluation framework: https://gitlab.teklia.com/adr/newspaper/evaluation, public, MIT License (GitLab API `visibility: public`, `license.key: mit`; README "licensed using the MIT license"), last activity 2026-07-06, package name `newspaper-eval`. [s4]
- Tiramisu training code and synthetic newspaper generator: https://git.litislab.fr/tiramisu/tiramisu-newspaper-articles-extractor, the URL given in the abstract and in "Reproducibility" (Abstract, p. 1; p. 16). [s2]
- That URL was not readable without an account on 2026-11-28: the request ended on the GitLab sign-in page and the project API returned HTTP 404; licence therefore not read. [s5]
- Weights: the paper names no released checkpoint for the trained YOLO26, the fine-tuned LayoutReader or Tiramisu ("Reproducibility", p. 16, lists dataset, evaluation framework and training code only). [s2]
- No model with "finlam", "newspaper" or "Liberte" in its name is listed among the 27 models of the Hugging Face account that hosts the dataset. [s6]
- Starting checkpoint of the pipeline's reading-order model: `hantian/layoutreader` on Hugging Face (Sec. 4.2 and footnote 5, p. 7); its page and licence were not opened by this lead. [s2]
- Pipeline code (YOLO26 training, LSD step, hierarchy updater): no repository is given in the paper; the only code or data URLs in the PDF are the dataset, the evaluation framework, the Tiramisu repository and the LayoutReader checkpoint (searched full PDF text for URLs). [s2]
- No code card written by this lead; `check_code` proposed in `leads/inbox/L-000023-2.json` (evaluation) and `leads/inbox/L-000023-3.json` (Tiramisu, sign-in wall). [s4] [s5]

## Limitations stated by authors
- Dataset: "the OCR quality doesn't match current state-of-the-art models, and though segmentation and reading order are mostly reliable, specific pages contain errors"; a gold standard set is "in development" (Sec. 6, p. 12). [s2]
- Dataset annotations are "of moderate quality and limited variability"; real annotations are "noisier and lexically less diverse than the synthetic pages" (Sec. 5.4, p. 10; Sec. 6.1, p. 12). [s2]
- Tiramisu "requires synthetic data for training and shows some detection misses" (Sec. 8, p. 16). [s2]
- The pipeline is a dependency chain of several models, "more complex to deploy and maintain" (Sec. 7.2, p. 16; Sec. 8, p. 16). [s2]
- BLEU on matched elements ignores unmatched elements (Sec. 7.1, p. 13). [s2]
- Arcanum comparison is zero-shot with a class mapping that "inherently introduces classification mismatches" (Sec. 7.2, p. 14). [s2]

## Open questions
- Which split Tables 1-4 are computed on, and on how many pages the inference times of Table 4 are averaged, are not stated. [s2]
- Sec. 7.1 (p. 14) says the Count Jaccard Index is computed "considering the sequence of blocks (BLEU_block) and articles (BLEU_article)", while Table 2 (p. 15) prints Jaccard_article and Jaccard_section; no block-level Jaccard value is printed. [s2]
- Sec. 7.1 (p. 13) describes the matched-index BLEU "at the section level"; Table 3 (p. 15) names the column BLEU_article; whether the sequence is of sections or of articles is not resolved by the text. [s2]
- The paragraph under "Article detection quality" (p. 15) first says Tiramisu outperforms the pipeline on count-based metrics and then repeats it with "However"; the numbers in Table 2 are unambiguous (Tiramisu higher on both Jaccard columns, pipeline higher on F1 and mIOU). [s2]
- The pipeline is described as "three models" in Sec. 7.2 (p. 16) and as "four stages" in Sec. 8 (p. 16). [s2]
- Sec. 4.3 (p. 7) names the trigger zones ARTICLE-TITLE and SECTION-TITLE; the class lists of Sec. 3 (p. 6) and Sec. 6 (p. 12) contain TITLE and SECTION-TITLE but no ARTICLE-TITLE. [s2]
- Class names differ between the paper and the released files: the paper lists FREEAD, SECTION-SUBTITLE and SECTION-ILLUSTRATEDTEXT (Sec. 6, p. 12); the dataset card's 16 `zone_classes` contain ANNOUNCEMENT, TABLECONTENT and ASIDE instead (README front matter). [s2] [s3]
- Not stated for Tiramisu: Swin variant, input resolution, parameter count, number of epochs, training hardware and time, values of the loss weights alpha and psi_MSE (Sec. 5.1-5.4, p. 8-11). [s2]
- Not stated for the pipeline: YOLO26 model size (n/s/m/l/x), how LSD separators are encoded for LayoutReader, hardware of the 15-hour YOLO training (Sec. 4.1-4.2, p. 7). [s2]

## Leads raised
- `leads/inbox/L-000023-1.json`: download_dataset dataset/finlam-la-liberte (MIT on the dataset card, not gated, 10,051,632,298 bytes). [s3]
- `leads/inbox/L-000023-2.json`: check_code code/teklia-newspaper-evaluation (public, MIT). [s4]
- `leads/inbox/L-000023-3.json`: check_code code/litislab-tiramisu-newspaper-articles-extractor (sign-in wall on 2026-11-28; owner decision). [s5]
- `leads/inbox/L-000023-4.json`: read_paper "LIAS: Layout information-based article separation in historical newspapers" (Sun et al., TPDL 2024; reference [18], p. 17). [s2]
- `leads/inbox/L-000023-5.json`: read_paper "STRAS: A semantic textual-cues leveraged rule-based approach for article separation in historical newspapers" (Girdhar et al., ICADL 2023; reference [5], p. 17). [s2]
- `leads/inbox/L-000023-6.json`: read_paper "Multi-scale gated fully convolutional DenseNets for semantic labeling of historical newspaper images" (Soullard et al., Pattern Recognition Letters 2020; reference [17], p. 17). [s2]
- `leads/inbox/L-000023-7.json`: read_paper paper/arxiv-2509.25164 "YOLO26: Key Architectural Enhancements and Performance Benchmarking for Real-Time Object Detection" (reference [16], p. 17; id as printed, title confirmed by the arXiv API). [s2] [s7]
- `leads/inbox/L-000023-8.json`: read_paper "Document layout analysis with deep learning and heuristics" (Rezanezhad et al., HIP 2023; reference [15], p. 17). [s2]
- `leads/inbox/L-000023-9.json`: chase_refs paper/arxiv-2607.15082 (new benchmark: dataset plus evaluation framework). [s2]
- LayoutReader (reference [20], p. 17) is not proposed again: `leads/inbox/L-000012-5.json` and `leads/inbox/L-000013-7.json` already propose paper/arxiv-2108.11591. [s2]
