# Blind recompute (own code: mine/compute.py; raw print in mine/my_output.txt)

Method: own t cdf/ppf (incomplete beta); exact numerical integration over the chi distribution of s for T1, T3, T5, T7a; exact binomial/Poisson sums for T4, T6; Monte Carlo 200,000 draws for T2 (numpy default_rng seed 12345) and T7b,c (seed 12346).
Assumptions: T2 simulated with 24 animals per group, pilot = first 5 per group, boundary case pilot SD includes the group shift (labels ignored, as stated); T3 final sample independent of the pilot, margin = s_b.

## T1 (TOST power, true difference 0)
| n | m=0.75 | m=1.0 | m=1.5 |
|---|---|---|---|
| 8 | 0.035 | 0.235 | 0.772 |
| 12 | 0.146 | 0.534 | 0.944 |
| 16 | 0.333 | 0.737 | 0.988 |
| 20 | 0.506 | 0.856 | 0.997 |

Smallest n with power >= 0.80: margin 0.75 -> 32; 1.0 -> 18; 1.5 -> 9.
Smallest margin at power 0.80: n=8 1.540; n=16 1.059; n=24 0.858 (also n=12 1.233, n=20 0.942).

## T2
| | M=1.0 | M=1.5 |
|---|---|---|
| P(n=8) | 0.076 | 0.519 |
| P(n=12) | 0.176 | 0.332 |
| P(n=16) | 0.219 | 0.115 |
| P(n=20) | 0.190 | 0.028 |
| P(n=24) | 0.139 | 0.006 |
| P(none) | 0.200 | 0.001 |
| mean n (none = 8) | 14.957 | 10.670 |
| P(claim), d=0 | 0.624 | 0.918 |
| P(claim), d=M | 0.050 | 0.061 |

## T3 (margin = s_b, independent final sample, d=0)
n=8 0.247; n=16 0.630; n=20 0.741.

## T4
(a) 0.867 (0.8665). (b) L = 9 for 0.80 (P 0.893); L = 10 for 0.90 (P 0.966). (c) L = 11 (P 0.838). (d) knockouts 56, controls 52, animals 108, litters 32.

## T5 (smallest d, two-sided 0.05, power 0.80)
m=3.2 rho=0.1: DE 1.22, k_eff 6.557, d = 1.698. m=3.2 rho=0.5: DE 2.10, k_eff 3.810, d = 2.475. Independent 8 per group: d = 1.507.

## T6
(a) smallest U: K=0 -> 5; K=1 -> 7; K=2 -> 9; K=3 -> 10.
(b) smallest lambda (step 0.005) with P >= 0.80: r=0 -> 0.285 (P 0.812); r=0.25 -> 0.620 (P 0.801).
(c) P at lambda 0.30, r=0: 0.844.
(d) 24 treated / 48 untreated, p0 = 1/3: smallest U: K=0 -> 8; K=1 -> 12; K=2 -> 15; K=3 -> 18. r=0 smallest lambda 0.215 (P 0.807).

## T7
(a) one-sided power, true I = 0.75: n=8 0.274; n=12 0.360; n=16 0.438.
(b) W2 joint: n=8 0.050; n=16 0.132.
(c) W3 joint: n=8 0.166; n=16 0.682.

## Audit of the other script (design_options.py)
Read against T1 to T7. I found no formula or definition that differs from the spec text and no off-by-one in degrees of freedom:
- T1: TOST via integration over s, nu = 2n-2, t(0.95); min_margin bisection correct. Matches.
- T2: decision thresholds are the min_margin values, n = smallest eligible, final test on first n including pilot, pilot SD = 10-animal SD with labels ignored (9 d.f.), true shift included at the boundary. Matches. Its header "mean n/arm (excl. no-claim)" is a different quantity from the spec mean, but the script also prints the spec version (column "all, no-claim = 8").
- T3: uses a 50-point subsample (every 4th of 200 midpoint quantiles) of the s_b distribution, which is coarse; this is a small approximation, not a definition error. Margin = s_b and an independent final sample, same as mine.
- T4, T5 (fractional nu, 2 k_eff - 2, se sqrt(2/k_eff)), T6 (Clopper-Pearson upper bound < p0 implemented by bisection, rate condition K/Tt <= 0.5 U/Tu; Poisson tables truncated at 40 treated and 160 untreated events, harmless at the thresholds, but for the 48-pup-day option the grid above lambda 3.3 would be truncated, which does not affect any reported number), T7 (R2 = W2, R3 = W3, legs and quantiles as specified): match.
- Comment issue only: the header text says "exact permutation tests" are matched in size by t tests; this is a statement, not a computation. The G4 comment "R3: A4 smaller (R4 > 0)" is one-sided 0.05 as in spec.

## Comparison of their numbers with mine (their_output.txt)
Integers: all identical (T1 n and margin thresholds; T2 chosen-n bands; T4 L values and totals; T6 smallest U; T6 lambdas 0.285, 0.620, 0.215).
Probabilities differing by more than 0.01: none. Differences 0.005 to 0.01 only in T3: theirs n=8 0.240, n=16 0.622, n=20 0.733 versus mine 0.247, 0.630, 0.741 (about 0.008 lower, same sign each time). I believe mine: it integrates over the full s_b density, theirs samples it at 50 quantile points, which under-represents the extreme tails. Smaller Monte Carlo differences (<= 0.003): T2 P(none) 0.201 vs 0.200, boundary 0.0485 vs 0.050 and 0.0602 vs 0.061, W2 n=16 0.131 vs 0.132, W3 n=8 0.165 vs 0.166 and n=16 0.679 vs 0.682, all Monte Carlo noise from different seeds.

Verdict: I would change nothing material; optionally replace the 50-point sampling in the T3 average by the full integral (shifts those three numbers by about +0.008).
