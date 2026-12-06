MAGUS control on 70 datasets: mean SPFN 11.884, SPFP 10.798, err 11.341 (%).

## best setting per strategy (lowest mean Δerr)

| variant | n | ΔSPFN | ΔSPFP | Δerr | W/T/L | Δerr 1000L3 | Δerr 1000M1 | Δerr 1000S1 | Δerr RNASim | Δtime (s) | edges kept | added |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| strict_k_optimize-K5 | 70 | -0.171 | -0.053 | -0.112 | 37/26/7 | -0.064 | -0.170 | -0.112 | -0.092 | -23 | 0.169 | 0 |
| trace-traceminclusters-optimizetrue | 70 | -0.396 | +0.219 | -0.088 | 28/41/1 | -0.082 | -0.076 | -0.104 | -0.095 | +42 | 1.000 | 0 |

## merge

| variant | n | ΔSPFN | ΔSPFP | Δerr | W/T/L | Δerr 1000L3 | Δerr 1000M1 | Δerr 1000S1 | Δerr RNASim | Δtime (s) | edges kept | added |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| strict_k_optimize-K3 | 70 | -0.396 | +0.184 | -0.106 | 32/38/0 | -0.103 | -0.109 | -0.110 | -0.097 | -13 | 0.284 | 0 |
| strict_k_optimize-K4 | 70 | -0.345 | +0.129 | -0.108 | 34/34/2 | -0.094 | -0.126 | -0.103 | -0.110 | -20 | 0.208 | 0 |
| strict_k_optimize-K5 | 70 | -0.171 | -0.053 | -0.112 | 37/26/7 | -0.064 | -0.170 | -0.112 | -0.092 | -23 | 0.169 | 0 |
| trace-traceminclusters-optimizetrue | 70 | -0.396 | +0.219 | -0.088 | 28/41/1 | -0.082 | -0.076 | -0.104 | -0.095 | +42 | 1.000 | 0 |

