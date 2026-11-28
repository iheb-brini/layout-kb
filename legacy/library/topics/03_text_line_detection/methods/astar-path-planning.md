---
type: method
name: A* Path Planning for Text Line Segmentation
family: classical_bottom_up
task: [text_line]
year_introduced: 2014
authors: [Asi, Saabni, El-Sana]
key_paper: asi-2014-astar
code: []
status: drafted
last_updated: 2026-05-12
---

# A* Path Planning for Text Line Segmentation

## TL;DR
Models the document as a 2D grid graph where foreground (ink) pixels have high traversal cost, then uses A* search to find minimum-cost separator paths between adjacent text lines — handling curved and varying-spacing lines more efficiently than exhaustive dynamic programming.

## What it is / what it does
The A* path planning approach (Asi, Saabni & El-Sana, ICFHR 2014) models the document as a 2D grid graph. Each pixel is a node with a traversal cost derived from the distance transform of the binarised image: background pixels (far from ink) have low cost, foreground pixels have high cost. Inter-line gaps thus form low-cost corridors.

Seed points are identified on the left and right margins at positions corresponding to inter-line gaps. A* search finds the minimum-cost path connecting seeds on opposite margins; this path is the separator between two adjacent text lines. The A* heuristic (typically Euclidean distance to the goal) makes the search more efficient than the exhaustive dynamic programming used in seam carving.

Connected components intersected by a separator path are split or assigned to the nearest line based on overlap area. Curved separator paths are naturally handled since A* does not constrain the path to be straight or monotonic. The method is closely related to seam carving but uses the A* heuristic for directed, efficient search.

## When to use it
- Curved, skewed, or variable-spacing text lines in historical manuscripts.
- When a more directed and efficient path search than dynamic programming is preferred.
- Historical handwritten documents including Arabic, Hebrew, and Latin scripts.
- When touching components need explicit separation.

## When NOT to use it
- Seed point selection is critical; incorrect seeds produce spurious or missing paths.
- Very closely packed lines with minimal gap between them.
- Poor binarisation quality undermines cost function reliability.
- Performance degrades when text lines touch frequently throughout the document.

## How it connects
- Improves on: seam-carving (A* heuristic provides directed search vs. exhaustive DP)
- Related: seam-carving (same problem formulation, different algorithm), projection-profiles (simpler but assumes straight horizontal lines)
- Datasets: handwritten historical document collections (Saabni/El-Sana group, including Arabic datasets)

## Notes
A* path planning is closely associated with the El-Sana group at Ben-Gurion University, which has produced several important text line segmentation papers for Arabic historical manuscripts. This makes it directly relevant to the LTU Arabic manuscript project context.

## Sources
- Asi, T., Saabni, R., & El-Sana, J. (2014). "A* path planning for line segmentation of handwritten documents." ICFHR 2014, pp. 175–180.
- Saabni, R., Asi, T., & El-Sana, J. (2014). "Text line extraction for historical document images." Pattern Recognition Letters, 35, pp. 23–33.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/text_line_methods.md`
