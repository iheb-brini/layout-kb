---
id: method/docling-heron
type: method
title: "Docling layout models: heron, heron-101, egret-m, egret-l, egret-x"
aliases: [heron, heron-101, egret-m, egret-l, egret-x, old-docling, docling-layout-heron, docling-layout-heron-101, docling-layout-egret-medium, docling-layout-egret-large, docling-layout-egret-xlarge, docling-layout-old]
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2509.11720v1            # s1
    where: "Table 2 and caption, p. 3"
  - url: https://arxiv.org/abs/2509.11720v1            # s2
    where: "Section 'Object Detectors' (sections are unnumbered), text, pp. 2-3"
  - url: https://arxiv.org/abs/2509.11720v1            # s3
    where: "Section 'Data', text, pp. 1-2; Table 1, p. 2"
  - url: https://arxiv.org/abs/2509.11720v1            # s4
    where: "Section 'Evaluation Methods', p. 3"
  - url: https://arxiv.org/abs/2509.11720v1            # s5
    where: "Table 3 and caption, p. 4"
  - url: https://arxiv.org/abs/2509.11720v1            # s6
    where: "Section 'Results', text, pp. 3-5; Table 4, p. 5"
  - url: https://arxiv.org/abs/2509.11720v1            # s7
    where: "Table 5 and caption, p. 9"
  - url: https://arxiv.org/abs/2509.11720v1            # s8
    where: "Abstract and Figure 1 caption, p. 1; Section 'Conclusion', p. 5"
  - url: https://huggingface.co/docling-project/docling-layout-heron   # s9
    where: "model card README.md at revision 8f39ad3c0b4c58e9c2d2c84a38465abf757272d8: front matter 'license: apache-2.0'; section 'Inference code example' (classes_map, model and processor classes)"
  - url: https://huggingface.co/docling-project/docling-layout-heron/raw/8f39ad3c0b4c58e9c2d2c84a38465abf757272d8/preprocessor_config.json   # s10
    where: "keys size, do_resize, do_rescale, rescale_factor, do_normalize, do_pad, image_processor_type"
  - url: https://huggingface.co/docling-project/docling-layout-heron/raw/8f39ad3c0b4c58e9c2d2c84a38465abf757272d8/config.json   # s11
    where: "keys architectures, model_type, num_queries, id2label, backbone_config.depths, transformers_version"
  - url: https://huggingface.co/api/models?author=docling-project&search=layout   # s12
    where: "JSON list read 2026-11-28: 7 repos (docling-layout-heron, -heron-101, -egret-medium, -egret-large, -egret-xlarge, -old, -heron-onnx), each with tag 'license:apache-2.0'"
  - url: https://huggingface.co/api/models/docling-project/docling-layout-heron-101   # s13
    where: "field config.architectures, read 2026-11-28; the same field was read at the sibling URLs .../docling-layout-egret-medium, -egret-large, -egret-xlarge and -old"
  - url: https://api.github.com/repos/docling-project/docling   # s14
    where: "field license.spdx_id = 'MIT', read 2026-11-28; directory listing https://api.github.com/repos/docling-project/docling/contents/docling/utils contains 'layout_postprocessor.py'"
  - url: https://arxiv.org/html/2509.11720v1           # s15
    where: "whole text searched 2026-11-28 for 'held out', 'held-out', 'train split', 'training split', 'training set', 'pycocotools', 'COCOeval', 'input size', 'memory', 'VRAM', 'training time', 'ImageNet': 0 occurrences each"
links: [paper/arxiv-2509.11720, dataset/canonical-doclaynet, dataset/doclaynet, dataset/doclaynet-v2, dataset/wordscape, metric/coco-map, metric/coco-ap50, method/rt-detr, method/rtdetrv2, method/d-fine, code/docling-project-docling, code/docling-project-docling-eval]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A family of page-layout object detectors for the Docling document-conversion pipeline: heron and heron-101 (RT-DETRv2), egret-m, egret-l and egret-x (D-FINE); the paper also scores the previous Docling model, old-docling (RT-DETRv1). [s1]
- "Docling v2.50.0 uses heron as the default layout model." [s1]
- All predict the same 17 "canonical" layout classes. [s3]
- All are trained on one corpus of 150,000 single-page documents built from a filtered DocLayNet, the proprietary DocLayNet-v2 and WordScape documents. [s3]

## Paradigm
- detection (Transformer-based real-time object detectors of the DETR family); the models take PNG page images, with no text or layout-language input to the detector. [s2] [s4]

## Inputs / outputs
- Input: one page image; in the paper's evaluation "the image input to all models were PNG images". [s4]
- The released heron image processor (`RTDetrImageProcessor`) resizes to 640x640, rescales by 1/255, and applies no normalisation and no padding. [s10]
- Output: bounding boxes, each with a class label and a confidence score. [s4]
- Label ids of the released heron checkpoint: 0 Caption, 1 Footnote, 2 Formula, 3 List-item, 4 Page-footer, 5 Page-header, 6 Picture, 7 Section-header, 8 Table, 9 Text, 10 Title, 11 Document Index, 12 Code, 13 Checkbox-Selected, 14 Checkbox-Unselected, 15 Form, 16 Key-Value Region. [s9]
- Ids 0-10 are the 11 classes DocLayNet has; ids 11-16 are the six classes the paper calls "delta" classes, absent from DocLayNet. [s3]
- The released heron config has `num_queries: 300` and `architectures: [RTDetrV2ForObjectDetection]`. [s11]
- Optional Docling post-processing takes the boxes plus the PDF's native text cells and removes overlaps; a regular element that overlaps a "special" element is assigned to it as a child, and "Form" and "Key Value Region" boxes are expanded to enclose their children. [s4]

## Key idea (≤5 lines)
- Use only permissively licensed real-time detectors (RT-DETRv1/v2 with ResNet-50/101, D-FINE with HGNet-V2), train them with their native code on a unified 17-class corpus, then convert the checkpoints to safetensors for Hugging Face Transformers inference. [s2]
- Make the 11-class DocLayNet usable for 17-class training by dropping every page that a helper detector flags (confidence threshold 0.3) as likely to contain one of the six missing classes; the remainder is "canonical-DocLayNet". [s3]
- Report accuracy under three settings (all boxes, score > 0.5, Docling post-processing) and two tools (COCO-tools, docling-eval), and show that the settings that look better to a reader score lower mAP. [s6]

## Reported results
- Rows r-0043 to r-0054 of `results/results.csv` (12 reported rows, all from Table 3); all carry `method/docling-heron` with the variant named first in `conditions`. [s5]
- All are test-split values scored with "COCO-tools" (Table 3), which the paper cites as the COCO-Tools package (Blumenfeld et al. 2014); no version and no pycocotools/COCOeval name are given. [s4] [s15]
- heron, original DocLayNet test split: mAP-50:95 0.699 and AP-50 0.859 with all boxes; 0.660 with score > 0.5; 0.564 after Docling post-processing. [s5]
- heron-101, canonical-DocLayNet test split, all boxes: mAP-50:95 0.780 (the "78% mAP" of the abstract). [s5] [s8]
- Whether pages of the original DocLayNet test split were excluded from training is not stated in the paper. [s15]
- Training recipe: RT-DETRv2 models 72 epochs, learning rate 1e-4, AdamW, weight decay 1e-4; D-FINE models 132/80/80 epochs (m/l/x); training images resized to 640x640. [s2]

## Code / weights
- Weights: https://huggingface.co/docling-project/docling-layout-heron (default model), licence `apache-2.0` per the model card front matter; loaded with `RTDetrV2ForObjectDetection` and `RTDetrImageProcessor` from Hugging Face Transformers. [s9]
- Sibling weight repos under `docling-project` on the Hub, each tagged `license:apache-2.0`: `docling-layout-heron-101`, `docling-layout-egret-medium`, `docling-layout-egret-large`, `docling-layout-egret-xlarge`, `docling-layout-old`, `docling-layout-heron-onnx`. [s12]
- Architectures recorded in the repos' configs: heron-101 `RTDetrV2ForObjectDetection`; egret-medium/-large/-xlarge `DFineForObjectDetection`; old `RTDetrForObjectDetection`. [s13]
- Pipeline code with the post-processing: https://github.com/docling-project/docling (licence MIT; file `docling/utils/layout_postprocessor.py` exists). Proposed card: `code/docling-project-docling` (lead `leads/inbox/L-000017-1.json`). [s14]
- The abstract says "All trained checkpoints, code, and documentation are released under a permissive license on HuggingFace"; the paper names no training-code repository or training-data release, and says the models were trained with the detectors' "native code implementations". [s2] [s8]

## Compute
- Parameters (millions): egret-m 19.5, egret-l 31.2, egret-x 62.7, old-docling 42.9, heron 42.9, heron-101 76.7. [s1]
- Runtime is seconds per image, amortised over the DocLayNet test split, excluding I/O. [s6]
- Nvidia A100 80GB, batch size 200, mean s/image: egret-m 0.024, egret-l 0.026, egret-x 0.031, old-docling 0.028, heron 0.031, heron-101 0.028. [s7]
- Nvidia A100 80GB, batch size 100, mean s/image: egret-m 0.024, egret-l 0.027, egret-x 0.030, old-docling 0.025, heron 0.030, heron-101 0.174. [s7]
- CPU AMD EPYC 7763 with 4 threads, batch size 32, mean s/image: egret-m 0.334, egret-l 0.472, egret-x 0.808, old-docling 0.603, heron 0.643, heron-101 0.988. [s7]
- Apple M3 Max (MPS), batch size 50, mean s/image: egret-m 0.033, egret-l 0.040, egret-x 0.094, old-docling 0.072, heron 0.044, heron-101 0.062. [s7]
- GPU memory, training hardware and training time: not stated. [s15]
