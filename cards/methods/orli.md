---
id: method/orli
type: method
title: "Orli (Ordered Regression of Lines)"
aliases: ["Orli", "Ordered Regression of Lines", "orli_base"]
blocks: [B3, B4]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2606.04166v1            # s1
    where: "Abstract, p. 1; Sec. 1 'Introduction', pp. 1-2"
  - url: https://arxiv.org/abs/2606.04166v1            # s2
    where: "Sec. 2.2 'Text Line Segmentation', pp. 3-4; Sec. 2.3 'Reading Order Determination', pp. 4-5"
  - url: https://arxiv.org/abs/2606.04166v1            # s3
    where: "Sec. 3.1 'Task Formulation', p. 5"
  - url: https://arxiv.org/abs/2606.04166v1            # s4
    where: "Sec. 3.2 'Architecture Overview' (paragraphs Backbone, Hybrid encoder, Decoder), pp. 5-6; Fig. 1, p. 6"
  - url: https://arxiv.org/abs/2606.04166v1            # s5
    where: "Sec. 3.3 'Curve Regression Head' (paragraphs Curve representation, Iterative refinement, Local visual refiner), pp. 6-9; Fig. 2, p. 7; Fig. 3, p. 8"
  - url: https://arxiv.org/abs/2606.04166v1            # s6
    where: "Sec. 3.4 'Training Objective', p. 9; Sec. 3.5 'Training and Inference', p. 9"
  - url: https://arxiv.org/abs/2606.04166v1            # s7
    where: "Sec. 4.1 'Data and Training Protocols', pp. 10-11; Table 1, p. 10"
  - url: https://arxiv.org/abs/2606.04166v1            # s8
    where: "Sec. 4.2 'Evaluation Metrics', p. 11"
  - url: https://arxiv.org/abs/2606.04166v1            # s9
    where: "Table 2 and Sec. 5.1 'Ablation Study', p. 12"
  - url: https://arxiv.org/abs/2606.04166v1            # s10
    where: "Table 3, p. 13; Sec. 5.2, pp. 12-13"
  - url: https://arxiv.org/abs/2606.04166v1            # s11
    where: "Table 4, p. 14; Sec. 5.3, pp. 13-14; Sec. 6 'Discussion', p. 14"
  - url: https://arxiv.org/html/2606.04166v1           # s12
    where: "whole text (HTML, and pdftotext of the PDF), searched 2026-11-28, case-insensitive, for 'kraken', 'FPS', 'seconds', 'speed', 'million', 'params', 'beam', 'Hungarian', 'publicly': 0 occurrences each; 'GPU' occurs once (p. 9, 'three A40 GPUs'); 'parameters' occurs only on p. 7 (curve parameters); 'memory' occurs only on pp. 6 and 8 (encoder memory tokens); 'epoch' occurs only on p. 12"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/README.md   # s13
    where: "README.md at commit f495aee (head of 'main', 2026-08-29): intro, sections 'Installation', 'Model', 'Scores', 'Dataset Preparation', 'Training and Fine-Tuning', 'Evaluation', 'License'"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/pyproject.toml   # s14
    where: "pyproject.toml at commit f495aee: license 'Apache-2.0', dependencies ('kraken~=7.0.2', 'timm', 'python-bidi', 'rich'), entry-point tables 'ketos.cli', 'kraken.models', 'kraken.lightning_modules', 'kraken.configs'"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/orli/configs.py   # s15
    where: "orli/configs.py at commit f495aee: lines 96-109 (image_size default (1280, 960); line 105 line_class_mapping {'DefaultLine': 1}; line 106 region_class_mapping {} with comment 'no support for region detection'); lines 112-120 (max_predicted_lines 768, polygonize False); lines 123-131 (tolerance 10.0, match_threshold 0.5)"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/orli/orli.py   # s16
    where: "orli/orli.py at commit f495aee: lines 335-356 (BaselineLine objects with tag type 'default'; optional calculate_polygonal_environment when 'polygonize' is set; return Segmentation(type='baselines', ...)); lines 399-426 (argmax token selection in a loop bounded by max_predicted_lines)"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/orli/metrics.py   # s17
    where: "orli/metrics.py at commit f495aee: module docstring lines 15-23; match_baselines lines 122-154; compute_detection_metrics lines 157-195; compute_ordering_metrics lines 198-244; aggregate_metrics lines 337-391"
  - url: https://zenodo.org/api/records/20558179       # s18
    where: "Zenodo record 'Orli base model for text-line baseline detection and reading-order generation' (html https://zenodo.org/records/20558179), read 2026-11-28: publication_date 2026-06-05, license.id 'apache2.0', access_right 'open', files (orli_base.safetensors 594,442,756 bytes, md5 a9a6b0caf497203e758dbd4fc624af10), description sections 'Architecture', 'Uses', 'Bias, Risks, and Limitations', 'Training Data'"
  - url: https://pypi.org/pypi/orli/json                # s19
    where: "PyPI JSON read 2026-11-28: version '0.0.2' (only release, uploaded 2026-06-05), license_expression 'Apache-2.0', requires_dist ('kraken~=7.0.2', 'python-bidi', 'rich', 'timm')"
  - url: https://github.com/mittagessen/orli            # s20
    where: "repository page read 2026-11-28: licence label 'Apache-2.0 license', 105 commits, default branch 'main', head commit f495aeede391640aedab9ab552ac0099d6e25a6c (2026-08-29 per https://github.com/mittagessen/orli/commits/main.atom)"
links: [paper/arxiv-2606.04166, dataset/orli-composite-corpus, metric/matched-line-coverage, dataset/cbad-2019, dataset/ohg, dataset/fcr, dataset/read-abp, metric/cbad-f-value, metric/spearman-footrule, metric/kendall-tau, method/curt, method/rt-detr, code/mittagessen-orli, code/mittagessen-kraken]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- Orli, "Ordered Regression of Lines", is an end-to-end layout-analysis model for historical documents introduced in `paper/arxiv-2606.04166` (B. Kiessling, arXiv v1 of 2026-06-02). [s1]
- From a page image it generates text-line baselines one after another, directly in reading order: line detection and reading-order determination are one image-to-sequence task. [s1] [s3]
- It keeps the line-based intermediate representation of conventional text-recognition pipelines (detected lines can be inspected, corrected or passed to a line recogniser). [s1]
- Released as a plugin package for the Kraken engine (kraken 7), with one base model trained on 196,691 pages. [s13] [s7]

## Paradigm
- other: autoregressive image-to-sequence regression of line geometry (CNN backbone, RT-DETR-style hybrid encoder, LLaMA-style transformer decoder). [s4]
- The paper places it in the "direct-regression family" of line detectors (no pixel-labelling stage), but generating a sequence instead of predicting a set as DETR-style detectors do. [s2]
- No text, OCR output or language model is used for ordering; the order is predicted from the image alone. [s2] [s3]

## Inputs / outputs
- Input: one page image, resized without keeping the aspect ratio to 1280x960 pixels (low-resolution model) or 1920x1440 pixels (high-resolution model, the released one). [s6] [s18]
- Output: a variable-length sequence of tokens (class, curve vector) with classes BOS, EOS, LINE and padding; each LINE token is one baseline, and the emission order of LINE tokens is the reading order. [s3]
- A baseline is decoded to a polyline of K = 16 points; training targets are baselines resampled to 16 points. [s5] [s6]
- No region output, no line polygons and no line classes in the paper's formulation. [s3]
- Released code: a Kraken `Segmentation` container of type `baselines`; one line class (`DefaultLine`); "no support for region detection"; at most 768 generated lines per page by default. [s16] [s15]
- Released code: an optional `polygonize` setting (default off) adds line boundary polygons with Kraken's `calculate_polygonal_environment`. [s16] [s15]
- Through the Kraken command line the result can be written as PAGE XML (`kraken ... -x segment -bl --model orli_base.safetensors`). [s13]
- Downstream text recognition is outside the model; the paper reports no recognition result. [s1] [s8]

## Key idea (≤5 lines)
- One autoregressive decoder emits lines in reading order, so ordering is learned jointly with detection as "a supervised visual prediction problem" instead of a geometric sorting rule applied afterwards. [s1]
- Chord-frame baseline representation: x = (c_x, c_y, L/sqrt(2), (1+sin θ)/2, (1+cos θ)/2, d_0..d_15), i.e. chord midpoint, length and direction plus 16 signed perpendicular offsets, all scaled to [0,1]. [s5]
- Anchor-initialised iterative refinement: one of 8 anchor curves mined from training baselines is selected, then four logit-space offset steps use decoder states of layers 2, 5, 8 and 12. [s5]
- Local visual refiner: encoder features sampled along the predicted line give one last logit-space correction, aimed at "local alignment drift" of the curve within the writing body. [s5]
- Adaptation to a collection's ordering convention is done by fine-tuning the same model (shown on ABP), not by changing a rule. [s11]

## Architecture and training details
- Backbone: ConvNeXtV2-tiny, timm weights `convnextv2_tiny.fcmae_ft_in22k_in1k`, feature maps at strides 8, 16, 32. [s4]
- Hybrid encoder (after RT-DETR): 256 channels, one transformer encoder layer on the stride-32 map with 2D sine-cosine positions, top-down FPN and bottom-up PAN, levels flattened and concatenated into one memory sequence with a learned level embedding. [s4]
- Decoder: 12 layers, embedding dimension 576, intermediate dimension 1536, causal self-attention with rotary position embeddings and grouped-query attention (9 query heads, 3 key/value heads), cross-attention to the memory; input embedding sums a projection of the one-hot class and a projection of the curve vector. [s4]
- Refiner: at each of the 16 points features are bilinearly sampled from every memory level; the last decoder state attends over the K x M local tokens with 8-head attention; a single refiner iteration is used. [s5]
- Loss: L = L_cls + L_anc + L_poly + L_param, unweighted; focal loss (γ = 2) over the four token classes; focal loss (γ = 2, α = 0.25) over the anchor table; L1 on decoded polylines; L1 on curve parameters; applied to every refinement output and to the refiner output. [s6]
- Optimisation: AdamW, weight decay 1e-4, learning rate 5e-4 with cosine decay to 5e-6 after a 1000-step linear warm-up, bf16-mixed precision, per-device batch 12 with 2 gradient-accumulation steps (effective 24). [s6]
- Augmentation: pixel dropout, colour jitter, random conversion to greyscale, blur, coarse dropout. [s6]
- Inference: greedy generation until EOS. [s6]
- Training data: `dataset/orli-composite-corpus`, 196,691 training pages (147,596 natural pages in ten writing systems, 49,095 synthetic arXiv renderings); the constituent datasets are not named in the paper and the corpus is not released. [s7]
- In the released code the target order of a training page is "the sequence of line elements in the source file" (PageXML or ALTO); other reading-order annotations are ignored. [s13]

## Reported results
- Rows 1-12 of `results/inbox/L-000021.csv` (no `result_id` yet; the curator assigns them); all carry `method/orli` with the variant named first in `conditions`. [s10] [s11] [s9]
- cBAD 2019 test set, high-resolution base model without cBAD training: precision 0.9378, recall 0.9302, F1 0.9340, matched-line coverage 0.9406; after fine-tuning on the cBAD training split: F1 0.9351. [s10]
- Same table, low-resolution base model: F1 0.7533, coverage 0.7781. [s10]
- OHG, high-resolution base, zero-shot: F1 0.9938, coverage 0.9993, normalised Spearman footrule 0.0033, Kendall tau 0.9967. [s11]
- FCR, high-resolution base, zero-shot: F1 0.9884, coverage 0.9905, footrule 0.0028, Kendall tau 0.9971. [s11]
- ABP, high-resolution base, zero-shot: F1 0.8201, coverage 0.8071, footrule 0.5372, Kendall tau 0.2878; fine-tuned on ABP: F1 0.8137, coverage 0.7931, footrule 0.0898, Kendall tau 0.8972. [s11]
- Composite-corpus test split: best F1 0.9669 (low resolution, 24 epochs, ablation row 5); the high-resolution model kept as the base scores F1 0.9559 (row 6). [s9]
- Detection uses "the cBAD baseline-detection metric"; ordering uses normalised Spearman footrule and Kendall's tau on matched lines only, reported with matched-line coverage. [s8]
- Per the README the line metrics are "computed using the cBAD evaluation score implemented in `orli test`"; that code says it is "adapted from the Transkribus Baseline Evaluation Scheme, using optimal (Hungarian) matching instead of greedy matching" and uses one pixel tolerance for all lines (default 10.0). [s13] [s17] [s15]
- The tolerance used for the paper's numbers and any check of `orli test` against the official cBAD tool are not stated. [s12] [s13]
- Status of these numbers in this knowledge base: reported only; nothing was run. [s10]

## Code / weights
- Code: https://github.com/mittagessen/orli, Apache-2.0 (repository licence label, README, pyproject); head of `main` f495aee (2026-08-29); proposed card `code/mittagessen-orli` (lead `leads/inbox/L-000021-1.json`). [s20] [s13] [s14]
- PyPI: `orli` 0.0.2 (2026-06-05), Apache-2.0. [s19]
- Weights: `orli_base.safetensors`, 594,442,756 bytes, Zenodo DOI 10.5281/zenodo.20558179, licence id `apache2.0`, open access; "the high resolution variant from the paper" (1920x1440). [s18]
- Kraken: the paper never mentions Kraken. [s12]
- Kraken, per the repository: Orli is a separate package that "integrates with kraken 7 through its model plugin system"; pyproject requires `kraken~=7.0.2` and registers entry points in the groups `kraken.models`, `kraken.lightning_modules`, `kraken.configs` and `ketos.cli`. [s13] [s14]
- Usage per README: `kraken get 10.5281/zenodo.20558179`, then `kraken --precision bf16-mixed -i input.jpg output.xml -x segment -bl --model orli_base.safetensors`. [s13]
- "The base model *only* works in bfloat16 precision! Other precisions are likely to cause runaway generation." [s13]
- Training and fine-tuning: `orli compile` builds Arrow datasets from PageXML or ALTO files (not compatible with Kraken's compiled datasets); `orli train --load` fine-tunes; `orli test` evaluates. [s13]
- README example for fine-tuning the base model: image size 1920x1440, 8 epochs, learning rate 5e-5, AdamW, cosine schedule, batch size 8 with 8 accumulation steps; the README does not say this is the recipe behind the paper's fine-tuned rows. [s13]

## Compute
- Training hardware: three A40 GPUs; a full training run takes "approximately 32 hours". [s6] [s9]
- Weights file size: 594,442,756 bytes (safetensors). [s18]
- Parameter count, GPU memory at training or inference, and inference speed: not stated in the paper. [s12]
- The Zenodo record says the model "should perform reasonably well on most printed and handwritten historical texts in non-CJK writing systems" and "currently lacks line type classification and markers to break the predicted lines into semantic blocks". [s18]
