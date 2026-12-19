---
id: method/kraken-blla
type: method
title: "kraken BLLA baseline and region segmenter (R-BLLA)"
aliases: ["blla", "BLLA", "R-BLLA", "kraken segment -bl", "kraken baseline segmenter", "kraken default segmentation model", "blla.mlmodel"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s1
    where: "paper/doi-10-1109-icfhr2020-2020-00064 (Kiessling, ICFHR 2020, pp. 313-318; HAL copy, CC BY 4.0): HAL cover PDF p. 1; Abstract and Sec. I 'Introduction' incl. footnote 2 'http://kraken.re', PDF p. 2. Read in full 2026-12-19"
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s2
    where: "Sec. II 'Method' (intro) and II.A 'R-BLLA - Architecture', PDF pp. 3-4; Fig. 1 and caption, PDF p. 4"
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s3
    where: "Sec. II.B 'Training', PDF p. 4"
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s4
    where: "Sec. II.C 'Baseline vectorization', PDF pp. 4-5; Algorithm 1 'Triangulation filter', PDF p. 4"
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s5
    where: "Sec. II.D 'Polygonization', PDF pp. 5-6; Fig. 2, PDF p. 5"
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s6
    where: "Sec. II.E 'Region extraction', PDF p. 6"
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s7
    where: "Sec. III 'Evaluation' (intro) and III.A 'Metrics', PDF p. 6"
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s8
    where: "Table I with footnotes 3 and 4, PDF p. 6"
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s9
    where: "Table II, PDF p. 6"
  - url: https://github.com/mittagessen/kraken/blob/fafc2c5a9af7dc5b3911fc2af62df475cc29969a/docs/user_guide/training_segmentation.rst   # s10
    where: "Kraken repository at commit fafc2c5 (2026-12-04, tag 7.3), docs/user_guide/training_segmentation.rst lines 171-181: 'kraken ships one segmentation training architecture. - blla (default) uses a VGSL network to detect text baselines and regions.'; example 'ketos segtrain --arch blla -t train.lst -e val.lst'"
  - url: https://github.com/mittagessen/kraken/blob/fafc2c5a9af7dc5b3911fc2af62df475cc29969a/kraken/configs/vgsl.py   # s11
    where: "Commit fafc2c5, kraken/configs/vgsl.py lines 115-138, class BLLASegmentationTrainingConfig: default spec '[1,1800,0,3 Cr7,7,64,2,2 Gn32 Cr3,3,128,2,2 Gn32 Cr3,3,128 Gn32 Cr3,3,256 Gn32 Cr3,3,256 Gn32 Lbx32 Lby32 Cr1,1,32 Gn32 Lby32 Lbx32]' (line 127); bl_tol 10.0 'Tolerance in pixels for baseline detection metrics'; dice_weight 0.5; epochs 50; lrate 2e-4; weight_decay 1e-5; cos_t_max 50; cos_min_lr 2e-5"
  - url: https://github.com/mittagessen/kraken/blob/fafc2c5a9af7dc5b3911fc2af62df475cc29969a/pyproject.toml   # s12
    where: "Commit fafc2c5, pyproject.toml line 106 and line 117: entry point 'blla = \"kraken.train:BLLASegmentationModel\"'; LICENSE file at the same commit: Apache License 2.0; kraken/blla.mlmodel at the same commit: 5,047,641 bytes, md5 f3d933d00dba8b47bbc2f11804cd32f0 (computed 2026-12-19, equal to the Zenodo md5 of s13)"
  - url: https://zenodo.org/records/22879549   # s13
    where: "Zenodo record 22879549 'General segmentation model for print and handwriting' (B. Kiessling, published 2026-09-21, licence apache2.0), read through the Zenodo API 2026-12-19: description sections 'BLLA base model', 'Training Data' (table of six datasets), 'Biases and Limitations', 'Training', 'Evaluation'; file blla.mlmodel 5,047,641 bytes, md5 f3d933d00dba8b47bbc2f11804cd32f0; train.lst, val.lst, test.lst"
  - url: https://kraken.re/6.0.0/advanced/segmentation.html   # s14
    where: "kraken 6.0.0 docs, 'Page Segmentation', section 'Baseline Segmentation' (pixel labelling with line and region classes plus two auxiliary orientation classes; vectorization; default model gives 'a single line type and a generic text region class'; 'kraken -i input.jpg segmentation.json segment -bl'), and section 'Legacy Box Segmentation'. Fetched 2026-12-19"
  - url: results/results.csv   # s15
    where: "This repository, results/results.csv as of 2026-12-19: the 94 rows whose method column is method/kraken-blla (all kind 'reproduced', all kraken 7.2 per their conditions column), listed below by dataset"
  - url: runs/20261128-experimenter-kraken-cbad2017/notes.md   # s16
    where: "This repository, run notes of E-B3-02: line 4 (kraken 7.2, segment -bl, stock model, model card Zenodo 22879549); line 16 (stock model trained on cBAD 2019 among others); line 43 (1.69 GPU-hours, 3.3 s/page simple, 4.3 s/page complex); line 46 (683 'Polygonizer failed' warnings, about 0.9% of 79,764 lines); metrics.json line 70 (peak_gpu_memory_used_mib_all_processes 2785)"
  - url: https://inria.hal.science/hal-05144723v1/file/021.pdf   # s17
    where: "Kiessling, 'Version 5 of the Kraken ATR Engine for the Humanities' (ICDAR 2025), HAL copy: Sec. 3.2, paragraph 'Layout Analysis', PDF p. 9; reference list entry 16 = DOI 10.1109/ICFHR2020.2020.00064"
links: [paper/doi-10-1109-icfhr2020-2020-00064, code/mittagessen-kraken, dataset/cbad-2019, dataset/badam, dataset/ohg, dataset/bozen, dataset/read-bad, dataset/diva-hisdb, dataset/muharaf, dataset/arams-28k, dataset/rasm-2018, dataset/vml-ahte, dataset/vml-moc, dataset/agapet, dataset/transcriboquest-2025, dataset/openiti-makhzan, metric/cbad-f-value, metric/cbad-precision, metric/cbad-recall, metric/frequency-weighted-iou, metric/line-iou, metric/line-f-measure, metric/diva-layout-mean-iu, method/orli]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- The trainable baseline-and-region segmenter of the kraken OCR/ATR engine, introduced in `paper/doi-10-1109-icfhr2020-2020-00064` (Kiessling, ICFHR 2020), where its architecture section is titled "R-BLLA". [s1] [s2]
- It labels every pixel with one or more line, region and auxiliary classes, then turns the maps into directed baselines with bounding polygons, and into region polygons. [s2] [s14]
- In kraken it is the `blla` architecture: "kraken ships one segmentation training architecture", `blla` (default); `kraken ... segment -bl` runs it with the default model. [s10] [s14]
- The Kraken v5 paper describes the same design for kraken's layout module and lists the ICFHR 2020 paper as reference 16. [s17]
- Distinct from kraken's "legacy" box segmenter (`segment -x`), which outputs rectangular boxes and needs binarized input. [s14]

## Paradigm
- other: semantic segmentation (multi-label pixel classification) followed by geometric post-processing; no object detector, no sequence model over lines. [s2] [s4]
- Rule-based steps (superpixels, triangulation filter, seam carving, marching squares) turn heatmaps into vectors. [s4] [s5] [s6]

## Inputs / outputs
- Input in the paper: whole RGB page images scaled to a height of 1200 pixels. [s3]
- Output in the paper: per class, directed baselines (polylines) with bounding polygons, and region polygons; k baseline types and l region types, set by the training data. [s2] [s5] [s6]
- Baselines are not restricted to regions; they may lie outside regions or cross region borders. [s2]
- Line direction: all scripts are treated as "canonically left-to-right"; the start marker fixes the line's start, so rotated lines and mixed reading directions need no extra knowledge. [s2]
- The default kraken model outputs "a single line type and a generic text region class". [s14]

## Key idea (≤5 lines)
- One multi-label network predicts baselines and regions together; overlapping classes are possible because each pixel may carry several labels. [s2] [s17]
- Two auxiliary classes, start_sep and end_sep, sit at the ends of each baseline: they separate lines that nearly touch (e.g. across columns) and give the line orientation. [s2]
- Decoding happens at the downsampled resolution of the last layer, which the author says "roughly halves the memory requirements" against "an equivalent U-Net with a Resnet-50 backbone". [s2]
- Bounding polygons come from line-wise seam carving on a smoothed gradient map, biased by distance from the baseline. [s5]

## Architecture and post-processing (paper)
- Feature extractor: 3×3 convolutions with 2×2 dilation and ReLU; then a bidirectional 1D LSTM sweep in one direction followed by one in the other (ReNet style); final 1×1 convolution with |τ| filters and sigmoid. [s2]
- Group normalization (G = 32) after each convolutional layer. [s2]
- Fig. 1 labels the layers with widths 64, 128, 64, 32, 32, 32, 32, 32 before the output layer (salmon 3×3 convolutions, purple 1×1 convolution, blue bidirectional LSTM blocks). [s2]
- Ground truth: baselines drawn as polylines with a width; regions as filled polygons; a multi-hot target tensor. [s2]
- Loss: binary cross-entropy; optimizer Adam (printed "α = 20^-5", β1 = 0.9, β2 = 0.999, weight decay 10^-6); default 50 epochs. [s3]
- Augmentation with probability 0.5: rotation, flipping, blurring, shifting, elastic transformations, hue changes (Albumentations). [s3]
- Superpixels: baseline map binarized at 0.2, skeletonized by medial axis; skeleton pixels sorted by probability and thinned to a minimum distance d_min = 10. [s4]
- Triangulation filter on the Delaunay graph of the superpixels: keep an edge if mean baseline probability ≥ 0.4 and variance ≤ 0.05 along it, and mean separator probability ≤ 0.125 and max ≤ 0.25 (Algorithm 1). [s4]
- Each connected component is one baseline; the polyline is the shortest path between its two most distant vertices, lengthened at both ends by the average stroke diameter. [s4]
- Orientation: compare max-filtered (size 2·d_min) start and end separator maps at the two ends with threshold 0.2; else fall back to left-to-right by x coordinate. [s4]
- Polygonization: Gaussian smoothing σ = 2.5, Sobel gradient energy, distance bias E + D·E·0.01, RoIs rotated to the line direction, dynamic-programming seam on each side. [s5]
- Regions: each region map thresholded at 0.5, contours by marching squares. [s6]

## What differs in today's kraken code and default model
- The default `blla` network spec at commit fafc2c5 is `[1,1800,0,3 Cr7,7,64,2,2 Gn32 Cr3,3,128,2,2 Gn32 Cr3,3,128 Gn32 Cr3,3,256 Gn32 Cr3,3,256 Gn32 Lbx32 Lby32 Cr1,1,32 Gn32 Lby32 Lbx32]`: six `Cr` convolution blocks and four `Lbx`/`Lby` LSTM blocks, against three 3×3 convolutions and widths up to 128 in Fig. 1, so it is not the paper's network. [s11] [s2]
- Default training settings at that commit: 50 epochs, learning rate 2e-4, weight decay 1e-5, cosine schedule to 2e-5, `dice_weight` 0.5; the paper used binary cross-entropy and Adam. [s11] [s3]
- The stock model `blla.mlmodel` (Zenodo 22879549, 2026-09-21, Apache-2.0) "replaces the previous base model trained on cBAD 2019 alone"; it was trained "with the recently implemented hybrid CE+Dice loss". [s13]
- Its training data: 11,271 training pages from six datasets (OCR-D-LAYOUT-GT-DTA, Burchards Dekret Digital, cBAD 2019, Muharaf, CLLG, Baybars), split at random 11,271 / 1,000 / 1,000; line and region types merged into single classes. [s13]
- Its training recipe: from scratch, "kraken's default BLLA architecture", 20 epochs, AdamW, learning rate 2e-4, weight decay 1e-5, gradient clipping 1.0, cosine schedule with 2,000 warm-up steps to 2e-5. [s13]
- The model card's stated weak spots: "Tilted and vertical writing" and writing embedded in decoration; the corpus is Latin, Arabic and Greek script with "relatively simple layouts". [s13]
- The kraken repository at fafc2c5 ships a `blla.mlmodel` with the same md5 as the Zenodo file. [s12] [s13]
- kraken's own test metric (`ketos segtest`) uses a fixed baseline tolerance `bl_tol` of 10.0 pixels by default; our runs scored with the Transkribus jar and dynamic tolerance instead. [s11] [s16]

## Reported results
- Reported by the paper, Table I (P / R / F, baseline metric of READ-BAD with default tolerances): cBAD 2019 (random 200 test pages) 0.867 / 0.945 / 0.904; BADAM 0.932 / 0.957 / 0.944. [s8] [s7]
- Table I, OHG: baseline-only model 0.978 / 0.973 / 0.975; combined region-and-baseline model 0.909 / 0.919 / 0.914. [s8]
- Table I, Bozen: baseline-only model 0.972 / 0.982 / 0.977; combined model 0.936 / 0.949 / 0.942. [s8]
- Table II (regions; mean accuracy / mean IU / fw IU): OHG 0.988 / 0.486 / 0.912; Bozen 0.988 / 0.81 / 0.915. [s9]
- These 24 reported rows are in `results/inbox/L-000149.csv` (no result_id yet). [s8] [s9]
- Reported by the model card of the current stock model, on its own random 1,000-page test split with "kraken's adaptation of the cBAD baseline evaluation metric": P 0.964, R 0.947, F1 0.950; text region pixel accuracy 0.965, IoU 0.929. Not put into results (composite test split with no dataset card). [s13]
- Reproduced (our runs; 94 rows, kraken 7.2, both the stock model and models fine-tuned from it; conditions column says which): [s15]
- READ-BAD (cBAD 2017): r-0197, r-0198 (stock model). [s15]
- cBAD 2019: r-0203 to r-0206. [s15]
- BADAM: r-0201, r-0202, r-0412, r-0460, r-0461, r-0462. [s15]
- DIVA-HisDB, cbad-f-value: r-0207 to r-0210, r-0328, r-0329, r-0331, r-0332, r-0334, r-0335, r-0337, r-0338, r-0340, r-0341, r-0343, r-0344, r-0346, r-0347, r-0349, r-0350, r-0352, r-0353, r-0355, r-0356, r-0358, r-0359, r-0361, r-0362, r-0364, r-0365, r-0367, r-0368, r-0370 to r-0377. [s15]
- DIVA-HisDB, diva-layout-mean-iu: r-0327, r-0330, r-0333, r-0336, r-0339, r-0342, r-0345, r-0348, r-0351, r-0354, r-0357, r-0360, r-0363, r-0366, r-0369. [s15]
- Muharaf: r-0211 to r-0214, r-0413, r-0414, r-0469, r-0470, r-0471. [s15]
- ARAMS-28K: r-0409, r-0442, r-0444, r-0446 (cbad-f-value); r-0410, r-0443, r-0445, r-0447 (line-iou); r-0411 (line-f-measure). [s15]
- RASM 2018: r-0415; VML-AHTE: r-0416, r-0478, r-0479, r-0480; VML-MOC: r-0417. [s15]
- AGAPET: r-0543; TranscriboQuest 2025: r-0548; OpenITI Makhzan: r-0575. [s15]
- Stock-model (no fine-tuning) rows among these: r-0197, r-0198, r-0202, r-0205, r-0206, r-0209, r-0210, r-0213, r-0214, r-0372 to r-0377, r-0409 to r-0417, r-0543, r-0548, r-0575; the other rows are fine-tuned from the stock model. [s15]
- No row reproduces a number of the 2020 paper: the paper's models were never released, and our runs use the 2026 stock model, which differs in architecture, loss and training data. [s1] [s13] [s15]
- Caution for zero-shot rows: the stock model's training data include cBAD 2019 and Muharaf, drawn from a random split of the pooled corpus. [s13] [s16]
- Rows r-0204, r-0206, r-0212, r-0214 and r-0414 are scored only on test pages absent from the blla training list (split column); the other cBAD 2019 and Muharaf rows use the full test split. [s15]

## Code / weights
- Code: https://github.com/mittagessen/kraken, Apache-2.0; entry point `blla = kraken.train:BLLASegmentationModel`; code card `code/mittagessen-kraken` not yet written (lead `leads/inbox/L-000149-1.json`). [s12]
- Training: `ketos segtrain --arch blla`; testing: `ketos segtest`. [s10]
- Weights: stock `blla.mlmodel`, Zenodo 22879549, 5,047,641 bytes, Apache-2.0, with its train/val/test lists. [s13]
- The 2020 paper gives no repository URL, commit, model file or training lists. [s1]

## Compute
- Paper: no parameter count, GPU, training time or speed stated; only the claim of about half the memory of an equivalent ResNet-50 U-Net. [s2] [s3]
- Our E-B3-02 run (stock model, kraken 7.2, cBAD 2017 test): 3.3 s/page (simple track) and 4.3 s/page (complex track), 1.69 GPU-hours in total, peak GPU memory 2,785 MiB summed over all processes on the visible GPUs. [s16]
- Same run: kraken logged "Polygonizer failed" for 683 lines, about 0.9% of 79,764 predicted lines. [s16]

## Open questions
- Which model (baseline-only or combined) produced Table II, and on which pages each model was trained and tested for BADAM, OHG and Bozen. [s9] [s7]
- Whether the comparator "[24]" in Tables I and II is Quirós 2018 or dhSegment (reference numbering in the HAL copy is shifted; see the paper card). [s8]
- Exact kraken version in which the network spec and the CE+Dice loss changed from the 2020 design (not traced through the commit history). [s11] [s13]
