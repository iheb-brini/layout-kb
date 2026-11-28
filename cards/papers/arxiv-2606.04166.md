---
id: paper/arxiv-2606.04166
type: paper
title: "End-to-End Text Line Detection and Ordering"
aliases: ["Orli paper", "Ordered Regression of Lines"]
blocks: [B3, B4]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2606.04166v1            # s1
    where: "arXiv record (also https://export.arxiv.org/api/query?id_list=2606.04166): title, single author Benjamin Kiessling, v1 submitted 2026-06-02 (only version on 2026-11-28), primary category cs.CV, no comment or journal reference; abstract page link 'view license' -> http://arxiv.org/licenses/nonexclusive-distrib/1.0/; PDF 18 pages, title block p. 1 (affiliation 'ALMAnaCH, Inria, France')"
  - url: https://arxiv.org/abs/2606.04166v1            # s2
    where: "Abstract, p. 1"
  - url: https://arxiv.org/abs/2606.04166v1            # s3
    where: "Sec. 1 'Introduction', pp. 1-2"
  - url: https://arxiv.org/abs/2606.04166v1            # s4
    where: "Sec. 2.2 'Text Line Segmentation', pp. 3-4; Sec. 2.3 'Reading Order Determination', pp. 4-5"
  - url: https://arxiv.org/abs/2606.04166v1            # s5
    where: "Sec. 3.1 'Task Formulation', p. 5"
  - url: https://arxiv.org/abs/2606.04166v1            # s6
    where: "Sec. 3.2 'Architecture Overview' (paragraphs Backbone, Hybrid encoder, Decoder), pp. 5-6; Fig. 1, p. 6"
  - url: https://arxiv.org/abs/2606.04166v1            # s7
    where: "Sec. 3.3 'Curve Regression Head' (paragraphs Curve representation, Iterative refinement, Local visual refiner), pp. 6-9; Fig. 2, p. 7; Fig. 3, p. 8"
  - url: https://arxiv.org/abs/2606.04166v1            # s8
    where: "Sec. 3.4 'Training Objective', p. 9"
  - url: https://arxiv.org/abs/2606.04166v1            # s9
    where: "Sec. 3.5 'Training and Inference', p. 9"
  - url: https://arxiv.org/abs/2606.04166v1            # s10
    where: "Sec. 4.1 'Data and Training Protocols', pp. 10-11, incl. footnote 1 on p. 10 (its only content is the word 'redacted')"
  - url: https://arxiv.org/abs/2606.04166v1            # s11
    where: "Table 1 and caption, p. 10"
  - url: https://arxiv.org/abs/2606.04166v1            # s12
    where: "Sec. 4.2 'Evaluation Metrics', p. 11"
  - url: https://arxiv.org/abs/2606.04166v1            # s13
    where: "Table 2, p. 12; Sec. 5.1 'Ablation Study', p. 12"
  - url: https://arxiv.org/abs/2606.04166v1            # s14
    where: "Table 3, p. 13; Sec. 5.2 'Line-Detection Benchmarks', pp. 12-13"
  - url: https://arxiv.org/abs/2606.04166v1            # s15
    where: "Table 4 and caption, p. 14; Sec. 5.3 'Reading-Order Benchmarks', pp. 13-14"
  - url: https://arxiv.org/abs/2606.04166v1            # s16
    where: "Sec. 6 'Discussion', p. 14; Sec. 7 'Conclusion', p. 15"
  - url: https://arxiv.org/abs/2606.04166v1            # s17
    where: "References, pp. 15-18 (entries [8], [10], [11], [13], [14], [15], [22], [23], [24])"
  - url: https://arxiv.org/html/2606.04166v1           # s18
    where: "whole text (HTML, and pdftotext of the PDF), searched 2026-11-28, case-insensitive, for: 'kraken', 'limitation', 'future work', 'FPS', 'seconds', 'speed', 'million', 'params', 'beam', 'Hungarian', 'publicly', 'release', 'ALTO', 'CJK' - 0 occurrences each; 'GPU' occurs once (p. 9, 'three A40 GPUs'); 'license' occurs only in the abstract (p. 1); 'epoch' occurs only on p. 12; 'parameters' occurs only on p. 7 (curve parameters, not a model size)"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/README.md   # s19
    where: "README.md at commit f495aee (head of 'main', committed 2026-08-29): intro, sections 'Installation', 'Model', 'Scores', 'Dataset Preparation', 'Training and Fine-Tuning', 'Evaluation', 'License'"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/pyproject.toml   # s20
    where: "pyproject.toml at commit f495aee: [project] license = 'Apache-2.0', dependencies ('kraken~=7.0.2', 'timm', 'python-bidi', 'rich'), requires-python '>=3.10,<3.14', entry-point tables 'ketos.cli', 'kraken.models', 'kraken.lightning_modules', 'kraken.configs'"
  - url: https://zenodo.org/api/records/20558179       # s21
    where: "Zenodo record 'Orli base model for text-line baseline detection and reading-order generation' (html https://zenodo.org/records/20558179), read 2026-11-28: metadata.publication_date 2026-06-05, metadata.license.id 'apache2.0', access_right 'open', community 'ocr_models', files (README.md 4,257 bytes; orli_base.safetensors 594,442,756 bytes, md5 a9a6b0caf497203e758dbd4fc624af10), description sections 'Architecture', 'Uses', 'Bias, Risks, and Limitations', 'Training Data'"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/orli/metrics.py   # s22
    where: "orli/metrics.py at commit f495aee: module docstring lines 15-23; _point_scores lines 78-97; match_baselines lines 122-154; compute_detection_metrics lines 157-195; compute_ordering_metrics lines 198-244; aggregate_metrics lines 337-391. The file is byte-identical at commit 37079c4 of 2026-06-05"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/orli/configs.py   # s23
    where: "orli/configs.py at commit f495aee: OrliSegmentationTrainingDataConfig lines 96-109 (line 105 line_class_mapping, line 106 region_class_mapping); OrliSegmentationInferenceConfig lines 112-120 (max_predicted_lines 768); OrliSegmentationTestConfig lines 123-131 (tolerance 10.0, match_threshold 0.5)"
  - url: https://github.com/mittagessen/orli            # s24
    where: "repository page read 2026-11-28: licence label 'Apache-2.0 license', 105 commits, 13 stars, default branch 'main', head commit f495aeede391640aedab9ab552ac0099d6e25a6c; root listing (.github/workflows, orli/, .gitignore, LICENSE, README.md, pyproject.toml, tox.ini); listings of orli/, orli/assets (only __init__.py and anchors.json), orli/contrib, orli/cli, orli/modules; commit feed https://github.com/mittagessen/orli/commits/main.atom (latest entry 2026-08-29T11:22:59Z)"
  - url: https://pypi.org/pypi/orli/json                # s25
    where: "PyPI JSON read 2026-11-28: info.version '0.0.2' (only release, uploaded 2026-06-05), info.license_expression 'Apache-2.0', info.requires_dist ('kraken~=7.0.2', 'python-bidi', 'rich', 'timm')"
  - url: https://pypi.org/pypi/kraken/json              # s26
    where: "PyPI JSON read 2026-11-28: releases 7.0 (2026-04-02), 7.0.1 (2026-04-24), 7.0.2 (2026-04-30), 7.0.3 (2026-07-24), 7.1 (2026-08-04), 7.1.1 (2026-09-04), 7.2 (2026-11-20, latest)"
  - url: https://github.com/mittagessen/kraken/blob/a9cdc25ba34802ad83c859bfb816a79e2baabd0b/pyproject.toml   # s27
    where: "Kraken repository at commit a9cdc25 (head of 'main', 2026-11-27): pyproject.toml (entry-point tables 'kraken.models', 'kraken.lightning_modules', 'kraken.configs', 'ketos.cli' exist), README.rst and docs/index.rst searched case-insensitively for 'orli': 0 occurrences in the three files"
links: [method/orli, dataset/orli-composite-corpus, metric/matched-line-coverage, dataset/cbad-2019, dataset/ohg, dataset/fcr, dataset/read-abp, metric/cbad-f-value, metric/cbad-precision, metric/cbad-recall, metric/spearman-footrule, metric/kendall-tau, method/kraken-blla, method/curt, method/parsenet, method/fdtd-reading-order, paper/doi-10-1007-s00521-022-06948-5, code/mittagessen-orli, code/mittagessen-kraken]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)
- Single-author preprint (Benjamin Kiessling, ALMAnaCH, Inria; arXiv v1 of 2026-06-02, 18 pages, arXiv non-exclusive distribution licence) that introduces Orli, "Ordered Regression of Lines". [s1] [s2]
- Orli treats text-line detection and reading order as one image-to-sequence task: from a page image it generates text-line baselines autoregressively, and the order of generation is the reading order. [s2] [s5]
- A baseline is a "chord-frame" vector (chord midpoint, chord length, chord orientation, and 16 perpendicular offsets), refined in four steps and then corrected once by a local visual refiner. [s7]
- The base model is trained on a composite corpus of 196,691 pages (147,596 natural pages in ten writing systems plus 49,095 synthetic arXiv renderings). [s10] [s11]
- Reported: cBAD 2019 test F1 0.9340 without cBAD training; Kendall tau 0.9967 on OHG and 0.9971 on FCR zero-shot; on ABP Kendall tau 0.2878 zero-shot and 0.8972 after fine-tuning. [s14] [s15]

## Task(s) addressed
- B3 text lines and baselines: baseline detection on historical pages; output is one polyline per text line, no pixel map and no line polygons. [s5] [s4]
- B4 reading order: line-level reading order at page level, produced by the same forward pass as the lines rather than by a separate sorter. [s3] [s5]
- Stated motivation: line-based pipelines stay inspectable and suit low-resource historical material, while reading order "is still most often delegated to a heuristic post-processor" that fails on marginalia, columns, tables and collection-specific conventions. [s3]
- Out of scope here: the line recogniser (HTR/OCR) that consumes the ordered baselines; the paper evaluates no text recognition. [s3] [s12]

## Method
- Method card: `method/orli`. [s2]
- Output sequence: tokens y_t = (class, curve vector); four token classes BOS, EOS, LINE and padding; a LINE token carries one baseline; "the order in which LINE tokens are produced" is the reading order. [s5]
- Backbone: ConvNeXtV2-tiny initialised from timm `convnextv2_tiny.fcmae_ft_in22k_in1k`; feature maps at strides 8, 16 and 32. [s6]
- Hybrid encoder after RT-DETR: features projected to 256 channels, one transformer encoder layer on the stride-32 map, top-down FPN plus bottom-up path aggregation, all levels flattened into one memory sequence with 2D sine-cosine and level embeddings. [s6]
- Decoder: LLaMA-style transformer, 12 layers, embedding dimension 576, intermediate dimension 1536, causal self-attention with rotary position embeddings and grouped-query attention (9 query heads, 3 key/value heads), plus cross-attention to the encoder memory. [s6]
- Curve vector: x = (c_x, c_y, L/sqrt(2), (1+sin θ)/2, (1+cos θ)/2, d_0..d_15), all in [0,1]; K = 16 normal offsets d_i measured from equally spaced chord points. [s7]
- Curve head: one of N = 8 anchor curves (clustered from training baselines) is selected, then refined in four iterations using decoder states from layers 2, 5, 8 and 12, each adding an offset in logit space. [s7]
- Local visual refiner: encoder features are bilinearly sampled at the 16 predicted points on every memory level; the last decoder state attends over them (8 heads) and one more logit-space correction is added. [s7]
- Loss: sum of a focal token-classification loss (γ = 2), a focal anchor-classification loss (γ = 2, α = 0.25), an L1 loss on decoded polylines and an L1 loss on the curve parameters; no loss weights. [s8]
- Input size: images are resized to 1280x960 pixels "in a non-aspect-ratio-preserving manner" for the ablations and the low-resolution base model; the high-resolution base model used for the benchmarks is trained at 1920x1440. [s9]
- Training: bf16-mixed precision, AdamW (weight decay 1e-4), three A40 GPUs, learning rate 5e-4 with cosine decay to 5e-6 after 1000 warm-up steps, per-device batch 12 with 2 accumulation steps (effective 24). [s9]
- Augmentation: pixel dropout, colour jitter, random greyscale, blur, coarse dropout. [s9]
- Inference: greedy generation until EOS. [s9]
- A full training run takes "approximately 32 hours" on that hardware. [s13]
- The high-resolution model is described as "a higher-resolution fine-tuning stage" added after the 24-epoch model (ablation row 6 after row 5). [s13]
- Not stated: the number of epochs of ablation rows 1-4, the fine-tuning recipe for cBAD and ABP (epochs, learning rate), the parameter count, inference speed and GPU memory. [s18]

### How baselines and reading order come out of one model
- There is no set prediction and no sorting step: the decoder emits one LINE token at a time and stops at EOS; each step sees the earlier tokens through causal self-attention and the page through cross-attention to the encoder memory. [s5] [s6] [s9]
- Orli is placed "within the direct-regression family"; it differs from set-based detectors (DETR family, CurT) by generating baselines autoregressively, so "the generated sequence is therefore both the detection result and the reading order". [s4]
- Ordering is therefore "a supervised visual prediction problem trained jointly with detection rather than a collection-specific post-processing rule applied after the fact". [s3]
- The paper does not say how the target order of the training pages is obtained. [s10]
- In the released code the order target is "the implicit reading order, i.e. the sequence of line elements in the source file" (PageXML or ALTO); "other reading-order annotations are ignored". [s19]
- The paper uses no text input and no language model for ordering; it argues that text-based order models need OCR output first and pretrained language models that the long tail of historical languages lacks. [s4]

## Datasets used
### Training corpus (size, sources, public or not)
- Dataset card: `dataset/orli-composite-corpus` (the paper gives the corpus no name; it calls it a "heterogeneous composite corpus"). [s10]
- Size: 196,691 training pages, 1,919 validation pages, 1,914 test pages. [s10]
- Held-out pages are sampled at random within each language, each held-out split capped at the smaller of 100 pages or 5% of that language's training pages. [s10]
- Component 1, synthetic: 49,095 pages (25.0%) of rendered arXiv articles, English academic text, with baseline annotations "recovered from the rendering pipeline". [s10]
- Component 2, natural: 147,596 pages of "real-world handwriting and print corpora drawn from a variety of sources", from twentieth-century correspondence and administrative records to printed books, stenographic shorthand and fragmentary Genizah documents. [s10]
- Natural pages by script (pages, share of the 196,691): Latin 100,935 (51.3%); Hebrew 29,872 (15.2%); Cyrillic 8,210 (4.2%); Arabic 6,666 (3.4%); Other 1,913 (1.0%). [s11]
- Latin languages listed: Dutch 19,075, German 16,274, Swedish 11,326, Norwegian 11,087, Middle French 6,885, Portuguese 6,646, English 6,217, with a long tail down to fewer than 50 pages each for Picard, Occitan and Corsican. [s11]
- Hebrew script: Hebrew 28,170, Yiddish 1,702. Cyrillic: Russian 4,466, Church Slavonic 3,047, Ukrainian 697. Arabic script: Arabic 4,301, Urdu 1,191, Persian 859, Ottoman Turkish 315. [s11]
- Other: Syriac 804, German stenographic shorthand 630, Ancient Greek 252, Georgian 183, Malayalam 44. [s11]
- Scout note (count on Table 1, not a statement of the author): the table names nine scripts (Latin, Hebrew, Cyrillic, Arabic, Syriac, shorthand, Greek, Georgian, Malayalam); the text says "ten writing systems" and does not list them. [s11] [s10]
- **Sources: not named in the paper.** It says "the full list of constituent datasets is provided as part of the open software distribution of the method" and attaches footnote 1, which reads only "redacted". [s10]
- No such list was found in the repository at commit f495aee: the README has no dataset list and the directory listings read (root, `orli/`, `orli/assets`, `orli/contrib`, `orli/cli`, `orli/modules`) contain code and `anchors.json` only. [s19] [s24]
- The Zenodo model record describes the training data only in round numbers ("a corpus of 200k pages", 150k natural, 50k synthetic) and names no constituent dataset. [s21]
- **Public or not: the paper does not say the corpus is released; no download link for it is given in the paper, the README or the Zenodo record.** [s18] [s19] [s21]
- Annotation caveat by the author: constituent datasets "were created with different annotation goals", so missing marginalia, secondary lines or collection-specific line definitions affect detection and ordering scores on the held-out split. [s10]
- The Zenodo record adds that "a significant proportion of the training material is only partially annotated, omitting elements such as marginal notes, archival marks". [s21]

### Evaluation data
- Held-out test split of the composite corpus (1,914 pages): used for the ablation study (Table 2). [s10] [s13]
- cBAD 2019 test set (`dataset/cbad-2019`, cited as Diem et al., ICDAR 2019): "primarily European historical handwritten documents annotated with baseline polylines"; base model without adaptation, and a model fine-tuned on the cBAD training split. [s10] [s17]
- Reading-order benchmarks, with "the splits and line-at-page-level comparison protocol used by Quirós and Vidal" (2022): OHG, FCR and ABP. [s10]
- OHG (`dataset/ohg`, Oficio de Hipotecas de Girona, Zenodo 10.5281/zenodo.1322666): notarial records with paragraph, marginal and page-number regions. [s10] [s17]
- FCR (`dataset/fcr`, Finnish Court Records-sub500, Zenodo 10.5281/zenodo.3945088): Finnish court records, single- and double-page images with marginalia and tables. [s10] [s17]
- ABP (`dataset/read-abp`, READ ABP Table Datasets, Zenodo 10.5281/zenodo.1243098): table-heavy parish records, reading order defined over dense cell and line structures. [s10] [s17]
- Orli is run zero-shot on all three; fine-tuning is reported only for ABP. [s10]
- Not stated in this paper: the number of pages in the cBAD 2019, OHG, FCR and ABP splits. [s10] [s15]

## Reported results
### How detection is evaluated
- Metric named: "the cBAD baseline-detection metric" (READ-BAD scheme of Grüning et al. 2018). [s12] [s17]
- As described in the paper: baselines are normalised as polygonal chains; a tolerance band per ground-truth baseline is estimated from the local interline distance; recall is the average coverage of ground-truth baselines by the predicted set; precision is computed after a greedy one-to-one alignment, which penalises splits and merges; F1 is the harmonic mean. [s12]
- The paper names no evaluation tool. The repository README says "Line metrics are computed using the cBAD evaluation score implemented in `orli test`", and its score tables carry the same values as the high-resolution Orli rows of Tables 2, 3 and 4. [s18] [s19]
- That implementation describes itself as "adapted from the Transkribus Baseline Evaluation Scheme, using optimal (Hungarian) matching instead of greedy matching". [s22]
- In that code a point scores 1 within the tolerance, falls linearly to 0 at three times the tolerance, pairs are scored symmetrically, matched with `linear_sum_assignment`, and per page precision = sum of matched scores / predicted lines, recall = sum of matched scores / ground-truth lines. [s22]
- Page values are macro-averaged and F1 is computed from the averaged precision and recall. [s22]
- The tolerance in that code is one value in pixels for all lines (`--tolerance`, default 10.0), not a per-line value from the interline distance; the value used for the paper's numbers is not stated. [s23] [s18]
- Comparison systems in Table 3 (Planet, DocExtractor, DMRZ, UPVLC cited to the cBAD 2019 report; ParseNet cited to Kodym and Hradiš 2021) are printed with three decimals; the paper does not say that any of them was re-run. [s14] [s10]
- Scout note for the curator: whether `orli test` and the official cBAD evaluation tool give the same value on the same predictions is not shown in the paper or the repository; the Orli rows and the quoted competitor rows of Table 3 may come from different implementations. [s19] [s22]

### How ordering is evaluated
- Normalised Spearman footrule: F(t, m) = sum over i of |t_i - m_i| divided by floor(n^2 / 2), with t_i and m_i the ground-truth and predicted ranks of the i-th matched line among n matched lines; lower is better. [s12]
- Kendall's tau: tau(t, m) = 1 - 4 D(t, m) / (n (n - 1)), with D the number of discordant line pairs. [s12]
- Both are computed on matched line instances only, so the paper also reports matched-line coverage (`metric/matched-line-coverage`): the fraction of ground-truth lines paired with a predicted line before the ordering metric is computed. [s12]
- In the released code a match counts for ordering when its score is at least 0.5 (`match_threshold`), pages with fewer than two matched lines are skipped, and page values are averaged. [s22] [s23]
- TBLR (top-to-bottom, left-to-right heuristic) and FDTD (Quirós and Vidal's MLP plus "First Decide Then Decode" decoder) are quoted from Quirós and Vidal 2022; both order existing line instances, so the author says they are not "direct end-to-end comparisons". [s15]
- Their values were converted: footrule percentages divided by 100, and Kendall distance (average absolute swaps) converted "to approximate Kendall τ using the average number of lines per page for each dataset". [s15]
- Footrule and Kendall tau "are not directly comparable" between models whose coverage differs substantially. [s14]

### Rows written to results/inbox/L-000021.csv
- All values as printed (fraction 0-1). Rows 1-11 are the high-resolution model (1920x1440); "base" means no training on the benchmark. [s14] [s15] [s13]
- For OHG, FCR and ABP the paper says it follows "the splits" of Quirós and Vidal and does not name the evaluated part; the table below writes "eval" for it. [s10]

| # | Model | Dataset, split | Metric | Value | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | high-res base | cBAD 2019, test | F1 | 0.9340 | [s14] |
| 2 | high-res base | cBAD 2019, test | matched-line coverage | 0.9406 | [s14] |
| 3 | high-res fine-tuned on cBAD train | cBAD 2019, test | F1 | 0.9351 | [s14] |
| 4 | high-res base | OHG, eval | F1 | 0.9938 | [s15] |
| 5 | high-res base | OHG, eval | Kendall tau | 0.9967 | [s15] |
| 6 | high-res base | FCR, eval | F1 | 0.9884 | [s15] |
| 7 | high-res base | FCR, eval | Kendall tau | 0.9971 | [s15] |
| 8 | high-res base | ABP, eval | F1 | 0.8201 | [s15] |
| 9 | high-res base | ABP, eval | Kendall tau | 0.2878 | [s15] |
| 10 | high-res fine-tuned on ABP train | ABP, eval | Kendall tau | 0.8972 | [s15] |
| 11 | high-res fine-tuned on ABP train | ABP, eval | matched-line coverage | 0.7931 | [s15] |
| 12 | high-res base (ablation row 6) | composite corpus, test | F1 | 0.9559 | [s13] |

### Other values in the tables (not in result rows; cap of 12)
- cBAD 2019, high-res base: precision 0.9378, recall 0.9302, footrule 0.0768, Kendall tau 0.9113. [s14]
- cBAD 2019, high-res fine-tuned: precision 0.9395, recall 0.9306, coverage 0.9421, footrule 0.0720, Kendall tau 0.9165. [s14]
- cBAD 2019, low-res base (1280x960): precision 0.7512, recall 0.7554, F1 0.7533, coverage 0.7781, footrule 0.0763, Kendall tau 0.9101. [s14]
- Quoted cBAD 2019 competitors (P / R / F1): Planet 0.937 / 0.926 / 0.931; DocExtractor 0.920 / 0.931 / 0.925; DMRZ 0.925 / 0.905 / 0.915; UPVLC 0.911 / 0.902 / 0.907; ParseNet 0.906 / 0.897 / 0.902. [s14]
- OHG, high-res base: precision 0.9940, recall 0.9937, coverage 0.9993, footrule 0.0033; quoted TBLR footrule 0.0291, tau 0.9667; quoted FDTD footrule 0.0069, tau 0.9913. [s15]
- FCR, high-res base: precision 0.9894, recall 0.9874, coverage 0.9905, footrule 0.0028; quoted TBLR footrule 0.3184, tau 0.3978; quoted FDTD footrule 0.0094, tau 0.9840. [s15]
- ABP, high-res base: precision 0.8505, recall 0.7919, coverage 0.8071, footrule 0.5372. [s15]
- ABP, high-res fine-tuned: precision 0.8498, recall 0.7806, F1 0.8137, footrule 0.0898; quoted TBLR footrule 0.1093, tau 0.7790; quoted FDTD footrule 0.0783, tau 0.8359. [s15]
- Low-res base on the reading-order sets (F1 / coverage / tau): OHG 0.7536 / 0.8210 / 0.9771; FCR 0.8023 / 0.8353 / 0.9745; ABP 0.6464 / 0.7048 / 0.3113. [s15]
- Ablation on the composite test split, F1 / coverage / footrule / tau: (1) direct point prediction 0.9474 / 0.9584 / 0.0289 / 0.9662; (2) Bézier curve prediction 0.9592 / 0.9665 / 0.0316 / 0.9638; (3) chord prediction 0.9220 / 0.9515 / 0.0315 / 0.9638. [s13]
- Ablation, continued: (4) + refiner 0.9656 / 0.9720 / 0.0323 / 0.9632; (5) + 24 epochs 0.9669 / 0.9723 / 0.0288 / 0.9670; (6) + high-res 0.9559 / 0.9667 / 0.0304 / 0.9649. [s13]
- The ablation is "cumulative rather than factorial". [s13]
- The chord representation alone (row 3) scores below direct point and Bézier regression on aggregate F1; with the refiner (row 4) it gives the best aggregate result of rows 1-4. [s13]
- Row 5 has the best composite-corpus score; row 6 (high-res) is kept as the benchmark base because it "transfers substantially better to the benchmark pages". [s13]

## Code and weights
- Paper's statement: "source code and model weights are available under an open license at https://github.com/mittagessen/orli". [s2]
- Code: https://github.com/mittagessen/orli, licence Apache-2.0 (repository licence label, README 'License' section, pyproject `license = "Apache-2.0"`); head of `main` is commit f495aee of 2026-08-29; 105 commits. [s24] [s19] [s20]
- PyPI package `orli`, version 0.0.2 (the only release, uploaded 2026-06-05), licence expression Apache-2.0. [s25]
- Weights: `orli_base.safetensors`, 594,442,756 bytes, Zenodo DOI 10.5281/zenodo.20558179 (published 2026-06-05, licence id `apache2.0`, open access, community `ocr_models`). [s21]
- The Zenodo record says the file "is the high resolution variant from the paper and uses an input size of 1920x1440 pixels". [s21]
- Fine-tuned cBAD and ABP models and the low-resolution model: no download named in the README or the Zenodo record. [s19] [s21]
- **Relation to Kraken: the paper does not mention Kraken at all** (0 occurrences of "kraken" in the full text). [s18]
- Per the repository, Orli is a separate package that "integrates with kraken 7 through its model plugin system"; it is not part of the Kraken code base. [s19]
- Its pyproject requires `kraken~=7.0.2` and registers entry points in Kraken's plugin groups `kraken.models`, `kraken.lightning_modules`, `kraken.configs` and `ketos.cli`. [s20]
- Scout note: `~=7.0.2` is a PEP 440 compatible-release pin (7.0.2 or a later 7.0.x); PyPI lists kraken 7.0.2 (2026-04-30) and 7.0.3 (2026-07-24) in that range, and 7.1, 7.1.1 and 7.2 outside it. [s20] [s26]
- Inference goes through the Kraken command line: `kraken --precision bf16-mixed -i input.jpg output.xml -x segment -bl --model orli_base.safetensors` (PAGE XML output); the weights are fetched with `kraken get 10.5281/zenodo.20558179`. [s19]
- "The base model *only* works in bfloat16 precision! Other precisions are likely to cause runaway generation." [s19]
- Kraken's own repository (head of `main`, commit a9cdc25 of 2026-11-27) does not name Orli in `pyproject.toml`, `README.rst` or `docs/index.rst`; other Kraken files were not searched. [s27]
- Training data: not released (see "Training corpus" above). [s19] [s21]
- Code card not written; proposed as lead `leads/inbox/L-000021-1.json` (`check_code`, `code/mittagessen-orli`). [s24]

## Limitations stated by authors
- The paper has no limitations or future-work section; the points below are statements made in the text or on the model record. [s18]
- ABP "is not solved zero-shot": its reading order "follows a dataset-specific traversal convention that the base model has no way to infer from the page alone"; fine-tuning lifts the order metrics but leaves detection F1 "essentially unchanged". [s16]
- Detection on ABP is "geometry-bound by the small, densely packed cell entries at the resolution used". [s16]
- The low-resolution base model "transfers poorly to cBAD" (F1 0.7533); "double-page scans in FCR, dense table layouts in ABP, and small secondary elements such as marginalia and page numbers make global downsampling more lossy". [s14] [s13]
- Ordering scores are conditioned on detection: they cover matched lines only and must be read against coverage. [s15]
- Scores on the composite test split are affected by inconsistent annotation goals of the constituent datasets and are "best read as evidence of generalization in a highly diverse setting". [s10]
- "Different scholarly uses of the same page may therefore imply different reading orders" (example: a marginal addition read at its insertion mark in one transcription norm and at the end of the page in another). [s3]
- Model record: "should perform reasonably well on most printed and handwritten historical texts in non-CJK writing systems"; for strongly out-of-domain layouts, specialised reading orders and omitted elements "fine-tuning is probably necessary". [s21]
- Model record: "The model currently lacks line type classification and markers to break the predicted lines into semantic blocks." [s21]
- Released code: one line class (`DefaultLine`), "no support for region detection", and at most 768 generated lines per page by default. [s23]

## Leads raised
- `leads/inbox/L-000021-1.json`: `check_code` `code/mittagessen-orli` (code Apache-2.0, weights Apache-2.0 on Zenodo). [s24] [s21]
- `leads/inbox/L-000021-2.json`: `read_paper` Kiessling 2022, "CurT: End-to-end text line detection in historical documents with transformers", DOI 10.1007/978-3-031-21648-0_3. [s17]
- `leads/inbox/L-000021-3.json`: `read_paper` Kodym and Hradiš 2021, "Page layout analysis system for unconstrained historic documents" (ParseNet), DOI 10.1007/978-3-030-86331-9_32. [s17]
- `leads/inbox/L-000021-4.json`: `read_paper` Grüning et al. 2018, "READ-BAD: A new dataset and evaluation scheme for baseline detection in archival documents", DOI 10.1109/DAS.2018.38 (definition of the cBAD metric). [s17]
- Not proposed: Quirós and Vidal 2022, "Reading order detection on handwritten documents", DOI 10.1007/s00521-022-06948-5 (source of the OHG/FCR/ABP protocol and of the TBLR and FDTD values), because `leads/inbox/L-000024-2.json` already proposes it. [s17]
- Not proposed: no `download_dataset` lead, because the training corpus is not released and OHG, FCR, ABP and cBAD 2019 are only used here. [s10] [s19]
