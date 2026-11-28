---
id: paper/arxiv-2509.12965
type: paper
title: "ICDAR 2025 Competition on FEw-Shot Text line segmentation of ancient handwritten documents (FEST)"
aliases: ["FEST", "ICDAR 2025 FEST", "FEST competition report"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2509.12965v1            # s1
    where: "arXiv abstract page and arXiv API record (https://export.arxiv.org/api/query?id_list=2509.12965), read 2026-11-28: title, 5 authors, v1 submitted 16 Sep 2025 (only version), comment 'Accepted to ICDAR 2025', journal reference, related DOI, primary category cs.CV, licence link 'http://creativecommons.org/licenses/by/4.0/'; PDF title page p. 1 (affiliation, equal-contribution footnote); PDF has 17 pages"
  - url: https://arxiv.org/abs/2509.12965v1            # s2
    where: "Abstract, p. 1"
  - url: https://arxiv.org/abs/2509.12965v1            # s3
    where: "Sec. 1 Introduction, pp. 1-2, incl. footnote 1"
  - url: https://arxiv.org/abs/2509.12965v1            # s4
    where: "Sec. 2 Dataset, pp. 2-3; Fig. 1 and caption, p. 3"
  - url: https://arxiv.org/abs/2509.12965v1            # s5
    where: "Sec. 3 Systems Description, pp. 4-12 (one paragraph block per team, in the order CV-Group, Codecrackers, TAU-CH, SRCB, VAI-OCR, PERO, DIA-Group, CV-Lab, BBA, GPI, LDLD); Fig. 2 p. 4, Fig. 3 p. 5, Fig. 4 p. 7"
  - url: https://arxiv.org/abs/2509.12965v1            # s6
    where: "Table 1 and caption, p. 12"
  - url: https://arxiv.org/abs/2509.12965v1            # s7
    where: "Sec. 4 Evaluation Protocol, pp. 12-13, Eqs. (1)-(3)"
  - url: https://arxiv.org/abs/2509.12965v1            # s8
    where: "Table 2 and caption, p. 14"
  - url: https://arxiv.org/abs/2509.12965v1            # s9
    where: "Sec. 5 Experimental Results, pp. 13-14; Fig. 5 and caption, p. 15"
  - url: https://arxiv.org/abs/2509.12965v1            # s10
    where: "Sec. 6 Conclusion and 'Declarations', p. 15"
  - url: https://arxiv.org/abs/2509.12965v1            # s11
    where: "References, pp. 16-17 (entries [1], [4], [7], [10], [18], [19], [23], [24], [25])"
  - url: https://arxiv.org/html/2509.12965v1           # s12
    where: "whole text (HTML, and pdftotext of the PDF), searched 2026-11-28: 'gitlab', 'source code', 'publicly available', 'zenodo', 'future work', 'seed', 'per page', 'per image', 'dpi', 'JPEG', 'COCO', 'inference time', 'runtime', 'evaluation tool', 'Colab', 'Gallica', 'century' - 0 occurrences each; 'github' occurs only in reference [9] (Ultralytics); 'licen' occurs only in the HTML page header ('License: CC BY 4.0'); 'limitation' occurs once (DIA-Group system description); 'GPU' occurs once (DIA-Group)"
  - url: https://sites.google.com/view/avml-lab-fest-icdar2025/rules   # s13
    where: "Competition website, page 'Rules' (sections 'Evalutation', 'Data argumentation and additional datasets', 'Submission'), read 2026-11-28. Reached from the URL in footnote 1 of the paper, https://ai4ch.uniud.it/FESTcompICDAR25/, which redirects (meta refresh) to this Google Sites site"
  - url: https://sites.google.com/view/avml-lab-fest-icdar2025/home    # s14
    where: "Competition website, page 'Home' (sections 'Important Dates', 'Winners' with embedded ranking table, 'Citation' with embedded BibTeX), read 2026-11-28"
  - url: https://sites.google.com/view/avml-lab-fest-icdar2025/data    # s15
    where: "Competition website, page 'Data' (section 'Dataset' and link 'Download dataset: U-DIADS-TL web site'), read 2026-11-28"
  - url: https://api.crossref.org/works/10.1007/978-3-032-04630-7_34   # s16
    where: "Crossref record read 2026-11-28: title, container-title 'Document Analysis and Recognition - ICDAR 2025' / 'Lecture Notes in Computer Science', page '586-602', published 2025-09-16, 5 authors"
  - url: https://sites.google.com/view/avml-lab-udiadstl/home          # s17
    where: "U-DIADS-TL web site, page 'Home' (menu links 'Download' and 'Paper'; sections 'Description' and 'Citation'), read 2026-11-28"
links: [dataset/u-diads-tl, metric/line-iou, metric/pixel-iou, metric/line-f-measure, dataset/u-diads-bib, dataset/diva-hisdb, dataset/read-bad, dataset/pero-layout, dataset/prima-layout, method/parsenet, method/hookformer, method/segformer, method/dbnet, method/u-net, method/fcn, method/pspnet, method/deeplabv3-plus, paper/arxiv-2102.11838, paper/doi-10-1109-tgrs-2024-3368215, paper/doi-10-1007-s10032-026-00585-7]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)
- Report of the ICDAR 2025 competition FEST, organised by five authors from the University of Udine; arXiv v1 of 16 Sep 2025, 17 pages, paper licence CC BY 4.0, published in the ICDAR 2025 proceedings (LNCS vol. 16027, pp. 586-602, DOI 10.1007/978-3-032-04630-7_34). [s1] [s16]
- Task: pixel-level text line segmentation of ancient manuscript pages, with only three annotated images per manuscript as training set. [s2] [s3]
- Data: U-DIADS-TL, 84 colour pages from three manuscripts (Latin 2, Latin 14396, Syriaque 341), 28 pages each; per manuscript 3 training, 10 validation and 15 private test images. [s4]
- 11 teams submitted results; the ranking is the Line IU averaged over the three manuscripts. [s5] [s7]
- Rank 1 PERO (average Line IU 0.961), rank 2 SRCB (0.924), rank 3 CV-Group (0.897), rank 4 GPI (0.856, a pipeline without any neural component). [s8] [s9]

## Task(s) addressed
- B3 text-line segmentation: "accurately identifying text lines in ancient manuscript pages with pixel-level precision"; the output is a mask in which each text line is a separate instance. [s3] [s4]
- Few-shot setting: "only three images, with their corresponding ground truths, as the training set" for each manuscript. [s3]
- The authors state that FEST is, to their knowledge, the first competition on text line segmentation of handwritten historical documents in a few-shot setting; the earlier ICDAR 2024 SAM competition covered few-shot layout segmentation on U-DIADS-Bib (`dataset/u-diads-bib`). [s3]
- Coupling to recognition: the introduction says line segmentation "directly impacts the quality of subsequent processes, such as optical word or character recognition, layout analysis, and information extraction"; the competition evaluates no recognition step. [s3] [s7]
- Schedule on the competition website: registration opened 10 December 2024, test images released to participants 7 April 2025, deadline 25 April 2025 (moved from 20 April), winner announcement 30 June 2025. [s14]

## Method
- The report introduces no method of its own; it describes the 11 submitted systems "as described by their respective development teams". [s5]
- No method cards were written for the participants (decision of this lead's task text); the table below is the report's description, one line per team, with rank and average Line IU from Table 2. [s5] [s8]

| Rank | Team | Affiliation (as printed) | System as described in the report | Avg Line IU | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | PERO | Brno University of Technology | ParseNet-based layout model (ref. [10]) trained on the PERO layout dataset predicts baselines, distances to the top and bottom of each line polygon and region borders; then adaptive Gaussian thresholding inside each text region, predicted baselines drawn onto the map, dilation, removal of small connected components (OpenCV) | 0.961 | [s5] [s8] |
| 2 | SRCB | Ricoh Software Research Center Beijing Co., Ltd. | SegFormer semantic segmentation (Dice and Lovász-Softmax losses were compared), then a contour-based post-processing, proposed for the merged lines of Lovász-Softmax outputs, that cuts erroneous connections between adjacent lines and removes small components | 0.924 | [s5] [s8] |
| 3 | CV-Group | Pattern Recognition Lab, Friedrich-Alexander-Universität Erlangen-Nürnberg | HookFormer (ref. [19]) two-branch Swin-Unet segmentation on 224x224 patches, one model per manuscript, plus refinement with a Mask R-CNN pretrained on READ-BAD | 0.897 | [s5] [s8] |
| 4 | GPI | Grupo de Procesamiento de Imágenes, Universidad de la República, Uruguay | Non-neural pipeline: Total Variation denoising, Top-Hat contrast enhancement, elongated-kernel blurring, column detection from vertical profiles, Otsu thresholding, second-order polynomial fit per blob, anisotropic dilation, component matching | 0.856 | [s5] [s8] |
| 5 | CV-Lab | Technische Universität Wien | U-Net with ResNet-50 encoder (ImageNet-pretrained) on random 448x448 patches, Dice loss for 100 epochs, then 100 more epochs with Dice plus a topology-aware loss (ref. [6]); overlapping-patch inference with Gaussian weighting | 0.792 | [s5] [s8] |
| 6 | TAU-CH | Tel Aviv University Computational Humanities | Two-stage image-processing pipeline (no trained model is mentioned): Otsu binarisation, dilation, anisotropic Gaussian filtering at character-height scale, vertical separator mask for columns, watershed guided by the detected lines (Fig. 3) | 0.790 | [s5] [s8] |
| 7 | VAI-OCR | Artificial Intelligence department of Viettel AI | Two stages after DBNet (ref. [11]): SegFormer with EfficientNet-B7 backbone predicts shrunk line masks (shrink ratio 0.4) on 224x224 patches, then a U-Net + SegFormer ensemble (ResNeXt-50) segments each cropped line; both stages pretrained on DIVA-HisDB | 0.747 | [s5] [s8] |
| 8 | DIA-Group | State University of New York at Buffalo, Indian Institute of Technology Ropar, Amrita Vishwa Vidyapeetham | U-Net++ with EfficientNet-B4 encoder, Jaccard loss, patch-based augmentation (patches centred on a black canvas at 1344x2016), morphological closing with a 7x7 element | 0.572 | [s5] [s8] |
| 9 | BBA | University of Bordj Bou Arreridj, Algeria | Two U-Nets: the first finds paragraph regions (labels synthesised by dilating and eroding the line masks, Sauvola-binarised input), the second segments lines with the paragraph mask as attention gate | 0.219 | [s5] [s8] |
| 10 | Codecrackers | Indian Institute of Information Technology Sri City | U-Net on images resized to 512x512, Adam (learning rate 0.001), binary cross-entropy, 47 epochs | 0.203 | [s5] [s8] |
| 11 | LDLD | "BSadjad University of Technology and ENS Paris-Saclay" | RTMDet layout detection fine-tuned on PrimaLayout and the FEST training and validation sets, YOLOv11 line segmentation trained on 142 + 35 images sampled from "multiple public datasets", post-processing and regression of line positions | 0.000 | [s5] [s8] |

- Training data used by the top systems, as the report states it: PERO, "The provided development data was not used for training; however, it was employed to fine-tune the parameters of the processing pipeline". [s5]
- CV-Group trained "a dedicated model" per manuscript "from only three training samples with strong data augmentations (random rotations, flips)", with ImageNet-pretrained Swin-Unet backbones. [s5]
- SRCB: the report gives no training data, pre-training or input size for the SegFormer model. [s5]
- GPI: "the sole learned parameter" is the maximum area of a connected component, set to 120% of the 95th percentile of training-set component areas. [s5]
- LDLD did not use the FEST training and validation sets in its line segmentation stage, "due to the lack of appropriate ground truth". [s5]
- Competition rule on external data (website): data augmentation and "external, public data for pre-training purposes" are allowed if declared; changing the train/validation/test split or training on the validation images is forbidden. [s13]
- Baselines added by the organisers: FCN, PSPNet and DeepLabV3+ semantic segmentation models, "following the benchmarks proposed in [23]" (Zottin et al., CEUR Workshop Proceedings vol. 3937, 2025). [s9] [s11]

## Datasets used
- `dataset/u-diads-tl` (card written by this lead): 84 colour page images, 28 from each of Latin 2, Latin 14396 and Syriaque 341; the report calls it "a proprietary collection" of the University of Udine. [s4]
- Ground truth: one pixel-accurate PNG mask per image at the image resolution, with "two mutually exclusive classes: background and text lines"; in the samples "each color denotes a distinct text line segmentation instance". [s4]
- Split per manuscript: 13 annotated images given to participants, "three of which constituted the training set", the remaining ten usable for validation; "An additional 15 test images per manuscript were kept private and used for the final evaluation". [s4]
- The competition website's Data page gives the same description and adds that the page images are JPEG at a resolution of 1344x2016 pixels. [s15]
- Evaluation split: the 15 private test images per manuscript; participants received the test images without ground truth. [s7]
- External datasets named in system descriptions, not described further in the report: READ-BAD (`dataset/read-bad`, CV-Group), DIVA-HisDB (`dataset/diva-hisdb`, VAI-OCR), PERO layout dataset (`dataset/pero-layout`, PERO), PrimaLayout (`dataset/prima-layout`, LDLD), ImageNet (CV-Group, VAI-OCR, CV-Lab). [s5]

## Reported results
### Metrics and protocol
- Five metrics, taken from "the two most prominent evaluation benchmarks available in the literature [18,4]" (DIVA-HisDB and the ICFHR 2010 handwriting segmentation contest): Pixel IU (PIU), Line IU (LIU), Detection Rate (DR), Recognition Accuracy (RA), F-measure (FM). [s7] [s11]
- IU = TP / (TP + FP + FN); for PIU the counts are text-line pixels, for LIU they are lines, a predicted and a ground-truth line matching "if both pixel-level precision and recall exceed a threshold of 75%" (`metric/pixel-iou`, `metric/line-iou`). [s7]
- DR = M / N1, RA = M / N2, FM = 2 DR RA / (DR + RA), with M the number of one-to-one matches at MatchScore >= 75%, N1 ground-truth lines and N2 detected lines (`metric/line-f-measure`). [s7]
- "All metrics are computed individually for each manuscript. The final ranking on the leaderboard is based on the average Line IU score across the three manuscripts". [s7]
- All values are printed as fractions (0-1): two decimals per manuscript in Table 1, three decimals for the averages in Table 2. [s6] [s8]

### Final ranking (Table 2, average over the three manuscripts, private test set)
| Rank | Team | PIU | LIU | DR | RA | FM | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | PERO | 0.803 | 0.961 | 0.815 | 0.849 | 0.830 | [s8] |
| 2 | SRCB | 0.782 | 0.924 | 0.839 | 0.797 | 0.817 | [s8] |
| 3 | CV-Group | 0.784 | 0.897 | 0.818 | 0.167 | 0.277 | [s8] |
| 4 | GPI | 0.743 | 0.856 | 0.561 | 0.575 | 0.566 | [s8] |
| 5 | CV-Lab | 0.682 | 0.792 | 0.720 | 0.470 | 0.601 | [s8] |
| 6 | TAU-CH | 0.691 | 0.790 | 0.501 | 0.533 | 0.514 | [s8] |
| 7 | VAI-OCR | 0.649 | 0.747 | 0.709 | 0.795 | 0.748 | [s8] |
| 8 | DIA-Group | 0.541 | 0.572 | 0.488 | 0.392 | 0.430 | [s8] |
| 9 | BBA | 0.516 | 0.219 | 0.195 | 0.098 | 0.130 | [s8] |
| 10 | Codecrackers | 0.434 | 0.203 | 0.087 | 0.064 | 0.072 | [s8] |
| 11 | LDLD | 0.384 | 0.000 | 0.000 | 0.000 | 0.000 | [s8] |

- The same table is embedded in the "Winners" section of the competition website, with identical values. [s14]
- Rows written to `results/inbox/L-000027.csv` (12 rows): LIU, PIU and FM of ranks 1 to 4 (PERO, SRCB, CV-Group, GPI). [s8]
- Method ids in those rows name the submitted system, not its base model: `method/fest2025-pero`, `method/fest2025-srcb`, `method/fest2025-cv-group`, `method/fest2025-gpi`; the team and the system description are in `conditions`; no method cards exist for them. [s5] [s8]
- Not written as rows (cap of 12): DR and RA of ranks 1 to 4, all values of ranks 5 to 11, the per-manuscript values of Table 1 and the three baselines. [s6] [s8]

### Per-manuscript Line IU of the top four and the baselines (Table 1)
| System | Latin 2 | Latin 14396 | Syriaque 341 | Source |
| --- | --- | --- | --- | --- |
| PERO | 0.97 | 0.94 | 0.97 | [s6] |
| SRCB | 0.94 | 0.90 | 0.94 | [s6] |
| CV-Group | 0.96 | 0.77 | 0.97 | [s6] |
| GPI | 0.93 | 0.76 | 0.88 | [s6] |
| DeepLabV3+ (baseline) | 0.53 | 0.58 | 0.22 | [s6] |
| FCN (baseline) | 0.45 | 0.49 | 0.08 | [s6] |
| PSPNet (baseline) | 0.40 | 0.52 | 0.02 | [s6] |

- Authors' reading: "most of the competition entries outperform the baseline models". [s9]
- PERO "achieved the top scores across all evaluation metrics, except for the Detection Rate metric"; it leads CV-Group "by 6.4%" and SRCB "by 3.7%", which are the absolute Line IU differences 0.961 - 0.897 and 0.961 - 0.924. [s9] [s8]
- CV-Group's RA is 0.18, 0.14 and 0.19 on the three manuscripts while its DR is 0.87, 0.63 and 0.96; the report notes that many systems, "including the one proposed by the third placed CV-Group, achieved lower performance on the RA and FM metrics" and gives no cause. [s6] [s9]
- GPI is singled out for reaching rank 4 "by relying exclusively on traditional computer vision techniques, without the use of any neural-based component". [s9]

### Inconsistencies in the source (scout notes, not statements of the authors)
- Table 2 prints FM 0.601 for CV-Lab; the mean of its three per-manuscript FM values in Table 1 (0.56, 0.49, 0.64) is 0.563. All other Table 2 cells are within 0.004 of the mean of the two-decimal Table 1 values. [s6] [s8]
- Table 2 sets two DR values in bold, 0.839 (SRCB) and 0.818 (CV-Group), although the caption says the best method per metric is in bold. [s8]
- The first column of Table 1 is headed "Backbone" but lists baseline models and team names. [s6]
- The website BibTeX gives year "2026" for the proceedings chapter; Crossref gives the publication date 2025-09-16. [s14] [s16]

## Code and weights
- None linked in the report: no repository, code or weight URL for the competition, the evaluation tool or any submitted system. [s12]
- The competition rules say "We provide the Python script with the evaluation code, which we will use for our final test"; no link to the script is present in the HTML of the Rules page. [s13]
- Participants had to send a Google Colab notebook with training and evaluation code, the predicted test maps, the final checkpoint and a report of at most 3 pages to the organisers by e-mail; these submissions are not published on the website. [s13] [s14]
- Dataset download and the dataset paper (IJDAR 2026, DOI 10.1007/s10032-026-00585-7) are linked from the U-DIADS-TL web site; see `dataset/u-diads-tl`. [s17]

## Limitations stated by authors
- The report has no limitations section; the points below are statements made in the text. [s12]
- The Conclusion names no limitation and no future work; it says the competition frames text line segmentation as a few-shot problem to encourage work on "domain adaptation and low-resource document analysis". [s10]
- Lower RA and FM for many systems suggest "that there is still space to explore more advanced approaches in this field". [s9]
- The matching threshold T = 75% is justified only as "in our experience ... a value that allows to achieve good quality segmentations, without being too strict". [s7]
- Not stated in the report: image resolution, the number of text lines per split, how the pages and the split were selected, how per-page scores are aggregated into a per-manuscript score, how ties or one-to-many overlaps are resolved in the Line IU matching, inference time or hardware of the systems (hardware is given for Codecrackers and DIA-Group only). [s12] [s5]
- The winning system was not trained on the competition's three training images per manuscript (see Method), so the first rank is not a result of few-shot training on U-DIADS-TL; the report does not comment on this. [s5] [s9]

## Leads raised
- `leads/inbox/L-000027-1.json`: `download_dataset` `dataset/u-diads-tl`. [s17]
- `leads/inbox/L-000027-2.json`: `read_paper` `paper/arxiv-2102.11838` (Kodym and Hradiš, "Page Layout Analysis System for Unconstrained Historic Documents", ref. [10], basis of the rank-1 system). [s11]
- `leads/inbox/L-000027-3.json`: `read_paper` "Contextual HookFormer for Glacier Calving Front Segmentation" (ref. [19], DOI 10.1109/TGRS.2024.3368215, basis of the rank-3 system; scope unsure). [s11]
- `leads/inbox/L-000027-4.json`: `read_paper` "ICDAR 2024 Competition on Few-Shot and Many-Shot Layout Segmentation of Ancient Manuscripts (SAM)" (ref. [25], the organisers' earlier few-shot competition on U-DIADS-Bib). [s11]
- `leads/inbox/L-000027-5.json`: `chase_refs` `paper/arxiv-2509.12965`. [s11]
- Not proposed because a lead or proposal already exists: the U-DIADS-TL dataset paper (`leads/inbox/find-hist-7.json`). [s17]
