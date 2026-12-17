# E-B4-02 — LayoutReader on ReadingBank test (50,009 pages)

Avg. Page-level BLEU (higher is better) and ARD (lower is better). `ws` = ReadingBank words (tokenisation of the dataset's `bleu` column and of the paper's heuristic row); `bert` = BERT-uncased word pieces glued back, as in the official decode script (where the released model's '98.2' is computed). Mean over pages; ± = standard error of the mean.

| Method | Weights | Reported BLEU | Reported ARD | BLEU (ws) | ARD (ws) | BLEU (bert) | ARD (bert) | Pages |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Heuristic (src order) | – | 0.6972 | 8.46 | 0.6972 ± 0.0009 | 8.46 ± 0.06 | 0.7667 ± 0.0008 | 9.99 ± 0.07 | 50,009 |
| LayoutReader (text + layout) | official `zilongwang/layoutreader-base` | 0.9819 | 1.75 | 0.9703 ± 0.0004 | 1.87 ± 0.04 | 0.9819 ± 0.0002 | 1.75 ± 0.03 | 50,009 |
| LayoutReader (layout only) | port `hantian/layoutreader` (LayoutLMv3-large, span-level training) | 0.9732 | 2.31 | 0.8169 ± 0.0008 | 3.92 ± 0.04 | 0.8519 ± 0.0007 | 4.32 ± 0.04 | 50,009 |
| (diagnostic) port, orders read as 'scatter' like E-B4-03 | port | – | – | 0.5405 ± 0.0011 | 10.52 ± 0.07 | 0.6297 ± 0.0010 | 11.95 ± 0.07 | 50,009 |
| layoutreader-text-only-bert | not released | 0.8510 | 12.08 | not run | | | | |
| layoutreader-text-only-unilm | not released | 0.8765 | 10.65 | not run | | | | |

Official-script subset (decode_seq2seq.py drops the last partial batch of 32, i.e. the 25 shortest pages): LayoutReader BLEU (bert) 0.9820 on 49,984 pages.

## By difficulty (heuristic page BLEU bins of ReadingBank Table 1), BLEU (ws) / ARD (ws)

| Bin | Pages | Heuristic | LayoutReader | Port (layout only) |
| --- | --- | --- | --- | --- |
| (0.00, 0.25] | 1,232 | 0.1297 / 15.15 | 0.8359 / 5.70 | 0.7939 / 5.19 |
| (0.25, 0.50] | 7,329 | 0.4078 / 12.96 | 0.9575 / 2.59 | 0.8466 / 3.45 |
| (0.50, 0.75] | 19,555 | 0.6293 / 11.54 | 0.9673 / 2.32 | 0.7971 / 4.42 |
| (0.75, 1.00] | 21,893 | 0.8867 / 3.82 | 0.9849 / 1.00 | 0.8258 / 3.55 |

## Checks

- Heuristic BLEU (ws) vs. the dataset's `bleu` column: max |diff| = 1.11e-16; column mean 0.6972.
- Words with an invalid box (dropped from model inputs, as the official loader does): 13,266 of 9,829,452 on 826 pages.
- Pages over 511 word pieces (truncated by the official model): 0 (max 510); max words per page 502.
- Official model: 1,011 pages with a repeated pointer, 1,112 pages with omitted words (6,323 words).
- Runtime (1× A100-40GB): layoutreader: 50,009 pages in 1.42 GPU-h; port-layout-only: 50,009 pages in 0.37 GPU-h; peak GPU memory 7.8 GiB.
