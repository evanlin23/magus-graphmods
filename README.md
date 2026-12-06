# magus-graphmods

**AI disclosure:** We used AI to develop the code in this repository.

This repository holds the code and results for "Editing MAGUS's alignment graph" (Evan Lin and Peter Lin, CS 581,
UIUC, Fall 2026). We edit only the alignment graph of [MAGUS](https://github.com/vlasmirnov/MAGUS) before it is
clustered. Each file in `strategies/` is one method from the report.

## Tables from our results

```bash
python3 scripts/score_all.py --summary                          # Table 1
python3 -m graphmods.tables results/ceiling_rows.jsonl          # Table 2
python3 -m graphmods.tables results/strict_network_rows.jsonl   # Tables 3, 4
python3 -m graphmods.tables results/opal_rows.jsonl             # Tables 4, 5
python3 -m graphmods.tables results/optimizer_rows.jsonl        # Table 4
```

## Rerunning

We ran everything on the Illinois Campus Cluster. We ran it in Apptainer since the Campus Cluster doesn't have
Docker. We pinned MAGUS commit `39041fc` and FastSP commit `146c409`, which are both included as submodules. The
Dockerfile pins exact versions for everything else.

```bash
git clone --recurse-submodules https://github.com/evanlin23/magus-graphmods && cd magus-graphmods
docker build --platform linux/amd64 -f docker/Dockerfile -t magus-graphmods .
docker save magus-graphmods -o magus-graphmods.tar
apptainer build magus-graphmods.sif docker-archive:magus-graphmods.tar

# data (doi:10.13012/B2IDB-2643961_V1)
curl -L -o data/raw/Datasets.zip https://databank.illinois.edu/datafiles/u373n/download
unzip -q data/raw/Datasets.zip -d data/raw/extracted
python3 scripts/stage_rose.py && python3 scripts/stage_rnasim.py && python3 scripts/build_manifest.py

# run every command from here on with: apptainer exec --cleanenv --home /tmp --bind "$PWD":/work --pwd /work magus-graphmods.sif ...

# MAGUS on each <name> in data/manifest.tsv, then score
mkdir -p runs/<name>
/usr/bin/time -v -o runs/<name>/time.txt magus -d runs/<name>/work -i data/datasets/<name>/unaligned.fasta -o runs/<name>/magus.aln -np 4
python3 scripts/score_all.py

# sweeps: <sweep> and <strategies> are listed below
python3 scripts/graphmods_reps.py
python3 -m graphmods.sweep --reps runs/graphmods_reps.tsv --only <strategies> --work runs/_graphmods/<sweep> --out runs/<sweep>_rows.jsonl
python3 -m graphmods.tables runs/<sweep>_rows.jsonl
```

| `<sweep>` | `<strategies>` |
|---|---|
| ceiling | `oracle_add,oracle_edges,oracle_graph` |
| strict_network | `strict_k,strict_kn,embeddedness,overlap,triadic_add` |
| opal | `opal_evidence` |
| optimizer | `trace,strict_k_optimize` |
