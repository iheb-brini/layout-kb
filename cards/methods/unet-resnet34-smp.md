---
id: method/unet-resnet34-smp
type: method
title: "U-Net with ResNet-34 encoder (segmentation_models_pytorch)"
aliases: ["U-Net ResNet-34", "smp.Unet(resnet34)", "u-resnet34", "U-Net (segmentation_models_pytorch, ResNet-34 encoder)"]
blocks: [B3, B7]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/1505.04597v1   # s1
    where: "s1: Ronneberger, Fischer, Brox, 'U-Net: Convolutional Networks for Biomedical Image Segmentation', arXiv PDF v1, 8 pages, read in full 2026-12-19: Abstract p. 1; Sec. 1 p. 2-3, Fig. 1 p. 2, Fig. 2 p. 3; Sec. 2 p. 4; Sec. 3 p. 4-5; Sec. 3.1 p. 5-6; Sec. 5 p. 8"
  - url: https://arxiv.org/abs/1512.03385v1   # s2
    where: "s2: He, Zhang, Ren, Sun, 'Deep Residual Learning for Image Recognition', arXiv PDF v1 (12 pages): Sec. 3.2 Eq. 1-2 p. 2-3; Sec. 3.3 p. 3-4; Table 1 p. 5 (34-layer column); Fig. 5 left p. 6; Table 3 p. 6. Read for the encoder only (Sec. 3, Tables 1 and 3); not read in full"
  - url: https://github.com/qubvel-org/segmentation_models.pytorch/blob/420ce84b0c2df0286fa9bb2bd1499eea625c9b33/segmentation_models_pytorch/decoders/unet/model.py   # s3
    where: "s3: smp tag v0.5.0 (commit 420ce84b), class Unet: docstring lines 16-30, example lines 86-96 (classes=5, 2x3x256x256 in, 2x5x256x256 out) and 98-99 (reference arXiv 1505.04597); __init__ defaults lines 106-120; encoder lines 132-138; decoder lines 142-150; segmentation head (kernel_size=3) lines 152-157; model name 'u-{encoder_name}' line 166"
  - url: https://github.com/qubvel-org/segmentation_models.pytorch/blob/420ce84b0c2df0286fa9bb2bd1499eea625c9b33/segmentation_models_pytorch/decoders/unet/decoder.py   # s4
    where: "s4: smp v0.5.0, UnetDecoderBlock: two Conv2dReLU 3x3 with padding=1 lines 24-39; forward: F.interpolate to the skip size, torch.cat with the skip, conv1, conv2 lines 43-61; Conv2dReLU itself is defined in segmentation_models_pytorch/base/modules.py lines 89-114 of the same commit as Sequential(Conv2d, norm layer (default batchnorm), ReLU)"
  - url: https://github.com/qubvel-org/segmentation_models.pytorch/blob/420ce84b0c2df0286fa9bb2bd1499eea625c9b33/segmentation_models_pytorch/encoders/resnet.py   # s5
    where: "s5: smp v0.5.0, encoders/resnet.py: imports torchvision ResNet and BasicBlock lines 28-30; ResNetEncoder deletes fc and avgpool lines 52-53; entry 'resnet34' lines 118-131 (BasicBlock, layers [3, 4, 6, 3], out_channels [3, 64, 64, 128, 256, 512], ImageNet weights repo_id smp-hub/resnet34.imagenet, revision 7a57b34f723329ff020b3f8bc41771163c519d0c)"
  - url: https://github.com/qubvel-org/segmentation_models.pytorch/blob/420ce84b0c2df0286fa9bb2bd1499eea625c9b33/LICENSE   # s6
    where: "s6: LICENSE at v0.5.0, line 1 'The MIT License', line 3 'Copyright (c) 2019, Pavel Iakubovskii'; GitHub API repos/qubvel-org/segmentation_models.pytorch queried 2026-12-19: licence MIT, 11,844 stars, last push 2026-12-15; tag v0.5.0 = commit 420ce84b0c2df0286fa9bb2bd1499eea625c9b33"
  - url: https://huggingface.co/api/models/smp-hub/resnet34.imagenet   # s7
    where: "s7: Hugging Face model API, queried 2026-12-19: id smp-hub/resnet34.imagenet, current sha fa54a662fb7bb5149049a30c11fac0deb86cf7e7, tag 'license:other'"
  - url: results/results.csv   # s8
    where: "s8: this repository, results/results.csv as of 2026-12-19: the 33 rows whose method column is method/unet-resnet34-smp (all kind 'reproduced'), r-0378 to r-0392, r-0454 to r-0459, r-0466 to r-0468, r-0475 to r-0477, r-0484 to r-0486, r-0572 to r-0574; conditions column of each row"
  - url: experiments/E-B7-04/unet_train.py   # s9
    where: "s9: this repository, E-B7-04 training script, module docstring lines 2-21 (recipe); build_model lines 63-71 (smp.Unet(encoder_name='resnet34', encoder_weights=None, classes=3), encoder filled from a local safetensors file)"
  - url: experiments/E-B3-07/pixel_train.py   # s10
    where: "s10: this repository, E-B3-07 training script, module docstring lines 15-26 ('--arch unet': E-B7-04 recipe adapted to one class, smp.Unet(resnet34, classes=1), BCE + Dice mode 'binary')"
  - url: runs/20261129-experimenter-e-b7-04-unet-cb55-n10-s0/notes.md   # s11
    where: "s11: this repository, run notes: line 28 (training 541 s = 0.150 GPU-h, nvidia-smi peak 7811.0 MiB, torch peak allocated 4575 MiB); line 63 (U-Net runs 0.15-0.19 GPU-h); line 65 (A100 40 GB, U-Net about 7.8 GB); env.txt line 6 (Python 3.10.12), line 79 (segmentation_models_pytorch==0.5.0), line 83 (torch==2.14.1+cu126)"
links: [paper/arxiv-1505.04597, dataset/diva-hisdb, dataset/arams-28k, dataset/badam, dataset/muharaf, dataset/vml-ahte, metric/diva-layout-mean-iu, metric/cbad-f-value, metric/line-iou, metric/region-f1-iou50, method/connectivity-aware-unetpp, method/kraken-blla, code/qubvel-org-segmentation-models-pytorch]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- The `Unet` model of the `segmentation_models_pytorch` (smp) library, built with `encoder_name="resnet34"`; this is also the class default. [s3]
- The architecture idea comes from the U-Net paper (`paper/arxiv-1505.04597`), which smp names as the reference for its `Unet` class. [s1] [s3]
- It is not the 2015 network. The encoder is a ResNet-34 (He et al. 2015) instead of the paper's plain convolution stacks, and the decoder uses padded 3x3 convolutions. [s1] [s2] [s4] [s5]
- In this knowledge base it is our own pixel-segmentation baseline: three region masks on DIVA-HisDB (E-B7-04) and one text-line mask on Arabic and historical line datasets (E-B3-07). [s8] [s9] [s10]
- The id has no single primary paper. U-Net (paper card), ResNet (no card; out of scope, image classification) and the smp code together define it. [s1] [s2] [s3]

## Paradigm
- other: a fully convolutional encoder-decoder for per-pixel semantic segmentation (not a detector; no boxes, no sequence output). [s1] [s3]

## Inputs / outputs
- Input: an image tensor with `in_channels` channels (default 3, RGB). [s3]
- Output: a mask with `classes` channels at the input's spatial size. The docstring example maps a 2x3x256x256 input to 2x5x256x256 for `classes=5`. [s3]
- `activation` defaults to None, so the model returns logits. [s3]
- Our runs: 3 independent sigmoid channels (comment, decoration, main text) for DIVA-HisDB, and 1 line-mask channel for E-B3-07. Polygons or baselines come from separate post-processing scripts, not from the model. [s8] [s9] [s10]

## Key idea (≤5 lines)
- From U-Net: a contracting path for context and a symmetric expanding path for localisation. Encoder features are concatenated into the decoder at matching resolutions (skip connections). [s1] [s3]
- smp decoder block: interpolate the feature map to the skip's size (default mode "nearest"), concatenate the skip, then two 3x3 conv + norm + ReLU with padding 1. Defaults: decoder_channels (256, 128, 64, 32, 16), encoder_depth 5, batch norm; then a 3x3 segmentation head. [s3] [s4]
- Paper U-Net instead uses unpadded 3x3 convolutions, 2x2 up-convolutions, cropped skips and a final 1x1 convolution (23 conv layers). Its output is smaller than its input (572 to 388 px in Fig. 1). [s1]
- Encoder ResNet-34: residual blocks y = F(x) + x with two 3x3 convolutions ("basic" block), stage depths 3, 4, 6, 3 at 64, 128, 256, 512 channels, after a 7x7 stride-2 conv and a 3x3 max pool. [s2] [s5]
- smp builds the encoder from torchvision's `ResNet` and `BasicBlock`, deletes the `fc` and `avgpool` layers, and exposes 6 feature levels with channels 3, 64, 64, 128, 256, 512. [s5]

## Training (as used in our runs; the paper's own recipe differs)
- Paper recipe: SGD with momentum 0.99, batch of one large tile, weighted cross-entropy, elastic-deformation augmentation. [s1]
- Our E-B7-04 recipe: random 768 px crops of pages scaled by 0.5, batch 8, AdamW lr 3e-4, weight decay 1e-4, 100 warm-up steps then cosine, 3000 steps, bf16 autocast, loss BCE + Dice (smp DiceLoss "multilabel"), brightness/contrast jitter, no flips. [s9]
- Model selection: validation every 250 steps on the validation pages (numpy port of the DIVA metric); prediction on the full page at 0.5 scale, logits upsampled bilinearly. [s8] [s9]
- E-B3-07 used the same recipe adapted to one class (DiceLoss "binary"). [s10]
- Encoder initialisation: ImageNet weights, from the file the owner placed for `smp-hub/resnet34.imagenet` (sha256 checked). smp v0.5.0 pins revision 7a57b34f of that Hugging Face repo. [s5] [s8]

## Reported results
- No reported number exists for this exact configuration. The U-Net paper reports only biomedical results (EM, cell tracking), which are out of scope; they are listed in `paper/arxiv-1505.04597`. [s1]
- Reproduced rows (our runs; 33 rows, all kind `reproduced`): [s8]
- DIVA-HisDB, metric/diva-layout-mean-iu (E-B7-04; 3, 10 or all 20 training pages per manuscript; private test set, 10 pages): CB55 r-0378 to r-0382, CSG18 r-0383 to r-0387, CSG863 r-0388 to r-0392. [s8]
- DIVA-HisDB, metric/region-f1-iou50 (macro F1 over comment, decoration and main text from connected components; models trained on all 20 pages, seed 0): CB55 r-0572, CSG18 r-0573, CSG863 r-0574. [s8]
- ARAMS-28K (E-B3-07, few-shot with 1, 3 or 5 training pages, mean over 3 page draws): metric/cbad-f-value r-0454, r-0456, r-0458; metric/line-iou r-0455, r-0457, r-0459. [s8]
- BADAM, metric/cbad-f-value: r-0466, r-0467, r-0468 (E-B3-07 few-shot). [s8]
- Muharaf, metric/cbad-f-value: r-0475, r-0476, r-0477 (E-B3-07 few-shot). [s8]
- VML-AHTE, metric/cbad-f-value: r-0484, r-0485, r-0486 (E-B3-07 few-shot). [s8]
- The row ranges above are each run's own reproduced numbers. None of them reproduces a number from a paper. Conditions (train pages, seed, scale) are in each row's conditions column. [s8]

## Code / weights
- Code: https://github.com/qubvel-org/segmentation_models.pytorch, MIT licence, copyright 2019 Pavel Iakubovskii. Our runs used tag v0.5.0 (commit 420ce84b). [s6] [s11]
- Code card `code/qubvel-org-segmentation-models-pytorch` is not written yet; its `check_code` lead is open in the queue as L-000246 (curator L-000416, 2026-12-19). [s6]
- ImageNet encoder weights: Hugging Face `smp-hub/resnet34.imagenet`, tagged `license:other`. The licence text itself was not read. [s7]
- Original U-Net code (Caffe) and trained networks: announced at the authors' Freiburg page. Not opened; not used here. [s1]

## Compute
- Paper U-Net: under one second per 512x512 image "on a recent GPU"; 10 hours of training on an NVidia Titan (6 GB). This applies to the 2015 network, not to this variant. [s1]
- ResNet-34 classifier (224x224 input): 3.6 billion FLOPs (multiply-adds). Parameter count of the smp U-Net not stated in the sources read. [s2]
- Our E-B7-04 runs on an A100 40 GB: 0.15-0.19 GPU-h per run, nvidia-smi peak about 7.8 GB (7811.0 MiB for CB55 n=10). Environment: Python 3.10.12, smp 0.5.0, torch 2.14.1+cu126. [s11]

## Open questions
- Parameter count and inference speed per page of the smp `Unet(resnet34)` were not measured in the sources read. [s11]
- The licence terms of the `smp-hub/resnet34.imagenet` weights ("other") were not read. [s7]
