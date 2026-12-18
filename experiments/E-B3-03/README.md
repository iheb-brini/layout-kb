# E-B3-03 — Reproduce one reported cBAD result from released weights: Orli on cBAD 2019

**Question:** does the released Orli base model give the cBAD 2019 test score its paper reports
(r-0084: P 0.9378, R 0.9302, F 0.9340, no cBAD-specific training), inference only?

## Choice of method

Candidates in `results/results.csv` with a reported cBAD 2017 or 2019 number, checked 2026-12-17:

| method | reported rows | released weights | already reproduced? | verdict |
| --- | --- | --- | --- | --- |
| kraken blla | none reported (only `reproduced` rows) | yes | E-B3-02 (r-0197/0198), E-B3-05 (r-0203..0206) | done |
| Doc-UFCN | none on cBAD | yes | E-B3-06 on Arabic sets | no cBAD number to reproduce |
| **Orli** | r-0084 (base, F 0.9340), r-0086 (fine-tuned on cBAD 2019 train, F 0.9351) on cBAD 2019 test | **yes**: `orli_base.safetensors`, Zenodo 10.5281/zenodo.20558179, Apache-2.0 (the fine-tuned model is not released) | no | **chosen (r-0084)** |
| ARU-Net | r-0132/0133 (cBAD 2017 A/B), r-0140 | a demo model in the GitHub repo (not checked); the reported numbers are second-hand (quoted by a review) and need the paper's baseline post-processing, not checked to be released | no | second choice |
| Jia et al. 2021, Planet, DocExtractor, CurT | r-0134..0139 | not checked / not known; all numbers quoted by a review, split unstated | no | not chosen |
| dhSegment, P2PaLA | no cBAD row in results.csv | — | — | out of scope |

Orli has a first-hand number, the exact released model it was measured with, and the evaluation
command (`orli test`) in its repository, so it is the cleanest reproduction target.

## What is run (inference only, one A100, GPU 3)

1. **Paper protocol (headline number):** `orli compile -o test.arrow --allow-textless -r 1920 1440 -F xml.lst`
   on the 1511 GT PAGE XML files of the cBAD 2019 test split, then
   `orli -d cuda:0 --precision bf16-mixed test --no-compile --load orli_base.safetensors test.arrow`: the
   README's evaluation command (only `--no-compile` added). Metric: `orli/metrics.py` (adapted Transkribus
   scheme, Hungarian matching, tolerance 10 px in the 1440x1920 input frame, page macro-average).
2. **Saved predictions:** `infer.py` runs orli's API inference path (kraken `SegmentationTaskModel` +
   `OrliSegmentationInferenceConfig`, what `orli.pred.segment` does) with precision `bf16-true` and keeps
   one JSON per page (baselines in page pixels, EOS flag). They are scored twice:
   - `orli_metric.py`: the same `orli/metrics.py` functions in the same frame (cross-check of 1);
   - the Transkribus BaseLineEvaluationScheme v0.1.3 jar as in E-B3-02/E-B3-05, so the number sits next to
     kraken blla on the same pages (r-0205: 0.9181).
   Sanity checks: GT against itself = 1.0 under both scorers (20 pages).

## Run

```bash
export KB_ROOT=... DATA_ROOT=...
bash setup.sh                                                  # venv, weights check, evaluator, cBAD 2019 test from Drive
SMOKE=1 LIMIT=5 CUDA_VISIBLE_DEVICES=3 DEVICE=cuda:0 bash run.sh   # smoke test, 5 pages, ~2 min
CUDA_VISIBLE_DEVICES=3 DEVICE=cuda:0 THREADS=4 bash run.sh        # full run, 1511 pages
```

Run folder `runs/<DAY>-experimenter-orli-cbad2019[-smoke]/`: `metrics.json`, `table.md`, `eval/`
(`orli_test.txt`, `orli_metric.json`, `orli_metric_pages.tsv`, `cbad_jar.txt.gz` with per-page P/R/F,
sanity files, `timing.txt`), `config.yaml`, `command.txt`, `env.txt`, `log.txt`, `gpu_mem.csv`, `notes.md`.
Predictions stay in `$DATA_ROOT/_work/E-B3-03/<run id>/pred` and are archived to Drive `experiments/E-B3-03/`.

## Deviations found while making it run (smoke tests, 2026-12-17)

| Tried | Result on cBAD 2019 test pages | Conclusion |
| --- | --- | --- |
| orli **git head f495aee** (2026-08-29), README commands (`kraken ... --precision bf16-mixed segment -bl --model ...`, `orli test` with bf16-mixed or bf16-true) | 768 lines on every page (the `max_predicted_lines` cap), no EOS, F about 0.01 | head does not work with the released weights (weights load with all 633 tensors matching, so the change is in the code) |
| orli **0.0.2** (PyPI, 2026-06-05, same day as the weights), `orli test --precision bf16-mixed` | stops normally, 5-page smoke F 0.9775 | used for the paper protocol |
| orli 0.0.2, kraken CLI `--precision bf16-mixed` (README's inference command) | 768 lines, no EOS | in kraken 7.0.3 inference, bf16-mixed leaves the weights in float32 and no autocast is applied, so the model runs in float32, which the README says causes "runaway generation" |
| orli 0.0.2, API path with `bf16-true` (`infer.py`) | stops normally, 32 lines vs 33 GT on cPAS-0003 | used for the saved predictions |
| orli 0.0.2 `orli test --precision bf16-true` | `TypeError: Got unsupported ScalarType BFloat16` in orli/metrics.py | not used |
| CPU (AMD EPYC 7352, no native bf16), orli head | 3 pages had not finished after 42 min | stopped; but this was head, i.e. 768-line runaway, so not a fair CPU timing (see notes.md for a 0.0.2 CPU timing) |

## Facts and sources

| Fact | Value | Where read |
| --- | --- | --- |
| Code | `orli` 0.0.2 from PyPI (only release, 2026-06-05), Apache-2.0; depends on `kraken~=7.0.2` (7.0.3 installed), `timm`. Git head f495aee read for the README and code facts below; it does not work with the weights (Deviations) | https://pypi.org/pypi/orli/json; https://github.com/mittagessen/orli |
| Weights | `orli_base.safetensors`, 594,442,756 bytes, md5 a9a6b0caf497203e758dbd4fc624af10 | Zenodo record 20558179 (cards/papers/arxiv-2606.04166.md, s21) |
| Weights copy used | `~/.local/share/htrmopo/c690cc12-.../orli_base.safetensors` (left by an earlier `kraken get`, dated 2026-09-28); md5 matches the record. Zenodo answers 403 "unusual traffic" to the DGX (2026-11-28, again 2026-12-17) | `md5sum`; `curl https://zenodo.org/api/records/20558179` |
| Inference / eval commands, bf16 note, scores | README at f495aee: "kraken --precision bf16-mixed -i input.jpg output.xml -x segment -bl --model orli_base.safetensors"; "orli test --load model.safetensors test.arrow"; cBAD 2019 base P 0.9378 R 0.9302 F1 0.9340 | https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/README.md |
| Test defaults | tolerance 10.0, match_threshold 0.5, max_predicted_lines 768 | `orli/configs.py` lines 112-131 |
| Metric frame | `test_step` scores curves in the model input frame (`image_size` = image tensor size, 1920x1440 for the base model) | `orli/model.py` `test_step` |
| Data | cBAD 2019 (Zenodo 3568023, CC-BY-4.0), test split 1511 pages; Drive `datasets/cbad-2019/cbad-2019.tar.zst` (catalogue ds-cbad-2019); listing in `$DATA_ROOT/_archives/contents/` | E-B3-05 README; listing |
| PAGE XML image path | cBAD keeps images one level above `page/`; kraken resolves `imageFilename` relative to the XML, so `prep.py` writes copies with absolute paths (as E-B3-05's `eb305.py`) | `experiments/E-B3-05/eb305.py` |
| Torch | 2.9.1+cu126 from the PyTorch index (PyPI's CUDA 13 wheels do not start on the DGX driver 555 / CUDA 12.5, E-B3-02 notes); kraken 7.0.3 allows torch>=2.4,<=2.12 | https://pypi.org/pypi/kraken/7.0.3/json |

## Known risks
- Orli's training corpus (196,691 pages, not released) may contain cBAD 2019 pages; the paper says
  only "without dataset-specific adaptation". Overlap with the test split is not checkable.
- CPU: the DGX CPUs (AMD EPYC 7352) have no native bf16, so bf16 runs emulated and slowly; the full run
  used GPU 3 (given by the coordinator).
- The paper does not name its tolerance; `orli test`'s default (10 px) is used. The paper's software
  version is not stated; 0.0.2 is the release published with the weights.
