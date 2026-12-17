# E-B0-02 tables

PRImA Layout Analysis Dataset, 478 pages, 8271 text regions (median 16 per page). Region types: TextRegion 8271, SeparatorRegion 931, ImageRegion 583, GraphicRegion 374, NoiseRegion 84, TableRegion 48, ChartRegion 42, MathsRegion 42, FrameRegion 15, LineDrawingRegion 14. Text region subtypes: paragraph 5164, heading 945, footer 467, page-number 418, caption 390, credit 280, floating 276, drop-capital 176, header 153, - 2.

All counts in foreground (ink) pixels of E-B0-01's Sauvola binarisation; definitions in `experiments/E-B0-02/README.md`. Pooled over pages (sums, then ratios). `Split`: share of reference regions split over two or more predictions; `Merged`: share of reference regions inside a prediction that covers two or more; `Side`: merges joining side-by-side regions (columns), per page; `Missed`: share of references with under 10 % of their ink in any prediction; `False`: share of kept predictions on no reference; `1-region`: pages where the method returned one region; `Ignored`: predictions with half their ink on non-text (text view) or on separators, noise and frames (all view).

## Text view (primary): references = every TextRegion

### Setting `raw`

| Method | Pixel P | Pixel R | Pixel F1 | mIoU | Obj. P | Obj. R | Obj. F1 @0.5 | Obj. F1 (area IoU) | Split | Merged | Side / page | Missed | False | Regions / page (median) | 1-region | Ignored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| xycut | 0.265 | 0.986 | 0.418 | 0.257 | 0.549 | 0.202 | **0.295** | 0.263 | 2.5% | 82.8% | 0.80 | 0.0% | 5.8% | 6 | 57 | 718 |
| rlsa | 0.705 | 0.380 | 0.494 | 0.382 | 0.065 | 0.316 | **0.109** | 0.084 | 57.0% | 30.4% | 1.32 | 0.0% | 2.3% | 94 | 0 | 4834 |
| docstrum | 0.341 | 0.881 | 0.492 | 0.350 | 0.134 | 0.287 | **0.183** | 0.165 | 32.0% | 79.4% | 1.89 | 0.0% | 14.6% | 48 | 0 | 23947 |
| voronoi | 0.433 | 0.969 | 0.599 | 0.480 | 0.464 | 0.413 | **0.437** | 0.400 | 28.1% | 76.2% | 0.73 | 0.0% | 13.4% | 28 | 0 | 10071 |
| whitespace | 0.281 | 0.988 | 0.437 | 0.230 | 0.536 | 0.165 | **0.252** | 0.220 | 13.1% | 91.6% | 1.43 | 0.0% | 4.4% | 6 | 62 | 481 |

### Setting `noframe`

| Method | Pixel P | Pixel R | Pixel F1 | mIoU | Obj. P | Obj. R | Obj. F1 @0.5 | Obj. F1 (area IoU) | Split | Merged | Side / page | Missed | False | Regions / page (median) | 1-region | Ignored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| xycut | 0.299 | 0.985 | 0.458 | 0.297 | 0.569 | 0.239 | **0.336** | 0.301 | 2.9% | 80.1% | 0.76 | 0.0% | 5.6% | 7 | 21 | 802 |
| rlsa | 0.736 | 0.353 | 0.477 | 0.393 | 0.063 | 0.328 | **0.106** | 0.082 | 59.1% | 27.2% | 1.31 | 0.0% | 2.3% | 99 | 0 | 5144 |
| docstrum | 0.381 | 0.868 | 0.530 | 0.350 | 0.134 | 0.287 | **0.183** | 0.165 | 21.0% | 76.0% | 1.76 | 0.0% | 14.7% | 48 | 0 | 23944 |
| voronoi | 0.486 | 0.965 | 0.647 | 0.482 | 0.465 | 0.414 | **0.438** | 0.401 | 16.9% | 72.8% | 0.61 | 0.0% | 13.7% | 28 | 0 | 10196 |
| whitespace | 0.311 | 0.987 | 0.473 | 0.265 | 0.559 | 0.195 | **0.289** | 0.254 | 15.0% | 90.1% | 1.49 | 0.0% | 4.2% | 6 | 10 | 539 |

## All-regions view (secondary): every region but separators, noise and frames, class-agnostic

### Setting `raw`

| Method | Pixel P | Pixel R | Pixel F1 | mIoU | Obj. P | Obj. R | Obj. F1 @0.5 | Obj. F1 (area IoU) | Split | Merged | Side / page | Missed | False | Regions / page (median) | 1-region | Ignored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| xycut | 0.439 | 0.988 | 0.608 | 0.265 | 0.553 | 0.210 | **0.305** | 0.269 | 2.7% | 83.2% | 0.90 | 0.0% | 4.9% | 6 | 57 | 204 |
| rlsa | 0.821 | 0.565 | 0.669 | 0.405 | 0.074 | 0.344 | **0.122** | 0.094 | 53.8% | 34.9% | 1.69 | 0.0% | 2.1% | 94 | 0 | 1189 |
| docstrum | 0.594 | 0.883 | 0.710 | 0.384 | 0.076 | 0.332 | **0.124** | 0.110 | 38.0% | 79.0% | 2.17 | 0.0% | 6.3% | 48 | 0 | 1009 |
| voronoi | 0.605 | 0.969 | 0.745 | 0.499 | 0.243 | 0.440 | **0.313** | 0.281 | 33.6% | 75.6% | 1.09 | 0.0% | 5.7% | 28 | 0 | 467 |
| whitespace | 0.464 | 0.990 | 0.632 | 0.250 | 0.604 | 0.188 | **0.287** | 0.247 | 14.0% | 91.7% | 1.63 | 0.0% | 3.8% | 6 | 62 | 108 |

### Setting `noframe`

| Method | Pixel P | Pixel R | Pixel F1 | mIoU | Obj. P | Obj. R | Obj. F1 @0.5 | Obj. F1 (area IoU) | Split | Merged | Side / page | Missed | False | Regions / page (median) | 1-region | Ignored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| xycut | 0.472 | 0.982 | 0.638 | 0.303 | 0.566 | 0.246 | **0.343** | 0.303 | 3.2% | 80.7% | 0.88 | 0.1% | 4.8% | 7 | 21 | 213 |
| rlsa | 0.840 | 0.540 | 0.657 | 0.416 | 0.071 | 0.356 | **0.118** | 0.092 | 55.6% | 31.8% | 1.69 | 0.1% | 2.1% | 99 | 0 | 1202 |
| docstrum | 0.630 | 0.862 | 0.728 | 0.384 | 0.076 | 0.331 | **0.124** | 0.110 | 27.6% | 75.8% | 2.04 | 0.0% | 6.3% | 48 | 0 | 1009 |
| voronoi | 0.649 | 0.958 | 0.774 | 0.501 | 0.243 | 0.443 | **0.314** | 0.281 | 23.2% | 72.2% | 0.98 | 0.1% | 5.8% | 28 | 0 | 472 |
| whitespace | 0.493 | 0.986 | 0.658 | 0.284 | 0.618 | 0.218 | **0.323** | 0.278 | 16.0% | 90.4% | 1.73 | 0.0% | 3.6% | 6 | 10 | 116 |

## Ranking (text view)

- `raw`: object F1 voronoi > xycut > whitespace > docstrum > rlsa; pixel F1 voronoi > rlsa > docstrum > whitespace > xycut; mIoU voronoi > rlsa > docstrum > xycut > whitespace.
- `noframe`: object F1 voronoi > xycut > whitespace > docstrum > rlsa; pixel F1 voronoi > docstrum > rlsa > whitespace > xycut; mIoU voronoi > rlsa > docstrum > xycut > whitespace.

## Sensitivity: incompletely annotated pages

Share of a page's ink inside any ground-truth region: median 0.998, 5th percentile 0.839. 8 pages are below 0.5 (00000087 0.427, 00000090 0.385, 00000272 0.015, 00000273 0.242, 00000672 0.381, 00000699 0.018, 00000826 0.055, 00001288 0.151): text there that has no region counts against the methods as false detections. Text view without them:

| Setting | Method | Pixel F1 | mIoU | Obj. F1 @0.5 | False |
| --- | --- | ---: | ---: | ---: | ---: |
| raw | xycut | 0.418 -> 0.424 | 0.257 -> 0.258 | 0.295 -> 0.296 | 5.8% -> 4.9% |
| raw | rlsa | 0.494 -> 0.496 | 0.382 -> 0.383 | 0.109 -> 0.109 | 2.3% -> 1.9% |
| raw | docstrum | 0.492 -> 0.500 | 0.350 -> 0.350 | 0.183 -> 0.198 | 14.6% -> 6.3% |
| raw | voronoi | 0.599 -> 0.607 | 0.480 -> 0.481 | 0.437 -> 0.462 | 13.4% -> 6.4% |
| raw | whitespace | 0.437 -> 0.443 | 0.230 -> 0.231 | 0.252 -> 0.253 | 4.4% -> 3.5% |
| noframe | xycut | 0.458 -> 0.464 | 0.297 -> 0.298 | 0.336 -> 0.337 | 5.6% -> 4.8% |
| noframe | rlsa | 0.477 -> 0.479 | 0.393 -> 0.394 | 0.106 -> 0.106 | 2.3% -> 1.8% |
| noframe | docstrum | 0.530 -> 0.538 | 0.350 -> 0.350 | 0.183 -> 0.199 | 14.7% -> 6.4% |
| noframe | voronoi | 0.647 -> 0.655 | 0.482 -> 0.482 | 0.438 -> 0.464 | 13.7% -> 6.6% |
| noframe | whitespace | 0.473 -> 0.479 | 0.265 -> 0.266 | 0.289 -> 0.290 | 4.2% -> 3.3% |

## Runs and time

| Setting | Method | Pages ok | Failed | s / page (median) | s / page (max) | Pages with frames removed |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| raw | xycut | 478 | 0 | 0.0 | 0.1 | 0 |
| raw | rlsa | 478 | 0 | 0.81 | 5.4 | 0 |
| raw | docstrum | 478 | 0 | 0.18 | 2.4 | 0 |
| raw | voronoi | 478 | 0 | 17.43 | 65.5 | 0 |
| raw | whitespace | 478 | 0 | 24.67 | 111.6 | 0 |
| noframe | xycut | 478 | 0 | 0.0 | 0.1 | 66 |
| noframe | rlsa | 478 | 0 | 0.73 | 5.5 | 66 |
| noframe | docstrum | 478 | 0 | 0.15 | 1.4 | 66 |
| noframe | voronoi | 478 | 0 | 15.13 | 25.8 | 66 |
| noframe | whitespace | 478 | 0 | 21.31 | 54.7 | 66 |

Wall-clock seconds per page for the method alone (no loading or binarisation), one process per page, 7 at a time, on the shared DGX CPUs (load average 120 to 300 on 48 cores during the run), so times are only indicative.
