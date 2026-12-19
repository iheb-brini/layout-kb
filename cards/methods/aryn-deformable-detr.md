---
id: method/aryn-deformable-detr
type: method
title: Aryn Deformable DETR (DocLayNet)
aliases: ["Aryn/deformable-detr-DocLayNet", "Deformable DETR model trained on DocLayNet", aryn, "Aryn"]
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://huggingface.co/Aryn/deformable-detr-DocLayNet/blob/d5503a90ae08dd43565de6984a5dd7924cad2400/README.md
    where: "s1: model card README at revision d5503a90ae08dd43565de6984a5dd7924cad2400 (read in full 2026-12-19; identical to main): YAML header (license apache-2.0, datasets ds4sd/DocLayNet); heading 'Deformable DETR model trained on DocLayNet' lines 17-21"
  - url: https://huggingface.co/Aryn/deformable-detr-DocLayNet/blob/d5503a90ae08dd43565de6984a5dd7924cad2400/README.md
    where: "s2: sections 'Model description' (lines 23-35) and 'How to use' (lines 42-72)"
  - url: https://huggingface.co/Aryn/deformable-detr-DocLayNet/blob/d5503a90ae08dd43565de6984a5dd7924cad2400/README.md
    where: "s3: section 'Evaluation results', line 76 (the only sentence: 57.1 box mAP on DocLayNet)"
  - url: https://huggingface.co/Aryn/deformable-detr-DocLayNet/blob/d5503a90ae08dd43565de6984a5dd7924cad2400/README.md
    where: "s4: sections 'Training data' and 'BibTeX entry and citation info', lines 78-96 (cites arXiv 2206.01062 and arXiv 2010.04159)"
  - url: https://huggingface.co/Aryn/deformable-detr-DocLayNet/blob/d5503a90ae08dd43565de6984a5dd7924cad2400/config.json
    where: "s5: config.json keys architectures, backbone, d_model, encoder_layers, decoder_layers, encoder_attention_heads, decoder_attention_heads, torch_dtype, encoder_n_points, decoder_n_points, num_feature_levels, num_queries, two_stage, two_stage_num_proposals, with_box_refine, id2label, transformers_version"
  - url: https://huggingface.co/Aryn/deformable-detr-DocLayNet/blob/d5503a90ae08dd43565de6984a5dd7924cad2400/preprocessor_config.json
    where: "s6: preprocessor_config.json keys image_processor_type, size (shortest_edge 800, longest_edge 1333), image_mean, image_std"
  - url: https://huggingface.co/api/models/Aryn/deformable-detr-DocLayNet
    where: "s7: Hub API read 2026-12-19: sha d5503a90ae08dd43565de6984a5dd7924cad2400, createdAt 2024-03-19T00:46:32Z, lastModified 2025-08-08T22:03:22Z, siblings; tree API: model.safetensors 164,653,696 bytes, LFS sha256 e3861d34685d3b36e5f38370597daf98fb2f98a852cfa5c125035057ded06809"
  - url: https://arxiv.org/abs/2010.04159v4
    where: "s8: Deformable DETR paper (read in full 2026-12-19): Sec. 4.1, Sec. 4.2, Sec. 5 Implementation Details, Table 1 p. 8; see paper/arxiv-2010.04159"
  - url: results/results.csv
    where: "s9: rows with method = method/aryn-deformable-detr, re-read by curator L-000411 on 2026-12-19: 14 rows; 13 reproduced (r-0195, r-0196, r-0285..r-0288, r-0604, r-0605, r-0616, r-0617, r-0626, r-1018, r-1019) and 1 reported (r-1816, the model-card 57.1)"
  - url: runs/20261128-experimenter-aryn-deformable-detr-doclaynet/notes.md
    where: "s10: sections 'Known differences', 'Result vs reported', 'Surprises / problems' (predict.py 418.4 s for 4,999 images, 0.0837 s/img, peak GPU memory 9,021 MiB, batch 8, fp32, A100-SXM4-40GB)"
  - url: runs/20261217-experimenter-detectors-same-protocol/notes.md
    where: "s11: item 5 'Speed and memory' table (Aryn 0.365 s/page, 24,964 MB peak, batch 8, M6Doc 2,723 pages, machine load average about 250)"
  - url: runs/20261128-experimenter-aryn-deformable-detr-horae-lsv2-zeroshot/notes.md
    where: "s12: whole file (zero-shot HORAE-LSv2, mapped view)"
  - url: runs/20261128-experimenter-aryn-deformable-detr-textbite-zeroshot/notes.md
    where: "s13: whole file (zero-shot TextBite, mapped view)"
  - url: runs/20261219-experimenter-aryn-deformable-detr-textbite-subset150-zeroshot/notes.md
    where: "s14: whole file (TextBite 150-page seeded subset rescoring)"
  - url: https://huggingface.co/api/models/Aryn/deformable-detr-DocLayNet/commits/main
    where: "s15: commit list read 2026-12-19: 18 commits, first 'initial commit' 2024-03-19, weights added d7e6683c4588 2024-03-19, last d5503a90ae08 2025-08-08 'Update README.md (#6)'"
links: [paper/arxiv-2010.04159, paper/arxiv-2206.01062, paper/arxiv-2005.12872, dataset/doclaynet, dataset/canonical-doclaynet, dataset/m6doc, dataset/d4la, dataset/textbite, dataset/horae-lsv2, metric/coco-map, metric/coco-ap50, metric/coco-map-class-agnostic, method/rtdetrv2, method/docling-heron, code/fundamentalvision-deformable-detr]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A Deformable DETR object detector trained on DocLayNet and released by the Hugging Face organisation Aryn as `Aryn/deformable-detr-DocLayNet`, licence apache-2.0 in the card header. [s1]
- The card describes the training data as DocLayNet "including 80k annotated pages in 11 classes". [s1]
- No paper, report or training recipe from Aryn exists for this checkpoint; the model card is the only defining source, and it cites the Deformable DETR paper and the DocLayNet paper. [s1] [s4]
- The repository was created 2024-03-19 and weights were added the same day; the card was last edited 2025-08-08 (revision d5503a90). [s7] [s15]
- The card says the model can be used in Aryn's serverless "Aryn Partitioning Service". [s1]

## Paradigm
- detection (DETR family: Transformer encoder-decoder with multi-scale deformable attention, set prediction with Hungarian matching). [s2] [s8]

## Inputs / outputs
- Input: a page image, resized by `DeformableDetrImageProcessor` to shortest edge 800 and longest edge 1333; image_mean [0, 0, 0] and image_std [1, 1, 1]. [s6]
- Output: class-labelled axis-aligned boxes with scores, one per object query; config `num_queries` 200. [s5]
- Classes (config `id2label`): N/A (0), Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title, i.e. the 11 DocLayNet classes plus an N/A index 0. [s5]
- The card's example loads it with `AutoImageProcessor` and `DeformableDetrForObjectDetection` from Hugging Face Transformers and keeps detections with score > 0.7. [s2]

## Key idea (≤5 lines)
- Architecture is Deformable DETR (Zhu et al., ICLR 2021): deformable attention attends to a small set of sampling points around a reference point, over multi-scale feature maps without FPN. [s4] [s8]
- Config enables both paper variants: `with_box_refine` true (iterative bounding-box refinement) and `two_stage` true with `two_stage_num_proposals` 200. [s5] [s8]
- Config: backbone resnet50, d_model 256, 6 encoder and 6 decoder layers, 8 heads, 4 feature levels, 4 sampling points in encoder and decoder; saved with transformers 4.36.2. [s5]
- The card's "Model description" text is generic DETR text ("For COCO, the number of object queries is set to 100"); the released config uses 200 queries. [s2] [s5]
- Training schedule, initialisation, augmentation and DocLayNet split used for training are not stated anywhere in the repository. [s1] [s5] [s15]

## Reported results
- The only reported number: "This model achieves 57.1 box mAP on DocLayNet"; split, scorer and IoU range are not named. Merged as reported row r-1816 with split `unstated`. [s3] [s9]
- Reproduced (ours), all from the released weights at revision d5503a90, shortest edge 800 / longest 1333, score threshold 0, top 100 boxes, pycocotools COCOeval bbox: [s9]
  - DocLayNet test (4,999 images): COCO mAP 74.43 pct (r-0195), AP50 90.75 pct (r-0196), class-agnostic mAP 81.14 pct (r-0626). [s9] [s10] [s11]
  - Zero-shot M6Doc test, mapped to DocLayNet classes: mAP 21.94 pct (r-0604); class-agnostic 38.94 pct (r-0605). [s9] [s11]
  - Zero-shot D4LA test, mapped: mAP 16.27 pct (r-0616); class-agnostic 37.91 pct (r-0617). [s9] [s11]
  - Zero-shot HORAE-LSv2 (own manuscript-grouped split, mapped view): mAP 6.82 pct (r-0285), AP50 11.33 pct (r-0286). [s9] [s12]
  - Zero-shot TextBite test (mapped view): mAP 8.07 pct (r-0287), AP50 17.08 pct (r-0288); 150-page seeded subset: mAP 8.65 pct (r-1018), AP50 17.60 pct (r-1019). [s9] [s13] [s14]
- Our DocLayNet test mAP (74.43) is 17.3 points above the card's 57.1; because the card names no split or scorer, no reproduced / not-reproduced verdict is possible, so the card is not marked `reproduced` (it is `verified`: claims checked against sources by curator L-000411). [s3] [s10]
- Results.csv uses `dataset/doclaynet`, which has no card yet (seed lead L-000009); `dataset/canonical-doclaynet` is Docling's filtered DocLayNet subset, a different dataset, not the card for these rows (curator correction, L-000411). [s9]

## Code / weights
- Weights: https://huggingface.co/Aryn/deformable-detr-DocLayNet, `model.safetensors` 164,653,696 bytes, LFS sha256 e3861d34685d3b36e5f38370597daf98fb2f98a852cfa5c125035057ded06809, licence apache-2.0 (card header). [s1] [s7]
- Inference code: Hugging Face Transformers `DeformableDetrForObjectDetection`; no training code is published with the weights. [s2] [s7]
- Reference implementation of the architecture: https://github.com/fundamentalvision/Deformable-DETR (stated in the paper's Abstract); no `code/` card yet; the `check_code` proposal L-000181-1 was marked dead by curator L-000411 (B2 GPU budget exceeded; owner may reopen). [s8]
- Our runs used predictor `experiments/E-B2-02/predict.py` and scorer `experiments/E-B2-02/eval_coco.py`. [s9] [s10]

## Compute
- Params, GPU memory and speed: not stated in the model card. [s1]
- Weights file size 164,653,696 bytes (fp32 per config `torch_dtype` float32). [s5] [s7]
- Paper figure for the R50 two-stage variant on COCO: 40 M params, 173 GFLOPs, 19 FPS on a V100 (Table 1); not measured for this checkpoint. [s8]
- Ours, DocLayNet test, A100-SXM4-40GB, fp32, batch 8: 0.0837 s/img, peak 9,021 MiB whole-GPU memory. [s10]
- Ours, M6Doc test, batch 8, on a heavily loaded machine: 0.365 s/page, peak 24,964 MB. [s11]
