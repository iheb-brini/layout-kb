# Degradation and restoration

Axis: clean to degraded pages (scan noise, blur, low resolution, compression, bleed-through, stains, fading, warping, camera capture, perspective), and what restoration does to layout results.
Section written 2026-11-29. Every number is as printed in the cited table; "drop" is always computed here as clean minus degraded, in the metric's own points.

## Summary

1. On the only layout-detection robustness benchmark found (RoDLA), detectors trained on clean pages keep most of their mAP under illumination and ink bleeding but collapse under heavy blur, speckle and paper texture: on PubLayNet-P, DINO (InternImage) falls from 95.4 to 25.8 mAP at vibration blur level 3 and to 1.6 under texture level 3 [Chen 2024, Table 11].
2. Severity matters more than perturbation type: the same DINO model loses 0.3 mAP at defocus level 1 but 11.6 at level 3, and 1.9 at vibration level 1 but 69.6 at level 3 [Chen 2024, Table 11].
3. Restoration before layout analysis can hurt: running DocTr++ rectification before Faster R-CNN lowers the four-perturbation average on PubLayNet-P from 68.8 to 41.2 mAP, and on DocLayNet-P from 50.6 to 22.4 [Chen 2024, Table 21]. A commercial unwarping step before full-page parsers, in contrast, recovers most of the loss on photographed pages [Du 2025, Table 2].
4. In full-page parsing, real recapture costs more than synthetic degradation: on PureDocBench the mean drop is 3.34 points on the Digital track and 11.61 on the Real track [Li 2026, abstract]. The layout front-end decides much of that loss: with the same recogniser, Real5 skew pages score 48.74 with DocLayout-YOLO and 91.66 with RT-DocLayout [Cui 2026, Table 2].
5. Training-time geometric augmentation helped more than any restoration step found: in RT-DocLayout, it raised the skew score from 77.55 to 91.66, while the clean OmniDocBench v1.5 score moved from 94.39 to 94.50 [Cui 2026, Table 3]. No controlled degradation study for historical line segmentation was found.

## Findings

### F1. Robustness benchmarks for layout detection

- RoDLA builds PubLayNet-P, DocLayNet-P and M6Doc-P: 12 perturbation types in 5 groups (spatial, content, inconsistency, blur, noise), each at 3 severity levels [Chen 2024, Sec. 3 and Table 1].
- The abstract states about 450K images and a taxonomy of 36 perturbations, which matches 12 types × 3 levels [Chen 2024, abstract and Table 1].
- All models are trained and validated on clean data only; perturbations are applied only at test time, with all methods re-implemented in MMDetection [Chen 2024, Sec. 5.1].
- The image-side effect of each perturbation (mPE: image-quality scores averaged with model degradation) is highest for rotation (58.30), texture (40.57) and keystoning (34.49), and lowest for defocus (8.10), ink-bleeding (8.91) and watermark (9.05) [Chen 2024, Table 1].
- Average mAP over the 12 perturbations (P-Avg) against clean mAP:
  - PubLayNet-P: RoDLA falls from 96.0 to 70.0, DINO (InternImage) from 95.4 to 69.0, Faster R-CNN from 90.2 to 66.2, and DiT (Cascade R-CNN) from 94.5 to 76.7 [Chen 2024, Table 2].
  - DocLayNet-P: RoDLA falls from 80.5 to 65.6, LayoutLMv3 from 75.1 to 62.1, and Faster R-CNN from 73.4 to 53.9 [Chen 2024, Table 3].
  - M6Doc-P: RoDLA falls from 70.0 to 61.7, and Faster R-CNN from 62.0 to 49.6 [Chen 2024, Table 4].
- A higher clean score does not imply robustness. On PubLayNet-P, Co-DINO (InternImage) has 94.2 clean mAP but the worst mRD of the InternImage models (230.3), while DiT has 94.5 clean and the best mRD (95.8) [Chen 2024, Table 2].
- Texture is near-fatal for most detectors on PubLayNet-P: DINO scores 1.3 mAP and RoDLA 0.3, while LayoutLMv3 scores 45.1 and DiT 41.8 [Chen 2024, Table 2, column P12]. DiT and LayoutLMv3 are the two rows marked as using extra pre-training data [Chen 2024, Table 2, column "Ext."].
- Perturbations add up. On M6Doc-P, RoDLA's P-Avg falls from 64.9 with warping and watermark to 41.9 with five perturbations stacked, against a clean 70.0 [Chen 2024, Table 7 and Table 4].
- The RoDLA arXiv text gives RoDLA's PubLayNet-P mRD as 115.7 in the abstract but 116.0 in Table 2. The 115.7 value matches one ablation row in Table 6 [Chen 2024, abstract, Table 2 and Table 6]. This section uses the table values.
- DocLayNet itself was found only as a perturbed base set (DocLayNet-P), not in a separate perturbation study. OmniDocBench reports layout-detection mAP by page type, not by image quality [Ouyang 2025, Table 6].

### F2. Image quality in full-page parsing benchmarks

These benchmarks score full-page parsing, not layout boxes. The parts closest to layout are the reading-order edit distance and, in RT-DocLayout, swapping the layout module while keeping the recogniser fixed.

- **OmniDocBench.** OmniDocBench tags pages as "Fuzzy scan" (28 pages), "Watermark" (65) and "Colorful background" (246) [Ouyang 2025, Table S3]. It reports these attributes only for end-to-end text edit distance. For example, Marker scores 0.333 on fuzzy scans and 0.062 with no special issue, and MinerU scores 0.15 against 0.079 [Ouyang 2025, Table 4].
- **PureDocBench.** Each of 1,475 pages comes in Clean, Digital (synthetic degradation) and Real (physical or screen recapture) versions, with the same source-derived annotations [Li 2026, abstract].
  - The Digital track has ten scene profiles built from OpenCV/NumPy operations: aged archive, book binding, multi-generation copy, fax/thermal, low-quality print, ink bleed, heavy compression, uneven lighting, geometric distortion, and noise-blur combinations [Li 2026, App. F].
  - The Real track records phone, screen and screenshot sources, paper state (flat, creased, bent, photocopy), lighting and view geometry [Li 2026, App. F].
- **PureDocBench averages.** Over 58 models, the mean drop is 3.34 points on Digital and 11.61 on Real [Li 2026, abstract]. Pipeline specialists lose 5.17 and 14.23 points on average, and general VLMs lose 1.84 and 9.30 [Li 2026, Sec. 1, finding (3)].
  - The numbers here come from arXiv v2 (58 models). A search summary indicated that an earlier version evaluated fewer models, which was not checked.
- **PureDocBench reading order.** Reading-order edit distance rises under degradation. MinerU2.5 goes from 0.327 (Clean) to 0.374 (Digital) and 0.446 (Real), and PaddleOCR-VL-1.6 from 0.556 to 0.596 and 0.619 [Li 2026, Tables 4, 5 and 6].
- **Real5-OmniDocBench.** Real5 physically re-captures all 1,355 OmniDocBench v1.5 pages under five conditions: scanning, warping, screen photography, illumination and skew [Zhou 2026, abstract].
  - Skew is the hardest condition for pipeline tools: PP-StructureV3 scores 84.68 on Scanning and 37.98 on Skew [Zhou 2026, Table 1].
- **RT-DocLayout.** With the recogniser fixed to PaddleOCR-VL-1.5-0.9B, only the layout front-end changes [Cui 2026, Tables 1 and 2]:
  - DocLayout-YOLO (with XY-cut ordering) scores 87.29 on clean OmniDocBench v1.5 and 48.74 on Real5 Skew.
  - PP-DocLayoutV2 scores 93.56 and 77.03.
  - RT-DocLayout scores 94.50 and 91.66.
- **DocPTBench.** DocPTBench builds on 981 OmniDocBench documents and holds 1,381 photographed and 1,381 unwarped images [Du 2025, Sec. 3.1 and Table 1]. Moving from born-digital to photographed pages costs popular multimodal LLMs an average 18% in parsing accuracy and specialised parsers 25% [Du 2025, abstract].

### F3. Restoration before layout analysis: helps or hurts

- **Learned rectification before a detector hurt (RoDLA).** In RoDLA's appendix, DocTr++ rectification was run before a clean-trained Faster R-CNN [Chen 2024, App. E, Table 21]:
  - The four-perturbation average fell on all three sets: PubLayNet-P from 68.8 to 41.2 mAP, DocLayNet-P from 50.6 to 22.4, and M6Doc-P from 48.5 to 22.1.
  - Rectification helped only at the strongest rotations (PubLayNet-P rotation level 3: 20.6 without, 49.6 with).
  - The authors write that DocTr++ often adds spatial distortions. It takes 0.45 s per image for spatial perturbations and 8.2 s for illumination [Chen 2024, App. E.1].
  - The appendix calls the model "DocTr", but its reference [15] is DocTr++ ("Deep Unrestricted Document Image Rectification") [Chen 2024, references].
- **Commercial unwarping before parsers helped (DocPTBench).** DocPTBench ran a commercial unwarping API (TextIn) on all photographed pages [Du 2025, Sec. 3.1]. Unwarping recovered most of the photographic loss for specialised parsers, but not all of it [Du 2025, Table 2].
  - MinerU2.5 reading-order edit (En) went from 4.5 on the original to 29.0 photographed and 8.30 unwarped.
  - For Gemini2.5-Pro the photographic loss was small to begin with (overall edit, En: 14.8, 18.2, 16.9).
- **Why the two results differ.** The two experiments are not comparable. RoDLA applies synthetic warps to born-digital pages, uses a research rectifier, and scores box mAP. DocPTBench uses real photographs, a commercial rectifier, and scores end-to-end edit distance.
- **Binarisation, DIBCO era.** One 2012 study reports that the choice of binarisation method changes text-line segmentation detection rate and recognition accuracy on IAM and IAM-historical. Only the abstract was read, and it gives no numbers [Ben Messaoud 2012, abstract].
  - Binarisation-free line segmentation was proposed because binarisation adds noise on degraded pages [Garz 2012, abstract; Rabaev 2013, abstract]. Neither abstract states a with-and-without comparison.
- **Binarisation, learned methods.** DE-GAN and DocEnTr report results on DIBCO and H-DIBCO binarisation benchmarks [Souibgui 2020, abstract; Souibgui 2022, abstract]. No paper was found that measures layout or line-detection scores before and after learned binarisation.
- **Dewarping papers measure OCR, not layout.** DewarpNet reports a 42% average reduction in character error rate [Das 2019, abstract]. DocTr reports a 20.02% CER [Feng 2021, abstract]. DocUNet's abstract describes a benchmark of real distorted photos, with no layout metric [Ma 2018, abstract].
- **Newer systems handle distortion in the layout model itself.** RT-DocLayout and PP-DocLayoutV2 are front-ends of a two-stage parser. RT-DocLayout predicts masks and reading order directly on distorted pages and trains on synthetic warps, with no separate dewarping stage [Cui 2026, Sec. 2 and 3.4]. DocPTBench describes the traditional route as unwarping, then document models, and treats end-to-end multimodal LLMs as the alternative [Du 2025, Sec. 1].

### F4. Synthetic degradation for training and evaluation

- RT-DocLayout's "physical spatial aware" augmentation simulates surface warping and then camera viewpoint, starting from flat annotations [Cui 2026, Sec. 3.4]. Adding it raised the Real5 scores, while the clean score barely moved [Cui 2026, Table 3]:

  | Condition | Without augmentation | With augmentation |
  | --- | --- | --- |
  | Skew | 77.55 | 91.66 |
  | Warp | 86.68 | 91.25 |
  | Clean OmniDocBench v1.5 | 94.39 | 94.50 |

- Augraphy is a Python library that builds pipelines of ink, paper and post-processing effects: bleed-through, low ink, dirty drum and rollers, folding, book binding, JPEG, faxify and others [Groleau 2022, Table 2]. Its paper uses it to train a denoiser and to make robustness test sets, but reports no layout experiment [Groleau 2022, abstract and Tables 3–4].
- DocCreator is open-source software that generates synthetic document images with controlled ground truth and degradation models [Journet 2017, abstract]. The Augraphy paper lists it with 12 augmentations under LGPL-3.0 [Groleau 2022, Table 1].
- SDADDS-Guelma's partial release uses 84 handwritten pages, 120 printed pages and 25 historical backgrounds to produce 26,316 degraded Arabic images [Kefali 2025, Zenodo record].
  - The degradation types include local noise, show-through, rotation, curvature and combinations.
  - The ground truth covers text, pixels (binary and clean images) and structure (XML with bounding boxes).
- DocSynth generates document images from a given layout (boxes and classes). It is proposed as a way to augment layout-analysis training data, not as a degradation model [Biswas 2021, abstract].
- PureDocBench also releases its degradation generators, and keeps an ablation generator that splits degradation into 15 operations over a print, paper, capture and digital chain [Li 2026, abstract and App. F].

## Table 1. Clean and degraded scores per perturbation and severity

### Table 1a. Layout detection under RoDLA perturbations (models trained on clean data only)

Metric: mAP as printed (per-level P-Avg, which for one perturbation at one level is the mAP on that perturbed set) [Chen 2024, Tables 11 and 15]. L1 to L3 run from light to heavy. Drop = Clean minus L3, in mAP points. Clean scores are from the same rows. The PubLayNet-P and DocLayNet-P numbers are not comparable with each other, because they use different classes and difficulty [Chen 2024, Tables 2 and 3].

#### PubLayNet-P

| Model (backbone) | Perturbation | Clean | L1 | L2 | L3 | Drop at L3 | Metric | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Faster R-CNN (ResNet) | Warping | 90.2 | 79.7 | 75.2 | 71.0 | 19.2 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Keystoning | 90.2 | 80.0 | 74.1 | 68.8 | 21.4 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Illumination | 90.2 | 81.9 | 81.3 | 81.1 | 9.1 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Background | 90.2 | 58.8 | 50.4 | 50.4 | 39.8 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Ink-bleeding | 90.2 | 83.6 | 82.7 | 81.8 | 8.4 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Defocus | 90.2 | 83.9 | 81.7 | 76.3 | 13.9 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Vibration | 90.2 | 79.7 | 64.8 | 45.1 | 45.1 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Speckle | 90.2 | 75.4 | 54.4 | 37.2 | 53.0 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Texture | 90.2 | 20.3 | 22.7 | 29.8 | 60.4 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Warping | 95.4 | 89.5 | 82.7 | 74.3 | 21.1 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Keystoning | 95.4 | 89.2 | 82.6 | 74.9 | 20.5 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Illumination | 95.4 | 92.0 | 91.6 | 91.6 | 3.8 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Background | 95.4 | 59.8 | 54.2 | 59.2 | 36.2 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Ink-bleeding | 95.4 | 94.4 | 92.4 | 91.5 | 3.9 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Defocus | 95.4 | 95.1 | 93.7 | 83.8 | 11.6 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Vibration | 95.4 | 93.5 | 70.9 | 25.8 | 69.6 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Speckle | 95.4 | 80.4 | 39.5 | 22.0 | 73.4 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Texture | 95.4 | 01.3 | 00.9 | 01.6 | 93.8 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Warping | 96.0 | 89.0 | 80.4 | 68.5 | 27.5 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Keystoning | 96.0 | 88.4 | 81.2 | 72.1 | 23.9 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Illumination | 96.0 | 92.0 | 91.4 | 91.5 | 4.5 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Background | 96.0 | 64.4 | 58.4 | 61.9 | 34.1 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Ink-bleeding | 96.0 | 94.6 | 92.4 | 90.8 | 5.2 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Defocus | 96.0 | 95.7 | 94.4 | 83.8 | 12.2 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Vibration | 96.0 | 93.3 | 71.2 | 38.5 | 57.5 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Speckle | 96.0 | 81.6 | 51.2 | 43.6 | 52.4 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Texture | 96.0 | 00.5 | 00.2 | 00.1 | 95.9 | mAP | [Chen 2024, Table 11] |

#### DocLayNet-P

| Model (backbone) | Perturbation | Clean | L1 | L2 | L3 | Drop at L3 | Metric | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Faster R-CNN (ResNet) | Warping | 73.4 | 65.2 | 60.4 | 58.8 | 14.6 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Keystoning | 73.4 | 62.1 | 52.7 | 46.3 | 27.1 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Illumination | 73.4 | 70.6 | 70.5 | 70.1 | 3.3 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Background | 73.4 | 65.8 | 61.6 | 61.0 | 12.4 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Ink-bleeding | 73.4 | 72.1 | 69.8 | 66.2 | 7.2 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Defocus | 73.4 | 72.3 | 66.5 | 27.7 | 45.7 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Vibration | 73.4 | 69.4 | 19.6 | 05.3 | 68.1 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Speckle | 73.4 | 48.3 | 21.5 | 09.9 | 63.5 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Texture | 73.4 | 35.5 | 27.5 | 27.7 | 45.7 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Warping | 80.5 | 72.6 | 64.2 | 59.4 | 21.1 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Keystoning | 80.5 | 73.2 | 65.8 | 59.1 | 21.4 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Illumination | 80.5 | 80.3 | 80.2 | 80.0 | 0.5 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Background | 80.5 | 74.2 | 71.1 | 70.4 | 10.1 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Ink-bleeding | 80.5 | 80.7 | 78.4 | 77.1 | 3.4 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Defocus | 80.5 | 81.5 | 82.0 | 77.3 | 3.2 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Vibration | 80.5 | 81.8 | 67.5 | 44.7 | 35.8 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Speckle | 80.5 | 58.9 | 37.8 | 26.3 | 54.2 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Texture | 80.5 | 59.7 | 51.3 | 48.7 | 31.8 | mAP | [Chen 2024, Table 15] |

### Table 1b. Full-page parsing: clean against degraded or recaptured pages

The metrics differ between rows; compare only within a row group. "Drop" is clean minus degraded for scores, and degraded minus clean for edit distances (higher is worse).

| Model | Clean | Degraded condition: score | Drop | Metric | Source |
| --- | --- | --- | --- | --- | --- |
| DocLayout-YOLO + PaddleOCR-VL-1.5-0.9B | 87.29 (OmniDocBench v1.5) | Real5 Scan 85.57; Warp 74.70; Screen 77.67; Illum 83.65; Skew 48.74 | 1.72; 12.59; 9.62; 3.64; 38.55 | Overall (0–100) | [Cui 2026, Tables 1 and 2] |
| PP-DocLayoutV2 + PaddleOCR-VL-1.5-0.9B | 93.56 | Scan 92.04; Warp 86.00; Screen 83.28; Illum 90.80; Skew 77.03 | 1.52; 7.56; 10.28; 2.76; 16.53 | Overall | [Cui 2026, Tables 1 and 2] |
| RT-DocLayout + PaddleOCR-VL-1.5-0.9B | 94.50 | Scan 93.43; Warp 91.25; Screen 91.76; Illum 92.16; Skew 91.66 | 1.07; 3.25; 2.74; 2.34; 2.84 | Overall | [Cui 2026, Tables 1 and 2] |
| MinerU2.5 | 74.90 (PureDocBench Clean) | Digital 68.92; Real 59.15 | 5.98; 15.75 | Overall | [Li 2026, Table 2] |
| PaddleOCR-VL-1.6 | 64.46 | Digital 59.29; Real 54.24 | 5.17; 10.22 | Overall | [Li 2026, Table 2] |
| Gemini 3.6 Flash | 79.97 | Digital 79.11; Real 75.73 | 0.86; 4.24 | Overall | [Li 2026, Table 2] |
| MinerU2.5 | 0.327 | Digital 0.374; Real 0.446 | +0.047; +0.119 | Reading-order edit (lower is better) | [Li 2026, Tables 4–6] |
| dots.ocr | 0.379 | Digital 0.417; Real 0.467 | +0.038; +0.088 | Reading-order edit | [Li 2026, Tables 4–6] |
| Gemini 3.6 Flash | 0.381 | Digital 0.391; Real 0.406 | +0.010; +0.025 | Reading-order edit | [Li 2026, Tables 4–6] |
| MinerU (pipeline) | 0.079 (no special issue) | Fuzzy scan 0.15; Watermark 0.151 | +0.071; +0.072 | Text edit (mean, lower is better) | [Ouyang 2025, Table 4] |
| Marker | 0.062 | Fuzzy scan 0.333; Watermark 0.484 | +0.271; +0.422 | Text edit | [Ouyang 2025, Table 4] |

In the Real5 rows, the clean score is from OmniDocBench v1.5 and the degraded scores are from physical recaptures of the same 1,355 pages, all within one paper [Cui 2026, Tables 1 and 2; Zhou 2026, abstract]. The OmniDocBench rows compare different pages (28 fuzzy-scan pages against pages with no special issue), not the same pages degraded [Ouyang 2025, Tables 4 and S3].

## Table 2. Layout or parsing results with and without restoration

### Table 2a. Learned rectification (DocTr++) before a clean-trained Faster R-CNN, synthetic perturbations

Metric: mAP. Each perturbation shows its three severity levels as L1 / L2 / L3. P-Avg is the mean over these four perturbations only [Chen 2024, Table 21 caption].

| Dataset | Pipeline | Clean | Rotation | Warping | Keystoning | Illumination | P-Avg (4) | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PubLayNet-P | Faster R-CNN, no rectification | 90.2 | 67.9 / 44.1 / 20.6 | 79.7 / 75.2 / 71.0 | 80.0 / 74.1 / 68.8 | 81.9 / 81.3 / 81.1 | 68.8 | [Chen 2024, Table 21] |
| PubLayNet-P | DocTr++ then Faster R-CNN | 90.2 | 37.5 / 50.6 / 49.6 | 18.9 / 19.8 / 20.0 | 20.6 / 27.1 / 31.4 | 74.1 / 72.7 / 72.1 | 41.2 | [Chen 2024, Table 21] |
| DocLayNet-P | Faster R-CNN, no rectification | 73.4 | 37.6 / 11.0 / 1.4 | 65.2 / 60.4 / 58.8 | 62.1 / 52.7 / 46.3 | 70.6 / 70.5 / 70.1 | 50.6 | [Chen 2024, Table 21] |
| DocLayNet-P | DocTr++ then Faster R-CNN | 73.4 | 10.9 / 21.0 / 20.9 | 4.5 / 4.2 / 4.0 | 4.8 / 6.5 / 7.8 | 62.1 / 61.4 / 60.8 | 22.4 | [Chen 2024, Table 21] |
| M6Doc-P | Faster R-CNN, no rectification | 62.0 | 44.6 / 24.4 / 6.2 | 60.1 / 58.4 / 57.8 | 56.6 / 50.5 / 48.8 | 59.3 / 58.1 / 56.6 | 48.5 | [Chen 2024, Table 21] |
| M6Doc-P | DocTr++ then Faster R-CNN | 62.0 | 12.8 / 25.1 / 24.2 | 6.2 / 7.0 / 7.0 | 7.0 / 8.7 / 9.1 | 53.7 / 52.6 / 52.0 | 22.1 | [Chen 2024, Table 21] |

### Table 2b. Commercial unwarping before full-page parsers, real photographs (DocPTBench, English pages)

Metric: edit distance as printed in the table (lower is better). "Original" means born-digital pages. "Photographed" and "Unwarped" use the same photographed pages, before and after the TextIn unwarping API [Du 2025, Sec. 3.1 and Table 2].

| Model | Overall edit: Original / Photographed / Unwarped | Reading-order edit: Original / Photographed / Unwarped | Source |
| --- | --- | --- | --- |
| PaddleOCR-VL | 10.5 / 37.5 / 15.9 | 4.5 / 29.1 / 9.10 | [Du 2025, Table 2] |
| MinerU2.5 | 11.1 / 37.3 / 17.3 | 4.5 / 29.0 / 8.30 | [Du 2025, Table 2] |
| dots.ocr | 12.5 / 33.7 / 16.3 | 4.0 / 32.8 / 7.90 | [Du 2025, Table 2] |
| MonkeyOCR | 14.6 / 46.4 / 18.8 | 9.3 / 37.9 / 13.5 | [Du 2025, Table 2] |
| Gemini2.5-Pro | 14.8 / 18.2 / 16.9 | 4.9 / 11.2 / 10.0 | [Du 2025, Table 2] |
| Qwen-VL-Max | 16.6 / 27.7 / 19.0 | 6.5 / 16.8 / 9.00 | [Du 2025, Table 2] |

No source was found that reports layout or line-detection results with and without binarisation, denoising or inpainting. The only evidence is abstract-level and qualitative [Ben Messaoud 2012, abstract].

## Tools and code

Licences were read from the repository licence file or the GitHub licence API on 2026-11-29.

| Tool | Purpose | Repository | Licence | Paper |
| --- | --- | --- | --- | --- |
| RoDLA | Robustness benchmark generator and robust detector | https://github.com/yufanchen96/RoDLA | Apache-2.0 | [Chen 2024] |
| PureDocBench | Clean, Digital and Real parsing benchmark, with degradation generators | https://github.com/zhihengli-casia/PureDocBench | Code: MIT. Data: CC BY 4.0 (README, LICENSE_DATA) | [Li 2026] |
| Real5-OmniDocBench | Physical recapture of OmniDocBench v1.5 | https://huggingface.co/datasets/PaddlePaddle/Real5-OmniDocBench | Apache-2.0 (dataset card) | [Zhou 2026] |
| DocPTBench | Photographed, and photographed-plus-unwarped, parsing benchmark | https://github.com/Topdu/DocPTBench | Apache-2.0 | [Du 2025] |
| OmniDocBench | Parsing benchmark with page-quality tags | https://github.com/opendatalab/OmniDocBench | Apache-2.0 | [Ouyang 2025] |
| Augraphy | Degradation augmentation pipelines (Python) | https://github.com/sparkfish/augraphy | MIT | [Groleau 2022] |
| DocCreator | Synthetic degraded documents with ground truth (C++/Qt) | https://github.com/DocCreator/DocCreator | LGPL-3.0 | [Journet 2017] |
| DocSynth | Layout-guided document image synthesis | https://github.com/biswassanket/synth_doc_generation | MIT | [Biswas 2021] |
| SDADDS-Guelma | Synthetic degraded Arabic document images, 12.8 GB | https://zenodo.org/records/10896123 | CC BY 4.0 | [Kefali 2025] |
| DE-GAN | GAN enhancement: clean-up, binarisation, deblurring, watermark removal | https://github.com/dali92002/DE-GAN | GPL-3.0 | [Souibgui 2020] |
| DocEnTr | Transformer enhancement and binarisation | https://github.com/dali92002/DocEnTR | CC BY-NC 4.0 (LICENSE file) | [Souibgui 2022] |
| DewarpNet | Learned dewarping, Doc3D dataset | https://github.com/cvlab-stonybrook/DewarpNet | MIT | [Das 2019] |
| DocTr | Geometric unwarping and illumination correction | https://github.com/fh2019ustc/DocTr | Custom licence, non-commercial use; commercial use by contact | [Feng 2021] |
| DocTr++ | Unrestricted rectification | https://github.com/fh2019ustc/DocTr-Plus | Custom licence, non-commercial use | [Feng 2023] |
| ScanTailor | Interactive scan post-processing: page splitting, deskewing, borders, content selection; the Advanced fork adds dewarping and adaptive binarisation (README files) | https://github.com/scantailor/scantailor (archived); maintained fork https://github.com/4lex4/scantailor-advanced | GPL-3.0 (both) | [ScanTailor] |

DocUNet has no official code repository recorded here. Its benchmark is described in the paper [Ma 2018, abstract].

## Open questions

1. No study was found that applies controlled degradations (noise, blur, resolution, bleed-through) to historical text-line or baseline detection and reports per-severity scores. Older work argues for binarisation-free line segmentation without giving with-and-without numbers in the abstracts [Garz 2012; Rabaev 2013]. This gap could be measured in this repository, for example with Augraphy on U-DIADS-TL or cBAD.
2. No paper was found that measures layout or line-detection results before and after learned binarisation (DE-GAN, DocEnTr) or learned denoising or inpainting. DIBCO-style papers report pixel F-measure or PSNR, not layout scores [Souibgui 2020; Souibgui 2022].
3. RoDLA (rectification hurts) and DocPTBench (unwarping helps) disagree. The causes may be synthetic against real distortion, research against commercial rectifier, or box mAP against edit distance. A same-data test with one detector, with and without DocTr++, UVDoc or DewarpNet, on Real5 Warp and Skew would settle it.
4. Low resolution and JPEG compression appear only inside PureDocBench's composite scenes (heavy compression, down-up sampling), with no per-factor layout score [Li 2026, App. F]. RoDLA has no resolution or compression perturbation [Chen 2024, Table 1].
5. The RoDLA mAP definition (IoU range) was not confirmed from the extracted text. The CVPR camera-ready may differ from arXiv v1, and its abstract and Table 2 differ on one mRD value.
6. Does Real5's skew collapse for box-only detectors (DocLayout-YOLO, Skew 48.74) come from axis-aligned boxes or from XY-cut ordering? RT-DocLayout's ablation suggests both matter: with boxes only and XY-cut, Skew scores 77.18 [Cui 2026, Table 3].

## References

- [Chen 2024] Yufan Chen, Jiaming Zhang, Kunyu Peng, Junwei Zheng, Ruiping Liu, Philip Torr, Rainer Stiefelhagen. "RoDLA: Benchmarking the Robustness of Document Layout Analysis Models." CVPR 2024. https://arxiv.org/abs/2403.14442 (read: arXiv HTML v1, tables 1–21).
- [Li 2026] Zhiheng Li, Zongyang Ma, Jiaxian Chen, Jianing Zhang, Zhaolong Su, Yutong Zhang, et al. "How Far Is Document Parsing from Solved? PureDocBench: A Source-Traceable Benchmark across Clean, Degraded, and Real-World Settings." arXiv preprint, 2026. https://arxiv.org/abs/2605.07492 (read: HTML v2, 27 Sep 2026, 58 models).
- [Ouyang 2025] Linke Ouyang, Yuan Qu, Hongbin Zhou, Jiawei Zhu, Rui Zhang, et al., Conghui He. "OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations." CVPR 2025. https://arxiv.org/abs/2412.07626 (read: HTML v2).
- [Zhou 2026] Changda Zhou, Ziyue Gao, Xueqing Wang, Tingquan Gao, Cheng Cui, Jing Tang, et al. "Real5-OmniDocBench: A Full-Scale Physical Reconstruction Benchmark for Robust Document Parsing in the Wild." arXiv preprint, 2026. https://arxiv.org/abs/2603.04205 (read: HTML v2). The author order is from the arXiv metadata; the HTML v2 lists Cheng Cui first.
- [Cui 2026] Cheng Cui, Tingquan Gao, Xueqing Wang, Changda Zhou, Hongen Liu, Ting Sun, et al. "RT-DocLayout: Real-Time End-to-End Document Layout Analysis with Reading Order in the Wild." arXiv preprint, 2026. https://arxiv.org/abs/2606.23344 (read: HTML v1).
- [Du 2025] Yongkun Du, Pinxuan Chen, Xuye Ying, Zhineng Chen. "DocPTBench: Benchmarking End-to-End Photographed Document Parsing and Translation." arXiv preprint, 2025. https://arxiv.org/abs/2511.18434 (read: HTML v1).
- [Ben Messaoud 2012] Ines Ben Messaoud, Hamid Amiri, Haikal El Abed, Volker Märgner. "Binarization effects on results of text-line segmentation methods applied on historical documents." ISSPA 2012. https://doi.org/10.1109/ISSPA.2012.6310453 (full text not open; only the abstract, via OpenAlex, was read).
- [Garz 2012] Angelika Garz, Andreas Fischer, Robert Sablatnig, Horst Bunke. "Binarization-Free Text Line Segmentation for Historical Documents Based on Interest Point Clustering." DAS 2012. https://doi.org/10.1109/DAS.2012.23 (only the abstract was read).
- [Rabaev 2013] Irina Rabaev, Ofer Biller, Jihad El-Sana, Klara Kedem, Itshak Dinstein. "Text Line Detection in Corrupted and Damaged Historical Manuscripts." ICDAR 2013. https://doi.org/10.1109/ICDAR.2013.166 (only the abstract was read).
- [Ma 2018] Ke Ma, Zhixin Shu, Xue Bai, Jue Wang, Dimitris Samaras. "DocUNet: Document Image Unwarping via a Stacked U-Net." CVPR 2018. https://doi.org/10.1109/CVPR.2018.00494 (only the abstract was read).
- [Das 2019] Sagnik Das, Ke Ma, Zhixin Shu, Dimitris Samaras, Roy Shilkrot. "DewarpNet: Single-Image Document Unwarping With Stacked 3D and 2D Regression Networks." ICCV 2019. https://doi.org/10.1109/ICCV.2019.00022 (only the abstract was read).
- [Feng 2021] Hao Feng, Yuechen Wang, Wengang Zhou, Jiajun Deng, Houqiang Li. "DocTr: Document Image Transformer for Geometric Unwarping and Illumination Correction." ACM Multimedia 2021. https://arxiv.org/abs/2110.12942 (only the abstract was read).
- [Feng 2023] Hao Feng, Shaokai Liu, Jiajun Deng, Wengang Zhou, Houqiang Li. "Deep Unrestricted Document Image Rectification" (DocTr++). IEEE TMM 2023. https://arxiv.org/abs/2304.08796 (only the abstract was read).
- [Souibgui 2020] Mohamed Ali Souibgui, Yousri Kessentini. "DE-GAN: A Conditional Generative Adversarial Network for Document Enhancement." IEEE TPAMI 2020. https://arxiv.org/abs/2010.08764 (only the abstract was read).
- [Souibgui 2022] Mohamed Ali Souibgui, Sanket Biswas, Sana Khamekhem Jemni, Yousri Kessentini, Alicia Fornés, Josep Lladós, Umapada Pal. "DocEnTr: An End-to-End Document Image Enhancement Transformer." ICPR 2022. https://arxiv.org/abs/2201.10252 (only the abstract was read).
- [Groleau 2022] Alexander Groleau, Kok Wei Chee, Stefan Larson, Samay Maini, Jonathan Boarman. "Augraphy: A Data Augmentation Library for Document Images." arXiv preprint, 2022 (v2). https://arxiv.org/abs/2208.14558 (read: HTML v2, Tables 1–4).
- [Journet 2017] Nicholas Journet, Muriel Visani, Boris Mansencal, Van Cuong Kieu, Antoine Billy. "DocCreator: A New Software for Creating Synthetic Ground-Truthed Document Images." Journal of Imaging 3(4):62, 2017. https://doi.org/10.3390/jimaging3040062 (open access; only the abstract was read).
- [Biswas 2021] Sanket Biswas, Pau Riba, Josep Lladós, Umapada Pal. "DocSynth: A Layout Guided Approach for Controllable Document Image Synthesis." ICDAR 2021. https://arxiv.org/abs/2107.02638 (only the abstract was read).
- [Kefali 2025] Abderrahmane Kefali, Ismail Bouacha, Chokri Ferkous, Toufik Sari. "SDADDS-Guelma: A large-scale, multi-purpose dataset for degraded Arabic document analysis and recognition." Expert Systems with Applications 269:126453, 2025. https://doi.org/10.1016/j.eswa.2025.126453. The article was not read; it is paywalled, and its metadata comes from Crossref. Dataset facts come from the Zenodo record https://zenodo.org/records/10896123 ("SDADDS-Guelma: A Multi-purpose Dataset for Synthetic Degraded Arabic Documents", v1.0, 2024-04-02, CC BY 4.0).
- [ScanTailor] ScanTailor and ScanTailor Advanced, open-source software, no paper. https://github.com/scantailor/scantailor (archived) and https://github.com/4lex4/scantailor-advanced. The licence is from the COPYING file and the GitHub API, and the features from the two README files (the original README states the project is no longer maintained). No accuracy claims are made for it here.
