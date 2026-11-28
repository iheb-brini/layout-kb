---
type: tool
name: Leptonica
license: BSD-2-Clause
language: C
capabilities: [preprocessing]
last_release: "1.87.0"
last_release_date: 2024-06
active: true
url: https://github.com/DanBloomberg/leptonica
docker: false
status: drafted
last_updated: 2026-05-12
---

# Leptonica

## TL;DR
Dan Bloomberg's comprehensive C library for image processing and analysis; the required dependency of Tesseract OCR that provides binary morphology, skew detection, adaptive binarization, and connected component analysis.

## What it is / what it does
Leptonica is an ANSI C library for image processing developed by Dan Bloomberg (formerly Xerox PARC, then Google). It is best known as Tesseract's required dependency, providing all the low-level image processing operations that Tesseract uses for document preprocessing and layout analysis.

Key capabilities include highly efficient rasterop-based binary morphology (packed 32-bit words), grayscale and color morphology, skew detection accurate to ~0.1 degrees, adaptive binarization via background normalization and local thresholding, connected component analysis with size/shape/location filtering, and seed-fill region growing. It supports a wide range of image formats (PNG, JPEG, TIFF, BMP, PNM, WebP, JP2).

Over 140 regression tests are provided, and regular releases continue as of 2024, driven by Tesseract's dependency requirements.

## When to use it
- When building document image preprocessing pipelines in C or C-interoperable environments.
- As the morphology and CC analysis engine in Tesseract-based pipelines (it is automatically used).
- When skew detection and correction are needed as standalone preprocessing steps.
- When high-performance binary morphology is required without the overhead of Python bindings.

## When NOT to use it
- Python-first projects — use OpenCV or scikit-image for similar preprocessing with more ecosystem support.
- Deep learning preprocessing — modern DL frameworks handle normalization differently.
- Projects requiring only Python — the C API requires binding via ctypes or third-party wrappers.

## How it connects
- Used by: tesseract (required dependency for all image processing)
- Related: scantailor (similar preprocessing focus), olena-scribo

## Notes
BSD 2-Clause license (permissive) makes Leptonica freely usable in commercial and proprietary contexts. The library's page segmentation capabilities are less often used standalone — they are most relevant as Tesseract internals. Dan Bloomberg maintained this as a personal project alongside his commercial work.

## Sources
- Official site: http://www.leptonica.org
- GitHub: https://github.com/DanBloomberg/leptonica
- Originally extracted from: `docs/02_classical_methods/tools_and_repos.md`
- Last checked: 2026-05-12
