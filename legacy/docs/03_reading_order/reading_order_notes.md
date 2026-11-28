# Reading Order for Historical Documents — Working Notes

Notes from a skill-guided discussion (2026-07) on handling reading order, from the
simple two-column case up to marginalia, and how the Track C graph-based approach
handles the hard cases. Grounded in `library/topics/06_reading_order/`,
`docs/01_original_prompt/literature_study.md` §10, and
`docs/01_original_prompt/claude_research_strategy.md` Track C.

---

## 1. Two-column documents: a hierarchical sorting problem

The classic failure is sorting all detected lines globally by y-coordinate — that
interleaves the two columns line-by-line (`left-1, right-1, left-2, …`). Reading
order for columned documents is **hierarchical**:

1. **Segment the columns as regions** in the layout-analysis stage — never treat
   the page as one bag of lines. If the line detector gives no regions, cluster
   lines into columns afterwards (x-coordinate of baseline start/centroid; a
   vertical projection-profile valley or XY-cut finds the gutter).
2. **Order the regions**: left → right for Latin scripts, **right → left for
   Arabic/Hebrew** — script direction decides, and this silently breaks when an
   LTR pipeline is reused on RTL material.
3. **Order lines within each region** top-to-bottom by baseline centroid. On
   skewed pages, project centroids onto the column's principal axis rather than
   using raw y.

For a genuinely two-column layout with a clean gutter, rule-based **XY-cut
ordering** solves this in one shot and is the standard baseline — no learned
method needed. The strategy doc's risk mitigation says exactly this: start
Track C with simple cases (single/double columns).

### PAGE XML encoding

Express the order explicitly rather than relying on element order:

```xml
<ReadingOrder>
  <OrderedGroup id="ro_1">
    <RegionRefIndexed index="0" regionRef="col_left"/>
    <RegionRefIndexed index="1" regionRef="col_right"/>
  </OrderedGroup>
</ReadingOrder>
```

Line order within each `<TextRegion>` is given by the order of `<TextLine>`
elements. kraken/eScriptorium and Transkribus read and write this structure.

### Where rules stop working

- **Column-spanning elements** — a heading or rubric across both columns must be
  read before descending into columns; XY-cut handles this only if it is
  segmented as its own region.
- **Marginalia and interlinear glosses** — see §2; the decision is semantic, not
  geometric.
- **Footnotes/catchwords** at column bottom, or a column continuing across the
  fold.

---

## 2. Marginalia: reading order stops being a sorting problem

With two columns, a single total order exists — you just have to find it.
Marginalia breaks that assumption, because "where does the margin note go in the
sequence?" has **three different correct answers depending on what the note is**:

1. **Scribal insertion** (correction with an insertion mark / signe-de-renvoi):
   belongs *inline* in the main text stream, at the anchor point — often
   mid-sentence.
2. **Commentary or gloss**: a *separate parallel stream*, read after (or
   alongside) the main text — a glossed Bible or legal commentary is effectively
   a second document keyed to the first.
3. **Later reader annotations**: often *excluded* from the edition entirely, or
   kept as an unordered set.

Geometry cannot distinguish these — a correction and a gloss can sit in the same
physical spot. The answer depends on the *function* of the region, which is a
semantic/philological decision. This is the deep reason rules fail and why the
library flags reading order as the field's biggest gap (`literature_study.md`
§10, gap 3: only rule-based approaches exist, none learning-based on historical
material).

Consequences:

- Ground truth must decide the semantics **before** any method is trained.
- The output becomes a **partial order** (a main chain plus attached
  side-content), not a permutation.
- PAGE XML supports this natively: `<ReadingOrder>` allows **nested
  `OrderedGroup` / `UnorderedGroup`** — e.g. an ordered main-text group plus an
  unordered marginalia group, or an ordered gloss stream as a sibling group.
- The standard evaluation (Clausner et al. 2013, the PRImA method cited in
  Track C) is defined over exactly these grouped structures, so partial orders
  are measurable — no new metric needs inventing.

---

## 3. How the graph-based approach (Track C, Option A) handles marginalia

The marginalia case is the argument for graphs over sequence models: a sequence
model (LayoutReader-style) must emit one flat permutation and has no way to say
"this node hangs off the main chain" — it is forced to splice the margin note
somewhere into a total order. A graph formulation makes the edges *typed*:

- **Nodes**: text lines or regions, with geometric features (position, size,
  orientation) plus visual features highly informative for marginalia — smaller
  script, different ink/hand, rubrication, position in the margin zone.
- **Edge types** predicted by the GNN, not just "B follows A":
  - `next-in-stream` — successor within a reading stream (main text, or within
    the gloss stream);
  - `anchors-to` — this marginal note attaches to that main-text line (the
    insertion/gloss relationship);
  - `no-relation`.
- **Node-classification head**: predicts region role (main text / marginalia /
  heading), which feeds the edge decisions and ties into the hierarchical-layout
  gap in `library/topics/02_layout_analysis` ("marginalia, glosses, captions as
  nested regions — no canonical dataset").
- **Decoding**: chain-decompose the `next-in-stream` edges (topological sort, or
  max-weight path with a ≤1-successor constraint per stream) to get the main
  sequence and any parallel streams; then attach marginalia via the
  highest-scoring `anchors-to` edge. The output is a forest/DAG — mapping
  one-to-one onto nested PAGE XML reading-order groups.

The elegance: two-column, main-plus-gloss, and catchwords all become the *same*
problem — typed relation prediction over a graph — without changing the
architecture. The column case is the degenerate graph with one chain.

### Practical difficulties to plan for

1. **Anchor prediction is the hard part.** For scribal insertions the true
   anchor is often a tiny insertion symbol in the main text. Detecting those
   symbols is its own detection problem, and no dataset annotates them.
   Realistic start: `anchors-to` at line granularity ("this note belongs near
   that line"); symbol-level anchoring is future work.
2. **No training data exists.** Hence the strategy doc makes the ~500-page
   annotated dataset the first deliverable — for marginalia specifically, the
   annotation schema (edge types, stream semantics) *is* a research
   contribution, arguably more citable than the model. DIVA-HisDB is the natural
   source: complex medieval layouts with glosses and existing layout GT.
3. **Evaluation must be per-stream.** Kendall tau over a flat order punishes
   decisions the ground truth itself calls ambiguous. Report three numbers,
   mirroring the project's multi-level evaluation principle:
   - main-stream order metrics (normalized Kendall tau, Spearman, reading-order
     edit distance — Clausner et al. 2013);
   - marginalia attachment accuracy (correct anchor line);
   - region-role classification accuracy.

### Composition with tracked ideas

The VLM re-ranking idea (`library/_meta/ideas.md`,
`vlm-autorotation-reading-order`) composes well: the GNN proposes the graph, and
a VLM adjudicates exactly the cases geometry cannot decide ("is this note a
correction or a comment?"). That A + C combination is what the strategy doc
already recommends — building the marginalia-typed edge schema into the graph
model from the start extends the tracked plan rather than duplicating it.

---

## 4. Baselines and evaluation checklist

- Baselines to compare against: naive top-to-bottom (should score badly — sanity
  check on the metric), XY-cut ordering, LayoutReader zero-shot (caveats per its
  library card: modern LTR PDF pre-training, needs reliable OCR tokens, untested
  on historical material).
- Metrics: normalized Kendall tau distance, Spearman rank correlation,
  reading-order edit distance (Clausner et al., ICDAR 2013), computed over PAGE
  XML grouped structures for partial orders.
- Library gap to fill: `library/topics/06_reading_order/` has **no dataset or
  tool cards yet** (only the LayoutReader method card). Even a small two-column
  evaluation set built from project material is worth adding as the topic's
  first dataset card — and doubles as the seed of the Track C annotation effort.
