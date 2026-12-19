---
id: method/tiramisu
type: method
title: Tiramisu (Tiered Transformers for Hierarchical Structure Understanding)
aliases: ["TIRAMISU", "Tiramisu (top-down)", "Tiered Transformers for Hierarchical Structure Understanding"]
blocks: [B7, B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2607.15082v1
    where: "s1: PDF v1, 17 pages; section, table, figure and page given on each line (abstract page: https://arxiv.org/abs/2607.15082v1)"
  - url: https://git.litislab.fr/tiramisu/tiramisu-newspaper-articles-extractor
    where: "s2: HTTP GET on 2026-11-28 ended on https://git.litislab.fr/users/sign_in (GitLab sign-in page); API api/v4/projects/tiramisu%2Ftiramisu-newspaper-articles-extractor returned HTTP 404 '404 Project Not Found'"
links:
  - paper/arxiv-2607.15082
  - method/finlam-bottom-up-pipeline
  - dataset/finlam-la-liberte
  - metric/map-50
  - metric/coco-map
  - metric/article-separation-f1
  - metric/count-jaccard-index
  - metric/reading-order-bleu
  - code/litislab-tiramisu-newspaper-articles-extractor
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- An end-to-end image-to-structure model for newspaper pages, introduced in `paper/arxiv-2607.15082`; the authors call it "the first end-to-end transformer-based model dedicated to the structured analysis of newspaper images" (Sec. 8, p. 16). [s1]
- It outputs, from the page image alone, sections, articles with a class, blocks with class and bounding box, the reading order at each level, and the text tokens of each block (Abstract, p. 1; Sec. 5.2, p. 8). [s1]
- It is the "top-down" system of the paper, compared with a bottom-up pipeline (`method/finlam-bottom-up-pipeline`) and the commercial Arcanum service on Finlam La Liberté (Tables 1-4, p. 14-16). [s1]
- The paper mentions no earlier model named Tiramisu; the stated inspirations are Donut and Nougat (Sec. 5.1, p. 8). [s1]

## Paradigm
- generative/VLM: a Swin transformer encoder and a transformer decoder with task heads that generates the structure level by level (Sec. 5.1-5.2, p. 8). [s1]

## Inputs / outputs
- Input: page image i in R^(H x W x 3); the image is the only external input described (no OCR output or pre-detected boxes are mentioned as input) (Sec. 5.1, p. 8). [s1]
- Decoder input per pass: the encoder feature map z plus the sequence of structured elements from the previous hierarchy level, each element carrying token ids, an article class id, HEAD and BODY block class ids and normalised box coordinates (Sec. 5.1-5.2, p. 8). [s1]
- Output heads: article classification, block classification, block coordinate regression (x, y, w, h), token prediction (Sec. 5.1, p. 8; Sec. 3, p. 6). [s1]
- Output structure: N = (Title Section, Content Section); Content Section = ordered sections; section = ordered articles; article = (class in {article, ad, freead}, HEAD blocks, BODY blocks) (Sec. 3, p. 5). [s1]
- Block classes: HEAD {section-title, section-subtitle, section-illustrated-text, title, subtitle, illustratedtext}; BODY {text, illustration, caption, table, author, insideheading}; Title Section {header-title, header-text, illustration} (Sec. 3, p. 6). [s1]
- Reading order: sections, articles and blocks are defined and decoded as ordered sequences; the listed heads (article class, block class, box regression, tokens) include no separate ordering head (Sec. 3, p. 5; Sec. 5.1-5.2, p. 8; Fig. 3, p. 9). [s1]
- No text-line geometry is output: boxes are predicted for blocks only (Sec. 3, p. 6; Sec. 5.2, p. 8). [s1]

## Key idea (≤5 lines)
- Four decoding passes, one per level: pass 1 lists sections (first block and first token of each); pass 2 lists the articles of each section; pass 3 lists the blocks of each article; pass 4 transcribes the tokens of each block (Sec. 5.2, p. 8). [s1]
- Pass-specific prompts: special tokens `<lvl1>` to `<lvl4>` are prepended, followed by the element predicted in the previous pass (pass 2 prompt = `<lvl2>` + the i-th predicted section); the model emits the closing token (e.g. `</lvl1>`) to end a pass (Sec. 5.3, p. 10). [s1]
- Stated advantages: level-specific attributes (article class at level 2, block class and box at level 3), short same-level context, and parallel decoding from level 2 on (all sections in parallel, all blocks in parallel at level 4) (Sec. 5.2, p. 10). [s1]
- Input embedding: token, article-class, block-class and coordinate embeddings for HEAD and BODY are concatenated and linearly projected to dimension d; tokens and coordinates share embedding weights between HEAD and BODY (Eq. 1-2, p. 9). [s1]
- Losses: cross-entropy for tokens and classes; boxes with L_bbox = alpha * GIoU + (1 - alpha) * MSE * psi_MSE (Sec. 5.2, p. 9). [s1]

## Training
- Dimensions used: d = 1024, d_token = 1024, d_classart = 8, d_classblock = 16, d_coords = 8 (Sec. 5.4, p. 10). [s1]
- Data: curriculum mixing synthetic and real pages; real share starts at 1 %, +1 % per epoch, capped at about 40 %; synthetic pages are generated asynchronously during training (Sec. 6.1, p. 12; Sec. 5.4, p. 11). [s1]
- Synthetic generator: varied layouts of sections, articles and visual elements; article text from French Wikipedia; images and advertisements from a set of synthetic visuals; degradations blur, transparency, smudges, stains (Sec. 5.4, p. 11). [s1]
- Real data: training split of `dataset/finlam-la-liberte` (1,350 issues, 7,957 pages); ADVERTISEMENT and FREEAD blocks excluded from training and evaluation (Sec. 6.1, p. 12; Sec. 5.4, p. 10). [s1]
- Not stated: Swin variant, input resolution, pre-training of encoder or decoder, optimiser, learning rate, batch size, number of epochs, alpha and psi_MSE values (Sec. 5.1-5.4, p. 8-11). [s1]

## Reported results
Rows r-0114 to r-0119 of `results/results.csv` (merged from `results/inbox/L-000023.csv`; method `method/tiramisu`, dataset `dataset/finlam-la-liberte`, split unstated). [s1]

| Metric | Value (%) | Where | Source |
| --- | --- | --- | --- |
| mAP@50 (blocks) | 39.14 | Table 1, p. 14 | [s1] |
| mAP@50-95 (blocks) | 22.05 | Table 1, p. 14 | [s1] |
| AS@0.5 F1 (articles) | 70.69 | Table 2, p. 15 | [s1] |
| AS@0.5 mIOU (articles), not in results.csv | 77.83 | Table 2, p. 15 | [s1] |
| Jaccard_article | 89.00 | Table 2, p. 15 | [s1] |
| Jaccard_section, not in results.csv | 83.78 | Table 2, p. 15 | [s1] |
| BLEU_block | 73.31 | Table 3, p. 15 | [s1] |
| BLEU_article | 97.43 | Table 3, p. 15 | [s1] |

- Against the bottom-up pipeline on the same tables: lower on mAP@50 (39.14 against 72.27), F1 (70.69 against 80.39), mIOU and BLEU_block; higher on Jaccard_article (89.00 against 86.19), Jaccard_section (83.78 against 74.26) and BLEU_article (97.43 against 97.08) (Tables 1-3, p. 14-15). [s1]
- Authors' explanation of the block mAP gap: hierarchical passes "can lead to cascading misses"; a section or article missed early loses all its child blocks (Sec. 7.2, p. 14). [s1]

## Code / weights
- Training code with the synthetic generator: https://git.litislab.fr/tiramisu/tiramisu-newspaper-articles-extractor (Abstract, p. 1; "Reproducibility", p. 16). [s1]
- Not readable without an account on 2026-11-28 (redirect to sign-in page; API 404); licence not read; no code card yet (`code/litislab-tiramisu-newspaper-articles-extractor` is a placeholder id). [s2]
- Weights: no released checkpoint is named in the paper ("Reproducibility", p. 16). [s1]

## Compute
- Inference time per image: 1.46 s on GPU (A100), 57.03 s on CPU (i5-12450H) (Table 4, p. 16). [s1]
- The pipeline is reported faster by x1.75 on GPU and x34 on CPU (Sec. 7.2 "Speed", p. 15). [s1]
- Parameter count, GPU memory, training time and training hardware are not stated; the acknowledgment names HPC resources of CRIANN and GENCI-IDRIS without figures (Sec. 9, p. 17). [s1]
- Whether the timed inference includes pass 4 (token transcription) is not stated (Table 4, p. 16). [s1]
