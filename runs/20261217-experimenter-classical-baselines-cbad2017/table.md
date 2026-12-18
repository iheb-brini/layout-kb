# E-B3-01 — classical baselines on cBAD 2017 test (cBAD metric, Transkribus jar v0.1.3)

| track | zones | method | P | R | F | hyp. lines | GT lines | pages |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Track A (simple) | GT text regions given | pp | 0.7019 | 0.8773 | 0.7799 | 22541 | 14735 | 539/539 |
| Track A (simple) | GT text regions given | docstrum | 0.3687 | 0.6950 | 0.4818 | 42876 | 14735 | 539/539 |
| Track A (simple) | GT text regions given | rlsa | 0.4450 | 0.7583 | 0.5608 | 44214 | 14735 | 539/539 |
| Track A (simple) | GT text regions given | *kraken 7.2 blla, hypotheses filtered to GT regions with -r (E-B3-02 variant, not in results.csv)* | *0.9444* | *0.9710* | *0.9575* | | | |
| Track A (simple) | whole page | pp | 0.5169 | 0.8553 | 0.6444 | 32872 | 14735 | 539/539 |
| Track A (simple) | whole page | docstrum | 0.3225 | 0.6031 | 0.4202 | 87669 | 14735 | 539/539 |
| Track A (simple) | whole page | rlsa | 0.3347 | 0.7559 | 0.4640 | 62919 | 14735 | 539/539 |
| Track A (simple) | whole page | *kraken 7.2 blla (stock model), r-0197* | *0.9384* | *0.9712* | *0.9545* | | | |
| Track B (complex) | whole page | pp | 0.3605 | 0.8044 | 0.4978 | 80997 | 88647 | 1010/1010 |
| Track B (complex) | whole page | docstrum | 0.3493 | 0.5608 | 0.4305 | 122801 | 88647 | 1010/1010 |
| Track B (complex) | whole page | rlsa | 0.2964 | 0.7236 | 0.4206 | 193226 | 88647 | 1010/1010 |
| Track B (complex) | whole page | *kraken 7.2 blla (stock model), r-0198* | *0.8496* | *0.8867* | *0.8677* | | | |

Methods use the settings chosen on train pages (tuning.md): docstrum `{"f_t": 8.0}`; pp `{"gap_h": 8.0}`; rlsa `{"c_h": 3.0}`.
Italic rows: kraken's learned segmenter on the same pages and scorer (E-B3-02), for comparison.
