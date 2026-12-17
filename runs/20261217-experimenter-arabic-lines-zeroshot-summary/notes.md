# E-B3-06 summary

Built by experiments/E-B3-06/summarize.py from 54 run folders (listed in log.txt). Per-run details, flags and deviations are in each run's notes.md. Reported numbers are compared in the run folders' notes.md, not here.

## 2026-12-17 extension: Agapet and TranscriboQuest 2025

This summary supersedes `runs/20261211-experimenter-arabic-lines-zeroshot-summary/` (36 runs, 6 datasets): it adds
12 runs (6 methods x 2 datasets), so 8 of the 9 planned datasets were covered at that point. OpenITI MAKHZAN was on hold until
the owner's copy was on Drive (owner, 2026-12-17); it was added the same day, see the next section.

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

## 2026-12-17: OpenITI MAKHZAN (9th dataset)

All 9 planned datasets are now covered (54 run folders: 6 methods x 9 datasets).

**Data.** The owner's Drive copy (`datasets/OpenITI-MAKHZAN/`) was checked before download: the data zip is
6,109,859,716 B with MD5 347a06a5714091665b7292775840a0f0, and the metadata TSV MD5 is 26e448803e90274a228ebee2a9df7e96.
Both match the Zenodo 19861912 pins in `get_data.sh`. Licence CC-BY-NC-SA-4.0 (research use, ACCEPT_MAKHZAN=1).
No example overlays (non-commercial). Of 1,497 parts, 218 were used: 123 test pages (Dataset Source
ACDC-Evaluation) and 95 pool pages (85 few-shot pool + 10 val). The test pages hold 2,213 GT lines, and kraken's
default model trained on none of them.

**Scores** (cBAD F / line IoU / line FM / pixel IoU, 123 test pages; cBAD P and R in brackets):

| method | makhzan |
| --- | --- |
| kraken | 0.782 / 0.300 / 0.433 / 0.753 (P 0.707, R 0.876) |
| surya | 0.731 / 0.393 / 0.515 / 0.755 (P 0.722, R 0.741) |
| docufcn | 0.698* / 0.012 / 0.007 / 0.469 (P 0.565, R 0.914) |
| paddle | 0.617* / 0.122 / 0.190 / 0.804 (P 0.462, R 0.928) |
| paddle-quad | 0.611* / 0.108 / 0.171 / 0.796 (P 0.470, R 0.871) |
| oracle | 0.935* / 1 / 1 / 1 |

**By language** (mean per-page cBAD F; "mixed" = 17 pages of mixed Arabic, Persian, Ottoman, Malay, Javanese):

| method | Arabic (64) | Ottoman Turkish (23) | Persian (19) | mixed (17) |
| --- | ---: | ---: | ---: | ---: |
| kraken | 0.769 | 0.759 | 0.801 | 0.656 |
| surya | 0.684 | 0.765 | 0.772 | 0.643 |
| docufcn | 0.670 | 0.700 | 0.699 | 0.463 |
| paddle | 0.561 | 0.668 | 0.576 | 0.478 |
| paddle-quad | 0.547 | 0.654 | 0.591 | 0.504 |

Kraken leads on every language group. Script makes a smaller difference than mixed pages do: all methods lose
0.1 to 0.2 on mixed pages. Paddle again over-segments (6,285 predicted lines for 2,213 GT; precision 0.46).

**Problems on the way.**
- The home-folder disk quota filled twice (other sessions' downloads plus the 6.1 GB zip and its unpacked
  copies), and all five GPU jobs of the first attempt (10:40) failed with "Errno 122 Disk quota exceeded".
  The zip and the intermediate folder were deleted (the Drive copy is verified). Predictions and temp files were
  moved to /dev/shm for the rerun.
- When kraken died on the full disk, its GPU-memory sampler (`nvidia-smi -l 2` started by `run_one.sh`) kept
  running and held an open file in the run folder, so the rerun could not replace the folder. The orphan was
  stopped by hand. `run_one.sh` does not stop the sampler when the job fails; fixing that is still open.
- Kraken's polygoniser logs "TopologyException" warnings on some lines; those lines get no polygon, and the
  pages still count.

**Cost.** About 0.52 GPU-hours on GPU 4 only (the main session had GPUs 1-3), 10:40 to 11:30. Kraken took
about 1,135 s (507 s for its first 50 pages in the failed attempt, which the rerun reused, plus 628 s), surya
304 s, paddle 141 s, paddle-quad 148 s and docufcn 134 s. The failed attempts used almost no GPU time. Peak
GPU memory: surya 16,441 MiB, paddle 9,083 MiB, kraken 6,323 MiB, docufcn 2,017 MiB.
