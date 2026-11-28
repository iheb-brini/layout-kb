---
type: paper
key: gruning-2019-arunet
title: "A Two-Stage Method for Text Line Detection in Historical Documents"
authors: [Gruning, Labahn, Diem, Kleber, Fink]
year: 2019
venue: "International Journal on Document Analysis and Recognition"
doi: "10.1007/s10032-019-00321-0"
arxiv: ""
topics: [text_line]
introduces: [arunet]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Gruning et al. (2019) — ARU-Net

## TL;DR
Introduces ARU-Net (Attention Residual U-Net), a two-stage baseline detection method that predicts a pixel-level baseline probability map then clusters it into individual baselines using superpixels — achieving top performance on cBAD 2017.

## What it is / what it does
Stage 1: ARU-Net (U-Net enhanced with residual connections and attention gates) predicts a probability map for baseline pixels. Training targets are baselines represented as 1-pixel-wide polylines dilated to approximately 5 pixels. The attention mechanism helps focus on relevant structural features while suppressing noise.

Stage 2: Superpixel-based clustering separates individual baselines from the semantic prediction map, converting the per-pixel probabilities into distinct polyline instances.

A key innovation is that the method works directly on grayscale images without binarization (demonstrated in the earlier ICDAR 2017 conference version). This established the two-stage paradigm — semantic segmentation followed by instance separation — that many subsequent methods follow (dhSegment, P2PaLA, kraken).

F-value on cBAD 2017: approximately 0.882 (Simple Track) and competitive on Complex Track.

## When to use it
- Historical document baseline detection with curved or complex baselines.
- Documents where binarization is unreliable or problematic.
- As a strong classical DL baseline before evaluating transformer methods.

## When NOT to use it
- As a current state-of-the-art method — HI-SAM, Doc-UFCN, and kraken's modern models surpass it.
- For very low-resource settings without GPU for inference.

## How it connects
- Improves on: seam carving, A* path planning (classical methods)
- Improves on: earlier FCN-based approaches (adds attention + residual connections)
- Related: ares-oliveira-2018-dhsegment (contemporaneous two-stage approach)
- Related: kiessling-2020-kraken (adopts similar two-stage pipeline)
- Datasets: diem-2017-cbad (primary evaluation), diem-2019-cbad

## Notes
The IJDAR journal version (2019) is the definitive reference; an earlier ICDAR 2017 conference version exists as "A Robust and Binarization-Free Approach for Text Line Detection in Historical Documents." Authors include Diem (Vienna/TU Wien) and Kleber — core organizers of the cBAD competition, giving this paper particular authority in the competition evaluation context.

## Sources
- DOI: 10.1007/s10032-019-00321-0
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §2.3, `docs/01_original_prompt/comprehensive_literature_review.md` §3.4
- Last checked: 2026-05-12
