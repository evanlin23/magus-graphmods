# Developed with AI for our CS 581 project.
"""Pairwise evidence from OPAL: every pair of subset alignments is aligned with OPAL (profile-profile, PASTA's DNA
merger), and each existing edge gets the letter pairs OPAL puts in one column (o = g.opal_pairs,
graphmods/evidence.py). New weight: w + lam * (sum w / sum o) * o, so OPAL's added weight totals lam times MAGUS's
total edge weight. No edges are added or deleted."""
FAMILY = "evidence"
GRID = [{"mode": "add", "lam": x} for x in (0.1, 0.25, 0.5, 1, 2, 4)]
NEEDS_INPUTS = True  # runs OPAL on the subset alignments


def apply(g, mode="add", lam=1):
    assert mode == "add", "only mode=add is kept"
    o = g.opal_pairs
    return g.w + lam * g.w.sum() / max(o.sum(), 1) * o
