---
id: paper/arxiv-2611.24726
type: paper
title: "Generalization of Text Line Segmentation for HTR in Historical Documents"
aliases: []
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2611.24726v1
    where: "s1: arXiv abstract page (title, authors, submission history: v1 only, 18 Nov 2026; comments field; licence link http://arxiv.org/licenses/nonexclusive-distrib/1.0/); read 2026-11-28"
  - url: https://arxiv.org/pdf/2611.24726v1
    where: "s2: PDF v1, 12 pages; section, table and page given on each line (same text as https://arxiv.org/html/2611.24726v1)"
  - url: https://zenodo.org/records/20289977
    where: "s3: Zenodo record 'Handwritten Document Dataset Splits' (DOI 10.5281/zenodo.20289977, cited in footnote 3 of the paper): title, creators, description, licence, file list; read through https://zenodo.org/api/records/20289977 on 2026-11-28"
  - url: https://github.com/LTU-Machine-Learning/Generalize_Text-line_Segmentation/tree/604674e589ba767300f3bfe9c2b7f8339ae52b5c
    where: "s4: repository at commit 604674e (head of main, 2026-09-02): README.md, file tree, Hi-SAM/README.md, Hi-SAM/LICENSE, Hi-SAM/demo_text_detection_mAP_stage1.py, Hi-SAM/utils/HTR_CRNN/evaluate/htr_eval_fn.py, HTR/README.md; read as text on 2026-11-28, nothing run"
  - url: https://api.github.com/repos/LTU-Machine-Learning/Generalize_Text-line_Segmentation
    where: "s5: GitHub API repository record (license, created_at, pushed_at, default_branch, stargazers_count); read 2026-11-28"
  - url: https://zenodo.org/records/22248705
    where: "s6: Zenodo record DOI 10.5281/zenodo.22248705 (model weights; linked from the repository README): title, resource type, creators, description, licence, file list; read through https://zenodo.org/api/records/22248705 on 2026-11-28"
  - url: https://github.com/LTU-Machine-Learning/Generalize_Text-line_Segmentation/blob/604674e589ba767300f3bfe9c2b7f8339ae52b5c/Supplementary%20Material%20for%20Generalization_of_Text_Line_Segmentation.pdf
    where: "s7: supplementary PDF in the repository, 6 pages, sha256 d8dc5e2a...9c7bc158; section, table and page given on each line"
  - url: http://export.arxiv.org/api/query?search_query=ti:%22Hi-SAM%22&max_results=5
    where: "s8: arXiv API record for 2401.17904v2 (title, authors, comment field); read 2026-11-28"
  - url: http://export.arxiv.org/api/query?search_query=ti:%22Robust+Text+Line+Detection+in+Historical+Documents%22&max_results=5
    where: "s9: arXiv API record for 2203.12346v2 (title, authors, journal_ref); read 2026-11-28"
  - url: https://api.crossref.org/works/10.1007/s10032-006-0023-z
    where: "s10: Crossref record (title, authors, journal, volume, pages); read 2026-11-28"
  - url: https://api.crossref.org/works/10.1038/s41597-025-05144-z
    where: "s11: Crossref record (title, authors, journal, licence URL); read 2026-11-28"
links:
  - dataset/handwritten-document-dataset-splits
  - metric/line-matched-cer
  - method/hi-sam
  - method/yolov8
  - method/rt-detr
  - method/sam
  - dataset/bentham-r0
  - dataset/norhand-v3
  - dataset/riksarkivet-bergskollegium-relationer-och-skrivelser
  - dataset/riksarkivet-goteborgs-poliskammare-fore-1900
  - dataset/read-2016
  - dataset/nuremberg-letterbooks
  - metric/coco-map
  - code/ltu-machine-learning-generalize-text-line-segmentation
  - paper/arxiv-2401.17904
  - paper/arxiv-2203.12346
  - paper/doi-10-1007-s10032-006-0023-z
  - paper/doi-10-1038-s41597-025-05144-z
  - paper/doi-10-1007-s10032-025-00526-w
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)
- Authors: Gayan H. Pathirage, Stephan M. Unter, Elisa H. Barney Smith (Machine Learning Group, Luleå University of Technology) and Simon Corbillé (University of Rouen Normandy) (title block, p. 1); arXiv v1 18 Nov 2026; the comments field says it will appear in the proceedings of the Historical Image Processing workshop 2026 (HIP 2026), connected to ICDAR. [s1] [s2]
- A comparison study, not a new method: three existing detectors (Hi-SAM, YOLOv8-l-seg, RT-DETR) are trained for text-line detection on four training sets and tested on nine historical handwritten datasets, in-domain and zero-shot out-of-domain (Sec. 3.5, p. 5; Table 2, p. 6). [s2]
- Line quality is measured twice: box mAP50:95, and the CER of a fixed per-dataset CRNN recogniser run on the predicted line boxes, reported as a gap to the CER on ground-truth boxes (Sec. 3.2, p. 4-5; Table 3, p. 7). [s2]
- Zero-shot, Mix-trained: average out-of-domain CER gap to the ground-truth-box baseline is 2.90 pp for Hi-SAM, 4.36 pp for YOLO, 27.41 pp for RT-DETR (Table 3, p. 7; Sec. 4.4, p. 8). [s2]
- Fine-tuning the Mix-trained model on 10 / 50 target pages lowers the gap to 1.69 / 1.19 pp (Hi-SAM) and 2.04 / 1.42 pp (YOLO) (Table 5, p. 9). [s2]

## Task(s) addressed
- B3 text lines: text-line detection on historical handwritten pages, with the output reduced to one axis-aligned bounding box per line (Sec. 3.5, p. 6). [s2]
- B3 evaluation: cross-dataset (domain) generalisation of line detectors and few-shot adaptation with 10 or 50 annotated target pages (Sec. 3.5, p. 5-6). [s2]
- B3 metrics: an argument that IoU-based mAP does not reflect usefulness of a line box for recognition, with a recognition-based measure used next to it (Sec. 4.3, p. 7; Fig. 3, p. 8; Sec. 5.2, p. 10). [s2]
- Coupling to HTR (out of scope, noted only): one CRNN recogniser per dataset consumes the predicted line boxes; the recogniser itself is not the object of study (Sec. 3.4, p. 5; Sec. 3.6, p. 6). [s2]
- Baseline detection, polygon or pixel-level line evaluation and reading order are not evaluated; the only geometric score is box mAP (Sec. 3.2, p. 4; Sec. 3.5, p. 6). [s2]

## Method
- No method is introduced; the contributions listed are a generalisation study, a look at evaluation metrics, a few-shot analysis and a resource overview (Sec. 1, contribution list, p. 2). [s2]
- method/hi-sam: Hi-SAM "huge" (H) variant, official PyTorch implementation; five modules (image encoder, pixel-level mask decoder, frozen SAM prompt encoder, self-prompt module, hierarchical mask decoder), with trainable adapters added to the encoder's ViT blocks and the encoder itself kept frozen; initialised from SAM weights (Sec. 3.3, p. 5; Sec. 3.5, p. 6). [s2]
- method/yolov8: "YOLO8-l-seg", the instance-segmentation variant, Ultralytics implementation, chosen after a preliminary study of versions and variants; initialised from COCO weights (Sec. 3.3, p. 5; Sec. 3.5, p. 6). [s2]
- method/rt-detr: RT-DETR "large", Ultralytics implementation; a box detector with no mask output; initialised from COCO weights; an extra NMS step is applied at inference because of many overlapping predictions (Sec. 3.3, p. 5; Sec. 3.5, p. 6). [s2]
- Hi-SAM training: 6 x A100 40 GB, batch size 1, learning rate 1e-4 reduced to 1e-5 after a patience of 200 epochs, then early stopping with a further patience of 200 epochs; original Hi-SAM augmentation with maximum random rotation limited to 20 degrees (Sec. 3.5, p. 5). [s2]
- Hi-SAM needs binary text masks: masks from Hi-SAM itself are combined with Otsu masks and cut to the ground-truth line polygons, because Hi-SAM's own masks are sensitive to bleed-through (Sec. 3.5, p. 5). [s2]
- YOLOv8 and RT-DETR training: up to 5,000 epochs, early stopping with patience 250, "MuSGD" optimizer as printed (learning rate 0.01, momentum 0.9), batch size 8, input 1280 x 1280 px (Sec. 3.5, p. 6). [s2]
- Few-shot fine-tuning: two nested sub-splits of 10 and 50 pages per target dataset; only those pages are used for training and the full target validation set for model selection; Hi-SAM at most 300 epochs (learning rate 1e-4, 1e-5 after 250 epochs); YOLO and RT-DETR 8,000 epochs without early stopping, AdamW, learning rate 0.002, momentum 0.9; one A100 (Sec. 3.5, p. 6). [s2]
- RT-DETR was left out of the few-shot stage because of its zero-shot results (Sec. 4.5, p. 9). [s2]

## Comparison design
Which detector was trained on what and tested on what (all three detectors in every cell of the first block). [s2]

| Stage | Detectors | Trained on | Tested on (test split) | Scores | Where | Source |
| --- | --- | --- | --- | --- | --- | --- |
| In-domain | Hi-SAM, YOLO, RT-DETR | NorHand-331861; READ 2016; Nuremberg LB 3 (one model per set) | the same set | mAP, CER | shaded cells of Table 2 (p. 6) and Table 3 (p. 7) | [s2] |
| Zero-shot out-of-domain, single source | Hi-SAM, YOLO, RT-DETR | NorHand-331861; READ 2016; Nuremberg LB 3 (one model per set) | the eight other sets | mAP, CER | Table 2 (p. 6), Table 3 (p. 7) | [s2] |
| Zero-shot out-of-domain, mixed source | Hi-SAM, YOLO, RT-DETR | Mix | Bentham, NorHand-72702, Riksarkivet BK 1, BK 2, GBG 1, GBG 2 (the three source sets count as in-domain) | mAP, CER | Table 2 (p. 6), Table 3 (p. 7); Sec. 4.1 (p. 7) | [s2] |
| Few-shot 10 and 50 pages | Hi-SAM, YOLO | Mix, then 10 or 50 target pages | the six target sets above | mAP, CER | Table 4 and Table 5 (p. 9) | [s2] |
| No historical pre-training | YOLO | COCO weights, then 10 or 50 target pages | the six target sets above | CER only | last two rows of Table 5 (p. 9); Sec. 5.3 (p. 10) | [s2] |
| Ground-truth boxes | none (reference row "GT-Boxes") | not applicable | all nine sets | CER | first row of Table 3 (p. 7) | [s2] |

- Supplementary only: YOLO with 5 and 25 target pages (Tables S-1, S-2, p. 2-3); READ 2016 as the pre-training set before few-shot (Tables S-3, S-4, p. 3-4); Hi-SAM initialised from Hi-SAM weights (Tables S-5, S-6, p. 4-5); Hi-SAM B/L/H variants (Fig. S-1, p. 2). [s7]

## Datasets used
Nine datasets plus one mixture; pages and lines as printed in Table 1 (p. 3), train / val / test / total. [s2]

| Name in the paper | Card id (not written by this lead) | Language, period | Role | Pages train/val/test/total | Lines train/val/test/total | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Bentham (reference [9], "Bentham Dataset R0") | dataset/bentham-r0 | English, 19th century | target | 350 / 50 / 33 / 433 | 9,198 / 1,415 / 860 / 11,473 | [s2] |
| NorHand 72702 (NorHand v3, book 72702) | dataset/norhand-v3 | Norwegian, 19th/20th century | target | 292 / 37 / 37 / 366 | 6,069 / 792 / 753 / 7,614 | [s2] |
| NorHand 331861 (NorHand v3, book 331861) | dataset/norhand-v3 | Norwegian, 19th/20th century | source | 319 / 40 / 40 / 399 | 6,053 / 784 / 766 / 7,603 | [s2] |
| Riksarkivet BK 1 ("Bergskollegium Relationer och skrivelser E3 10 1718-1727") | dataset/riksarkivet-bergskollegium-relationer-och-skrivelser | Swedish, 18th century | target | 184 / 23 / 24 / 231 | 8,824 / 1,147 / 1,117 / 11,088 | [s2] |
| Riksarkivet BK 2 ("Bergskollegium Relationer och skrivelser E3 11 1718-1727") | dataset/riksarkivet-bergskollegium-relationer-och-skrivelser | Swedish, 18th century | target | 175 / 22 / 22 / 219 | 9,510 / 1,201 / 1,186 / 11,897 | [s2] |
| Riksarkivet GBG 1 ("Göteborgs poliskammare före 1900 A II 12 1880") | dataset/riksarkivet-goteborgs-poliskammare-fore-1900 | Swedish, 19th century | target | 208 / 26 / 27 / 261 | 14,166 / 1,753 / 1,915 / 17,834 | [s2] |
| Riksarkivet GBG 2 ("Göteborgs poliskammare före 1900 A II 1b 1869") | dataset/riksarkivet-goteborgs-poliskammare-fore-1900 | Swedish, 19th century | target | 146 / 18 / 19 / 183 | 10,954 / 1,319 / 1,436 / 13,709 | [s2] |
| READ 2016 (reference [12], ICFHR2016 HTR competition; Ratsprotokolle council minutes) | dataset/read-2016 | German, 15th-19th century | source | 350 / 50 / 50 / 450 | 8,367 / 1,043 / 1,140 / 10,550 | [s2] |
| Nuremberg LB 3 (third volume of the Nuremberg Letterbooks, reference [13]) | dataset/nuremberg-letterbooks | German, 15th century | source | 433 / 55 / 53 / 541 | 12,820 / 1,759 / 1,604 / 16,183 | [s2] |
| Mix (one third each of the three source sets) | described in dataset/handwritten-document-dataset-splits | mixed | source | 336 / 47 / 46 / 429 | 9,067 / 1,196 / 1,150 / 11,413 | [s2] |

- Volume names of the four Riksarkivet books and the book numbers of NorHand v3 are given in Sec. 3.1 (p. 4). [s2]
- The four Riksarkivet sets hold double-page images; the authors cut each image in the centre between the given text-line regions, with "a couple of samples" adjusted by hand (Sec. 3.1, p. 4). [s2]
- The Riksarkivet transcriptions were, to the authors' knowledge, produced automatically by an HTR model and not corrected in detail (footnote 2, p. 4). [s2]
- The splits for NorHand-331861, NorHand-72702, Nuremberg LB 3, Riksarkivet BK 1 and 2, and Riksarkivet GBG 1 and 2 are published at https://doi.org/10.5281/zenodo.20289977 (footnote 3, p. 4); see dataset/handwritten-document-dataset-splits. [s2]
- Bentham and READ 2016 are not in that list; the paper does not say which split of either it uses beyond the counts in Table 1 (footnote 3, p. 4; Table 1, p. 3). [s2]
- All tables report on the test split: the six target sets are used through their test splits, with training and validation splits kept for fine-tuning (Sec. 3.1, p. 4), and the baseline is "evaluated on the GT testing split of each dataset" (Sec. 4.4, p. 8). [s2]
- The paper says "nine historical datasets" in the text and "ten datasets" in the caption of Table 1, which counts Mix (Sec. 3.1 and Table 1 caption, p. 3). [s2]

## Evaluation protocol
- Geometric score: mAP50:95, the mean of average precision over IoU thresholds 0.50 to 0.95 in steps of 0.05, with one class (text line); AP is the area under the precision-recall curve (Sec. 3.2, p. 4). [s2]
- It is computed on bounding boxes for every model: the masks from Hi-SAM and YOLO are converted to bounding boxes because RT-DETR outputs boxes only (Sec. 3.5, p. 6). [s2]
- Operating point: confidence and NMS thresholds (YOLO, RT-DETR) and score and NMS thresholds (Hi-SAM) come from a grid search on the source-domain validation set (Sec. 3.5, p. 6). [s2]
- The repository README adds that the Hi-SAM thresholds were optimised for F1 and then reused for all out-of-domain evaluations (README "Grid-Search"). [s4]
- The paper does not name the software that computes mAP. [s2]
- In the repository, the evaluation scripts under `Hi-SAM/` compute mAP with `torchmetrics.detection.mean_ap.MeanAveragePrecision(iou_type="bbox")` on boxes with one class label 0: `12DatasetEval_stage2.py` (line 309), `12DatasetEval_fewshot.py` (line 309) and `demo_text_detection_mAP_stage2.py` (line 337) use its default thresholds; `demo_text_detection_mAP_stage1.py` builds it once per threshold t in 0.5 ... 0.95 (lines 334, 347, 406-424). [s4]
- The repository holds no YOLO or RT-DETR training script; the only YOLO code is a helper that loads an Ultralytics `YOLO` model and saves its predicted boxes (Hi-SAM/utils/HTR_CRNN/save/save_yolo_prediction_boxes.py, lines 9, 32, 69) and a reader for YOLO-format boxes; no file name in the tree contains "detr". [s4]
- Downstream score: CER = (S + I + D) / N from the Levenshtein distance, N the number of ground-truth characters (Sec. 3.2, Eq. 1, p. 4). [s2]
- Line matching for CER: IoU between predicted and ground-truth boxes, then the Hungarian algorithm for the optimal assignment; edit distance per matched pair; "standard CER penalties for insertions and deletions" when the numbers of predicted and ground-truth boxes differ; distances summed over all lines and pages of the split and divided by the total N (Sec. 3.2, p. 4-5). [s2]
- The recogniser is a CRNN (7x7 convolution with 32 channels, ResNet blocks 2 x 64 / 4 x 128 / 4 x 256 channels, column-wise max pooling, three Bi-LSTM layers of size 256), trained once per dataset on lines cut with the ground-truth boxes (Sec. 3.4, p. 5; Sec. 3.6, p. 6). [s2]
- Reference row "GT-Boxes": CER of that recogniser on ground-truth boxes of the test split; "OOD AVG gap with Baseline" is the mean, over the out-of-domain test sets of a row, of predicted-box CER minus GT-box CER, in percentage points (Table 3, p. 7; Sec. 4.4, p. 8). [s2]
- The authors' argument against mAP alone: a box covering half of a line and a box slightly larger than the line on all sides can both have IoU 0.5, but only the first harms recognition (Sec. 4.3, p. 7; Fig. 3, p. 8). [s2]
- The authors' own name for the CER procedure, used in the repository, is "Line-Matched CER"; see metric/line-matched-cer. [s4]

## Reported results
Rows below are in `results/inbox/L-000020.csv` (12 rows). Rows 1-9 are the highest mAP in each test-set column of Table 2; the choice of the highest cell is the scout's, the paper marks no best value in Table 2. [s2]

| # | Detector | Trained on | Tested on (test split) | Setting | Metric | Value | Where | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | YOLO | NorHand-331861 | NorHand 331861 | in-domain | mAP50:95 | 81.67 | Table 2, p. 6 | [s2] |
| 2 | YOLO | READ 2016 | READ 2016 | in-domain | mAP50:95 | 81.12 | Table 2, p. 6 | [s2] |
| 3 | Hi-SAM | Nuremberg LB 3 | Nuremberg LB 3 | in-domain | mAP50:95 | 78.25 | Table 2, p. 6 | [s2] |
| 4 | Hi-SAM | NorHand-331861 | Bentham | zero-shot | mAP50:95 | 49.64 | Table 2, p. 6 | [s2] |
| 5 | Hi-SAM | NorHand-331861 | NorHand 72702 | zero-shot | mAP50:95 | 58.00 | Table 2, p. 6 | [s2] |
| 6 | YOLO | NorHand-331861 | Riksarkivet BK 1 | zero-shot | mAP50:95 | 74.78 | Table 2, p. 6 | [s2] |
| 7 | YOLO | NorHand-331861 | Riksarkivet BK 2 | zero-shot | mAP50:95 | 71.31 | Table 2, p. 6 | [s2] |
| 8 | YOLO | Mix | Riksarkivet GBG 1 | zero-shot | mAP50:95 | 61.24 | Table 2, p. 6 | [s2] |
| 9 | YOLO | Mix | Riksarkivet GBG 2 | zero-shot | mAP50:95 | 50.04 | Table 2, p. 6 | [s2] |
| 10 | YOLO | Mix + 10 target pages | NorHand 72702 | few-shot 10 | CER % | 3.08 | Table 5, p. 9; Sec. 4.5, p. 9 | [s2] |
| 11 | YOLO | Mix + 50 target pages | Riksarkivet BK 2 | few-shot 50 | CER % | 2.48 | Table 5, p. 9 | [s2] |
| 12 | YOLO | Mix + 50 target pages | Riksarkivet GBG 1 | few-shot 50 | CER % | 7.07 | Table 5, p. 9 | [s2] |

- Row 10 is the case the text calls the most extreme: CER on NorHand-72702 falls from 10.81 % (zero-shot) to 3.08 % with 10 pages; the GT-box CER for that set is 1.61 % (Sec. 4.5, p. 9; Table 5, p. 9). [s2]
- Rows 11 and 12 are the smallest and largest value of the "Few-shot 50 / YOLO" row of Table 5; they equal the range "2.48% to 7.07%" given in the abstract, which does not say which row it refers to (Abstract, p. 1; Table 5, p. 9). [s2]
- The GT-box CER for Riksarkivet BK 2 is also 2.48 %, and for GBG 1 it is 4.60 % (Table 5, p. 9). [s2]
- Not transcribed (pointers only): the other 99 cells of Table 2 and all 108 predicted-box cells of Table 3 (p. 6-7); Table 4, few-shot mAP for six target sets (p. 9); the remaining cells of Table 5 (p. 9); supplementary Tables S-1 to S-6. [s2] [s7]

## Averages over several datasets (not in the results file)
These are the paper's own summary numbers. They average over six or eight test sets, so they have no single dataset id and were left out of `results/inbox/L-000020.csv`; the curator may decide how to store them. [s2]

| Detector | Trained on | Setting | OOD average CER gap to GT-box baseline (pp) | Where | Source |
| --- | --- | --- | --- | --- | --- |
| Hi-SAM / YOLO / RT-DETR | NorHand-331861 | zero-shot, 8 sets | 5.09 / 9.65 / 54.40 | Table 3, p. 7 | [s2] |
| Hi-SAM / YOLO / RT-DETR | READ 2016 | zero-shot, 8 sets | 3.57 / 19.99 / 17.71 | Table 3, p. 7 | [s2] |
| Hi-SAM / YOLO / RT-DETR | Nuremberg LB 3 | zero-shot, 8 sets | 5.27 / 14.85 / 55.05 | Table 3, p. 7 | [s2] |
| Hi-SAM / YOLO / RT-DETR | Mix | zero-shot, 6 sets | 2.90 / 4.36 / 27.41 | Table 3, p. 7 | [s2] |
| Hi-SAM | Mix + 10 / + 50 target pages | few-shot, 6 sets | 1.69 / 1.19 | Table 5, p. 9 | [s2] |
| YOLO | Mix + 10 / + 50 target pages | few-shot, 6 sets | 2.04 / 1.42 | Table 5, p. 9 | [s2] |
| YOLO | COCO weights + 10 / + 50 target pages | few-shot, 6 sets | 20.23 / 1.42 | Table 5, p. 9 | [s2] |

- In Table 3 the four Hi-SAM values of this column are printed in bold (Table 3, p. 7). [s2]
- In-domain, the CER with Hi-SAM or YOLO boxes is at most 0.56 pp above the GT-box baseline (Sec. 4.4, p. 8). [s2]
- Single-source zero-shot mAP: with Hi-SAM, 2 of 24 out-of-domain cells are above 60 (NorHand-331861 to Riksarkivet BK 1 and BK 2); with RT-DETR all are below 50 (Sec. 4.1, p. 7). [s2]
- The authors read the two tables together as: Hi-SAM and YOLO have comparable mAP, but Hi-SAM boxes cover the full line and give lower CER (Sec. 5.2, p. 10). [s2]
- Supplementary: YOLO Mix-pretrained with 5 / 25 target pages reaches an average gap of 2.54 / 1.81 pp (Table S-2, p. 3). [s7]
- Supplementary: Hi-SAM initialised from Hi-SAM weights and trained on Mix has a zero-shot average gap of 2.50 pp, 1.54 pp with 10 pages and 1.01 pp with 50 pages (Table S-6, p. 5). [s7]

## Compute
All timings use the READ 2016 training set (350 pages) for training and its 50 test pages for inference, batch size 1 (Sec. 5.4, p. 10; Table 6, p. 11). [s2]

| Model | Parameters | Training GPU memory | Training time on A100 | Inference GPU memory | Inference per page: A100 / RTX 4080 / laptop CPU | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Hi-SAM | 699.2 M (62.2 trainable) | 40 GB | 690 GPUh from SAM weights; 380 GPUh from Hi-SAM weights | 13 GB | 1.6 s / 1.5 s / 100.13 s | [s2] |
| YOLO | 46.0 M | 26 GB | 2.5 GPUh (average 3100 epochs) | 1.5 GB | 0.12 s / 0.11 s / 4.75 s | [s2] |
| RT-DETR | 32.8 M | 23 GB | 2.0 GPUh (average 2500 epochs) | 1.2 GB | 0.13 s / 0.11 s / 4.66 s | [s2] |

- Desktop: AMD Ryzen 9 7950X3D, GeForce RTX 4080, 64 GB RAM; laptop: Intel Core Ultra 7 155 U, 64 GB RAM, no dedicated GPU (Sec. 5.4, p. 10). [s2]
- YOLO training on the RTX 4080 took 50 h for 3100 epochs; laptop training times (7500 h YOLO, 3800 h RT-DETR) are labelled extrapolations (Table 6, p. 11). [s2]

## Code and weights
- The paper gives no code or weights link; its only link to released material is the Zenodo record of the splits (footnote 3, p. 4). [s2]
- Found by repository search, not cited in the paper: https://github.com/LTU-Machine-Learning/Generalize_Text-line_Segmentation, description "Generalization of Text Line Segmentation for HTR in Historical Documents". [s5]
- The link between that repository and the paper rests on: the identical title, a sub-folder README that names the paper, a supplementary PDF with the same four authors, and a README link to a Zenodo record created by the same four authors (README.md; HTR/README.md; file tree). [s4] [s6]
- Contents at commit 604674e: `Hi-SAM/` (a copy of github.com/ymy-k/Hi-SAM with a mask-creation pipeline, mAP, F1 and CER evaluation and multi-GPU training added), `HTR/` (CRNN training), `LMDB_Creation/`, the supplementary PDF (README.md; Hi-SAM/README.md "What we added"). [s4]
- Code licence: the GitHub API reports `license: null` for the repository; there is no licence file at the repository root. [s5] [s4]
- `Hi-SAM/LICENSE` is the Apache License 2.0 text; it sits in the folder copied from the Hi-SAM project, and nothing states a licence for `HTR/` or `LMDB_Creation/` (file tree; Hi-SAM/LICENSE). [s4]
- Repository created 2026-07-06, last push 2026-09-02, default branch `main`, 1 star. [s5]
- Weights: https://zenodo.org/records/22248705, resource type "Model", licence CC BY 4.0, open access; the record's title is "Handwritten Document Dataset Splits", the same as the splits record. [s6]
- Weight files: `yolov8-l-seg-mixed.zip` (85,671,699 bytes), `Hi-SAM_weights-InitWith_SAM_weights_FinetunedOn_MixData.pth` (3,293,761,306 bytes), `Hi-SAM_weights-InitWith_Hi-SAM_weights_FinetunedOn_MixData.pth.pth` (3,293,761,306 bytes); described as Hi-SAM and YOLO models trained on the mixed dataset. [s6]
- No RT-DETR weights, no single-source models and no few-shot models are in that record (file list). [s6]
- The recogniser (CRNN) weights are not in that record either (file list). [s6]
- No code card written by this lead; `check_code` proposed in `leads/inbox/L-000020-1.json`. [s4]

## Limitations stated by authors
- The datasets have "a rather simple layout": single-column text in horizontal lines with minimal marginalia; curved or rotated lines and tabular structures are left to future work (Sec. 6, p. 11). [s2]
- Line detection is only the first step of an HTR pipeline; generalisation of the recogniser is not studied (Sec. 6, p. 11). [s2]
- Hi-SAM's predicted regions are "somewhat more extensive" than the ground-truth boxes on which the recognisers were trained (Sec. 5.1, p. 10). [s2]
- Hi-SAM costs far more to train and run than YOLO or RT-DETR (Sec. 5.4, p. 10; Table 6, p. 11). [s2]
- YOLO from COCO weights with only ten target pages is "noticeably unstable" and gives no usable result on some sets (Sec. 5.3, p. 10; Table 5, p. 9). [s2]
- The Riksarkivet ground-truth text may contain errors (footnote 2, p. 4). [s2]

## Open questions
- Which software computes mAP for YOLO and RT-DETR (the Ultralytics validator or the torchmetrics scripts in the repository) is stated neither in the paper nor in the repository README. [s2] [s4]
- Which of the repository's scripts produced the mAP values of Tables 2 and 4 is not stated; none was run by us. [s4]
- The paper says the main text is supported by "Supplementary Material" (Sec. 5.4, p. 10) but the arXiv PDF has none; the only copy found is the PDF in the GitHub repository. [s2] [s4]
- Table 4 labels one column "Riksarkivet BK" where Table 5 has "Riksarkivet BK 1"; the zero-shot values in that column equal the BK 1 values of Table 2 (Table 4, p. 9; Table 2, p. 6). [s2]
- Table 1 gives 336 training pages for Mix; one third of each source training split (319, 350 and 433 pages) would be about 367 pages; the selection rule is not described further (Table 1, p. 3; Sec. 3.1, p. 4). [s2]
- Whether the Mix split lists are part of the Zenodo splits record is not stated: its description names seven sets and not Mix. [s3]
- "MuSGD" is printed as the optimizer for the first training stage of YOLOv8 and RT-DETR, without a reference (Sec. 3.5, p. 6). [s2]
- NorHand-72702 is counted as out-of-domain although it comes from the same collection (NorHand v3) as the source set NorHand-331861 (Sec. 3.1, p. 4; Sec. 4.1, p. 7). [s2]
- The paper cites the Riksarkivet data only by the organisation page https://huggingface.co/Riksarkivet/datasets (reference [11], p. 12), so the exact Hugging Face dataset behind BK 1, BK 2, GBG 1 and GBG 2 is not named. [s2]
- Supplementary Table S-3 prints "67.,80" for YOLO few-shot 25 on Riksarkivet GBG 1 (Table S-3, p. 3). [s7]

## Leads raised
- `leads/inbox/L-000020-1.json`: check_code code/ltu-machine-learning-generalize-text-line-segmentation (no licence at repository root; weights on Zenodo, CC BY 4.0). [s5] [s6]
- `leads/inbox/L-000020-2.json`: download_dataset dataset/handwritten-document-dataset-splits (Zenodo 20289977, one file of 13,283 bytes, CC BY 4.0). [s3]
- `leads/inbox/L-000020-3.json`: read_paper paper/arxiv-2401.17904 "Hi-SAM: Marrying Segment Anything Model for Hierarchical Text Segmentation" (reference [6], p. 12). [s2] [s8]
- `leads/inbox/L-000020-4.json`: read_paper paper/arxiv-2203.12346 "Robust Text Line Detection in Historical Documents: Learning and Evaluation Methods" (reference [4], p. 12). [s2] [s9]
- `leads/inbox/L-000020-5.json`: read_paper DOI 10.1007/s10032-006-0023-z "Text line segmentation of historical documents: a survey" (reference [2], p. 12). [s2] [s10]
- `leads/inbox/L-000020-6.json`: read_paper DOI 10.1038/s41597-025-05144-z "Nuremberg Letterbooks: A Multi-Transcriptional Dataset of Early 15th Century Manuscripts for Document Analysis" (reference [13], p. 12). [s2] [s11]
- Not proposed: reference [5] (Rabaev and Litvak, systematic review, DOI 10.1007/s10032-025-00526-w) is already lead L-000025 in the queue (reference list, p. 12). [s2]
