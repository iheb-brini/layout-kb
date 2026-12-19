---
id: paper/arxiv-1505.04597
type: paper
title: "U-Net: Convolutional Networks for Biomedical Image Segmentation"
aliases: ["U-Net", "u-net", "Ronneberger et al. 2015"]
blocks: [B3, B7]
status: found
scope: unsure
sources:
  - url: https://arxiv.org/abs/1505.04597v1
    where: "s1: arXiv PDF v1 (18 May 2015, 8 pages, read in full 2026-12-19): Abstract p. 1; Sec. 1 p. 1-4 with Fig. 1 p. 2 and Fig. 2 p. 3; Sec. 2 p. 4; Sec. 3 p. 4-5 with Eq. 1-2 and Fig. 3 p. 5; Sec. 3.1 p. 5-6; Sec. 4 p. 6-7 with Table 1 p. 6 and Table 2 p. 7; Sec. 5 p. 7-8 with footnote 4 p. 8"
  - url: https://export.arxiv.org/api/query?id_list=1505.04597
    where: "s2: arXiv API record, queried 2026-12-19: title 'U-Net: Convolutional Networks for Biomedical Image Segmentation'; authors Olaf Ronneberger, Philipp Fischer, Thomas Brox; published 2015-05-18; only version v1; comment 'conditionally accepted at MICCAI 2015'"
  - url: https://github.com/qubvel-org/segmentation_models.pytorch/blob/420ce84b0c2df0286fa9bb2bd1499eea625c9b33/segmentation_models_pytorch/decoders/unet/model.py
    where: "s3: segmentation_models_pytorch tag v0.5.0 (commit 420ce84b), class Unet docstring, lines 98-99 ('.. _Unet: https://arxiv.org/abs/1505.04597')"
links:
  - method/unet-resnet34-smp
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Introduces the u-net: a fully convolutional network with a contracting path for context and a symmetric expanding path for precise localisation (Abstract, p. 1; Sec. 1, p. 2-3). [s1]
- Feature maps from the contracting path are cropped and concatenated into the expanding path ("copy and crop", Fig. 1, p. 2). [s1]
- Trained end-to-end from very few annotated images, with heavy elastic-deformation augmentation (Abstract, p. 1; Sec. 3.1, p. 5-6). [s1]
- Evaluated on biomedical data only: ISBI 2012 EM neuronal-structure segmentation and two ISBI 2015 cell-tracking light-microscopy sets (Sec. 4, p. 6-7). [s1]
- Authors: Olaf Ronneberger, Philipp Fischer, Thomas Brox (University of Freiburg); arXiv comment says "conditionally accepted at MICCAI 2015". [s1] [s2]

## Task(s) addressed
- Per-pixel semantic segmentation (a class label for each pixel) of biomedical images (Sec. 1, p. 1). [s1]
- The paper contains no document images. Scope is set to `unsure`: the architecture is used in this knowledge base for pixel-level region segmentation (B7, DIVA-HisDB) and text-line masks (B3), through `method/unet-resnet34-smp`. The curator decides. [s1]

## Method
- Linked method card: `method/unet-resnet34-smp`. That card describes a later library variant (ResNet-34 encoder, padded convolutions), not this paper's exact network. [s1]
- Contracting path: repeated pairs of unpadded 3x3 convolutions, each followed by ReLU, then 2x2 max pooling with stride 2; feature channels double at each downsampling step (Sec. 2, p. 4). [s1]
- Expanding path: each step upsamples the feature map, applies a 2x2 "up-convolution" that halves the channels, concatenates the cropped feature map from the contracting path, then applies two 3x3 convolutions with ReLU (Sec. 2, p. 4). [s1]
- Output: a final 1x1 convolution maps each 64-component feature vector to the number of classes; 23 convolutional layers in total; no fully connected layers (Sec. 2, p. 4; Sec. 1, p. 3). [s1]
- Example sizes in Fig. 1: input tile 572x572, output map 388x388, channels 64-128-256-512-1024, lowest resolution 32x32 (Fig. 1, p. 2). [s1]
- Only the valid part of each convolution is used, so the output covers only pixels whose full context is in the input. Large images are segmented with an overlap-tile strategy, and missing border context is extrapolated by mirroring (Sec. 1, p. 3; Fig. 2, p. 3). [s1]
- The input tile size must be chosen so that every 2x2 max pooling sees an even x- and y-size (Sec. 2, p. 4). [s1]
- Loss: pixel-wise soft-max over the final feature map with a weighted cross-entropy E = sum over x of w(x) log(p_l(x)(x)) (Sec. 3, Eq. 1, p. 4-5). [s1]
- Weight map: w(x) = w_c(x) + w0 * exp(-(d1(x) + d2(x))^2 / (2 sigma^2)), where w_c balances class frequencies and d1, d2 are the distances to the nearest and second-nearest cell border; w0 = 10, sigma about 5 pixels (Sec. 3, Eq. 2, p. 5). [s1]
- Training: SGD in Caffe, batch of a single image with large input tiles, momentum 0.99 (Sec. 3, p. 4). [s1]
- Initialisation: Gaussian weights with standard deviation sqrt(2/N), N = number of incoming nodes of one neuron (Sec. 3, p. 5). [s1]
- Augmentation: shifts, rotations, gray-value variations, and random elastic deformations from displacement vectors on a coarse 3x3 grid (Gaussian, 10 px standard deviation), interpolated bicubically per pixel; drop-out layers at the end of the contracting path (Sec. 3.1, p. 5-6). [s1]

## Datasets used
- ISBI 2012 EM segmentation challenge: 30 training images of 512x512 pixels (serial-section transmission EM, Drosophila first-instar larva ventral nerve cord); the test labels are secret and scored by the organisers (Sec. 4, p. 6). [s1]
- ISBI cell tracking challenge 2015, "PhC-U373": 35 partially annotated training images (phase contrast) (Sec. 4, p. 7). [s1]
- ISBI cell tracking challenge 2015, "DIC-HeLa": 20 partially annotated training images (DIC microscopy) (Sec. 4, p. 7). [s1]
- None of these is a document dataset. No dataset cards were written (out of scope, HANDOVER section 2). [s1]

## Reported results
Not copied to `results/inbox/`: the datasets are biomedical and out of scope (HANDOVER section 2). The numbers are listed here for completeness. [s1]

| Dataset | Metric | u-net value | Where |
| --- | --- | --- | --- |
| ISBI 2012 EM (ranking of 6 March 2015) | warping error | 0.000353 | Table 1, p. 6 [s1] |
| ISBI 2012 EM | Rand error | 0.0382 | Table 1, p. 6 [s1] |
| ISBI 2012 EM | pixel error | 0.0611 | Table 1, p. 6 [s1] |
| PhC-U373 | IOU | 0.9203 | Table 2, p. 7 [s1] |
| DIC-HeLa | IOU | 0.7756 | Table 2, p. 7 [s1] |

- The EM result averages over 7 rotated versions of the input and uses no further pre- or post-processing (Sec. 4, p. 6). [s1]
- Speed: segmentation of a 512x512 image takes "less than a second on a recent GPU" (Abstract, p. 1). [s1]
- Training time: 10 hours on an NVidia Titan GPU (6 GB) (Sec. 5, p. 8). [s1]

## Code and weights
- The authors' Caffe-based implementation and trained networks were announced at http://lmb.informatik.uni-freiburg.de/people/ronneber/u-net (Abstract, p. 1; footnote 4, p. 8). I did not open this page, and no licence was read. [s1]
- The implementation our runs use is the third-party `segmentation_models_pytorch` library; see `method/unet-resnet34-smp`. Its `Unet` class names this paper as its reference. [s3]

## Limitations stated by authors
- The paper has no limitations section. It names two drawbacks of the earlier sliding-window approach (redundant per-patch computation, and a trade-off between context and localisation) that the u-net is meant to remove (Sec. 1, p. 2). [s1]
- Tiling is needed for large images because "otherwise the resolution would be limited by the GPU memory" (Sec. 1, p. 3). [s1]

## Leads raised
- `leads/inbox/L-000158-1.json`: `check_code` for `code/qubvel-org-segmentation-models-pytorch`, the library behind `method/unet-resnet34-smp`. [s1]
- No `chase_refs`: this is neither a layout survey nor a layout seed or benchmark. [s1]
