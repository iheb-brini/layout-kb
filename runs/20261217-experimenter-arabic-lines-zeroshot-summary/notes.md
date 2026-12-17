# E-B3-06 summary

Built by experiments/E-B3-06/summarize.py from 48 run folders (listed in log.txt). Per-run details, flags and deviations are in each run's notes.md. Reported numbers are compared in the run folders' notes.md, not here.

## 2026-12-17 extension: Agapet and TranscriboQuest 2025

This summary supersedes `runs/20261211-experimenter-arabic-lines-zeroshot-summary/` (36 runs, 6 datasets): it adds
12 runs (6 methods x 2 datasets), so 8 of the 9 planned datasets are now covered. OpenITI MAKHZAN is on hold until
the owner's copy is on Drive (owner, 2026-12-17).

**Where the data came from.** Zenodo answered 403 again, but only to curl's default user agent: the record API and
file downloads return 200 with a generic agent string, so `get_data.sh` now sends `USER_AGENT`
(default `research-page-fetcher/1.0`). The owner put both datasets on Drive (`datasets/Agapet/`,
`datasets/TranscriboQuest2025/`) and they were taken from there; all 13 files match the md5 pinned in
`get_data.sh` (Zenodo API checksums). The kraken default-model lists came from Zenodo 22879549 (md5 ok).

| dataset | pages | test | GT lines (test) | licence |
| --- | ---: | ---: | ---: | --- |
| agapet (SA-418, Sin423, BnF Arabe 76) | 592 | 562 | 17,361 | CC-BY-4.0 |
| tq2025 (10 manuscripts, ALTO) | 45 | 31 | 1,209 | CC-BY-SA-4.0 |

**Scores** (cBAD F / line IoU / line FM / pixel IoU, all test pages):

| method | agapet | tq2025 |
| --- | --- | --- |
| kraken | 0.901 / 0.380 / 0.473 / 0.681 | 0.669 / 0.204 / 0.229 / 0.736 |
| surya | 0.822 / 0.387 / 0.540 / 0.642 | 0.587 / 0.149 / 0.174 / 0.710 |
| docufcn | 0.867* / 0.031 / 0.023 / 0.564 | 0.641* / 0.020 / 0.019 / 0.495 |
| paddle | 0.689* / 0.179 / 0.247 / 0.599 | 0.583* / 0.164 / 0.201 / 0.772 |
| paddle-quad | 0.694* / 0.198 / 0.271 / 0.598 | 0.551* / 0.139 / 0.162 / 0.751 |
| oracle | 0.983* / 1 / 1 / 1 | 0.834* / 1 / 1 / 1 |

`*` cBAD on baselines derived from predicted polygons. The oracle's cBAD is below 1 because its baselines are
derived from the GT polygons (lower-quarter rule) and the annotated baselines sit elsewhere, as on Muharaf.

**Findings and caveats.**
- **Agapet GT covers the main text block only.** On SA-418 (325 test pages) marginal notes, headers, bottom notes
  and the facing page's lines are not annotated (`examples/paddle-agapet-SA-418__0024.jpg`, GT blue, Paddle red).
  Every detector finds that text, so precision on SA-418 understates all methods: cBAD precision there is
  kraken 0.82, surya 0.60, paddle 0.22 (recall 0.90 to 0.99). Paddle also cuts lines into word-sized boxes
  (42,195 predicted lines for 17,361 GT). Per manuscript, mean per-page cBAD F:
  SA-418 kraken 0.880, surya 0.710, paddle 0.354; Sin423 (microfilm, 1132 x 800 px) kraken 0.919, surya 0.946,
  paddle 0.968; BnF Arabe 76 (10 pages) kraken 0.914, paddle-quad 0.938.
- **TranscriboQuest is the hardest set after VML-MOC**: best cBAD F 0.669 (kraken). 5 of its 31 test pages have
  polygons derived from baselines and are skipped by the polygon metrics.
- Polygon metrics (line IoU, FM) are low on both sets for the reason given above for Muharaf/RASM: GT polygon
  styles differ from what the detectors draw. Read them within a dataset only; results.csv gets cBAD rows only.
- Kraken's default model trained on none of these pages (`blla_trained_test_pages` 0 for both).

**Cost.** 2.15 GPU-hours of inference (7,746 s; kraken on agapet alone 5,328 s, 1.48 h, CPU-bound
post-processing under load about 250), 08:22 to 09:52 on GPUs 1, 2, 3, 5 (one job per GPU; another user's
idle 416 MiB context was on each, owner-approved). Peak GPU memory: surya 14,153 MiB, paddle 7,161, kraken 5,329,
docufcn 1,845.
