# Blind recompute (ADV-408), output of compute.py

Run: `python3 -I compute.py INPUT_TABLE.tsv`. Intervals are exact Clopper-Pearson 95 percent, computed by bisection on the binomial cdf (tails 0.025 each).

Uniqueness (pmid, stratum, block): 48 rows, no duplicates. Counted tally: Y 41, S 4, N 3.

## Table 1 (counted = Y)

### AMPAR
| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| A | 14 | 10 | 3 | 1 | 0 | 13/14 = 0.929 [0.661, 0.998] | 10/14 = 0.714 [0.419, 0.916] |
| A-LowMg | 1 | 0 | 0 | 1 | 0 | 0/1 = 0.000 [0.000, 0.975] | 0/1 = 0.000 [0.000, 0.975] |
| A-other | 13 | 10 | 3 | 0 | 0 | 13/13 = 1.000 [0.753, 1.000] | 10/13 = 0.769 [0.462, 0.950] |
| O | 3 | 3 | 0 | 0 | 0 | 3/3 = 1.000 [0.292, 1.000] | 3/3 = 1.000 [0.292, 1.000] |
| G | 0 | 0 | 0 | 0 | 0 | n/a | n/a |

### NMDAR
| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| A | 14 | 1 | 6 | 7 | 0 | 7/14 = 0.500 [0.230, 0.770] | 1/14 = 0.071 [0.002, 0.339] |
| A-LowMg | 2 | 1 | 1 | 0 | 0 | 2/2 = 1.000 [0.158, 1.000] | 1/2 = 0.500 [0.013, 0.987] |
| A-other | 12 | 0 | 5 | 7 | 0 | 5/12 = 0.417 [0.152, 0.723] | 0/12 = 0.000 [0.000, 0.265] |
| O | 5 | 1 | 4 | 0 | 0 | 5/5 = 1.000 [0.478, 1.000] | 1/5 = 0.200 [0.005, 0.716] |
| G | 0 | 0 | 0 | 0 | 0 | n/a | n/a |

### BOTH
| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| A | 4 | 3 | 1 | 0 | 0 | 4/4 = 1.000 [0.398, 1.000] | 3/4 = 0.750 [0.194, 0.994] |
| A-LowMg | 0 | 0 | 0 | 0 | 0 | n/a | n/a |
| A-other | 4 | 3 | 1 | 0 | 0 | 4/4 = 1.000 [0.398, 1.000] | 3/4 = 0.750 [0.194, 0.994] |
| O | 1 | 1 | 0 | 0 | 0 | 1/1 = 1.000 [0.025, 1.000] | 1/1 = 1.000 [0.025, 1.000] |
| G | 0 | 0 | 0 | 0 | 0 | n/a | n/a |

## Table 2 (tier T1, counted = Y)

### AMPAR
| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| A | 4 | 2 | 1 | 1 | 0 | 3/4 = 0.750 [0.194, 0.994] | 2/4 = 0.500 [0.068, 0.932] |
| O | 1 | 1 | 0 | 0 | 0 | 1/1 = 1.000 [0.025, 1.000] | 1/1 = 1.000 [0.025, 1.000] |

### NMDAR
| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| A | 5 | 0 | 3 | 2 | 0 | 3/5 = 0.600 [0.147, 0.947] | 0/5 = 0.000 [0.000, 0.522] |
| O | 1 | 0 | 1 | 0 | 0 | 1/1 = 1.000 [0.025, 1.000] | 0/1 = 0.000 [0.000, 0.975] |

### BOTH
| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| A | 2 | 1 | 1 | 0 | 0 | 2/2 = 1.000 [0.158, 1.000] | 1/2 = 0.500 [0.013, 0.987] |
| O | 0 | 0 | 0 | 0 | 0 | n/a | n/a |

## Table 3 (stratum A, depth split, counted = Y)

### AMPAR
| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| abstract | 14 | 10 | 3 | 1 | 0 | 13/14 = 0.929 [0.661, 0.998] | 10/14 = 0.714 [0.419, 0.916] |
| body | 0 | 0 | 0 | 0 | 0 | n/a | n/a |

### NMDAR
| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| abstract | 13 | 1 | 5 | 7 | 0 | 6/13 = 0.462 [0.192, 0.749] | 1/13 = 0.077 [0.002, 0.360] |
| body | 1 | 0 | 1 | 0 | 0 | 1/1 = 1.000 [0.025, 1.000] | 0/1 = 0.000 [0.000, 0.975] |

## Table 4 (F1 AMPAR collapse, stratum A)

F1 AMPAR counted rows: R06, R10, R14, R17, R27 (all stratum A-other, all abolished). Collapsed to one row: abolished.

| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| A before | 14 | 10 | 3 | 1 | 0 | 13/14 = 0.929 [0.661, 0.998] | 10/14 = 0.714 [0.419, 0.916] |
| A after collapse | 10 | 6 | 3 | 1 | 0 | 9/10 = 0.900 [0.555, 0.997] | 6/10 = 0.600 [0.262, 0.878] |

## Table 5 (paper level, one per (pmid, block), counted = Y)

Only paper with several outcomes for one block: 26763603 NMDAR (reduced, unchanged; tie, so reduced).

| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| AMPAR | 17 | 13 | 3 | 1 | 0 | 16/17 = 0.941 [0.713, 0.999] | 13/17 = 0.765 [0.501, 0.932] |
| NMDAR | 18 | 2 | 10 | 6 | 0 | 12/18 = 0.667 [0.410, 0.867] | 2/18 = 0.111 [0.014, 0.347] |
| BOTH | 5 | 4 | 1 | 0 | 0 | 5/5 = 1.000 [0.478, 1.000] | 4/5 = 0.800 [0.284, 0.995] |

## Table 6 (sensitivity: counted Y + S)

| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |
|---|---|---|---|---|---|---|---|
| AMPAR | 18 | 14 | 3 | 1 | 0 | 17/18 = 0.944 [0.727, 0.999] | 14/18 = 0.778 [0.524, 0.936] |
| NMDAR | 22 | 4 | 11 | 7 | 0 | 15/22 = 0.682 [0.451, 0.861] | 4/22 = 0.182 [0.052, 0.403] |

## Table 7 (AMPAR shrunk prior, M1, prior (0.6, 0.3, 0.1))

| cell | n | counts (red-or-abol, persist, rise) | n0 | posterior mean |
|---|---|---|---|---|
| A | 14 | (13, 1, 0) | 5 | (0.842, 0.132, 0.026) |
| A | 14 | (13, 1, 0) | 10 | (0.792, 0.167, 0.042) |
| A-LowMg | 1 | (0, 1, 0) | - | not informative |
| A-other | 13 | (13, 0, 0) | 5 | (0.889, 0.083, 0.028) |
| A-other | 13 | (13, 0, 0) | 10 | (0.826, 0.130, 0.043) |
| O | 3 | (3, 0, 0) | - | not informative |

## Assumptions added
- Strata A tables include A-LowMg plus A-other; stratum "unresolved" (R45, S only) appears only in the sensitivity table, where strata are ignored.
- Table 2 also reports BOTH (T1), though the brief only said strata A and O; empty cells are n/a (no interval).
- Table 4: the collapsed row is placed in stratum A (it comes from A-other); only the A line was recomputed, A-other would equal 8 rows (not shown).
- Table 5: a modal tie resolves to reduced (applied once, 26763603 NMDAR); the paper-level count ignores strata, so 26763603 NMDAR counts once.
- Table 7: cells with n below 5 get no posterior; the A line (n = 14) is also shown since it is a listed stratum.
- Interval for k = 0 has lower bound 0, for k = n upper bound 1.

## Ambiguity in the brief
Minor: Table 2 did not say which block classes (I gave all three); Table 4 did not say whether the collapsed row also redefines A-other (here it does, same stratum); Table 7 prior order is taken as (reduction-or-abolition, persistence, rise) as stated. No step blocked the computation.

I read only the brief and INPUT_TABLE.tsv
