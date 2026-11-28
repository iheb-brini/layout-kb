---
type: method
name: ARU-Net (Attention Residual U-Net)
family: cnn
task: [text_line]
year_introduced: 2019
authors: [Gruning, Labahn, Diem, Kleber, Fink]
key_paper: gruning-2019-arunet
code: []
status: drafted
last_updated: 2026-05-12
---

# ARU-Net (Attention Residual U-Net)

## TL;DR
A two-stage baseline detection method by Grüning et al. (IJDAR 2019): stage 1 predicts pixel-level baseline probability maps with an attention-enhanced residual U-Net; stage 2 uses superpixel-based clustering to separate individual baseline instances from the semantic map.

## What it is / what it does
ARU-Net enhances the standard U-Net encoder-decoder with residual connections (improving gradient flow) and attention gates (helping the network focus on relevant features for baseline detection). The network predicts a probability map where high values correspond to baseline pixels; training targets are 1-pixel-wide polylines dilated to ~5 pixels.

Stage 2 applies superpixel-based clustering on the predicted probability map to separate individual baseline instances — a necessary step since the stage 1 output is a semantic (all-baselines) map rather than per-instance masks.

Key properties: works directly on grayscale images without binarisation (demonstrated in the earlier ICDAR 2017 conference version); handles curved and complex baselines effectively through dense pixel prediction. The two-stage paradigm (semantic prediction + instance clustering) established by ARU-Net has been widely influential.

Performance: top performer on cBAD 2017 competition, F-value ~0.882 (Simple Track), competitive on Complex Track. The 2024 MDPI comparison showed Mask-RCNN outperforming ARU-Net for instance segmentation, but ARU-Net remains a standard baseline.

## When to use it
- Baseline detection in historical documents with curved or complex baselines.
- When binarisation quality is uncertain (grayscale input supported).
- As the standard strong CNN baseline before evaluating transformer or SAM methods.
- Well-documented cBAD competition baseline with known performance characteristics.

## When NOT to use it
- When individual instance masks are needed without post-processing (Mask R-CNN provides native instances).
- When the 2024 comparison evidence shows Mask R-CNN outperforms it for your target domain.
- Real-time applications (two-stage pipeline is slower).

## How it connects
- Improves on: unet (adds attention gates + residual connections)
- Related: dhsegment (similar ResNet+U-Net family), p2pala-method (multi-task alternative)
- Datasets: cBAD 2017, cBAD 2019, READ-BAD

## Notes
ARU-Net's two-stage paradigm (semantic prediction + clustering) is foundational for understanding subsequent baseline detection methods. The Grüning group (now planet-AI) has maintained this line of research. The LTU project should use ARU-Net as a primary CNN baseline alongside dhSegment.

## Sources
- Gruning, T., Labahn, R., Diem, M., Kleber, F., & Fink, G.A. (2019). "A Two-Stage Method for Text Line Detection in Historical Documents." IJDAR, 22, pp. 33–54.
- Gruning, T., Leifert, G., Strauß, T., Michael, J., & Labahn, R. (2017). "A Robust and Binarization-Free Approach for Text Line Detection in Document Images." ICDAR 2017, pp. 236–241.
- Last checked: 2026-05-12
- Originally extracted from: `docs/01_original_prompt/literature_study.md`
