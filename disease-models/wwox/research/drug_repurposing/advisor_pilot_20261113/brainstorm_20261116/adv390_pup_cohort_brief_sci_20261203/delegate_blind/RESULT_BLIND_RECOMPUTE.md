# RESULT_BLIND_RECOMPUTE

Produced by `compute.py` (stdlib only, `python3 -I`), from the brief alone.

Method for the t distribution function: the noncentral t CDF is P(T'<=t) = integral over v of Phi(t*sqrt(v/nu) - delta) * chi2_nu pdf(v) dv. This is done by composite Simpson (20000 intervals, upper limit nu + 60*sqrt(2nu) + 100). Phi uses math.erfc. The critical t (central, 0.975 quantile) comes from bisection on the same integral with delta = 0 (4000 intervals). Power = P(T'>tc) + P(T'<-tc). d is found by bisection to power 0.80. Sanity: k=10 unpaired gives 1.325 and paired k=10 gives 0.996, in line with textbook values.

## A. Exact permutation floors (one-sided)
| k | unpaired 1/C(2k,k) | paired 1/2^k |
|---|---|---|
| 3 | 0.050000 | 0.125000 |
| 4 | 0.014286 | 0.062500 |
| 5 | 0.003968 | 0.031250 |
| 6 | 0.001082 | 0.015625 |
| 7 | 0.000291 | 0.007812 |
| 8 | 0.000078 | 0.003906 |
| 9 | 0.000021 | 0.001953 |
| 10 | 0.000005 | 0.000977 |
| 11 | 0.000001 | 0.000488 |
| 12 | 0.000000 (about 4.2e-7) | 0.000244 |

Smallest k with floor <= 0.0125: unpaired k=5 (k=4 gives 0.0143, which is above); paired k=7 (0.0078; k=6 gives 0.0156, which is above).

## B. Smallest d with power 0.80 (two-sided alpha 0.05)
| k | t crit unpaired (df 2k-2) | d unpaired | t crit paired (df k-1) | d_z paired |
|---|---|---|---|---|
| 3 | 2.776 | 3.071 | 4.366 | 3.309 |
| 4 | 2.447 | 2.381 | 3.196 | 2.136 |
| 5 | 2.306 | 2.024 | 2.776 | 1.682 |
| 6 | 2.228 | 1.796 | 2.571 | 1.435 |
| 8 | 2.145 | 1.507 | 2.365 | 1.156 |
| 10 | 2.101 | 1.325 | 2.262 | 0.996 |
| 12 | 2.074 | 1.197 | 2.201 | 0.889 |

## C. Break-even SD (natural-log scale)
Effects: e_P = ln(87/53) = 0.4956; e_C = ln(77/170) = -0.7920 (absolute value used); e_I = ln((77/87)/(170/53)) = -1.2876 (absolute value used). Break-even SD = |e| x fraction / d_unpaired(k), using the unrounded d.

| quantity | fraction | k=5 | k=6 | k=8 | k=10 | k=12 |
|---|---|---|---|---|---|---|
| P | 1 | 0.24 | 0.28 | 0.33 | 0.37 | 0.41 |
| P | 0.5 | 0.12 | 0.14 | 0.16 | 0.19 | 0.21 |
| P | 0.25 | 0.06 | 0.07 | 0.08 | 0.09 | 0.10 |
| C | 1 | 0.39 | 0.44 | 0.53 | 0.60 | 0.66 |
| C | 0.5 | 0.20 | 0.22 | 0.26 | 0.30 | 0.33 |
| C | 0.25 | 0.10 | 0.11 | 0.13 | 0.15 | 0.17 |
| I | 1 | 0.64 | 0.72 | 0.85 | 0.97 | 1.08 |
| I | 0.5 | 0.32 | 0.36 | 0.43 | 0.49 | 0.54 |
| I | 0.25 | 0.16 | 0.18 | 0.21 | 0.24 | 0.27 |

## D. Litters = ceil(N/m)
| m | N=8 | N=16 | N=24 | N=40 |
|---|---|---|---|---|
| 1.75 | 5 | 10 | 14 | 23 |
| 0.455 (7 x 0.065) | 18 | 36 | 53 | 88 |
| 0.357 (7 x 0.051) | 23 | 45 | 68 | 113 |
| 1.365 (7 x 0.195) | 6 | 12 | 18 | 30 |

P(at least one knockout in a litter of 7) = 1-(1-f)^7: f=6.5%: 0.3753; f=5.1%: 0.3068; f=19.5%: 0.7809.

## E. Animal budget
- Stage 1 (8/8 x4 + 8/4): knockouts 40, controls 36, animals 76. Litters at m=1.75: ceil(40/1.75) = 23.
- Stage 2 (8/8 x2 + 8/4): knockouts 24, controls 20, animals 44. Litters: f=6.5%: 53; f=5.1%: 68; f=19.5%: 18.

## F. Zero-event upper bound 1-0.05^(1/n)
n=6: 0.393; n=8: 0.312; n=10: 0.259; n=12: 0.221.

## Ambiguities and readings
- "Floor" in A: p = 1/(number of distinct assignments); the paired case is one-sided with all signs positive.
- C: the sign of the effect was dropped (absolute value). The unrounded d from B was used. The index effect is the ratio of the two ratios as printed.
- D/E: the litter count uses only the knockout count (N or the stage knockout total), as the brief says. Controls are not counted in litters. A small epsilon (1e-12) guards ceil against float error; it changed no result. The brief's "N" in Part D is read as knockouts needed.
- k=2 is not needed. For paired k=3 the critical t is 4.366 (df 2).

harness figure of tokens and tool uses: not visible
