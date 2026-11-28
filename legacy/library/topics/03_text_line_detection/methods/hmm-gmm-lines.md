---
type: method
name: HMM/GMM Text Line Segmentation
family: classical_hybrid
task: [text_line]
year_introduced: 2010
authors: [Papavassiliou, Stafylakis, Katsouros, Carayannis]
key_paper: ""
code: []
status: drafted
last_updated: 2026-05-12
---

# HMM/GMM Text Line Segmentation

## TL;DR
Models the vertical structure of a document page as a Hidden Markov Model with alternating text-line and inter-line-gap states whose emission probabilities are Gaussian-distributed over piecewise projection values; Viterbi decoding finds optimal line boundaries.

## What it is / what it does
The HMM-based approach (Papavassiliou et al., Pattern Recognition 2010) divides the document page into vertical strips (zones) and computes piecewise horizontal projection profiles for each strip. These local projection values serve as observations for an HMM with two alternating states: text-line (producing high projection values, Gaussian emission) and inter-line gap (producing low values, Gaussian emission).

The Viterbi algorithm finds the optimal state sequence, determining boundaries between text lines and gaps within each strip. Boundaries from adjacent strips are then connected across the page width to form continuous line separators. The stochastic framework enforces the alternating structure constraint — text lines and gaps must alternate — which prevents false detections common in deterministic thresholding.

The GMM component models within-state variability: text-line projection values vary due to different character densities, ascender/descender intrusions, and noise. This Gaussian emission model provides robustness beyond simple threshold-based valley detection.

This approach combines piecewise projection profiles (for local analysis) with a probabilistic framework (for global structure enforcement) — a hybrid classical method.

## When to use it
- Documents with variable line spacing that can still be described statistically.
- When the alternating text/gap structure constraint is desirable.
- Combination with piecewise projections to handle moderate skew.
- As a principled probabilistic baseline for comparison.

## When NOT to use it
- Documents with marginal notes, illustrations, or other non-alternating structure.
- Severely touching or overlapping text lines where the alternating pattern breaks down.
- When training data or reliable parameter initialisation is not available.
- Documents with severely curved baselines (HMM assumes piecewise linear).

## How it connects
- Improves on: piecewise-projection-profiles (adds probabilistic framework and global constraint)
- Related: projection-profiles (simpler non-probabilistic version), hough-transform (another classical approach to skewed text lines)
- Datasets: IAM Handwriting Database, ICFHR 2010 handwriting segmentation contest

## Notes
The HMM/GMM approach produces clean line boundaries with well-understood statistical properties. For the LTU project, it is a classical probabilistic baseline that predates deep learning — useful for understanding the problem structure and as a comparison point.

## Sources
- Papavassiliou, V., Stafylakis, T., Katsouros, V., & Carayannis, G. (2010). "Handwritten document image segmentation into text lines and words." Pattern Recognition, 43(1), pp. 369–377.
- Vinciarelli, A. & Luettin, J. (2001). "A new normalization technique for cursive handwritten words." Pattern Recognition Letters, 22(9), pp. 1043–1050.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/text_line_methods.md`
