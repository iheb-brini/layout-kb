# E-B3-03 — Orli base model on cBAD 2019 test, reproduced from released weights

Pages: 5.

| scorer | P | R | F | note |
| --- | ---: | ---: | ---: | --- |
| reported (paper, r-0084) | 0.9378 | 0.9302 | 0.9340 | `orli test` metric per README |
| **ours, `orli test` (paper protocol, README command)** | **0.9803** | **0.9747** | **0.9775** | cov. 0.9818 (reported 0.9406); pages without EOS 0 / 5; 25.6 pred vs 25.8 GT lines/page |
| ours, infer.py predictions, orli/metrics.py (1440x1920 frame, tol 10) | 0.9824 | 0.9767 | 0.9795 | cov. 0.9879 (reported 0.9406); pages without EOS 0 / 5; 25.6 pred vs 25.8 GT lines/page |
| ours, Transkribus jar v0.1.3 (same predictions) | 0.9798 | 0.9754 | 0.9776 | 5/5 pages, 128 hyp. vs 129 GT lines |

For comparison, same pages and jar: kraken 7.2 blla stock model F 0.9181 (r-0205), fine-tuned on cBAD 2019 F 0.9152 (r-0203).
