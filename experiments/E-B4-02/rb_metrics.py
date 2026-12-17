"""ReadingBank metrics for E-B4-02: Average Page-level BLEU and Average Relative Distance (ARD).

Definitions (Wang et al., EMNLP 2021, arXiv 2108.11591v2, Sec. 5.3, p. 6):
  * Average Page-level BLEU: "The page-level BLEU refers to the micro-average precision of n-gram
    overlaps within a page" -- i.e. one BLEU per page, then the mean over pages.
    Implementation: nltk.translate.bleu_score.sentence_bleu([reference], hypothesis) with its defaults
    (uniform 1-4-gram weights, no smoothing), as in the official decode script
    microsoft/unilm@31c5b90:layoutreader/decode_seq2seq.py (`score = sentence_bleu([target], result)`).
  * ARD: A = [e1..en] is the ground-truth sequence, B = [e_i1..e_im] the generated one,
        s(e_k, B) = |k - I(e_k, B)| if e_k in B, else n;      ARD(A, B) = 1/n * sum_k s(e_k, B)
    where I(e_k, B) is the index of e_k in B. The paper does not say how repeated elements are matched.
    `ard()` matches the j-th occurrence of a value in A to the j-th occurrence of the same value in B
    (an unmatched occurrence counts as omitted). With word strings as elements this gives
    8.457 for the heuristic on the 50,009 test pages, i.e. the paper's 8.46 (Table 2); matching by first
    occurrence gives 35.44 and matching by word position 9.68 (see notes.md). The ARD reported per
    method is the mean of the page ARDs.

Tokenisations (`ws` and `bert`):
  ws    the ReadingBank words, split on whitespace, case kept. The `bleu` column shipped with ReadingBank
        (= heuristic order vs. gold) is exactly nltk sentence_bleu on these words (checked on all pages).
  bert  the official decode pipeline: each word -> BertTokenizer(bert-base-uncased, do_lower_case)
        word pieces, then `detokenize` (glue '##' pieces back), then split. This lowercases, strips
        accents and splits punctuation off words. The released model's "98.2" is computed this way.
"""
from collections import defaultdict

from nltk.translate.bleu_score import sentence_bleu


def page_bleu(reference, hypothesis):
    """nltk sentence_bleu with defaults; reference and hypothesis are token lists."""
    if not reference or not hypothesis:
        return 0.0
    return float(sentence_bleu([reference], hypothesis))


def ard(A, B):
    """ARD(A, B) per the paper; repeated values matched occurrence by occurrence (see module doc)."""
    n = len(A)
    if n == 0:
        return 0.0
    occ = defaultdict(list)
    for i, e in enumerate(B):
        occ[e].append(i)
    seen = defaultdict(int)
    total = 0
    for k, e in enumerate(A):
        j = seen[e]
        seen[e] += 1
        total += abs(k - occ[e][j]) if j < len(occ[e]) else n
    return total / n


def detokenize(tk_list):
    """Copy of `detokenize` in microsoft/unilm@31c5b90:layoutreader/decode_seq2seq.py."""
    r_list = []
    for tk in tk_list:
        if tk.startswith('##') and len(r_list) > 0:
            r_list[-1] = r_list[-1] + tk[2:]
        else:
            r_list.append(tk)
    return r_list


def valid_box(b):
    """The official loader drops words whose box has x1 < x0 or y1 < y0 (s2s_ft/utils.py)."""
    return b[2] >= b[0] and b[3] >= b[1]


def word_order_from_pointers(pointers, wp_word):
    """Project an official word-piece pointer sequence onto source words.

    pointers: model outputs (1-based positions into the source word pieces; 0 = [CLS]).
    wp_word:  wp_word[j] = source word index of word piece j.
    A word is placed where any of its pieces is first pointed to; words never pointed to are omitted.
    Positions outside the source are clamped the way get_tokens_from_src_and_index does it.
    """
    L = len(wp_word)
    order, seen = [], set()
    for p in pointers:
        j = min(p - 1, L - 1)          # same clamp as the official code; -1 -> last piece
        w = wp_word[j]
        if w not in seen:
            seen.add(w)
            order.append(w)
    return order
