---
id: method/doc-ufcn
type: method
title: "Doc-UFCN (Document U-shaped Fully Convolutional Network)"
aliases: ["Doc-UFCN", "DocUFCN", "docufcn", "doc-ufcn", "Doc UFCN"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2012.14163v2   # s1
    where: "paper/arxiv-2012.14163 (Boillet, Kermorvant, Paquet, ICPR 2020), arXiv PDF v2, read in full 2026-12-19: Abstract and Sec. I contributions paragraph, p. 1"
  - url: https://arxiv.org/pdf/2012.14163v2   # s2
    where: "Sec. III-B 'Description of Doc-UFCN' (p. 2 and p. 4, items 1-3) and Fig. 2c, p. 3"
  - url: https://arxiv.org/pdf/2012.14163v2   # s3
    where: "Sec. III-C 'Implementation details' items 1-5, p. 4"
  - url: https://arxiv.org/pdf/2012.14163v2   # s4
    where: "Sec. V-A 'Training', p. 5"
  - url: https://arxiv.org/pdf/2012.14163v2   # s5
    where: "Sec. V-B 'Results', Table II and Table III with footnote 1, p. 5"
  - url: https://arxiv.org/pdf/2012.14163v2   # s6
    where: "Sec. V-C 'Pre-training', Tables IV and V, p. 6"
  - url: https://arxiv.org/pdf/2012.14163v2   # s7
    where: "Sec. VI-C 'Dilation' and Table VII, Fig. 5, p. 7; Sec. VI-E 'Input image size', p. 8"
  - url: https://gitlab.teklia.com/dla/doc-ufcn/-/blob/main/README.md   # s8
    where: "Official library README, branch main, fetched 2026-12-19 via the GitLab API: line 3 (public implementation of Doc-UFCN from this paper, by the original authors at Teklia); lines 473-485 (citation boillet2020)"
  - url: https://gitlab.teklia.com/api/v4/projects/128?license=true   # s9
    where: "GitLab API record of dla/doc-ufcn, fetched 2026-12-19: licence bsd-3-clause; latest commit on main d1441add 2026-02-17 'Version 0.2.0rc6'"
  - url: https://pypi.org/pypi/doc-ufcn/json   # s10
    where: "PyPI JSON for doc-ufcn, fetched 2026-12-19: info.version 0.1.9 (uploaded 2023-11-13T13:29:43), requires_python '>= 3.10, < 3.11', author Mélodie Boillet, project_urls Source https://gitlab.teklia.com/dla/doc-ufcn/; 27 releases"
  - url: https://huggingface.co/api/models/Teklia/doc-ufcn-generic-historical-line   # s11
    where: "Hugging Face API record, fetched 2026-12-19: sha 3338539ef366fa0d963e87de675bc431183a7c80, cardData.license mit, lastModified 2024-09-10, files .gitattributes, README.md, model.pth, parameters.yml"
  - url: results/results.csv   # s12
    where: "This repository, results/results.csv as of 2026-12-19: the 11 rows whose method column is method/doc-ufcn (r-0401 to r-0408, r-0545, r-0550, r-0577), all kind reproduced, columns dataset, metric, value, conditions, source"
  - url: runs/20261211-experimenter-docufcn-arams-zeroshot/config.yaml   # s13
    where: "This repository, run config of E-B3-06: lines 6-7 (method_description 'doc-ufcn 0.1.9, generic-historical-line, min_cc 50'; weights 'HF Teklia/doc-ufcn-generic-historical-line@3338539ef366 (MIT)')"
  - url: experiments/E-B3-06/README.md   # s14
    where: "This repository, E-B3-06 run pack README: line 93 (Doc-UFCN entry: input resized to 768 px, torch 2.1.0+cu121, Python 3.10 only); line 103 (model card lists 10 historical training datasets, none named Arabic)"
  - url: https://arxiv.org/pdf/2012.14163v2   # s15
    where: "Sec. IV 'Data' item 3) READ-BAD, p. 5 (labels = bounding boxes of the TextLine objects)"
links: [paper/arxiv-2012.14163, dataset/balsac, dataset/horae, dataset/read-bad, dataset/diva-hisdb, dataset/arams-28k, dataset/badam, dataset/muharaf, dataset/rasm-2018, dataset/vml-ahte, dataset/vml-moc, dataset/agapet, dataset/transcriboquest-2025, dataset/openiti-makhzan, metric/pixel-iou, metric/precision, metric/recall, metric/f-measure, metric/cbad-f-value, metric/line-iou, metric/line-f-measure, method/kraken-blla]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A U-shaped fully convolutional network for text-line detection in historical documents, introduced in `paper/arxiv-2012.14163` (Boillet, Kermorvant, Paquet, ICPR 2020). [s1]
- It is trained from scratch on document images; it has no part pre-trained on natural-scene images. [s1]
- It labels each pixel with a class; text lines are the connected components of the thresholded line map. [s1] [s3]
- The authors' company Teklia publishes it as the Python library `doc-ufcn`. [s8] [s10]

## Paradigm
- other: semantic segmentation (pixel classification with a fully convolutional encoder-decoder), followed by thresholding and connected-component filtering. [s1] [s3]

## Inputs / outputs
- Input: a page image, resized to 384x384 px with padding in the paper; the network accepts variable input sizes as it has no dense layer. [s2] [s3]
- Output: c probability maps at input resolution (c = number of classes), then a binary map per class after post-processing. [s2] [s3]
- In the paper the classes are background and text line; READ-BAD lines are learned as bounding boxes of the PAGE `TextLine` objects, so the output is line regions, not baselines. [s5] [s15]

## Key idea (≤5 lines)
- Encoder: 4 dilated blocks, each of 5 successive 3x3 dilated convolutions with rates 1, 2, 4, 8, 16 (32, 64, 128, 256 filters), max pooling after the first three. [s2] [s3]
- Decoder: 3 blocks of a 3x3 convolution and a 2x2 transposed convolution (128, 64, 32 filters), with encoder features concatenated in; a last 3x3 convolution and softmax. [s2] [s3]
- Batch Normalization, ReLU and Dropout follow every convolution. [s3]
- Successive dilations give a receptive field of about 1000 px against 200 px with standard convolutions. [s7]
- Post-processing: keep pixels with confidence above t = 0.7, remove connected components under min_cc = 50 pixels. [s3] [s4]

## Reported results
- 60 reported rows from the source paper in `results/inbox/L-000185.csv` (result ids not yet assigned by the curator). [s5] [s6]
- They cover Balsac, Horae, READ-BAD Simple and Complex, and DIVA-HisDB, with pixel-level IoU, precision, recall and F1 for the text-line class. [s5] [s6]
- Three settings: trained per dataset (Table II), pre-trained on the five sets mixed (Table IV, top), and that model fine-tuned per dataset (Table IV, bottom). [s5] [s6]
- Example, Table II F1 (%): Balsac 91.11, Horae 84.93, READ-Simple 76.66, READ-Complex 73.16, DIVA-HisDB 86.09. [s5]

### Reproduced in this repository
- 11 reproduced rows, all zero-shot (no training on the target data) from experiment E-B3-06, using `doc-ufcn` 0.1.9 with the Teklia `generic-historical-line` weights and min_cc 50. [s12] [s13]
- These runs use a later released model, not the ICPR 2020 models, and Arabic-script datasets the paper did not test; they reproduce no number of the paper. [s12] [s13]
- cBAD F-value (fraction), with baselines derived from predicted polygons by the lower-quarter rule: [s12]
  - `dataset/arams-28k` test 0.8079 (r-0401); also line IoU 0.1871 (r-0402) and line F-measure 0.2331 (r-0403). [s12]
  - `dataset/badam` test 0.6337 (r-0404). [s12]
  - `dataset/muharaf` test 0.5149 (r-0405). [s12]
  - `dataset/rasm-2018` test 0.7213 (r-0406). [s12]
  - `dataset/vml-ahte` test 0.7924 (r-0407). [s12]
  - `dataset/vml-moc` test 0.4409 (r-0408). [s12]
  - `dataset/agapet` test 0.8673 (r-0545). [s12]
  - `dataset/transcriboquest-2025` test 0.6406 (r-0550). [s12]
  - `dataset/openiti-makhzan` test 0.6979 (r-0577). [s12]
- The run pack resizes inputs to 768 px for this model and notes that its model card lists 10 historical training sets, none named Arabic. [s14]

## Code / weights
- Official library: https://gitlab.teklia.com/dla/doc-ufcn (BSD 3-Clause; latest commit 2026-02-17, "Version 0.2.0rc6"). No `code/` card yet; a check_code lead is proposed. [s8] [s9]
- PyPI package `doc-ufcn`, latest release 0.1.9 (2023-11-13), Python 3.10 only. [s10]
- Weights used here: Hugging Face `Teklia/doc-ufcn-generic-historical-line` at revision 3338539e, licence MIT. [s11] [s13]
- The ICPR 2020 paper itself gives no code or weights link. [s1]

## Compute
- 4.1M parameters, against 32.8M for dhSegment (9.36M of them fully trained). [s5]
- Prediction time on a GeForce RTX 2070 8G: 0.41 s (Balsac) to 0.97 s (Horae) per image, 7.20 to 16.13 times faster than dhSegment (Table III). [s5]
- Training in the paper: at most 200 epochs, batch 4, Adam lr 5e-3, early stopping; GPU hours not stated. [s4]
