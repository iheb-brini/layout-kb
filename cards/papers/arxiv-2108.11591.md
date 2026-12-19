---
id: paper/arxiv-2108.11591
type: paper
title: "LayoutReader: Pre-training of Text and Layout for Reading Order Detection"
aliases: ["LayoutReader", "Wang et al. 2021 (EMNLP)"]
blocks: [B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2108.11591v2
    where: "s1: arXiv PDF v2 (27 Aug 2021, 10 pages, read in full 2026-12-19): title block and abstract p. 1; Sec. 1 p. 1-2; Sec. 2 p. 2; Sec. 3.1-3.4 and Fig. 2 p. 3-4; Table 1 p. 4; Sec. 4 and Fig. 3 p. 4-5; Sec. 5.1-5.2 p. 5-6; Sec. 5.3-5.5 and Table 2 p. 6; Tables 3-6 and Sec. 5.5-5.6 p. 7; Sec. 5.7, 6, 7 and Fig. 4 p. 8; Appendix A (Ethical Consideration) p. 9 (page corrected by curator L-000207)"
  - url: http://export.arxiv.org/api/query?id_list=2108.11591
    where: "s2: arXiv API record, queried 2026-12-19: authors Zilong Wang, Yiheng Xu, Lei Cui, Jingbo Shang, Furu Wei; published 2021-08-26; arxiv:comment 'EMNLP 2021'"
  - url: https://github.com/microsoft/unilm/blob/31c5b904ca1bf2afb4c234a6675c683a4e5fc7cd/layoutreader/README.md
    where: "s3: official README at commit 31c5b90 (2026-09-21; aka.ms/layoutreader redirects to github.com/microsoft/unilm/tree/master/layoutreader): lines 6 (EMNLP 2021), 10-22 (Installation), 25-26 (data and weights links), 27-77 (training and decoding commands), 80 (released model, 98.2% Avg. Page-level BLEU). Repository licence MIT (GitHub API, 2026-12-19)"
links: [method/layoutreader, dataset/readingbank, metric/reading-order-bleu, metric/average-relative-distance, method/top-to-bottom-order]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Introduces ReadingBank, 500,000 pages whose word-level reading order comes from DOCX XML and whose word boxes come from the PDF rendering, aligned by a colouring scheme (Abstract, Sec. 3, p. 1-4). [s1]
- Introduces LayoutReader, a seq2seq model with a LayoutLM encoder that outputs the reading order as a sequence of pointers into the input tokens (Sec. 4, p. 4-5). [s1]
- On ReadingBank test, LayoutReader (LayoutLM) reports 0.9819 average page-level BLEU and 1.75 ARD, against 0.6972 and 8.46 for left-to-right, top-to-bottom sorting (Table 2, p. 6). [s1]
- Token order from LayoutReader is mapped to OCR text lines and improves line order of Tesseract and of a commercial OCR (Sec. 5.6, Tables 5-6, p. 7). [s1]
- Authors: Zilong Wang, Yiheng Xu, Lei Cui, Jingbo Shang, Furu Wei (UC San Diego, Microsoft Research Asia); EMNLP 2021 (p. 1; arXiv comment). [s1][s2]

## Task(s) addressed
- B4 reading order: word-level reading order detection on visually-rich document pages (Sec. 2, p. 2). [s1]
- Task definition: given tokens t_i = (word w_i, box (x0, y0, x1, y1)) of a page, sort the tokens into reading order (Sec. 2, p. 2). [s1]
- Secondary: reordering the text lines returned by an OCR engine (Sec. 5.6, p. 7). [s1]

## Method
- `method/layoutreader`: LayoutLM encoder used in UniLM-style seq2seq; source and target segments are packed in one sequence with a self-attention mask (source tokens see all source tokens; target tokens see only the source and their left context) (Sec. 4, Fig. 3, p. 4-5). [s1]
- Decoder predicts at step k an index i in the source segment, P(x_k = i | x_<k) = softmax over source positions of (e_i^T h_k + b_k), with e_i the input embedding of source token i (Sec. 4, p. 5). [s1]
- Comparative variants: text only (BERT or UniLM instead of LayoutLM) and layout only (LayoutLM with token embeddings removed, only 1D and 2D position embeddings) (Sec. 5.1, p. 5). [s1]
- Baseline `method/top-to-bottom-order`: the paper's "Heuristic Method", sorting words left to right and top to bottom (Sec. 5.1, p. 5). [s1]
- Implementation: HuggingFace Transformers plus the s2s-ft toolkit of the UniLM repository; base-size pre-trained models; 4 Tesla V100, batch 4 per GPU, 3 epochs, about 6 hours of training, AdamW, initial learning rate 7e-5, 500 warm-up steps (Sec. 5.2, p. 5-6). [s1]
- Line adaptation: each token goes to the OCR text line whose box overlaps it most; each line is ranked by the minimum token index it holds (Sec. 5.6, p. 7). [s1]

## Datasets used
- `dataset/readingbank`, introduced here: 500,000 pages, split 8:1:1, 400,000 train / 50,000 validation / 50,000 test pages (Sec. 3 intro and 3.4, p. 3-4). [s1]
- Collection: DOCX files crawled from the web, English only (language-detection filter), pages with more than 50 words kept; 210,000 documents collected, 500,000 pages sampled (Sec. 3.1, p. 3). [s1]
- Ground truth: word sequence from the DOCX XML via python-docx (paragraphs in order, tables cell by cell); boxes from the PDF produced by PDF Metamorphosis .Net and parsed with MuPDF; duplicates resolved by colouring each word with its appearance index (Sec. 3.2-3.3, p. 3-4). [s1]
- Average words per page 196.36 over all splits; average BLEU of the left-to-right, top-to-bottom order against the ground truth 0.6974 (all) and 0.6972 (test) (Table 1, p. 4). [s1]
- All experiments in Tables 2-4 use the ReadingBank test set (Sec. 5.4, p. 6). [s1]

## Reported results
- Metrics: average page-level BLEU (micro-average n-gram precision within a page, averaged over pages) and Average Relative Distance (ARD); definitions in Sec. 5.3, p. 6. [s1]
- Table 2 (p. 6), source in left-to-right, top-to-bottom order for training and testing, BLEU / ARD: heuristic 0.6972 / 8.46; text only BERT 0.8510 / 12.08; text only UniLM 0.8765 / 10.65; layout only 0.9732 / 2.31; LayoutReader 0.9819 / 1.75. [s1]
- Table 3 (p. 7): input-order study with r = 100%, 50%, 0% of training samples token-shuffled, evaluated on left-to-right, top-to-bottom inputs; LayoutReader BLEU 0.9765 / 0.9788 / 0.9819. [s1]
- Table 4 (p. 7): the same models evaluated on token-shuffled inputs; LayoutReader BLEU 0.9772 / 0.9770 / 0.1783 and ARD 2.48 / 2.46 / 72.94 for r = 100% / 50% / 0%. [s1]
- Table 5 (p. 7), Tesseract text lines, BLEU / ARD: heuristic 0.3391 / 13.61; Tesseract OCR 0.7532 / 1.42; LayoutReader 0.9360 / 0.27. [s1]
- Table 6 (p. 7), commercial OCR text lines, BLEU / ARD: heuristic 0.3752 / 10.17; the commercial OCR 0.8530 / 2.40; LayoutReader 0.9430 / 0.59. [s1]
- Rows for Tables 2-4 are already in results/results.csv (r-0630, r-0631 heuristic; r-0632 to r-0679 LayoutReader variants), checked value by value against the PDF in this lead; rows for Tables 5-6 are r-1434 to r-1445 (merged by curator lead L-000207). [s1]
- Note (L-000174, 2026-12-19): method card `method/top-to-bottom-order` written for the "Heuristic Method" (Sec. 5.1, p. 5); Table 1 per-split heuristic BLEU (train 0.6974, validation 0.6974, all 0.6974; p. 4) proposed in results/inbox/L-000174.csv. [s1]
- Note (L-000160, 2026-12-19): this paper introduces ARD, `metric/average-relative-distance` ("The ARD score is proposed to evaluate the difference between reordered sequences", no citation; Sec. 5.3, p. 6). [s1]

## Code and weights
- Paper links code and data at aka.ms/layoutreader (p. 1-2), which redirects to github.com/microsoft/unilm/tree/master/layoutreader. [s1][s3]
- README links the data (HF `zilongwang/ReadingBank`, Parquet) and a released base model (HF `zilongwang/layoutreader-base`, also a Google Drive zip), and gives training and decoding commands (README lines 25-77). [s3]
- README environment: Python 3.7, PyTorch 1.7.1, NVIDIA apex, transformers 2.10.0 (README lines 10-22). [s3]
- Only the text + layout model is released; the README states it reaches 98.2% average page-level BLEU (README line 80). [s3]

## Limitations stated by authors
- English documents only; other languages are left to future work (Sec. 3.1, p. 3). [s1]
- Future work: synthesising noisy and rotated images from ReadingBank for robustness, and labelling reading order on real scanned documents (Sec. 7, p. 8). [s1]
- Text-only variants omit tokens during generation, which ARD penalises heavily (Sec. 5.4, p. 6). [s1]
- Models trained with r = 0% shuffled inputs overfit to the left-to-right, top-to-bottom order and fail on shuffled test inputs (Sec. 5.5, p. 7). [s1]
- Only about 100 pages are to be made public after manual checking; access to the full version requires the authors' permission; data under Apache 2.0 (Appendix A, p. 9). [s1]

## Leads raised
- L-000151-1: `check_code` for code/microsoft-unilm (layoutreader folder, official code and weights). [s1][s3]
- L-000151-2: `read_paper` for Li et al. 2020, "An end-to-end OCR text re-organization sequence learning for rich-text detail image comprehension" (ECCV 2020), the deep-learning prior work cited in Sec. 6 (p. 8). [s1]
- L-000151-3: `read_paper` for Clausner, Pletschacher and Antonacopoulos 2013, "The significance of reading order in document recognition and its evaluation" (ICDAR 2013), cited in Sec. 1 (p. 1). [s1]
