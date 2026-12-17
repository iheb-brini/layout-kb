# E-B1-03 label-noise sample audit: MACHINE-JUDGED results

Judged by Claude agents from the overlay JPEGs against each dataset's own guideline (`experiments/E-B1-03/machine_judge/RUBRIC.md`), **not by the owner**. 200 pages per dataset (seed 0). Intervals are 95% Wilson; the per-box rates treat boxes as independent (issues cluster by page, so the true intervals are wider).

## Pages with at least one issue, and issues per 100 boxes

| dataset | pages judged | boxes | pages with >=1 issue | 95% CI | issues | per 100 boxes | 95% CI |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- |
| PubLayNet val | 200 | 2,260 | 5 (2.5%) | 1.1-5.7% | 5 | 0.22 | 0.09-0.52 |
| DocBank test | 200 | 2,825 | 183 (91.5%) | 86.8-94.6% | 1292 | 45.73 | 43.90-47.58 |
| DocLayNet test | 200 | 2,620 | 42 (21.0%) | 15.9-27.2% | 91 | 3.47 | 2.84-4.25 |
| M6Doc test | 200 | 5,125 | 16 (8.0%) | 5.0-12.6% | 17 | 0.33 | 0.21-0.53 |
| D4LA test | 200 | 2,721 | 54 (27.0%) | 21.3-33.5% | 79 | 2.90 | 2.34-3.60 |

## Without text inside figures

Boxes whose centre lies inside a figure/picture box and that a judge flagged as spurious_box or wrong_class -> figure (text tokens of a chart or diagram labelled as their own text element; mostly DocBank). The two DocBank judges recorded this habit under different types, so it is split out here.

| dataset | such issues | other issues | per 100 boxes | 95% CI | pages with >=1 other issue | 95% CI |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| PubLayNet val | 0 | 5 | 0.22 | 0.09-0.52 | 5 (2.5%) | 1.1-5.7% |
| DocBank test | 600 | 692 | 24.50 | 22.95-26.12 | 183 (91.5%) | 86.8-94.6% |
| DocLayNet test | 0 | 91 | 3.47 | 2.84-4.25 | 42 (21.0%) | 15.9-27.2% |
| M6Doc test | 0 | 17 | 0.33 | 0.21-0.53 | 16 (8.0%) | 5.0-12.6% |
| D4LA test | 0 | 79 | 2.90 | 2.34-3.60 | 54 (27.0%) | 21.3-33.5% |

## Issues per 100 boxes by type (main judgement)

| dataset | wrong_class | loose_box | cut_box | missing_box | spurious_box | should_split | should_merge | duplicate | other |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PubLayNet val | 0.09 (2) | 0.04 (1) | 0.04 (1) | 0.04 (1) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| DocBank test | 17.88 (505) | 0.35 (10) | 0.07 (2) | 0.21 (6) | 15.19 (429) | 5.06 (143) | 6.41 (181) | 0.57 (16) | 0.00 |
| DocLayNet test | 2.02 (53) | 0.27 (7) | 0.04 (1) | 0.95 (25) | 0.00 | 0.11 (3) | 0.08 (2) | 0.00 | 0.00 |
| M6Doc test | 0.20 (10) | 0.02 (1) | 0.00 | 0.08 (4) | 0.00 | 0.02 (1) | 0.00 | 0.02 (1) | 0.00 |
| D4LA test | 1.73 (47) | 0.04 (1) | 0.04 (1) | 0.40 (11) | 0.07 (2) | 0.18 (5) | 0.44 (12) | 0.00 | 0.00 |

## Judge agreement (pages judged twice, blind)

| dataset | pages | same clean/issue verdict | Cohen kappa | issues judge 1 | issues judge 2 | same (box, type) pairs | Jaccard of (box, type) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PubLayNet val | 20 | 20/20 | - | 0 | 0 | 0 | - |
| DocBank test | 20 | 19/20 | 0.00 | 125 | 147 | 57 | 0.27 |
| DocLayNet test | 20 | 19/20 | 0.90 | 15 | 16 | 14 | 0.93 |
| M6Doc test | 20 | 16/20 | 0.22 | 3 | 3 | 1 | 0.20 |
| D4LA test | 20 | 15/20 | 0.49 | 8 | 10 | 5 | 0.38 |
