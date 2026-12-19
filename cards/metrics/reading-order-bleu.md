---
id: metric/reading-order-bleu
type: metric
title: BLEU for reading order (newspaper hierarchy variants BLEU_block and BLEU_article)
aliases: ["BLEU_block", "BLEU_article", "reading order BLEU", "BLEU score (class)"]
blocks: [B4, B7]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2607.15082v1
    where: "s1: PDF v1; Sec. 7.1 'Reading order with BLEU', p. 13-14; Sec. 7.2 and Table 3, p. 15; references [13] and [22], p. 17"
  - url: https://gitlab.teklia.com/adr/newspaper/evaluation
    where: "s2: commit 3016ea1 (master, 2026-07-06): newspaper_eval/reading_order/absolute_reading_order.py (evaluate_reading_order lines 42-181), newspaper_eval/reading_order/BLEUScore_StartWith.py (lines 33-199), newspaper_eval/cli.py (lines 4-10 and 61-76), pyproject.toml (dependencies), repository file tree; source read as text on 2026-11-28, not run"
  - url: https://arxiv.org/abs/2108.11591v2
    where: "s3: (added by scout, L-000151, 2026-12-19) arXiv PDF v2, Sec. 5.3 'Evaluation Metrics', p. 6; Table 1, p. 4; Tables 2-6, p. 6-7"
  - url: runs/20261217-experimenter-layoutreader-readingbank/notes.md
    where: "s4: (added by scout, L-000151, 2026-12-19) section 'Scorer validation' (tokenisation of ReadingBank BLEU)"
links:
  - paper/arxiv-2607.15082
  - dataset/finlam-la-liberte
  - method/tiramisu
  - method/finlam-bottom-up-pipeline
  - metric/article-separation-f1
  - code/teklia-newspaper-evaluation
  - paper/arxiv-2108.11591
  - method/layoutreader
  - dataset/readingbank
  - metric/average-relative-distance
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition
- This card records how `paper/arxiv-2607.15082` uses BLEU to score reading order on newspaper pages; BLEU itself is cited to Papineni et al. (ACL 2002, reference [13]) and its use for reading order to Zhang et al. (EMNLP 2023, reference [22]) (Sec. 7.1, p. 13; p. 17). [s1]
- Matched-element variant: predicted and ground-truth elements are first aligned with the Article Separation matching (Hungarian, mask IoU threshold); BLEU is then computed "over the indices of the matched elements", the order of elements being the sequence compared with the reference (Sec. 7.1, p. 13). [s1]
- The text introduces this variant "at the section level"; the results table reports a column BLEU_article (Sec. 7.1, p. 13; Table 3, p. 15). [s1]
- Block-level variant (BLEU_block): all blocks of the hierarchy are flattened into one sequence and BLEU is computed "over the class labels, independent of spatial position" (Sec. 7.1, p. 14). [s1]
- Stated reason for the class-label choice: it "avoids over-penalizing structural variations such as paragraph splitting or merging" (Sec. 7.1, p. 14). [s1]
- Scale: percent in the paper; higher is better (Table 3, p. 15). [s1]
- The paper does not state the n-gram order, smoothing or whether BLEU is computed per page or over the whole set (Sec. 7.1, p. 13-14). [s1]

## Reference implementation
- Repository: https://gitlab.teklia.com/adr/newspaper/evaluation, command `newspaper-eval reading_order`, function `evaluate_reading_order`. [s2]
- Its docstring: "It considers the absolute orders of blocks and texts. The hierarchy is not considered." [s2]
- It outputs three scores: "BLEU score (text start with)", "BLEU score (class)" and "BLEU score (global text)". [s2]
- "BLEU score (class)": for each page the zone labels are written as integers joined by spaces, in zone order, for prediction and for ground truth; `torchmetrics.text.BLEUScore(smooth=True)` (default 4-grams) is updated page by page and computed once over the whole set (corpus-level). [s2]
- This "class" score matches the paper's description of the block-level variant (class-label sequence of all blocks); the paper does not name the function that produced BLEU_block. [s2] [s1]
- "BLEU score (text start with)" uses a modified BLEU (`BLEUScore_StartWith`) whose tokens are whole zone texts separated by `//!//`, a predicted token matching when a target token starts with it; "global text" is BLEU on the concatenated zone texts; both depend on recognised text and are not reported in the paper. [s2] [s1]
- Pinned versions in `pyproject.toml`: torchmetrics 1.4.1, torch 2.4.0, scipy 1.15.3. [s2]
- No function computing BLEU over matched article or section indices was found at commit 3016ea1: the folder `newspaper_eval/reading_order/` holds only the two files above, the CLI has no other reading-order command, and "bleu" occurs in no other Python file of `newspaper_eval/` that was read (cli, io, journal, newspaper, utils, matching, layout/*, article_separation/miou). [s2]

## Known pitfalls
- BLEU_block compares class-label sequences only: two different blocks of the same class are interchangeable, and positions are not used (Sec. 7.1, p. 14). [s1]
- BLEU_block is computed on each system's own detected blocks, so it mixes detection, classification and ordering errors; the paper links Arcanum's low BLEU_block (55.58 %) to its block segmentation results (Sec. 7.2, p. 15). [s1]
- The matched-element variant ignores unmatched elements; the authors say it "should be interpreted jointly with AS" (Sec. 7.1, p. 13). [s1]
- Values at article level are close to saturation for the two trained systems (97.08 % and 97.43 %), a 0.35-point difference (Table 3, p. 15). [s1]
- Section or article: the definition text and the table header use different level names (see Definition). [s1]
- The implementation of BLEU_article could not be located in the released repository at the commit read, so its exact computation (sequence construction, n-gram order, smoothing) is unverified. [s2]
- These scores are not comparable with the reading-order edit distance used on OmniDocBench or with BLEU on token sequences in other reading-order papers: the compared sequences here are class ids or matched element indices (Sec. 7.1, p. 13-14). [s1]

## Which datasets use it
- `dataset/finlam-la-liberte` in `paper/arxiv-2607.15082` (Table 3, p. 15). [s1]

## Row convention in this knowledge base
- Rows use `metric/reading-order-bleu` with `variant=BLEU_block` or `variant=BLEU_article` in `conditions`. [s1]

## Average page-level BLEU in LayoutReader (added by scout, L-000151, 2026-12-19)
- `paper/arxiv-2108.11591` scores word-level reading order with "Average Page-level BLEU": BLEU between the predicted and the reference word sequence of a page, averaged over pages; page-level BLEU is described as "the micro-average precision of n-gram overlaps within a page" (Sec. 5.3, p. 6). [s3]
- Scale: fraction (0-1), higher is better (Table 2, p. 6). [s3]
- The same paper uses it to describe ReadingBank difficulty: BLEU of the left-to-right, top-to-bottom order against the ground truth averages 0.6974 over all splits (Table 1, p. 4). [s3]
- The paper gives no n-gram order, smoothing or tokenisation (Sec. 5.3, p. 6). [s3]
- Our run found that ReadingBank's stored `bleu` column equals nltk `sentence_bleu` on whitespace words, while the official decode script scores on BERT-uncased detokenised tokens; the two give different values for the same order. [s4]
- Rows from this paper use `metric/reading-order-bleu` with unit `fraction`: r-0630 and r-0632 to r-0678 even ids (Tables 2-4), r-1434 to r-1444 even ids (Tables 5-6, merged by curator lead L-000207). [s3]
