# TABLES (ADV-368 step 3, blind recompute)

P = 36/42 = 0.8571; z0 = Phi^-1(P) = 1.0676

## Task 1: block fraction f needed (model T; 'n.r.' = not reachable, f>1, raw value in brackets)

Model G: f equals the reduction (independent of s): 0.25 / 0.50 / 0.75 / 0.90.


s = 0.54

| sigma | 25% | 50% | 75% | 90% |
|---|---|---|---|---|
| 0.1 | 0.13 | 0.22 | 0.31 | 0.40 |
| 0.2 | 0.24 | 0.41 | 0.58 | 0.71 |
| 0.3 | 0.35 | 0.58 | 0.79 | 0.96 |
| 0.4 | 0.45 | 0.73 | 0.97 | n.r. (1.15) |
| 0.6 | 0.64 | 0.98 | n.r. (1.24) | n.r. (1.42) |
| G | 0.25 | 0.50 | 0.75 | 0.90 |

s = 0.59

| sigma | 25% | 50% | 75% | 90% |
|---|---|---|---|---|
| 0.1 | 0.11 | 0.20 | 0.29 | 0.37 |
| 0.2 | 0.22 | 0.37 | 0.53 | 0.65 |
| 0.3 | 0.32 | 0.53 | 0.72 | 0.88 |
| 0.4 | 0.41 | 0.67 | 0.89 | n.r. (1.06) |
| 0.6 | 0.58 | 0.89 | n.r. (1.14) | n.r. (1.30) |
| G | 0.25 | 0.50 | 0.75 | 0.90 |

s = 0.75

| sigma | 25% | 50% | 75% | 90% |
|---|---|---|---|---|
| 0.1 | 0.09 | 0.16 | 0.23 | 0.29 |
| 0.2 | 0.17 | 0.29 | 0.41 | 0.51 |
| 0.3 | 0.25 | 0.42 | 0.57 | 0.69 |
| 0.4 | 0.33 | 0.52 | 0.70 | 0.83 |
| 0.6 | 0.46 | 0.70 | 0.90 | n.r. (1.02) |
| G | 0.25 | 0.50 | 0.75 | 0.90 |

## Task 2: largest sigma with P(all 5 of 5 silent at f=1) >= threshold

Primary: per-slice silencing probability q = 1 - P(1)/P among baseline-bursting slices, probability q^5. Alternative (unconditional silent probability 1-P(1), any slice) in last two columns.

| s | sigma max (>=0.5) | sigma max (>=0.05) | uncond. (>=0.5) | uncond. (>=0.05) |
|---|---|---|---|---|
| 0.54 | 0.339 | 0.572 | 0.354 | 0.652 |
| 0.59 | 0.390 | 0.657 | 0.406 | 0.748 |
| 0.75 | 0.606 | 1.022 | 0.631 | 1.164 |

## Task 3: checks

60/26.2 = 2.29; 2.29/0.84 = 2.73

| baseline rate (/min) | minutes for 30 events | target 25% red. | 50% | 75% | 90% |
|---|---|---|---|---|---|
| 2.29 | 13.10 | 1.72 | 1.15 | 0.57 | 0.23 |
| 0.84 | 35.71 | 0.63 | 0.42 | 0.21 | 0.08 |

(Target rates in bursts/min = baseline*(1-reduction).)

## Task 4: f = 0.5, s = 0.59, fraction of baseline-bursting slices silenced (model T)

| sigma | silenced |
|---|---|
| 0.1 | 0.99 |
| 0.2 | 0.71 |
| 0.3 | 0.46 |
| 0.4 | 0.33 |
| 0.6 | 0.20 |

## Code approach
Closed form via normal quantile: P(f)=Phi(z0+ln(1-s f)/sigma), z0=Phi^-1(P). Task 1 inverts analytically; Task 2 uses bisection on sigma (q is monotone decreasing in sigma). Python stdlib statistics.NormalDist.
