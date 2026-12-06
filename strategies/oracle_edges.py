# Developed with AI for our CS 581 project.
"""Ceiling: MAGUS's graph with every false edge deleted, using the reference alignment. An edge is false when no
residue pair of its two columns is aligned in the reference. True edges keep MAGUS's weight, and MCL and the trace
run as in MAGUS. Not a method: it reads the reference."""
import numpy as np

FAMILY = "ceiling"
GRID = [{}]


def apply(g):
    return np.where(g.true_pairs > 0, g.w, 0)
