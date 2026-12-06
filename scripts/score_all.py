#!/usr/bin/env python3
"""Score every finished MAGUS run (runs/<name>/magus.aln) with FastSP, write results/scores.csv, and print the mean
SPFN, SPFP and err = (SPFN + SPFP) / 2 per condition (percent).

Usage (in the container): python3 scripts/score_all.py [--summary]   (--summary: only print, from the CSV)
"""
import csv
import os
import re
import statistics as st
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from graphmods.score import fastsp  # noqa: E402

OUT = os.path.join(ROOT, "results", "scores.csv")
COLUMNS = ["name", "condition", "replicate", "SPFN", "SPFP", "SPFN_SPFP_mean", "TC", "wall_s", "max_rss_mb"]


def parse_time(path):
    """(wall seconds, max RSS in MiB) from GNU time -v output."""
    text = open(path).read()
    wall = re.search(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (\S+)", text).group(1)
    seconds = 0.0
    for part in wall.split(":"):
        seconds = seconds * 60 + float(part)
    rss_kb = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)", text).group(1))
    return seconds, rss_kb / 1024


def score_row(row):
    run = os.path.join(ROOT, "runs", row["name"])
    s = fastsp(os.path.join(ROOT, row["reference"]), os.path.join(run, "magus.aln"))
    wall, rss = parse_time(os.path.join(run, "time.txt"))
    return [row["name"], row["condition"], row["replicate"], s["SPFN"], s["SPFP"], (s["SPFN"] + s["SPFP"]) / 2,
            s["TC"], round(wall, 2), round(rss, 1)]


def summary():
    rows = list(csv.DictReader(open(OUT)))
    groups = [(c, [r for r in rows if r["condition"] == c]) for c in dict.fromkeys(r["condition"] for r in rows)]
    print("condition  n   SPFN    SPFP    err    (%)")
    for c, rs in groups + [("all", rows)]:
        m = [100 * st.mean(float(r[k]) for r in rs) for k in ("SPFN", "SPFP", "SPFN_SPFP_mean")]
        print("{:9s} {:3d}  {:.3f}  {:.3f}  {:.3f}".format(c, len(rs), *m))
    print("median full MAGUS run: {:.1f} min".format(st.median(float(r["wall_s"]) for r in rows) / 60))


def main():
    if "--summary" not in sys.argv:
        manifest = list(csv.DictReader(open(os.path.join(ROOT, "data", "manifest.tsv")), delimiter="\t"))
        done = [r for r in manifest if os.path.exists(os.path.join(ROOT, "runs", r["name"], "magus.aln"))]
        with ThreadPoolExecutor(4) as pool:
            rows = list(pool.map(score_row, done))
        with open(OUT, "w", newline="") as f:
            csv.writer(f).writerows([COLUMNS] + rows)
        print("wrote results/scores.csv ({} of {} datasets)".format(len(rows), len(manifest)))
    summary()


if __name__ == "__main__":
    main()
