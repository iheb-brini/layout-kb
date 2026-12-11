# E-B3-06 summary

Built by experiments/E-B3-06/summarize.py from 36 run folders (listed in log.txt). Per-run details, flags and deviations are in each run's notes.md. Reported numbers are compared in the run folders' notes.md, not here.

## Surprises / problems

- **Zenodo answered HTTP 403 to the DGX all session** ("Access to this resource has been restricted due to unusual
  traffic from your network", 09:10 to 10:13, retried every 10 min). Consequences:
  - **Agapet, TranscriboQuest 2025 and OpenITI MAKHZAN are missing** (Zenodo-only; no mirror found). This summary
    covers 6 of 9 datasets: arams, badam, muharaf, rasm, vml-ahte, vml-moc (570 test pages).
  - kraken default-model lists (train/val/test.lst), BADAM and Muharaf were restored from the project's Drive
    archives (`_weights.tar.zst`, `badam.tar.zst`, `muharaf-pagexml.tar.zst`, stream MD5 = Drive MD5); the list files
    then passed get_data.sh's pinned size + md5 checks. AraMS-28k was restored from `arams-28k.tar.zst` (MD5 ok).
  - **VML-MOC comes from the authors' own copy** `https://beratkurar.github.io/data/moc_dataset.zip`
    (29,340,701 B, md5 030b32cdda97e4195a256203cabec2eb), not Zenodo 3559101 (27,133,981 B). Same folder layout and
    counts (20 train / 10 test XML); it also has a `moc_train_blobs` folder, which explains the size difference.
    Whether the test XML are identical to the Zenodo copy is UNVERIFIED.
  - RASM (British Library) and VML-AHTE (GitHub) downloaded normally (tofu sha256 stored).
- **kraken venv torch**: `pip install kraken==7.2` pulled torch 2.14.0+cu130, which does not start on the CUDA 12.5
  driver ("driver too old"). Replaced by torch 2.9.1+cu126 / torchvision 0.24.1+cu126 (inside kraken's >=2.9,<=2.14
  range); added the `KRAKEN_TORCH_CU` knob to experiments/E-B3-02/setup.sh, and `SKIP_CBAD_DATA=1` so the 4.2 GB
  cBAD 2017 download is skipped when only the venv/Java/evaluator are needed (home quota).
- **Line IoU / line FM are near 0 on Muharaf, RASM, AHTE and MOC for every method**, while cBAD F is high (kraken
  RASM 0.874). This is not a scorer error (oracle line IoU = 1.0 everywhere, overlays align): the 0.75
  pixel precision AND recall thresholds fail because GT polygon conventions differ from what the detectors draw.
  Muharaf GT polygons are much taller than kraken boundaries (pixel FN >> FP); RASM/AHTE GT polygons are tighter
  than predictions (FP >> FN). Read polygon metrics only within a dataset whose GT style matches (AraMS), and pixel IU.
- AraMS: only pages whose GT has boundary polygons get polygon metrics (others are bounding-box derived and skipped).
- Muharaf: 53 of 66 test pages are in kraken's training list; the blla_trained=false row has 13 pages.
- Measured cost: smoke (LIMIT=5, 6 datasets, GPU 0) projected about 2.6 GPU-h for the 570 pages (upper bound,
  model loading counted per page); the full run took 0.80 GPU-h of inference (0.99 GPU-h of job wall incl. scoring),
  09:47 to 10:14 on GPUs 0, 1, 3, 4. Peak GPU memory per job: surya up to 17,265 MiB (RASM), paddle 8,489 MiB, kraken 6,405 MiB,
  doc-ufcn 1,999 MiB.
- Smoke run folders moved to $DATA_ROOT/_smoke_runs/E-B3-06/ (36 runs + summary-lim5).
