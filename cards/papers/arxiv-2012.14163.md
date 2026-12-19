---
id: paper/arxiv-2012.14163
type: paper
title: "Multiple Document Datasets Pre-training Improves Text Line Detection With Deep Neural Networks"
aliases: ["Doc-UFCN paper", "Boillet et al. 2020 (ICPR)", "boillet2020", "doi:10.1109/ICPR48806.2021.9412447"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://export.arxiv.org/api/query?id_list=2012.14163   # s1
    where: "arXiv API record, queried 2026-12-19: title as above; authors Mélodie Boillet, Christopher Kermorvant, Thierry Paquet; published 2020-12-28; latest version v2; journal_ref '2020 25th International Conference on Pattern Recognition (ICPR)'; arxiv:doi 10.1109/ICPR48806.2021.9412447"
  - url: https://arxiv.org/pdf/2012.14163v2   # s2
    where: "arXiv PDF v2 (29 Mar 2021, 8 pages, read in full 2026-12-19): p. 1 Abstract and Sec. I 'Introduction' (contributions paragraph); affiliations LITIS Université de Rouen-Normandie and TEKLIA, Paris"
  - url: https://arxiv.org/pdf/2012.14163v2   # s3
    where: "Sec. II 'Related works', pp. 1-2"
  - url: https://arxiv.org/pdf/2012.14163v2   # s4
    where: "Sec. III-A 'Comparison of architectures' and III-B 'Description of Doc-UFCN', p. 2 (incl. footnote 1 dhSegment repository); Fig. 2a-2c, p. 3; Sec. III-B 1)-3), p. 4"
  - url: https://arxiv.org/pdf/2012.14163v2   # s5
    where: "Sec. III-C 'Implementation details' 1)-5), p. 4"
  - url: https://arxiv.org/pdf/2012.14163v2   # s6
    where: "Sec. IV 'Data' 1)-2) and Table I, p. 4; Sec. IV 3)-4), p. 5"
  - url: https://arxiv.org/pdf/2012.14163v2   # s7
    where: "Sec. V-A 'Training', p. 5"
  - url: https://arxiv.org/pdf/2012.14163v2   # s8
    where: "Sec. V-B 'Results', Table II and Table III with footnote 1, p. 5"
  - url: https://arxiv.org/pdf/2012.14163v2   # s9
    where: "Sec. V-C 'Pre-training', Table IV, Table V and Fig. 4, p. 6"
  - url: https://arxiv.org/pdf/2012.14163v2   # s10
    where: "Sec. VI 'Ablation study' A-E, Tables VI-IX and Fig. 5, pp. 6-8"
  - url: https://arxiv.org/pdf/2012.14163v2   # s11
    where: "Sec. VII 'Conclusion', p. 8"
  - url: https://gitlab.teklia.com/dla/doc-ufcn/-/blob/main/README.md   # s12
    where: "Official library README, branch main, fetched 2026-12-19 through the GitLab API (projects/128/repository/files/README.md/raw): line 3 (public implementation of Doc-UFCN 'presented in the paper' with this title, 'developed by the original authors from Teklia'); lines 473-485 'Cite us!' (BibTeX boillet2020, ICPR 2020, DOI 10.1109/ICPR48806.2021.9412447)"
  - url: https://gitlab.teklia.com/api/v4/projects/128?license=true   # s13
    where: "GitLab API project record for dla/doc-ufcn, fetched 2026-12-19: licence key bsd-3-clause; created 2023-08-01; latest commit on main d1441add, 2026-02-17, title 'Version 0.2.0rc6' (projects/128/repository/commits?per_page=1)"
links: [method/doc-ufcn, dataset/balsac, dataset/horae, dataset/read-bad, dataset/diva-hisdb, metric/pixel-iou, metric/precision, metric/recall, metric/f-measure, paper/arxiv-1712.01656, paper/arxiv-1505.04597]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Introduces Doc-UFCN, a U-shaped fully convolutional network for text-line detection in historical documents, trained from scratch with no ImageNet pre-training. [s2]
- Treats line segmentation as pixel-wise classification; the model outputs a pixel labelling of the input image. [s2]
- Compares Doc-UFCN with dhSegment trained by the authors in the same conditions on Balsac, Horae, READ-BAD (Simple, Complex) and DIVA-HisDB. [s7] [s8]
- Shows that pre-training on a mix of the five document sets (the "Multiple document dataset") raises Doc-UFCN's scores, mostly on the READ subsets. [s9]
- Published at ICPR 2020 (DOI 10.1109/ICPR48806.2021.9412447); arXiv v2 dated 29 Mar 2021. [s1] [s2]

## Task(s) addressed
- B3: text-line segmentation (detection of text-line regions as pixel masks, not baselines) on historical pages. [s2] [s6]
- Labels for READ-BAD are the bounding boxes of the PAGE `TextLine` objects, not its baselines. [s6]
- The authors frame the task as one case of layout analysis and list act segmentation (Balsac) and Horae layout analysis as future work. [s2] [s11]

## Method
- `method/doc-ufcn`: encoder of 4 dilated blocks (5 successive 3x3 dilated convolutions, rates 1, 2, 4, 8, 16; 32, 64, 128, 256 filters), max pooling after each block except the last. [s4] [s5]
- Decoder of 3 blocks (3x3 convolution then 2x2 transposed convolution, stride 2; 128, 64, 32 filters) with encoder features concatenated in; final 3x3 convolution to c class maps, then softmax. [s4] [s5]
- Every convolution is followed by Batch Normalization, ReLU and Dropout. [s5]
- Built from the core of Yang et al.'s multimodal FCN with the text-embedding bridge and the reconstruction decoder removed; unpooling replaced by transposed convolutions following Mechi et al. [s3] [s4]
- Post-processing as in dhSegment: keep pixels with confidence above t, drop connected components under min_cc pixels; chosen values t = 0.7 and min_cc = 50. [s5] [s7]
- Training: PyTorch, Adam, initial learning rate 5e-3, cross-entropy loss, Glorot initialisation, batch 4, dropout 0.4, at most 200 epochs with early stopping, model with lowest validation loss kept. [s7]
- Inputs resized to 384x384 px with padding to keep the aspect ratio. [s5]
- Baseline: dhSegment (ResNet-50 encoder pre-trained on ImageNet), trained on the same splits for at most 60 epochs on 400x400 px patches, learning rate 5e-5, same post-processing. [s7]

## Datasets used
| Dataset | Pages | Lines | Split used (train / val / test pages) | Source |
| --- | --- | --- | --- | --- |
| `dataset/balsac` | 913 (74 registers) | 46,159 | 730 / 92 / 91 | [s6] [s9] |
| `dataset/horae` (paper ref. [16]) | 557 (500 manuscripts) | 12,431 | 510 / 17 / 30 | [s6] [s9] |
| `dataset/read-bad` Simple | 486 for both subsets (9 archives) | 28,066 for both subsets | 172 / 22 / 22 | [s6] [s9] |
| `dataset/read-bad` Complex | (see above) | (see above) | 216 / 27 / 27 | [s6] [s9] |
| `dataset/diva-hisdb` | 120 (3 manuscripts) | 11,933 | 60 / 30 / 30 | [s6] [s9] |
- The split table (Table V) is given for the mixed "Multiple document dataset": 1,688 train, 188 validation, 200 test pages, 98,589 lines in total. [s9]
- The paper's READ-BAD set has 486 pages while it describes READ-BAD as 2,036 images; which 486 pages were used is not stated. [s6]

## Reported results
- Pixel-level mean IoU, precision, recall and F1 for the text-line class only (background not counted), with dhSegment predictions resized to 384x384 px before scoring. [s8]
- 60 Doc-UFCN rows written to `results/inbox/L-000185.csv`: Table II (trained per dataset, 20 rows) and Table IV (Multiple-document pre-training with and without fine-tuning, 40 rows). [s8] [s9]
- Table II, Doc-UFCN F1 (%): Balsac 91.11, Horae 84.93, READ-Simple 76.66, READ-Complex 73.16, DIVA-HisDB 86.09; dhSegment: 84.81, 82.32, 77.25, 69.27, 85.19. [s8]
- Table IV, Doc-UFCN pre-trained on the mixed set, F1 (%): Balsac 91.75, Horae 88.62, READ-Simple 79.45, READ-Complex 78.30, DIVA-HisDB 85.44; after fine-tuning on Balsac, 92.24. [s9]
- For Horae, READ-Simple, READ-Complex and DIVA-HisDB, fine-tuning gave no better model than the pre-trained one (fine-tuned rows equal or, for Horae, lower). [s9]
- Model size: 4.1M parameters for Doc-UFCN against 32.8M for dhSegment, of which 9.36M are fully trained. [s8]
- Prediction time on a GeForce RTX 2070 8G: Doc-UFCN 0.41 to 0.97 s per image, dhSegment 2.95 to 12.90 s per image; ratios 7.20 to 16.13 (Table III). [s8]
- Ablations on Batch Normalization, dropout placement, dilation rates (Balsac), training-set size (Balsac subsets of 90, 182, 365, 731 images) and input size (768x768 px on Balsac and DIVA-HisDB) are in Tables VI-IX; not written as result rows. [s10]
- Dilated blocks give a receptive field of about 1000 pixels instead of 200 with standard convolutions (Sec. VI-C, Fig. 5). [s10]
- dhSegment rows of Tables II and IV were not written as result rows (no `method/dhsegment` card yet). [s8] [s9]

## Code and weights
- The paper gives no code link; dhSegment's repository is linked in footnote 1. [s4]
- Official library by the authors' company Teklia: https://gitlab.teklia.com/dla/doc-ufcn, which names this paper as the source of Doc-UFCN. [s12]
- Licence BSD 3-Clause per the GitLab API; latest commit 2026-02-17 ("Version 0.2.0rc6"). [s13]
- Weights and repository details are on `method/doc-ufcn`. [s12]

## Limitations stated by authors
- Doc-UFCN "lacks in precision": it sometimes labels background pixels as text line; recall is higher than dhSegment's. [s9]
- The gain from mixed-dataset pre-training is smaller on Balsac (43 % of the mixed set) and on DIVA-HisDB (little training data, complex pages). [s9]
- Larger inputs (768x768 px) improve results a little, more on Balsac (731 training images) than on DIVA-HisDB (60). [s10]

## Leads raised
- `leads/inbox/L-000185-1.json`: check_code for the official library `code/teklia-doc-ufcn`. [s12]
- `leads/inbox/L-000185-2.json`: read_paper for dhSegment, the baseline (arXiv 1804.10371, resolved through the arXiv API). [s3]
- `leads/inbox/L-000185-3.json`: read_paper for Yang et al. 2017, the base architecture (paper ref. [13], arXiv abs/1706.02337 as printed in the reference list). [s3]

## Open questions
- Table VI's "BN + Drop2" row for Balsac (IoU 84.33, F 91.42) does not match Table II's Balsac row (IoU 83.79, F 91.11), which equals Table VII's [1, 2, 4, 8, 16] row; the paper does not explain the difference.
- Whether page scores are averaged per page or pooled over pixels is not stated; the paper cites Alberti et al.'s evaluation tool (ref. [19], `paper/arxiv-1712.01656`) but does not say it used it.
- Table II does not name the split it reports on; Table V's test split is assumed by the reader, not stated.
- Balsac access and licence are not given in the paper.
