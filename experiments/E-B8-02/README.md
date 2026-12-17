# E-B8-02: attribution maps for one CNN and one transformer detector

Row `E-B8-02` in `resources/experiments.csv`. Question: do the attribution maps of a CNN detector and a transformer detector fall on the regions the detectors predict?
The probe set has no ground truth, so "regions" here means the detector's own kept boxes (score >= 0.3), the same threshold as E-B2-01.

## Method (fixed 2026-12-17, before any map was computed)

**Models.** Both run from the shared detector venv of E-B2-03:
- CNN: released DocLayout-YOLO, DocLayNet checkpoint, input 1120.
- Transformer: our RT-DETRv2-R50, fine-tuned 12 epochs on DocLayNet (E-B2-04), input 640x640.

**Why not Grad-CAM or attention rollout.**
- Grad-CAM needs one scalar to differentiate. For a detector, that is one score per box, so each page would need hundreds of backward passes through NMS or top-k selection.
- Attention rollout assumes dense self-attention stacks (ViT). RT-DETRv2's backbone is a CNN (ResNet-50). Its encoder has one dense attention layer, on the coarsest level only. Its decoder uses *deformable* cross-attention: each query samples a few points per level. So there is no dense attention matrix to roll out.

**Map 1, EigenCAM, the same method for both models.**
- Source: Muhammad & Yeasin, "Eigen-CAM: Class Activation Map using Principal Components", IJCNN 2020. It is gradient-free and class-agnostic, and is commonly used for YOLO detectors.
- For each feature map F (C x H x W) at the detection-head input, the map is the projection of F onto its first right singular vector (SVD of the C x HW matrix, no centring). The sign is chosen so the map sums to a positive value, then ReLU is applied.
- Feature maps used:
  - YOLO: the three inputs of the detection head (P3, P4, P5).
  - RT-DETRv2: the three outputs of the hybrid encoder (the decoder's memory).
- Each level is upsampled to the network input, normalised to [0, 1], averaged over levels, and mapped back to page pixels (undoing the letterbox for YOLO and the 640x640 resize for RT-DETRv2).

**Map 2, decoder sampling attention, RT-DETRv2 only.**
- For each kept detection, take the last decoder layer's cross-attention sampling locations and their softmax weights (all heads, levels and points).
- Splat the weights at the locations onto a page-sized grid and blur with a Gaussian of sigma = 1 % of the page diagonal.
- The page map is the score-weighted sum over kept detections. This shows where each kept query actually reads from.

**Measures, per page with at least one kept box.**
- `mass_in_boxes`: share of the map's total mass inside the union of kept boxes.
- `area_in_boxes`: share of the page area covered by that union, which is the value a uniform map would get.
- `lift = mass_in_boxes / area_in_boxes`. A lift of 1 means the map is no more on the boxes than chance; above 1 means it is concentrated on them.
- `pointing`: 1 if the map's maximum lies inside a kept box (pointing game, Zhang et al., ECCV 2016).
- For map 2, also `own_box_mass`, per detection: the share of that detection's attention mass inside its own box. Reported as the median over detections.

**Reported**
- Per page type, the mean of each measure and the pointing-game hit rate.
- Overlays for six probe pages (same pages as E-B2-01).

**Not claimed.** These maps show where a model's features or queries respond. They are not causal and not ground truth. A high lift says the evidence sits on the predicted boxes, not that the boxes are right.

## Run
`GPU=2 bash run.sh` (one GPU, about 10 minutes). Outputs go to `runs/<date>-experimenter-attribution-maps-probe/`.
