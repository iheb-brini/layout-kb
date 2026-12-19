# B1 Datasets and evaluation — report (draft)

**Status:** draft for the owner and the reviewer (lead L-000481, 2026-12-19). The block is not closed.
**Inputs:** the 42 cards whose `blocks` include B1 (15 verified at the time of writing, 27 found) and the rows of `results/results.csv` on B1 datasets, up to r-1978. No paper was read and nothing was searched for this report.
**Conventions:** every factual sentence cites a card id or a result id. "(unverified)" marks a claim that rests on a card with status `found`. Reported numbers (from papers or READMEs) and reproduced numbers (from our runs) appear in separate tables.

## 1. State of the sub-field

Layout datasets differ along three axes that decide whether their numbers can be compared: how labels were made (automatic matching for PubLayNet [dataset/publaynet], LaTeX colour weak supervision for DocBank [dataset/docbank], manual annotation for D4LA and M6Doc [dataset/d4la] [dataset/m6doc]), the class list (5 [dataset/publaynet], 13 [dataset/docbank], 27 [dataset/d4la], 74 [dataset/m6doc]), and the split rules. Splits are sometimes leaky (DocBank [dataset/docbank]) or undocumented (M6Doc [dataset/m6doc]). The metric with the most rows in this repository, COCO mAP@[.50:.95] (212 rows), is defined by the pycocotools code, not by the COCO paper [metric/coco-map] [paper/arxiv-1405.0312] (unverified for the paper). In our measurements on DocLayNet val, ground truth scored against copies of itself with Gaussian edge noise of SD 3 px gave 49.6, and merging classes changed it by up to 14.1 points [metric/coco-map]. Classical page-segmentation benchmarks used region-correspondence measures (the PRImA measure) whose numbers depend on a weighting profile [metric/prima-measure]. Across the cards, the main finding is about trust rather than about a "best" dataset. Every carded start dataset has at least one documented quirk: a split mismatch, a licence conflict, leakage, encrypted access or a missing image. All our in-domain reproduced detector scores are on DocLayNet test [r-0189] [r-0491]; on M6Doc and D4LA our rows are zero-shot [r-0600] [r-0612]. DocLayNet itself still has no dataset card.

## 2. Landscape

### 2.1 Datasets

Deep-learning-era sets (start datasets and relatives):

| Dataset | Pages | Classes | Labels made by | Licence / access | Key quirk | Card |
| --- | --- | --- | --- | --- | --- | --- |
| PubLayNet | 335,703 / 11,245 / 11,405 (HF copy); paper Table II 340,391 / 11,858 / 11,983 | 5 | automatic XML–PDF matching of PMC articles | annotations CDLA-Permissive-1.0; images PMC OA terms | split sizes differ between paper and HF copy; no header/footer/formula class | [dataset/publaynet] |
| DocBank | 400K / 50K / 50K | 13 in COCO json (paper text: 12) | LaTeX colour, token level, weak | Apache-2.0 (README, HF) vs CC BY-NC-ND 4.0 (COCO json field) | 88.0 % of test pages from papers also in train | [dataset/docbank] |
| D4LA | 8,868 / 2,224 | 27 | manual | Apache License 2.0 (ModelScope field); image rights from RVL-CDIP not stated | paper calls the 2,224 split "Validation", release calls it `test` | [dataset/d4la] |
| M6Doc | 9,080 total, 6:1:3; no per-split page counts | 74 | manual, 47 annotators | CC BY-NC-ND 4.0; full zip password-encrypted, application form | which split `val2017` holds is unchecked; test zip lacks 1 of 2,724 images | [dataset/m6doc] |
| canonical-DocLayNet | 22,101 / 2,804 / 1,574 | 17-class label space, 11 present | DocLayNet pages filtered by a helper detector | not stated; no public copy found | filter precision and recall not reported | [dataset/canonical-doclaynet] |
| PP-DocLayout set | 30,000 / 500 | 23 | not described | not public | (unverified) | [dataset/pp-doclayout-dataset] |
| MeshLayout-1M | 1M synthetic | 11 | automatic, DocBank crops | no public release found | pre-training only (unverified) | [dataset/meshlayout-1m] |
| DocLayNet | — | — | — | — | **no card** (gap) | — |

Classical and historical sets:

| Dataset | Size | Format | Licence / access | Card |
| --- | --- | --- | --- | --- |
| PRImA-LAD | 1,240 images in 2009, no split | PAGE XML, isothetic polygons | not stated | [dataset/prima-lad] |
| ICDAR2009 PSC set | size not stated in the report | PAGE XML | not stated | [dataset/icdar2009-page-segmentation-competition] |
| ICDAR2007 PSC set | 32 evaluation images, bi-level | XML, isothetic polygons | not stated (unverified) | [dataset/icdar2007-page-segmentation-competition] |
| ICDAR2003 PSC set | 32 test images | XML, isothetic polygons | not stated (unverified) | [dataset/icdar2003-page-segmentation-competition] |
| UW-III | 1,600 pages per three sources, 1,601 per one | zone, line and word boxes | CD-ROM distribution | [dataset/uw-iii] |
| UW-I / UW-II | UW-I 1,147 English pages; UW-II 623 + 477 + 62 pages | zone-based | CD-ROM, no terms stated | [dataset/uw-i] [dataset/uw-ii] |
| OCR-D-LAYOUT-GT-DTA | 5,944 historical German pages, no splits | PAGE-XML with reading order | CC-BY-SA-4.0, open on Zenodo | [dataset/ocr-d-layout-gt-dta] |
| MAURDOR | "more than 8000" documents | not stated | ELRA catalogue, terms not checked (unverified) | [dataset/maurdor] |

### 2.2 Metrics by family

- **Box-detection AP (COCO family).** COCO mAP averages 101-point interpolated precision over 10 IoU thresholds from 0.50 to 0.95 and over all classes that have ground truth [metric/coco-map]. AP50 is the same computation at one threshold, 0.5 [metric/coco-ap50]. The code applies the 100-detection limit per image *and per class*, while the COCO page says "per image (across all categories)" [metric/coco-ap50]. AP75 and AR follow the same code (unverified) [metric/coco-ap75] [metric/coco-ar].
- **Coverage metrics.** PageIoU compares pixel coverage counts without one-to-one box matching [metric/pageiou]. The MinerU2.5 paper does not say how its Precision/Recall/F1 "@PageIoU" are derived from it [metric/pageiou]. The dots.ocr layout F1 merges unmatched boxes before matching and has no public implementation (unverified) [metric/dots-ocr-layout-f1].
- **Region-correspondence metrics.** The PRImA measure classifies merges, splits, misses and false detections, then weights them by a user profile [metric/prima-measure]. The Liang–Phillips–Haralick cost weights one-to-one, split, merge, miss, false-alarm and spurious matches (unverified) [metric/area-overlap-match-cost].
- **Pixel and set metrics.** Precision and recall are borrowed from information retrieval (unverified) [metric/precision] [metric/recall]. "F-measure" names several different computations in layout papers (unverified) [metric/f-measure]. Frequency-weighted IoU is printed in a garbled form in one survey (unverified) [metric/frequency-weighted-iou].

## 3. Dataset quirks that change numbers

- **PubLayNet.** Our validation audit found 26 boxes with zero or sub-pixel height and 30 nested different-class pairs [dataset/publaynet]. Which public release the HF copy follows is not stated [dataset/publaynet].
- **DocBank.** In the test json, 2,686 boxes have zero width or height, 18 pages have no box, and 109,201 paragraph boxes lie inside figure boxes [dataset/docbank]. The README says "Please DO NOT re-distribute our data" despite the Apache-2.0 licence field [dataset/docbank].
- **M6Doc.** Paragraph is 45.9 % of training instances, and three classes have 3 to 9 training instances [dataset/m6doc]. Formula boxes lie inside paragraph boxes by design [dataset/m6doc]. Which note-subset label version was released is not stated [dataset/m6doc].
- **canonical-DocLayNet.** The authors report that it raises mAP by 7.5 % to 8.4 % over the original DocLayNet [dataset/canonical-doclaynet]. Scores on the two sets are therefore not interchangeable.
- **Label quality, machine-judged.** Claude agents judged 200 sampled pages per dataset against each dataset's own guideline; these are not owner judgements. Pages with a clear label issue: PubLayNet 2.5 % [r-0764], DocBank 91.5 % [r-0766], DocLayNet 21.0 % [r-0769], M6Doc 8.0 % [r-0771], D4LA 27.0 % [r-0773]. DocBank has 45.73 issues per 100 boxes [r-0767], or 24.5 when the text-inside-figure habit is excluded [r-0768].

## 4. Best reproduced vs best reported

### 4.1 Reproduced (our runs)

DocLayNet test, 4,999 images, 11 classes, pycocotools COCOeval with default parameters, released weights, one A100:

| Method (checkpoint, input) | COCO mAP (pct) | AP50 (pct) | Result ids |
| --- | ---: | ---: | --- |
| yolo-doclaynet YOLO26-L, longest side 1024 | 77.31 | 88.36 | [r-0199] [r-0200] |
| DocLayout-YOLO, 2024 DocLayNet checkpoint, 1120 | 76.28 | 90.52 | [r-0191] [r-0192] |
| Aryn Deformable DETR, shortest edge 800 | 74.43 | 90.75 | [r-0195] [r-0196] |
| Docling heron (RT-DETRv2-r50vd), 640, classes 11–16 dropped | 68.9 | 86.19 | [r-0189] [r-0190] |
| RT-DETRv2-L (R50-vd), fine-tuned by us for 12 epochs on DocLayNet train | 76.29 | — | [r-0491] |
| PaddleOCR-VL-1.5 layout stage, zero-shot, our 25→11 label map | 33.78 | 53.53 | [r-1929] [r-1930] |

Zero-shot transfer of DocLayNet-trained detectors, with labels mapped to the 11 DocLayNet classes by our own map. Heron scored highest on both sets: 32.01 pct mAP on the M6Doc test (2,723 pages) [r-0606] and 35.43 pct on the D4LA test (2,224 pages) [r-0618]. With all classes collapsed into one, heron scores 46.61 pct [r-0607] and 47.93 pct [r-0619].

Classical methods on all 478 PRImA pages, with frames removed: area Voronoi reached region F1@IoU0.5 0.438 [r-0596] and pixel F1 0.647 [r-0597]. RLSA had the lowest region F1, 0.106 [r-0592].

### 4.2 Reported (papers and READMEs)

| Dataset | Method and conditions | Value | Result id |
| --- | --- | ---: | --- |
| DocLayNet, split unstated | HybriDLA, InternImage backbone | 83.5 pct mAP | [r-0023] |
| DocLayNet test | DocLayout-YOLO 2026 (YOLOv12-X + PALA, 1600, MeshLayout-1M pre-train) | 82.3 pct mAP | [r-0035] |
| DocLayNet test | yolo-doclaynet YOLO26-L, README, Ultralytics validator | 0.82 mAP | [r-1962] |
| DocLayNet test | Docling heron, direct-th0, "COCO-tools" | 0.699 mAP | [r-0043] |
| canonical-DocLayNet test | Docling heron-101, direct-th0 | 0.780 mAP | [r-0049] |
| PubLayNet test | DocLayout-YOLO 2026 | 97.5 pct mAP | [r-0034] |
| M6Doc test | DocLayout-YOLO 2026 | 75.5 pct mAP | [r-0030] |
| M6Doc, split unstated | HybriDLA, InternImage | 71.4 pct mAP | [r-0028] |
| M6Doc, split unstated | TransDLANet, 74 classes (unverified) | 64.5 pct mAP | [r-1854] |
| D4LA test | DocLayout-YOLO 2026 | 72.4 pct mAP | [r-0029] |
| D4LA test | MinerU2.5 zero-shot, F1@PageIoU, Full Page | 90.2 pct | [r-0015] |
| PP-DocLayout set, 500 images | PP-DocLayout-L | 90.4 pct mAP@0.5 | [r-0037] |

No reported number in these tables shares a checkpoint, split, input size and scorer with a reproduced number, except Docling heron on DocLayNet test ([r-0043] vs [r-0189]). For that pair the gap is 1.0 point, at the edge of the 1.0-point tolerance [r-0189].

## 5. Disagreements

- **Same model, different scorer.** We measured 77.31 pct on DocLayNet test with pycocotools [r-0199], against the README's 0.82 from the Ultralytics validator on the author's own YOLO conversion [r-1962]. The method card counts the two as not like for like [method/yolo-doclaynet].
- **Unexplained gap.** The Aryn model card states 57.1 box mAP on DocLayNet without a split or scorer [r-1816]. We measured 74.43 pct on test [r-0195], so no verdict is possible [method/aryn-deformable-detr].
- **Different versions under one name.** The DocLayout-YOLO row [r-0035] is the 2026 model; our 76.28 pct is the 2024 checkpoint [r-0191].
- **Dataset descriptions.** PubLayNet's paper and HF copy disagree on split sizes [dataset/publaynet]. DocBank's paper and json disagree on class count and licence [dataset/docbank]. UW-III is 1,600 or 1,601 pages depending on the source [dataset/uw-iii]. canonical-DocLayNet's "32 %" exclusion does not match its split sizes, which imply 32.7 % [dataset/canonical-doclaynet].
- **Metric choice changes rankings.** On the ICDAR2009 set the same methods span 78.35–93.14 % on F-measure but 20.81–77.55 % on the PRImA measure [metric/prima-measure]. The same FineReader 9.0 output scores 77.8 % to 97.5 % under four PRImA profiles [metric/prima-measure].
- **Class list changes mAP.** On DocLayNet val, the same predictions score 35.4 mAP with 11 classes, 49.5 merged to 5, and 43.3 with 1 class [metric/coco-map]. Boxes grown by 2 px keep AP50 at 99.0 but drop mAP to 62.6 [metric/coco-ap50].
- **Cross-dataset transfer (unverified).** TransDLANet trained on DocBank scores 15.32 pct on M6Doc's common labels, against 68.38 pct in-domain [r-1885] [r-1886].

## 6. What is still unknown (gaps)

1. No `dataset/doclaynet` card exists, although DocLayNet carries most reproduced rows; its classes, licence and splits are not carded (seed L-000009 open).
2. No code card exists for pycocotools or docling-eval. Ultralytics and mmeval AP were not checked against pycocotools [metric/coco-ap50].
3. Whether COCO AP50 equals PASCAL VOC AP (11-point vs all-point interpolation) is unchecked [metric/coco-ap50].
4. How Precision/Recall/F1 "@PageIoU" are computed is unstated [metric/pageiou]. The PRImA weight values and combining function are not given in the 2009 or 2011 papers [metric/prima-measure].
5. Neither PubLayNet nor DocBank has a reproduced detection score; there are only machine-judged label audits [r-0764] [r-0766].
6. No in-domain reproduced score exists on M6Doc or D4LA: all our rows there are zero-shot with mapped classes [r-0600] [r-0612].
7. Page counts per M6Doc split and the content of `val2017` are unknown [dataset/m6doc].
8. The licences of PRImA-LAD and the ICDAR PSC sets are not stated [dataset/prima-lad] [dataset/icdar2009-page-segmentation-competition], and the size of the ICDAR2009 set is also unknown [dataset/icdar2009-page-segmentation-competition].
9. MeshLayout-1M, the PP-DocLayout set and canonical-DocLayNet have no public download, so their reported numbers cannot be checked on data [dataset/meshlayout-1m] [dataset/pp-doclayout-dataset] [dataset/canonical-doclaynet].
10. 27 of 42 B1 cards, including 11 of 14 paper cards, are still `found`.

## 7. Recommended next steps for the owner

1. Run seed L-000009 (DocLayNet) first. A verified DocLayNet card would anchor most of the reproduced results.
2. Decide on M6Doc access under rule 7.5 (CC BY-NC-ND 4.0, encrypted zip) [dataset/m6doc]. Without it, no in-domain M6Doc reproduction is possible.
3. Re-score the yolo-doclaynet predictions with the Ultralytics validator, so that [r-0199] and [r-1962] can be compared like for like.
4. Spot-check the machine-judged label audits (E-B1-03) by hand before citing them as label-noise rates [r-0766].
5. Run check_code L-000308 (cocoapi) and settle the VOC-vs-COCO AP50 question [metric/coco-ap50].
6. Have the curator verify the found metric cards (`coco-ap75`, `coco-ar`, `f-measure`), which this report marks unverified.
