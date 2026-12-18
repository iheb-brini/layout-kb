# E-B3-03 — Orli base model on cBAD 2019 test, reproduced from released weights

Pages: 1511.

| scorer | P | R | F | note |
| --- | ---: | ---: | ---: | --- |
| reported (paper, r-0084) | 0.9378 | 0.9302 | 0.9340 | `orli test` metric per README |
| **ours, `orli test` (paper protocol, README command)** | **0.9417** | **0.9363** | **0.9390** | cov. 0.9455 (reported 0.9406); pages without EOS 14 / 1467; 64.5 pred vs 61.1 GT lines/page |
| ours, infer.py predictions, orli/metrics.py (1440x1920 frame, tol 10) | 0.9082 | 0.9018 | 0.9050 | cov. 0.9420 (reported 0.9406); pages without EOS 17 / 1511; 63.9 pred vs 64.4 GT lines/page |
| ours, Transkribus jar v0.1.3 (same predictions) | 0.8855 | 0.9171 | 0.9010 | 1511/1511 pages, 96478 hyp. vs 97296 GT lines |

For comparison, same pages and jar: kraken 7.2 blla stock model F 0.9181 (r-0205), fine-tuned on cBAD 2019 F 0.9152 (r-0203).
