# Developed with AI for our CS 581 project.
"""MAGUS's own graph and trace (minclusters), followed by MAGUS's trace optimizer (--graphtraceoptimize true), which
MAGUS leaves off by default."""
FAMILY = "merge"
GRID = [{"trace": "minclusters", "optimize": "true"}]


def apply(g, trace, optimize):
    return g.w


def magus_args(trace, optimize):
    return ["--graphtracemethod", trace, "--graphtraceoptimize", optimize]
