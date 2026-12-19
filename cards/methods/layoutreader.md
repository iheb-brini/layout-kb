---
id: method/layoutreader
type: method
title: LayoutReader
aliases: ["LayoutReader (text + layout)", "LayoutReader (layout only)", "LayoutReader (text only)", "layoutreader-base"]
blocks: [B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2108.11591v2
    where: "s1: arXiv PDF v2, read in full 2026-12-19: Abstract p. 1; Sec. 2 p. 2; Sec. 4 and Fig. 3 p. 4-5; Sec. 5.1-5.2 p. 5-6; Sec. 5.3-5.4 and Table 2 p. 6; Sec. 5.5-5.6 and Tables 3-6 p. 7"
  - url: https://github.com/microsoft/unilm/blob/31c5b904ca1bf2afb4c234a6675c683a4e5fc7cd/layoutreader/README.md
    where: "s2: official README at commit 31c5b90: lines 10-22 (environment), 25-26 (data and released weights), 33-51 (training command: max source 513, max target 511), 59-76 (decoding command: beam 1), 80 (released model 98.2% BLEU). Repository licence MIT (GitHub API, 2026-12-19)"
  - url: https://huggingface.co/zilongwang/layoutreader-base/tree/61c825955d72bb2824c67d906dbda59efee6572c
    where: "s3: HF model at commit 61c82595; card licence tag apache-2.0 (HF API, 2026-12-19)"
  - url: results/results.csv
    where: "s4: rows with method = method/layoutreader, read 2026-12-19: reported r-0632..r-0679 (paper Tables 2-4) and r-1438, r-1439, r-1444, r-1445 (Tables 5-6, merged by L-000207); reproduced r-0684..r-0691 (runs/20261217-experimenter-layoutreader-readingbank), r-0221, r-0222, r-0229, r-0230, r-0237, r-0238 (runs/20261201-experimenter-reading-order-historical-layoutreader) and r-0790..r-0795 (runs/20261219-experimenter-reading-order-historical-layoutreader-fix)"
  - url: runs/20261217-experimenter-layoutreader-readingbank/notes.md
    where: "s5: sections 'Scorer validation' and 'Reported vs. reproduced' (official weights, s2s_ft decode, ReadingBank test 50,009 pages) and 'Port hantian/layoutreader'"
  - url: runs/20261219-experimenter-reading-order-historical-layoutreader-fix/notes.md
    where: "s6: sections 'Why' and 'LayoutReader, old (inverted) vs fixed' (output-order bug in r-0221..r-0238, superseded by r-0790..r-0795)"
links: [paper/arxiv-2108.11591, dataset/readingbank, dataset/textbite, dataset/ocr-d-layout-gt-dta, dataset/arams-28k, metric/reading-order-bleu, metric/average-relative-distance, method/top-to-bottom-order]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A reading order detection model for document pages that captures text and layout with a seq2seq model, introduced with the ReadingBank dataset (Abstract, p. 1). [s1]
- It sorts the words of a page, each given as a word plus its bounding box, into reading order (Sec. 2, p. 2). [s1]
- Official code is in the microsoft/unilm repository (`layoutreader` folder); one base model is released (README lines 25-26). [s2]

## Paradigm
- Multimodal transformer (seq2seq with pointer-style decoding over the input tokens) (Sec. 4, p. 4-5). [s1]

## Inputs / outputs
- Input: the page's tokens, each a word w_i and a box (x0, y0, x1, y1), fed in a given source order (left to right, top to bottom in the main experiments) (Sec. 2, p. 2; Sec. 5.4, p. 6). [s1]
- Output: a sequence of indices into the source tokens giving the reading order (Sec. 4, p. 5). [s1]
- No image input: the encoder is LayoutLM with token, 1D position, segment and 2D layout embeddings (Fig. 3, p. 5). [s1]
- Line-level use: token order is turned into a text-line order by assigning each token to the OCR line box it overlaps most and ranking lines by their minimum token index (Sec. 5.6, p. 7). [s1]
- Released code limits: max source length 513 and max target length 511 tokens in the training command (README lines 41-42). [s2]

## Key idea (≤5 lines)
- Source and target segments are packed in one LayoutLM input; the self-attention mask lets source tokens attend to all source tokens and target tokens only to the source and their left context (Sec. 4, p. 4). [s1]
- Because the target is a reordering of the source, the decoder predicts source indices: P(x_k = i | x_<k) = exp(e_i^T h_k + b_k) / sum_j exp(e_j^T h_k + b_k), with e_i the input embedding of source token i (Sec. 4, p. 5). [s1]
- Variants: text only (BERT or UniLM encoder) and layout only (LayoutLM without token embeddings) (Sec. 5.1, p. 5). [s1]
- Paper finding: layout matters more than text; layout only beats text only by about 0.1 BLEU and about 9.0 ARD (Sec. 5.4, p. 6). [s1]

## Reported results
- ReadingBank test, left-to-right, top-to-bottom input, average page-level BLEU / ARD: LayoutReader (LayoutLM) 0.9819 / 1.75; layout only 0.9732 / 2.31; text only BERT 0.8510 / 12.08; text only UniLM 0.8765 / 10.65 (Table 2, p. 6). [s1]
- Same rows in results.csv: r-0632..r-0639 (Table 2); input-order study r-0640..r-0655 (Table 3) and r-0656..r-0679 (Table 4). [s4]
- Text-line reordering, BLEU / ARD: 0.9360 / 0.27 on Tesseract lines (Table 5) and 0.9430 / 0.59 on commercial OCR lines (Table 6), p. 7; rows r-1438, r-1439, r-1444, r-1445. [s1] [s4]

## Reproduced results
- Official weights `zilongwang/layoutreader-base` with the official s2s_ft decode on ReadingBank test (50,009 pages): BLEU 0.9819 and ARD 1.745 on the decode script's BERT-uncased tokens (r-0686, r-0687), 0.9703 and 1.865 on whitespace words (r-0684, r-0685). [s4][s5]
- Run notes: Table 2 most likely scores the heuristic on whitespace words and the models on BERT-uncased tokens, so the two are not on one scale. [s5]
- Third-party layout-only port `hantian/layoutreader` (LayoutLMv3-large, not the paper's layout-only model): 0.8169 / 3.915 (whitespace) and 0.8519 / 4.318 (BERT tokens) on ReadingBank test (r-0688..r-0691). [s4][s5]
- Same port on historical pages, given ground-truth regions or lines: r-0790..r-0795 (TextBite, OCR-D-LAYOUT-GT-DTA, AraMS-28k; Kendall tau and edit distance). [s4][s6]
- r-0221, r-0222, r-0229, r-0230, r-0237, r-0238 were computed with the port's output read as the inverse permutation; the fix run replaces them with r-0790..r-0795. [s6]

## Code / weights
- Code: github.com/microsoft/unilm, folder `layoutreader`, MIT licence for the repository; no code/ card yet (lead L-000151-1 proposed). [s2]
- Weights: `zilongwang/layoutreader-base` on Hugging Face, licence tag apache-2.0; the README says it reaches 98.2% average page-level BLEU (README line 80). [s2][s3]
- The layout-only and text-only models of the paper are not released (README lines 25-26 list only the base model). [s2]

## Compute
- Training: 4 Tesla V100 GPUs, batch size 4 per GPU, 3 epochs, about 6 hours; AdamW, initial learning rate 7e-5, 500 warm-up steps; base-size encoders (Sec. 5.2, p. 5-6). [s1]
- Parameter count, GPU memory and inference speed are not stated in the paper. [s1]
- README environment: Python 3.7, PyTorch 1.7.1, NVIDIA apex, transformers 2.10.0 (README lines 12-18). [s2]

## Open questions
- Which encoder variant produced the "LayoutReader" rows of Tables 5-6, and how many pages and which split the text-line adaptation uses: Sec. 5.6 does not say.
- The commercial OCR engine of Table 6 is not named in the paper.
