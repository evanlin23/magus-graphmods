# Developed with AI for our CS 581 project.
"""Ceiling: MAGUS's existing edges reweighted with the reference alignment. Each edge's weight is the number of residue
pairs of its two columns that the reference aligns, scaled so the total matches MAGUS's total edge weight (so the
self-loop and same-subset entries keep their relative size). No edges are added; MCL and the trace run as in MAGUS.
Not a method: it reads the reference."""
FAMILY = "ceiling"
GRID = [{"add": 0}]


def apply(g, add=0):
    assert add == 0, "only add=0 (reweight MAGUS's edges) is kept"
    t = g.true_pairs.astype(float)
    return t * (g.w.sum() / max(t.sum(), 1))
