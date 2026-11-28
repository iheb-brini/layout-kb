"""Reading-order metrics for E-B4-03 (our own code, standard library only).

Ground truth (GT) is a *partial order* over item ids (regions or lines):
  - `pairs`  : the set of ordered relations (a, b) = "a is read before b", transitively closed;
  - `chains` : sequences that are totally ordered in the GT (used for the edit distance).
A fully ordered page is the special case of one chain that holds every item.

GT can be built from
  - a total order                  -> from_sequence(seq)
  - a PAGE ReadingOrder tree       -> from_tree(tree), tree nodes are
        {"ordered": [child, ...]} | {"unordered": [child, ...]} | "<item id>"
  - directed edges (TextBite)      -> from_edges(items, edges)

Prediction = one sequence (a total order) over the scored items.

Metrics per page (only the GT-ordered pairs count; pairs the GT leaves open are ignored):
  - concordant C, discordant D over the GT pairs
  - kendall-tau          = (C - D) / (C + D)           in [-1, 1], higher is better.
                           For a total order of n items this is the usual Kendall tau,
                           1 - 4 * inversions / (n (n - 1)).
  - kendall-tau-distance = D / (C + D)                  in [0, 1], lower is better
                           (normalised Kendall tau distance).
  - ro-edit-distance     = sum_k lev(pred|chain_k, chain_k) / sum_k len(chain_k)   in [0, 1]
                           lev = Levenshtein distance (insert, delete, substitute, cost 1) between
                           the prediction restricted to the chain's items and the chain itself.
                           Lower is better. Only chains of length >= 2 count.
  - exact                = 1 if D == 0 (the prediction is consistent with every GT relation;
                           for a total order: the prediction equals the GT sequence).
Pages with no GT pair are not scored (they are counted as `pages_no_pairs`).
"""
from __future__ import annotations

from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

Pair = Tuple[str, str]


class GTOrder:
    """A partial order over item ids: transitively closed pairs plus totally ordered chains."""

    def __init__(self, items: Iterable[str], pairs: Iterable[Pair], chains: Iterable[Sequence[str]]):
        self.items: List[str] = list(dict.fromkeys(items))
        self.pairs: Set[Pair] = set(pairs)
        self.chains: List[List[str]] = [list(c) for c in chains if len(c) >= 2]
        item_set = set(self.items)
        for a, b in self.pairs:
            if a not in item_set or b not in item_set:
                raise ValueError(f"pair ({a}, {b}) refers to an unknown item")
            if a == b or (b, a) in self.pairs:
                raise ValueError(f"cycle in ground truth at ({a}, {b})")

    def restrict(self, keep: Iterable[str]) -> "GTOrder":
        """Induced sub-order on `keep` (used when only some GT items were matched)."""
        k = set(keep)
        return GTOrder([i for i in self.items if i in k],
                       [(a, b) for a, b in self.pairs if a in k and b in k],
                       [[i for i in c if i in k] for c in self.chains])

    def to_json(self) -> dict:
        return {"items": self.items, "pairs": sorted(map(list, self.pairs)), "chains": self.chains}


def _closure(items: Sequence[str], edges: Iterable[Pair]) -> Set[Pair]:
    succ: Dict[str, Set[str]] = {i: set() for i in items}
    for a, b in edges:
        succ.setdefault(a, set()).add(b)
        succ.setdefault(b, set())
    out: Set[Pair] = set()
    for s in succ:
        stack, seen = list(succ[s]), set()
        while stack:
            n = stack.pop()
            if n in seen:
                continue
            seen.add(n)
            out.add((s, n))
            stack.extend(succ.get(n, ()))
    return out


def from_sequence(seq: Sequence[str]) -> GTOrder:
    seq = list(dict.fromkeys(seq))
    pairs = [(seq[i], seq[j]) for i in range(len(seq)) for j in range(i + 1, len(seq))]
    return GTOrder(seq, pairs, [seq])


def tree_leaves(node) -> List[str]:
    if isinstance(node, str):
        return [node]
    key = "ordered" if "ordered" in node else "unordered"
    out: List[str] = []
    for c in node[key]:
        out.extend(tree_leaves(c))
    return out


def _fully_ordered(node) -> bool:
    if isinstance(node, str):
        return True
    if "unordered" in node:
        return len(node["unordered"]) <= 1 and all(_fully_ordered(c) for c in node["unordered"])
    return all(_fully_ordered(c) for c in node["ordered"])


def _tree_pairs(node, out: Set[Pair]) -> None:
    if isinstance(node, str):
        return
    if "ordered" in node:
        kids = node["ordered"]
        leaves = [tree_leaves(c) for c in kids]
        for i in range(len(kids)):
            for j in range(i + 1, len(kids)):
                for a in leaves[i]:
                    for b in leaves[j]:
                        out.add((a, b))
    for c in node.get("ordered", node.get("unordered", [])):
        _tree_pairs(c, out)


def _tree_chains(node, out: List[List[str]]) -> None:
    """Maximal fully ordered sub-groups become chains; unordered parts contribute their children's chains."""
    if isinstance(node, str):
        return
    if _fully_ordered(node):
        out.append(tree_leaves(node))
        return
    for c in node.get("ordered", node.get("unordered", [])):
        _tree_chains(c, out)


def from_tree(tree) -> GTOrder:
    """GT from a nested ordered/unordered group tree (PAGE ReadingOrder semantics).

    In an ordered group every leaf of child i precedes every leaf of child j > i.
    An unordered group adds no relation between its children (only inside them).
    Duplicate leaves are not allowed (the PAGE reader removes them before this call).
    """
    leaves = tree_leaves(tree)
    if len(leaves) != len(set(leaves)):
        raise ValueError("duplicate item in reading-order tree")
    pairs: Set[Pair] = set()
    _tree_pairs(tree, pairs)
    chains: List[List[str]] = []
    _tree_chains(tree, chains)
    return GTOrder(leaves, pairs, chains)


def from_edges(items: Sequence[str], edges: Iterable[Pair],
               chains: Optional[Sequence[Sequence[str]]] = None) -> GTOrder:
    """GT from directed "a before b" edges (TextBite relations, AraMS-28k anchors).

    pairs  = transitive closure of the edges;
    chains = given explicitly, or else the weakly connected components that form one simple
             path (in/out degree <= 1). Components that branch (one title linked to several
             blocks) still give pairs, but no chain.
    """
    edges = [(a, b) for a, b in edges]
    pairs = _closure(items, edges)
    if chains is not None:
        return GTOrder(items, pairs, chains)
    out_deg: Dict[str, int] = {}
    in_deg: Dict[str, int] = {}
    nxt: Dict[str, str] = {}
    adj: Dict[str, Set[str]] = {i: set() for i in items}
    for a, b in edges:
        out_deg[a] = out_deg.get(a, 0) + 1
        in_deg[b] = in_deg.get(b, 0) + 1
        nxt[a] = b
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    seen: Set[str] = set()
    chains: List[List[str]] = []
    for s in items:
        if s in seen or not adj.get(s):
            continue
        comp, stack = [], [s]
        while stack:  # weakly connected component
            n = stack.pop()
            if n in seen:
                continue
            seen.add(n)
            comp.append(n)
            stack.extend(adj[n])
        if any(out_deg.get(n, 0) > 1 or in_deg.get(n, 0) > 1 for n in comp):
            continue
        heads = [n for n in comp if in_deg.get(n, 0) == 0]
        if len(heads) != 1:
            continue  # a cycle; GTOrder() below rejects it anyway
        chain, n = [heads[0]], heads[0]
        while n in nxt:
            n = nxt[n]
            chain.append(n)
        if len(chain) == len(comp):
            chains.append(chain)
    return GTOrder(items, pairs, chains)


def from_json(d: dict) -> GTOrder:
    """Rebuild a GTOrder from the `gt` field written by ro_data.py."""
    kind = d["type"]
    if kind == "sequence":
        return from_sequence(d["sequence"])
    if kind == "tree":
        return from_tree(d["tree"])
    if kind == "edges":
        return from_edges(d["items"], [tuple(e) for e in d["edges"]], d.get("chains"))
    raise ValueError(f"unknown gt type {kind}")


def levenshtein(a: Sequence[str], b: Sequence[str]) -> int:
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, y in enumerate(b, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y))
        prev = cur
    return prev[-1]


def score_page(gt: GTOrder, pred: Sequence[str]) -> Optional[dict]:
    """Score one predicted sequence against a GT partial order. None if the GT has no pair."""
    pred = list(pred)
    if len(pred) != len(set(pred)):
        raise ValueError("prediction repeats an item")
    pos = {i: k for k, i in enumerate(pred)}
    missing = [i for i in gt.items if i not in pos]
    if missing:
        raise ValueError(f"prediction misses {len(missing)} GT item(s), e.g. {missing[:3]}")
    if not gt.pairs:
        return None
    c = sum(1 for a, b in gt.pairs if pos[a] < pos[b])
    d = len(gt.pairs) - c
    ed = n_ed = 0
    for ch in gt.chains:
        proj = sorted(ch, key=pos.__getitem__)
        ed += levenshtein(proj, ch)
        n_ed += len(ch)
    return {
        "n_items": len(gt.items), "n_pairs": len(gt.pairs), "concordant": c, "discordant": d,
        "kendall-tau": (c - d) / (c + d),
        "kendall-tau-distance": d / (c + d),
        "edit_sum": ed, "edit_len": n_ed,
        "ro-edit-distance": (ed / n_ed) if n_ed else None,
        "exact": int(d == 0),
    }


def _mean(xs: List[float]) -> Optional[float]:
    return sum(xs) / len(xs) if xs else None


def aggregate(page_scores: List[Optional[dict]]) -> dict:
    """Macro (mean over pages) and micro (pooled pairs / chain items) aggregates."""
    s = [p for p in page_scores if p is not None]
    pairs = sum(p["n_pairs"] for p in s)
    disc = sum(p["discordant"] for p in s)
    ed_len = sum(p["edit_len"] for p in s)
    return {
        "pages_scored": len(s),
        "pages_no_pairs": len(page_scores) - len(s),
        "kendall-tau": _mean([p["kendall-tau"] for p in s]),
        "kendall-tau-distance": _mean([p["kendall-tau-distance"] for p in s]),
        "ro-edit-distance": _mean([p["ro-edit-distance"] for p in s if p["ro-edit-distance"] is not None]),
        "exact-order-rate": _mean([float(p["exact"]) for p in s]),
        "micro": {
            "gt_pairs": pairs,
            "kendall-tau": ((pairs - 2 * disc) / pairs) if pairs else None,
            "kendall-tau-distance": (disc / pairs) if pairs else None,
            "chain_items": ed_len,
            "ro-edit-distance": (sum(p["edit_sum"] for p in s) / ed_len) if ed_len else None,
        },
        "pages_with_edit_distance": sum(1 for p in s if p["ro-edit-distance"] is not None),
    }
