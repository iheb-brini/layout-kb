# E-B4-02 — LayoutReader on ReadingBank test: reproduction notes

## What was run
- Data: ReadingBank test, 50,009 pages (HF `zilongwang/ReadingBank` @ dc9308f0, both parquet sha256 match the pins). Input = `src` words in left-to-right, top-to-bottom order, with their 0-1000 boxes. Gold = `tgt_index`.
- Models:
  - Official text+layout LayoutReader (`zilongwang/layoutreader-base` @ 61c82595), decoded with the official `s2s_ft` code (`microsoft/unilm` @ 31c5b90).
  - Third-party layout-only port `hantian/layoutreader` @ 629be376.
  - Heuristic = the `src` order itself.
- Scoring: `experiments/E-B4-02/score.py`; definitions in `experiments/E-B4-02/rb_metrics.py` and README "Metrics". GPU 4 only (one A100-40GB). Commands are in `command.txt`, versions in `env.txt`.
- Results: `table.md` and `metrics.json`. Per-page scores are in `per_page_scores.csv` if it is under 10 MB, otherwise in the Drive archive.

## Scorer validation (heuristic row = no model, so it checks the metric code)
- The paper does not give the BLEU tokenisation. ReadingBank's `bleu` column equals nltk `sentence_bleu([gold words], src words)` on whitespace words for every page (max |diff| 1.1e-16). Its mean is 0.697213, which is the paper's heuristic BLEU of 0.6972 (Table 2) and the README's "avg_geo 69.7". So the heuristic row uses whitespace words, with case and punctuation kept.
- The paper defines ARD without saying how repeated words are matched. These are the heuristic ARD variants on all 50,009 pages (paper: 8.46):

  | Variant | Heuristic ARD |
  | --- | --- |
  | elements = word strings, j-th occurrence in A matched to j-th occurrence in B (**used**) | **8.457** |
  | elements = word positions (permutation distance), mean of pages | 9.682 |
  | the same, valid-box words only | 9.629 |
  | elements = word positions, micro-average over all words | 11.633 |
  | elements = word strings, I() = first occurrence in B | 35.442 |

  Only the first variant gives 8.46, so `rb_metrics.ard` uses it.
- The official decode script scores the model on a different tokenisation than the heuristic row. It uses BERT-uncased word pieces glued back (`detokenize`), which lowercases words and splits punctuation off. On that tokenisation the heuristic scores higher (see `table.md`, BLEU (bert)). The paper's Table 2 therefore most likely mixes the two tokenisations: heuristic 0.6972 on words, models on the decode output. The tables here report both tokenisations for every method.

## Reported vs. reproduced (ReadingBank test, 50,009 pages)

| Method | Reported BLEU / ARD (Table 2) | Reproduced, `bert` tokens | Reproduced, `ws` tokens |
| --- | --- | --- | --- |
| Heuristic | 0.6972 / 8.46 | 0.7667 / 9.99 | **0.6972 / 8.46** |
| LayoutReader (text + layout), official weights | 0.9819 / 1.75 | **0.9819 / 1.75** | 0.9703 / 1.87 |
| LayoutReader (layout only), paper model | 0.9732 / 2.31 | not released | not released |
| Port `hantian/layoutreader` (layout only, not the paper's model) | – | 0.8519 / 4.32 | 0.8169 / 3.92 |
| LayoutReader (text only, BERT / UniLM) | 0.8510 / 12.08, 0.8765 / 10.65 | not released | not released |

- **The official model reproduces Table 2 exactly** when it is scored the way `decode_seq2seq.py` scores it (BERT-uncased detokenised tokens): BLEU 0.98190 (paper 0.9819) and ARD 1.745 (paper 1.75). The heuristic reproduces exactly on ReadingBank words: BLEU 0.69721 (paper 0.6972) and ARD 8.457 (paper 8.46).
- So Table 2 almost certainly scores the heuristic and the models on different token sets.
  - On one common token set the heuristic-to-LayoutReader gain is smaller than the paper's "+0.2847 BLEU, −6.71 ARD": on `bert` tokens it is +0.2152 BLEU and −8.24 ARD; on `ws` words it is +0.2731 BLEU and −6.59 ARD.
  - The model numbers are only reproducible on `bert` tokens, so cite them as the paper gives them but do not compare them across rows on one scale.
- On the 49,984 pages the official script itself would score (it drops the 25 shortest pages in its last partial batch), BLEU (bert) is 0.98199 and ARD (bert) 1.745: the same.
- Official model, `ws` view:
  - 1,011 pages have a repeated pointer, and 1,112 pages omit at least one word (6,323 of 9.8 M words). Greedy pointer decoding does not force a permutation.
  - In `ws` scoring each omission costs n in ARD. Lowercasing and punctuation splitting also matter there: they are why `ws` BLEU (0.9703) is below `bert` BLEU (0.9819).
- No page needed truncation: the maximum is 510 word pieces, under the 511 limit. 13,266 words (0.13 %) on 826 pages have an invalid box (x1 < x0 or y1 < y0). As in the official loader, they are not given to the models. In `ws` scoring they count as omitted.
- By difficulty (heuristic BLEU bins): on the hardest 1,232 pages (heuristic BLEU ≤ 0.25) LayoutReader reaches 0.836 BLEU (ws), against 0.130 for the heuristic. See `table.md`.

## Port `hantian/layoutreader` (layout only): why it is far below the paper's layout-only row
- It is not the paper's model.
  - Architecture and training: LayoutLMv3-large with token classification over 510 positions. It was trained by a third party on a span-level rebuild of ReadingBank train (words on the same line merged into one box, 50 % of pages with shuffled input; FreeOCR-AI/layoutreader `tools.py`).
  - Input mismatch: here it gets one box per word. That is out of distribution, because a single line now becomes many small boxes.
  - The paper's layout-only model (LayoutLM-base with token embeddings removed, seq2seq) was not released, so its 0.9732 / 2.31 cannot be checked.
- Result: 0.8169 / 3.92 on words, below the official text+layout model (0.9703 / 1.87) and above the heuristic. On the hardest bin its ARD (5.19) is lower than the official model's (5.70).
- **How to read its output.** The port's `parse_logits` returns `orders`. Its own eval.py (`v3/eval.py`: `pred_texts = [source_texts[idx] for idx in pred_index]`) and its training labels (`tools.py`: `target_index[reading position] = source position`, used by `DataCollator` as the label of input position k) both mean "orders[k] = the input box read k-th" (gather).
- **This affects E-B4-03.** `experiments/E-B4-03/layoutreader_infer.py` reads `orders` the other way round: orders[j] = reading position of box j ("scatter", the inverse permutation). Here the scatter reading gives 0.5405 / 10.52, worse than the heuristic (0.6972 / 8.46), and the gather reading gives 0.8169 / 3.92 (on 200 smoke pages, 0.52 against 0.84).
  - The E-B4-03 `method/layoutreader` rows (r-0221, r-0222, r-0229, r-0230, r-0237, r-0238, from `runs/20261201-experimenter-reading-order-historical-layoutreader`) are therefore probably based on the inverted permutation and should be re-run with `[feed_ids[k] for k in orders]`.
  - The two readings agree only when the predicted permutation is its own inverse, for example the identity or swaps of neighbours. The size of the error on the E-B4-03 datasets is unknown until E-B4-03 is re-run.

## Deviations and checks on the official decode
- **apex LayerNorm.** The 200-page smoke test with the file's fallback LayerNorm in fp16 gave BLEU (bert) 0.866. With `torch.nn.LayerNorm` standing in for apex `FusedLayerNorm` (fp32 statistics, as apex) it gave 0.973. On 64 pages, fp16 with this shim and fp32 gave identical pointers (fp32 was 3.5× slower).
- **Early stop per batch.** Each batch stops after its longest reference instead of always running 511 steps. On 200 pages at the same batch size, all pointers were identical with and without it. It halves the GPU time, from about 3.8 h to 1.4 h.
- **Batch size.** Batch 128 is used; the official command uses 32. In fp16 the batch shape is not perfectly neutral: batch 128 against 256 changed the pointers of 2 of 200 smoke pages. The paper's own run (V100, apex, torch 1.7) cannot be matched bit for bit anyway.
- **Other plumbing.** `transformers` 4.57 slow `BertTokenizer` replaces 2.10 (same vocabulary, `do_lower_case`). Weights come from `model.safetensors`. The pooler and next-sentence head are missing from the checkpoint and unused by decoding.
- **Revision.** The weights are the `main` revision of `zilongwang/layoutreader-base`, restored on 2026-09-21. The model card says the earlier upload (tag `v1-old`) lacked the 2D layout embeddings and the pointer head and is unusable. The Google Drive zip linked in the README was not tried, because the HF copy reproduced the paper.

## Paper tables not reproduced
- Table 2 rows for text only (BERT, UniLM) and layout only, and Tables 3 and 4 (input-order study): those models are not released. Their reported values are proposed as `reported` rows.
- Tables 5 and 6 (text-line adaptation to Tesseract and a commercial OCR): the OCR line outputs are not public.

## Runtime and resources
- GPU 4 only (A100-SXM4-40GB). Before launch an idle 416 MiB context of another user was on it, which is allowed. The guard in `run.sh` checks this.
- Official decode: 5,124 s = 1.42 GPU-h, peak 6.0 GiB. Feature preparation took about 34 min before decoding started: slow single-process tokenisation on a machine with load ≈ 130, with the GPU allocated but idle.
- Port: 1,329 s = 0.37 GPU-h, CPU-bound by `parse_logits`.
- Scoring: about 3.5 min on 8 processes.
- Total GPU-held wall time: about 2.4 h, under the 6 GPU-h limit. Smoke tests used about 0.15 GPU-h more.
- Smoke runs, 200 pages: `runs/...-smoke200` was used for checks and then removed. Its numbers are quoted above.

## Licence
- ReadingBank: research use only, do not redistribute. Nothing from it is in the repository or in the Drive archive except page ids, word indices and scores.
- Official weights: Apache-2.0; code: MIT.
- Port: CC BY-NC-SA 4.0, research use, approved for E-B4-03.

## Outputs archive
- Drive `experiments/E-B4-02/E-B4-02-outputs.tar.zst`: 16,566,398 B, md5 `46d6194d1b6663d83a7d0157dae9be3c`, https://drive.google.com/file/d/1w1Zgchj-9etm3j_lOUrMuObigyw8Z-X8/view
  - 31 files: `preds/<run>/official.jsonl` (pointers), `port.jsonl` (gather and scatter word orders), `per_page_scores.csv` (11.1 MB, so not in the repo), `metrics_scored.json`, the smoke-test predictions and scores, and a copy of this folder.
  - The listing is in `$DATA_ROOT/_archives/contents/experiments__E-B4-02__E-B4-02-outputs.tar.zst.txt`.
- The local work folder, weights and venv were deleted after the upload. `experiments/E-B4-02/setup.sh` rebuilds them.
