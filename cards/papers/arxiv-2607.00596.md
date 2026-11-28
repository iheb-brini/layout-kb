---
id: paper/arxiv-2607.00596
type: paper
title: "Semantic-Guided Reading Order Reconstruction in Historical Armenian Newspapers with LLMs"
aliases: ["Complex Reading Order in Armenian"]
blocks: [B4, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2607.00596v1
    where: "s1: arXiv abstract page (title, authors, submission history: v1 only, 1 Jul 2026; Comments field; 'view license' link); read 2026-11-28"
  - url: https://arxiv.org/pdf/2607.00596v1
    where: "s2: PDF v1, 15 pages; section, table, figure and page given on each line"
  - url: https://arxiv.org/html/2607.00596v1
    where: "s3: HTML v1; tables S3.T1, S4.T4, S5.T5, S5.T6, S5.T7 and equation S5.E1 used to cross-check the PDF text"
  - url: https://github.com/CVidalG/HYEpress-RO
    where: "s4: repository page, README.md and directory listings of images/, labels/, labels/blocs, labels/separators, labels/zones at commit 06ca5d7 (2026-06-30); read 2026-11-28; no file content other than README.md was opened"
  - url: https://github.com/calfa-co/hye-tesseract
    where: "s5: repository page, README.md and commit list at commit 9bd48e8 (2025-04-29); read 2026-11-28"
  - url: https://api.crossref.org/works/10.1007/978-3-032-31927-2_39
    where: "s6: Crossref record (title, authors, container titles, pages, publication date); read 2026-11-28"
links:
  - method/sd-generative-llm
  - dataset/hyepress-ro
  - metric/kendall-tau-distance
  - metric/spearman-footrule
  - metric/map-50
  - method/eclair
  - method/doclayout-yolo
  - method/yolov11
  - paper/arxiv-2502.04223
  - paper/arxiv-2410.12628
  - paper/doi-10-1007-s00521-022-06948-5
  - paper/doi-10-1007-978-3-031-70642-4-3
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)
- Authors: Chahan Vidal-Gorène, Nadi Tomeh, Victoria Khurshudyan; arXiv v1 submitted 1 Jul 2026; Comments field: "International Conference on Pattern Recognition, 2026, Lyon, France". [s1]
- Published version: DOI 10.1007/978-3-032-31927-2_39, in "Pattern Recognition", Lecture Notes in Computer Science, Springer Nature Switzerland, pp. 587-602, 3 Aug 2026 (not read; only the arXiv version was read). [s6]
- Compares eight ways of ordering paragraph boxes on historical Armenian newspaper pages: three geometric sorts, an MLP, a semantic-block sort, the end-to-end model ECLAIR, a prompt-only LLM, and the proposed "SD + Generative LLM" hybrid (Sec. 4.3, p. 8-10; Table 5, p. 11). [s2]
- Introduces a 66-page annotated dataset (1913-2009, 11 classes) and reports, for the hybrid with Mistral-8B-Instruct-2410, Kendall's tau distance 0.07 on shuffled ground-truth boxes and 0.10 on predicted boxes, single page (Sec. 3, p. 3; Table 5, p. 11). [s2]
- The authors frame the LLM pipeline as an annotation accelerator whose output humans verify, not as a production system (Sec. 1, p. 2; Sec. 6, p. 13). [s2]

## Task(s) addressed
- B4 reading order, Task 1: reading order within a single newspaper page; the compared methods order paragraph-level boxes (Sec. 4, p. 4; Fig. 1, p. 3; Sec. 4.3, p. 8-9). [s2]
- B4 reading order, Task 2: one global reading sequence across several pages, where an article starts on the front page and continues on a later page (Sec. 4, p. 4; Fig. 1, p. 3). [s2]
- B7 historical layouts (preliminary task): detection of 8 text-region classes with YOLOv11x and DocLayout-YOLO, with and without synthetic training pages (Sec. 4.2, p. 6; Table 4, p. 7). [s2]
- Out of scope, noted only: a Tesseract-based OCR model for historical Armenian print supplies the transcriptions that the LLM reads (Sec. 4.1, p. 6; Table 3, p. 7). [s2]

## Method
- method/sd-generative-llm ("SD + Generative LLM", proposed): three steps, (i) a two-pass YOLO detects semantic blocks (SD) and then the paragraphs inside them, (ii) paragraphs inside each SD are ordered by a Local Topological Sort without any LLM call, (iii) the order across SDs is decided by the LLM (Sec. 4.3, p. 10; Fig. 4, p. 10). [s2]
- What the LLM receives: OCR text only; the prompt in Fig. 3 passes paragraph text blocks and asks for the same blocks back in a new order, with no coordinates and no image (Fig. 3, p. 9; Sec. 4.1, p. 6: "Using LLMs requires transcriptions"). [s2]
- Step (iii) is done "through pairwise comparisons restricted to the first and last paragraphs of each pair of SDs", which the authors state reduces LLM calls from O(n^2) to O(k^2) with k much smaller than n (Sec. 4.3, p. 10). [s2]
- Prompting: role-play system prompt ("You are an expert in Armenian language"), two in-context examples (one that needs reordering, one already in order), temperature 0, about 8 s per page on one GPU (Sec. 4.3, p. 9-10; Fig. 3, p. 9). [s2]
- Default LLM: Mistral-8B-Instruct-2410; Gemini 3.0 Flash is also run "as a drop-in replacement" (Sec. 4.3, p. 9-10). [s2]

LLMs tested, as named in the paper (Table 7, p. 12): [s2]
- Ministral-3B, mode "Local", params "3B", cost per 1,000 pages "very low" (Table 7, p. 12). [s2]
- Mistral-8B-Instruct-2410 (also written "Mistral-8B"), mode "Local", params "8B", cost "low" (Table 7, p. 12). [s2]
- Mistral-Large, mode "API", params not given, cost "high" (Table 7, p. 12). [s2]
- Gemini 3.0 Flash, mode "API", params not given, cost "high" (Table 7, p. 12). [s2]

Methods it is compared with (Sec. 4.3, p. 8-9; abbreviations, p. 11): [s2]
- GTS, Global Topological Sort: a line-segment topological method "inspired by Breuel [3]", adapted to paragraph-level boxes; a partial order from geometric criteria (baseline alignment, spacing, font size) is resolved by a topological sort (Sec. 4.3, p. 8). [s2]
- W ded. + LTS, Whitespace deduction + Local Topological Sort: horizontal and vertical projection profiles H(y) and V(x) are computed from the YOLO boxes, whitespace separators are the long zero-valued spans after smoothing, each box gets a paragraph_id and a row_id, and boxes are sorted inside each group by row_id then horizontal position (Sec. 4.3, p. 8; Algorithm 1, p. 8). [s2]
- Algorithm 1 uses a band-height threshold T equal to the median paragraph height, splits tall bands into column zones by peaks of -V(x), merges overlapping groups by IoU and splits over-long rows heuristically (Algorithm 1, p. 8). [s2]
- W det. + LTS, Whitespace detection + LTS: a dedicated YOLO model detects horizontal and vertical separators, then the same grouping and LTS are run (Sec. 4.3, p. 9). [s2]
- MLP: a multi-layer perceptron trained on YOLO-detected paragraph boxes with ground-truth annotations to predict reading order from spatial features, "adapting [9]" (Sec. 4.3, p. 9). [s2]
- SD + LTS: the two-pass YOLO without an LLM; paragraphs are grouped by semantic block, sorted inside each block by LTS, and blocks are concatenated top to bottom (Sec. 4.3, p. 9). [s2]
- ECLAIR: an end-to-end OCR and layout model (ViT-H encoder, mBART decoder) cited as [6], arXiv 2502.04223 (Sec. 2, p. 2; abbreviations, p. 11; reference 6, p. 14). [s2]
- Gen. LLM: Mistral-8B-Instruct-2410, "prompt-only", given the page's paragraphs as raw OCR output and asked to reorder them (abbreviations, p. 11; Fig. 3, p. 9). [s2]

Preliminary layout detection (Sec. 4.2, p. 6): [s2]
- YOLOv11x with default hyperparameters, dropout 0.1, image size 1,560; DocLayout-YOLO cited as [19], arXiv 2410.12628, "pretrained on the synthetic DocSynth dataset" (Sec. 4.2, p. 6; reference 19, p. 15). [s2]
- Synthetic training pages: the corpus is enlarged to 500 images by image-to-image translation from semantic masks built from the PageXML annotations, without textual content, plus Albumentations degradations (ElasticTransform, RandomBrightnessContrast, Flip+Flop, RandomFog, GaussianBlur, ZoomBlur) (Sec. 3 "Synthetic data", p. 4). [s2]

## Metric definitions as used in this paper
- Both metrics are taken "following Quirós & Vidal [10]" (Neural Computing and Applications 34(12), 2022) (Sec. 5.1, p. 10; reference 10, p. 15). [s2]
- Kendall's tau distance: tau = 2K / (n(n-1)), K = number of inverted pairs, n = number of elements (Eq. 1, p. 10). [s2]
- Spearman's footrule: F = (sum over i = 1..n of |pi(i) - sigma(i)|) / floor(n^2 / 2), with pi(i) and sigma(i) the predicted and ground-truth ranks of item i (Eq. 1, p. 10). [s2]
- Both are stated as normalised to [0, 1], 0 = perfect agreement, lower is better (Sec. 5.1, p. 10; Sec. 5.2, p. 11). [s2]
- The HTML version prints the same two formulas (equation S5.E1). [s3]
- Both assume a single fully ordered ground truth, so swapping two independent articles is penalised like a real error; the authors say scores "should therefore be read as an upper bound on true ordering errors" (Sec. 5.1 "Metric scope and independent articles", p. 11). [s2]
- Stated artefact: in Exp. 2 missed detections reduce n, which shrinks the floor(n^2/2) denominator, so F can improve while tau degrades; the authors "rely primarily on tau for cross-experiment comparison" (Sec. 5.2 "Note on metric behaviour", p. 11-12). [s2]
- What counts as an "element" (paragraphs only, or also titles and other regions) is not stated in the metric section; the ordering methods are described on paragraph-level boxes (Sec. 5.1, p. 10; Sec. 4.3, p. 8-9). [s2]
- How predicted boxes are matched to ground-truth items in Exp. 2 is not stated (Sec. 5.1-5.2, p. 10-12). [s2]
- Authors' reading of the scale: tau < 0.1 "corresponds to minor line-level swaps", tau > 0.3 "signals disruption across columns or content blocks" (Sec. 5.3, p. 13). [s2]

## Datasets used
- dataset/hyepress-ro (introduced here; the paper gives it no name, the name is the repository's): 66 scanned pages, 1913-2009, 35 newspaper issues, 11 annotated classes (Sec. 3, p. 3-4; Table 1, p. 4). [s2]
- Split for all reading-order experiments: stratified 80/10/10 train/val/test, stratified by newspaper title; Tables 5 and 6 use the in-domain test split (Sec. 3 "Dataset splits", p. 4). [s2]
- The number of pages in each split is not printed (Sec. 3, p. 4). [s2]
- An additional 20 out-of-domain images from unseen newspaper titles form the test set of Tables 3 and 4 (Sec. 3 "Dataset splits", p. 4). [s2]
- Exp. 1 randomly shuffles ground-truth bounding boxes; Exp. 2 uses "predicted boxes from detection and recognition" (Sec. 5.2, p. 11). [s2]

## Reported results
Reading order, Task 1 (single page), in-domain test split; tau and F as defined above, lower is better (Table 5, p. 11). [s2]

| Method | Exp. 1 tau | Exp. 1 F | Exp. 2 tau | Exp. 2 F | Source |
| --- | --- | --- | --- | --- | --- |
| GTS | 0.35 | 0.55 | 0.42 | 0.50 | [s2] |
| W ded. + LTS | 0.25 | 0.45 | 0.38 | 0.43 | [s2] |
| W det. + LTS | 0.22 | 0.42 | 0.33 | 0.39 | [s2] |
| MLP | 0.70 | 0.68 | 0.73 | 0.66 | [s2] |
| SD + LTS | 0.14 | 0.38 | 0.17 | 0.35 | [s2] |
| ECLAIR | 0.18 | 0.40 | 0.22 | 0.38 | [s2] |
| Generative LLM (Mistral-8B) | 0.75 | 0.82 | 0.79 | 0.85 | [s2] |
| SD + Generative LLM (Mistral-8B) | 0.07 | 0.20 | 0.10 | 0.18 | [s2] |

- The same 32 values appear in the HTML rendering of Table 5 (S5.T5). [s3]

Reading order, Task 2 (cross-page), SD + Generative LLM only (Table 6, p. 12). [s2]

| Method | Exp. 1 tau | Exp. 1 F | Exp. 2 tau | Exp. 2 F | Source |
| --- | --- | --- | --- | --- | --- |
| SD + Generative LLM | 0.27 | 0.42 | 0.26 | 0.45 | [s2] |

LLM swap inside the SD + Generative LLM pipeline, Task 1, Exp. 1 (Table 7, p. 12). [s2]

| Model | Mode | Params | tau | F | Cost/1k p. | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Ministral-3B | Local | 3B | 0.12 | 0.28 | very low | [s2] |
| Mistral-8B-Instruct-2410 | Local | 8B | 0.07 | 0.20 | low | [s2] |
| Mistral-Large | API | – | 0.07 | 0.20 | high | [s2] |
| Gemini 3.0 Flash | API | – | 0.03 | 0.11 | high | [s2] |

Layout detection on the 20 out-of-domain images, column "All" over 8 text-region classes (Table 4, p. 7). [s2]

| Model | P | R | mAP50 | Source |
| --- | --- | --- | --- | --- |
| YOLOv11x | 0.720 | 0.686 | 0.739 | [s2] |
| YOLOv11x + Synth | 0.789 | 0.720 | 0.798 | [s2] |
| DocLayout-YOLO | 0.779 | 0.728 | 0.787 | [s2] |
| DocLayout-YOLO + Synth | 0.831 | 0.779 | 0.847 | [s2] |

- Rows written to `results/inbox/L-000024.csv` (12, the cap of this batch): SD + Generative LLM Task 1 Exp. 1 tau and F, Exp. 2 tau and F; SD + Gemini 3.0 Flash Exp. 1 tau; Task 2 Exp. 1 and Exp. 2 tau; Exp. 2 tau of GTS, W det. + LTS, SD + LTS and ECLAIR; DocLayout-YOLO + Synth mAP50 "All" (Tables 4-7, p. 7-12). [s2]
- Not written as rows (in the tables above only): the remaining Table 5 cells, the F values of Table 6, the other Table 7 rows, the other Table 4 rows and all per-class values of Table 4 (Tables 4-7, p. 7-12). [s2]
- The abstract's "up to 76%" is derived in the text as the tau reduction from GTS Exp. 2 (0.42) to SD + Generative LLM Exp. 2 (0.10) (Abstract, p. 1; Sec. 5.2, p. 11). [s2]
- Per-class detection: Marginalia mAP50 stays between 0.202 and 0.232 for all four models; Paragraph mAP50 is between 0.961 and 0.981 (Table 4, p. 7). [s2]
- OCR (out of scope, one line): specialised Tesseract CER 8.61 / 8.11 / 3.99 / 13.47 against default 28.95 / 36.64 / 11.75 / 48.93 on four out-of-domain line types (Table 3, p. 7). [s2]

## Code and weights
- The paper gives "dataset and code: https://github.com/CVidalG/HYEpress-RO" (Acknowledgements, disclosure, data, p. 14). [s2]
- On 2026-11-28 that repository holds `images/`, `labels/` and `README.md` only; the README reads "Data associated to ICPR 2026 paper ..." followed by "[TBA]"; no code file is listed. [s4]
- No LICENSE file is listed in the repository root and the repository page shows no licence. [s4]
- Repository facts: default branch `main`, 2 commits ("Initial commit", "Add data"), both dated 2026-06-30, head commit 06ca5d7, 0 stars. [s4]
- OCR model (out of scope): https://github.com/calfa-co/hye-tesseract, named in the paper as the released Tesseract model (Acknowledgements, disclosure, data, p. 14). [s2]
- That repository holds `README.md` and `hye-calfa-n.traineddata`; 3 commits dated 2025-04-28 and 2025-04-29, the last one "Upload model v1.0"; no LICENSE file is listed; the README calls it an "open OCR model". [s5]
- No weights for the YOLO detectors, the separator detector or the MLP are named in the paper (full text, p. 1-15). [s2]
- No code card written by this lead and no `check_code` lead proposed: there is no code to check yet (see log). [s4]

## Limitations stated by authors
- Cloud-API LLMs "scale poorly in cost and latency"; the method is framed as an annotation accelerator (Sec. 1, p. 2). [s2]
- On simple, unambiguous layouts the geometric methods (GTS, W det. + LTS) suffice "and the LLM cost is unjustified" (Sec. 6 "Limitations and future work", p. 13). [s2]
- The number of LLM calls is quadratic in the number of semantic blocks; pruning is left as future work (Sec. 6, p. 14). [s2]
- Armenian, especially Western Armenian, is sparsely covered by the LLMs; the authors name this as a plausible contributor to the Mistral-Gemini gap and say they cannot separate architecture, scale and language coverage (Sec. 5.3, p. 12-13; Sec. 6, p. 14). [s2]
- The prompt-only LLM scores tau 0.75 in Exp. 1, which the authors call "a systematic failure" (worse than their stated random level of about 0.5) (Sec. 5.3, p. 13). [s2]
- No full vision-language approach (page image in, ordered text out) was evaluated (Sec. 6, p. 14). [s2]
- Task 2 was evaluated for SD + Generative LLM only; no baseline is reported for cross-page order (Sec. 5.3, p. 13; Table 6, p. 12). [s2]
- The MLP is trained on fewer than 70 pages, which the authors call insufficient (Sec. 5.3, p. 12). [s2]
- Metric limitation: see "Metric definitions as used in this paper" (Sec. 5.1, p. 11). [s2]

## Open questions
- "Strongest geometric baseline": the text attaches the 76% figure to GTS in Exp. 2 (tau 0.42), while Table 5 prints lower Exp. 2 tau for W ded. + LTS (0.38), W det. + LTS (0.33) and SD + LTS (0.17) (Sec. 5.2 and Table 5, p. 11). [s2]
- "Smallest relative degradation": the text gives +43% for SD + Generative LLM against +50% for W det. + LTS and +20% for GTS, in the same sentence that calls +43% the smallest (Sec. 5.3 "OCR error cascade", p. 13). [s2]
- Test-set size: Tables 5 and 6 use a 10% split of 66 pages; the page count and the number of ranked elements are not printed, and no variance or confidence interval is given (Sec. 3, p. 4; Tables 5-6, p. 11-12). [s2]
- How the pairwise LLM answers of step (iii) are turned into one order across semantic blocks is not stated, and the prompt shown (Fig. 3) is the whole-page reordering prompt, not a pairwise one (Sec. 4.3 and Fig. 3, p. 9-10). [s2]
- Whether the LLM reads ground-truth text or OCR output in Exp. 1 is not stated (Sec. 5.2, p. 11). [s2]
- Which detector (YOLOv11x or DocLayout-YOLO) runs the two-pass semantic-block detection is not stated, and Table 4 has no SemanticBlock or separator column (Sec. 4.2-4.3, p. 6-10; Table 4, p. 7). [s2]
- How ECLAIR was run (released weights or fine-tuned, how its output was mapped to the ground-truth regions) is not stated (Sec. 4.3, p. 9; Table 5, p. 11). [s2]
- Table 7 labels Ministral-3B and Mistral-8B "Local" while Fig. 4 labels step 3 "LLM API" (Table 7, p. 12; Fig. 4, p. 10). [s2]
- The paper says the OCR model was trained "on the dataset of this paper" (Sec. 4.1, p. 6); the model file in the named repository was uploaded on 2025-04-29. [s5]
- The paper says the data come in PageXML and YOLO formats (Sec. 3, p. 3); the repository listing shows `.txt` label files and `classes.json` files and no `.xml` file. [s4]

## Leads raised
- `leads/inbox/L-000024-1.json`: download_dataset dataset/hyepress-ro (no licence shown on the repository; rule 7.5 applies). [s4]
- `leads/inbox/L-000024-2.json`: read_paper "Reading order detection on handwritten documents", Quirós and Vidal, 2022, the source of both metrics (reference 10, p. 15). [s2]
- `leads/inbox/L-000024-3.json`: read_paper "Optimizing HTR and reading order strategies for Chinese imperial editions with few-shot learning", Bizais-Lillig, Vidal-Gorène, Dupin, 2024, the stated model for the two-pass detector (reference 1, p. 14; Sec. 4.3, p. 9). [s2]
- Not proposed, already in `leads/inbox/`: "High performance document layout analysis", Breuel, 2003, the stated origin of the topological-sort ordering behind the GTS baseline (`legacy-B0-high-performance-document-layout-analysis.json`) (reference 3, p. 14; Sec. 4.3, p. 8). [s2]
- Not proposed, already in `leads/inbox/`: ECLAIR, arXiv 2502.04223 (`find-2025-23.json`) (reference 6, p. 14). [s2]
