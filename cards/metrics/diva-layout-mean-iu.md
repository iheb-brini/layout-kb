---
id: metric/diva-layout-mean-iu
type: metric
title: "DIVA layout analysis Mean IU (pixel-level, multi-label, DIVA LayoutAnalysisEvaluator)"
aliases: ["Mean IU (Jaccard index)", "mean Jaccard index (IU)", "macro-averaged IU", "DIVA-eval Mean IU", "ICDAR 2017 HisDoc layout Mean IU", "LayoutAnalysisEvaluator Mean IU"]
blocks: [B3, B7]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/1712.01656v1
    where: "s1. Alberti, Bouillon, Ingold, Liwicki, 'Open Evaluation Tool for Layout Analysis of Document Images' (arXiv v1, 5 PDF pages, read in full via https://arxiv.org/pdf/1712.01656v1). Page numbers are PDF pages: p.1 abstract, Sec. I; p.2 Sec. II, Sec. III (jar inputs, footnotes 5-7, DIVAServices), Sec. IV intro; p.3 Eq. (1)-(3), TP/TN/FP/FN, Sec. IV-A to IV-F, Eq. (9); p.4 Sec. IV-F end, IV-G Eq. (10), Sec. V; p.5 Sec. VI"
  - url: https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator/blob/87a11ede232f8fb490401a382b8764697b65ea8d/src/main/java/ch/unifr/LayoutAnalysisEvaluator.java
    where: "s2. Reference implementation at commit 87a11ede (2019-05-17, last commit on master): constructor line 91 (nbClasses); evaluateImages() lines 198-300 (boundary pre-processing lines 232-247, per-class TP/FN/FP/TN lines 250-263, evaluation[2] = mean(jaccard) line 292, evaluation[3] = weightedMean(jaccard, frequencies) line 293); mean() lines 450-454; weightedMean() lines 463-475 (NaN skip line 469); classFrequencies() lines 482-500; computeJaccard() lines 509-520; getLabels() lines 608-614; isBoundary() lines 624-626; getLargestClassLocation() lines 636-647. Read 2026-12-19"
  - url: https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator/blob/87a11ede232f8fb490401a382b8764697b65ea8d/src/main/java/ch/unifr/LayoutAnalysisEvaluatorTool.java
    where: "s3. Command-line entry point at commit 87a11ede: lines 100-103 (evaluateImages() called on one GT / prediction pair; comment 'Print the metric used to determine winner in competition'; prints 'Mean IU (Jaccard index) = %.5f' of results[2]). Read 2026-12-19"
  - url: https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator/blob/87a11ede232f8fb490401a382b8764697b65ea8d/README.md
    where: "s4. README at commit 87a11ede: lines 4-6 (competitions it serves), line 8 (minimal usage), lines 10-18 (parameters), lines 62-86 (ground-truth format, blue-channel bit encoding, multi-label pixels), lines 93-107 (citation: ICDAR 2017 pp. 43-47, DOI 10.1109/ICDAR.2017.311). GitHub API record: licence LGPL-3.0, language Java, pushed_at 2019-05-17. Read 2026-12-19"
  - url: results/results.csv
    where: "s5. This repository, results/results.csv as of 2026-12-19: rows whose metric column is metric/diva-layout-mean-iu (30 rows, all kind reproduced), columns result_id, method, split and conditions"
links: [paper/arxiv-1712.01656, dataset/diva-hisdb, metric/frequency-weighted-iou, method/kraken-blla, method/unet-resnet34-smp, code/diva-dia-diva-layout-analysis-evaluator]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- Introduced with the open DIVA evaluation tool for pixel-level layout analysis, first used for the ICDAR 2017 competition on Layout Analysis for Challenging Medieval Manuscripts (Abstract p.1; Sec. III p.2) [s1]
- Input per document: a ground-truth label image L and a prediction L', one label set per pixel; C is the set of classes, n the number of pixels (Sec. IV p.2) [s1]
- Per class c, each pixel is TP (both contain c), TN (both lack c), FP (prediction has c, GT does not) or FN (GT has c, prediction does not) (Sec. IV p.3) [s1]
- Class-wise Jaccard index: IU_c = TP_c / (TP_c + FP_c + FN_c) (Eq. 9, p.3) [s1]
- Mean IU is the macro average: Mean IU = (1/|C|) · Σ_{c∈C} IU_c, every class weighted equally regardless of size (Eq. 1, p.3) [s1]
- The tool also gives a micro (frequency-weighted) average Σ_c IU_c · f_c, with f_c = |{p : c ∈ L_p}| / Σ_i |L_i| (pixels whose GT set contains c over the total number of GT labels) (Eq. 2-3, p.3) [s1]
- Multi-label pixels are handled by one 2×2 contingency table per class instead of one confusion matrix (Sec. V p.4) [s1]
- The authors call IU the strictest metric of the set and recommend it if a single number must be used (Sec. IV-F p.4; Sec. VI p.5) [s1]
- Pixel accuracy is left out of the tool because it is dominated by TN when n is large and classes are small (Sec. IV-G, Eq. 10, p.4) [s1]

## Reference implementation

- Java tool `LayoutAnalysisEvaluator.jar`, repository DIVA-DIA/DIVA_Layout_Analysis_Evaluator, licence LGPL-3.0, last commit 87a11ede on 2019-05-17 [s4]
- The paper's footnote URL github.com/DIVA-DIA/LayoutAnalysisEvaluator now redirects (HTTP 301) to DIVA-DIA/DIVA_Layout_Analysis_Evaluator (footnote 5 p.2) [s1] [s4]
- Usage: `java -jar LayoutAnalysisEvaluator.jar -gt gt_image.png -p prediction_image.png`; optional `-o` original image, `-j` JSON output, `-out` output path, `-dv` disables the visualisation (README lines 8-18) [s4]
- The tool scores one GT / prediction image pair per call and prints "Mean IU (Jaccard index)" as the competition's ranking metric (LayoutAnalysisEvaluatorTool.java lines 100-103) [s3]
- Mean IU is `evaluation[2] = mean(jaccard)` in `evaluateImages()`; frequency-weighted IU is `evaluation[3]` (LayoutAnalysisEvaluator.java lines 292-293) [s2]
- `computeJaccard()` sets IU_c = TP / (TP + FN + FP) from the per-class counts (lines 509-520) [s2]
- `mean()` calls `weightedMean()` with all weights 1, and `weightedMean()` skips classes whose value is NaN, dividing by the weight of the remaining classes (lines 450-475, NaN test line 469) [s2]
- Frequencies for the weighted IU are (TP_c + FN_c) normalised to sum 1 over classes (`classFrequencies()`, lines 482-500) [s2]
- Labels are read as bits of the pixel's RGB value, bit c for class c; in DIVA-HisDB 0x1 = background (out of page), 0x2 = comment, 0x4 = decoration, 0x8 = main text body, with combined bits for multi-label pixels (getLabels() lines 608-614; README lines 62-86) [s2] [s4]
- Boundary pixels are flagged by bit 23 of the GT pixel (red channel); on them background is added to the GT labels, and if the prediction has at least one GT label, all GT labels are OR-ed into the prediction before counting (isBoundary() lines 624-626; lines 232-247) [s2]
- A RESTful version runs on DIVAServices; the paper gives the endpoint `.../api/v2/evaluation/icdar2017hisdoclayoutcomplineevaluation/1` (Sec. III p.2) [s1]

## Known pitfalls

- Background (bit 0) is one of the classes in the mean, so Mean IU mixes the large background class with the small foreground classes (README lines 76-79; loop over c from 0, lines 250-263) [s2] [s4]
- The number of classes is set from the highest bit of the largest blue value in the GT image, not from the set of classes present: a lower class absent from both GT and prediction gives IU = 0/0 = NaN and is skipped; a class absent from GT but predicted gets IU 0 and lowers the mean; bits above the GT's highest class are ignored even if predicted (constructor line 91; lines 636-647; NaN skip line 469) [s2]
- The paper describes C as "the set of unique classes present in the document", which differs from the code's rule above (Sec. IV p.2) [s1] [s2]
- Boundary relaxation means a prediction that hits any GT label on a boundary pixel is counted fully correct there; scores are not comparable with a plain per-pixel IoU (lines 232-247) [s2]
- The tool returns a per-page value; how pages are combined into a dataset score is up to the user. Our rows average the tool's per-page Mean IU over the test pages and also record a pooled numpy-port value in conditions (rows r-0327, r-0378 conditions) [s3] [s5]
- Same name, different metric: the "mean IU" of metric/frequency-weighted-iou is the single-label FCN definition from a confusion matrix; this card's Mean IU is per-class binary and multi-label (Sec. V p.4) [s1]

## Datasets that use it

- DIVA-HisDB (CB55, CSG18, CSG863), the database of the ICDAR 2017 competition; GT encoding as in footnote 7 (Sec. III p.2) [s1]
- The README also lists the ICDAR 2019 Historical Document Reading Challenge on Large Structured Chinese Family Records (README lines 4-5) [s4]

## Reported results

- The paper introducing the tool reports no scores (pp.1-5) [s1]
- Reproduced, DIVA-HisDB, `method/kraken-blla` (experiment E-B7-04): CB55 r-0327, r-0330, r-0333, r-0336, r-0339; CSG18 r-0342, r-0345, r-0348, r-0351, r-0354; CSG863 r-0357, r-0360, r-0363, r-0366, r-0369 [s5]
- Reproduced, DIVA-HisDB, `method/unet-resnet34-smp`: CB55 r-0378 to r-0382; CSG18 r-0383 to r-0387; CSG863 r-0388 to r-0392 [s5]
- All 30 rows use the jar at commit 87a11ede with `-dv`, on the ICDAR 2017 private test pages, 4 classes, NaN classes skipped, averaged over pages (conditions of the rows above) [s5]
