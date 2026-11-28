---
id: method/sd-generative-llm
type: method
title: "SD + Generative LLM (semantic-block detection + LLM reading order)"
aliases: ["SD + Generative LLM", "SD + Gen. LLM", "SD + LLM", "SD + Gemini"]
blocks: [B4, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2607.00596v1
    where: "s1: PDF v1, 15 pages; section, table, figure and page given on each line (abstract page: https://arxiv.org/abs/2607.00596v1)"
  - url: https://arxiv.org/html/2607.00596v1
    where: "s2: HTML v1; tables S5.T5, S5.T6, S5.T7 used to cross-check the values"
  - url: https://github.com/CVidalG/HYEpress-RO
    where: "s3: repository page, README.md and directory listings at commit 06ca5d7 (2026-06-30); read 2026-11-28"
links:
  - paper/arxiv-2607.00596
  - dataset/hyepress-ro
  - metric/kendall-tau-distance
  - metric/spearman-footrule
  - method/eclair
  - method/doclayout-yolo
  - method/yolov11
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- A three-step reading-order pipeline for newspaper pages, proposed in `paper/arxiv-2607.00596` under the name "SD + Generative LLM" (Sec. 4.3, p. 9-10; Fig. 4, p. 10). [s1]
- Step 1: a two-pass YOLO detects semantic blocks (SD, a grouped content zone such as an article) and then the paragraphs inside them (Sec. 4.3, p. 9-10; Table 1, p. 4). [s1]
- Step 2: paragraphs inside each SD are ordered by a Local Topological Sort (LTS), with no LLM call (Sec. 4.3, p. 10). [s1]
- Step 3: the order across SDs is decided by a generative LLM that reads OCR text (Sec. 4.3, p. 10; Fig. 3, p. 9). [s1]
- The authors present it as a data-bootstrapping tool that proposes orders for human verification, not as a production system (Abstract, p. 1; Sec. 6, p. 13). [s1]

## Paradigm
- other: a hybrid of detection (two-pass YOLO), rule-based sorting (LTS inside each block) and a prompted generative LLM over text (order across blocks) (Sec. 4.3, p. 9-10; Fig. 4, p. 10). [s1]
- No model is trained for the ordering step itself: the LLM is used with a role-play system prompt and two in-context examples (Sec. 4.3, p. 9-10). [s1]

## Inputs / outputs
- Pipeline input: a scanned page image, from which YOLO gives semantic-block and paragraph boxes and an OCR model gives the paragraph text (Fig. 4, p. 10; Sec. 4.1, p. 6). [s1]
- LLM input: text only. The prompt in Fig. 3 lists paragraph text blocks as "raw line-level OCR output"; it contains no coordinates and no image (Fig. 3, p. 9). [s1]
- Geometry (boxes) is used in steps 1 and 2 only: block membership and the within-block sort (Sec. 4.3, p. 10). [s1]
- LLM output: the same paragraphs "each on its own line, with no extra commentary", every word preserved, only the order changed (Fig. 3, p. 9). [s1]
- Pipeline output: one reading sequence over the detected paragraphs of a page (Task 1) or of several pages (Task 2) (Sec. 4, p. 4; Fig. 1, p. 3; Fig. 4, p. 10). [s1]
- In Exp. 1 the boxes are shuffled ground-truth boxes; in Exp. 2 they are "predicted boxes from detection and recognition" (Sec. 5.2, p. 11). [s1]

## Key idea (≤5 lines)
- Group paragraphs into semantic blocks first, so that geometry only has to order paragraphs inside one block and the LLM only has to order blocks (Sec. 4.3, p. 9-10). [s1]
- The LLM compares pairs of blocks using only the first and last paragraphs of each block, which the authors state cuts LLM calls from O(n^2) to O(k^2), k blocks, n paragraphs, k much smaller than n (Sec. 4.3, p. 10). [s1]
- Two-shot prompt: one example that needs reordering and one already in order, "so the model learns when not to act"; the prompt also says "Hyphens can be a relevant clue to help" (Sec. 4.3, p. 9-10; Fig. 3, p. 9). [s1]
- All runs use temperature 0 (Sec. 4.3, p. 10). [s1]
- Not stated: the wording of the pairwise prompt, and how pairwise answers are combined into one order over all blocks (Sec. 4.3, p. 9-10). [s1]

## Reported results
- Rows are in `results/inbox/L-000024.csv` until the curator merges them; all are `reported`, on `dataset/hyepress-ro`, in-domain test split, values in [0, 1], lower is better (Tables 5-7, p. 11-12). [s1]
- Task 1 (single page), Mistral-8B-Instruct-2410: Kendall's tau distance 0.07 and Spearman's footrule 0.20 in Exp. 1; 0.10 and 0.18 in Exp. 2 (Table 5, p. 11). [s1]
- Task 2 (cross-page), LLM not named in the table: tau 0.27, F 0.42 in Exp. 1; tau 0.26, F 0.45 in Exp. 2 (Table 6, p. 12). [s1]
- LLM swap, Task 1, Exp. 1 (tau / F): Ministral-3B 0.12 / 0.28; Mistral-8B-Instruct-2410 0.07 / 0.20; Mistral-Large 0.07 / 0.20; Gemini 3.0 Flash 0.03 / 0.11 (Table 7, p. 12). [s1]
- The same values appear in the HTML rendering of Tables 5, 6 and 7. [s2]
- Same pipeline without the LLM (SD + LTS, blocks concatenated top to bottom): tau 0.14 / F 0.38 in Exp. 1 and 0.17 / 0.35 in Exp. 2 (Table 5, p. 11). [s1]
- Same LLM without the pipeline (Generative LLM, prompt-only, Mistral-8B): tau 0.75 / F 0.82 in Exp. 1 and 0.79 / 0.85 in Exp. 2 (Table 5, p. 11). [s1]
- The test split is 10% of a 66-page dataset; its page count is not printed and no variance is reported (Sec. 3, p. 3-4; Table 5, p. 11). [s1]
- No reproduced result exists: no code is released (see "Code / weights"). [s3]

## Code / weights
- The paper names https://github.com/CVidalG/HYEpress-RO for "dataset and code" (Acknowledgements, disclosure, data, p. 14). [s1]
- On 2026-11-28 the repository lists `images/`, `labels/` and `README.md` only, the README ends with "[TBA]", and no code, prompt file or model weight is listed. [s3]
- No `code/` card exists for this method. [s3]
- The detector for step 1 is not released and not identified: the paper trains YOLOv11x and DocLayout-YOLO for text regions and does not say which one runs the two-pass semantic-block detection (Sec. 4.2, p. 6; Sec. 4.3, p. 9-10). [s1]

## Compute
- About 8 s per page "on one GPU" with Mistral-8B-Instruct-2410 at temperature 0; the GPU model is not stated (Sec. 4.3, p. 10). [s1]
- LLM sizes as printed: Ministral-3B "3B", Mistral-8B-Instruct-2410 "8B"; Mistral-Large and Gemini 3.0 Flash are run through an API with no parameter count given (Table 7, p. 12). [s1]
- Cost per 1,000 pages is given in words only: "very low", "low", "high", "high" (Table 7, p. 12). [s1]
- The OCR step that feeds the LLM is a Tesseract-based CRNN with under 300k parameters, 1.3 s per page on average (Sec. 4.1, p. 6); OCR itself is out of scope here. [s1]
- GPU memory, number of LLM calls per page and detector speed: not stated (full text, p. 1-15). [s1]
