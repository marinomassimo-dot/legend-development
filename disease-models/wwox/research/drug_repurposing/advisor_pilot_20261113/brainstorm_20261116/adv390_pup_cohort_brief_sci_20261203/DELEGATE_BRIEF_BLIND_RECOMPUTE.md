# Blind recompute brief: arithmetic only, from the printed inputs below

You are an independent calculator. Read no file other than this brief; do not search the repository or the web. Write your outputs in the folder named in the dispatch: a `compute.py` (Python standard library only; no numpy, no scipy; run with `python3 -I`) and `RESULT_BLIND_RECOMPUTE.md`. Report every number, the formula and rounding rule you used, and every place where this brief is ambiguous and how you read it. No drug amount is involved and none is to be written.

## Part A: exact permutation floors
For k animals per arm (unpaired, two arms of k), the smallest attainable one-sided p of an exact permutation test is 1 / C(2k, k). For k matched pairs (sign-flip test) it is 1 / 2^k. Give both for k = 3 to 12 (six decimals). Give the smallest k at which each is at most 0.0125 (= 0.05 / 4).

## Part B: smallest standardised difference detected with power 0.80
Two-sided t test, alpha 0.05, exact noncentral t (no normal approximation, no simulation; you may integrate numerically).
- Unpaired two-sample, k per arm: degrees of freedom 2k - 2, noncentrality d * sqrt(k / 2).
- Paired (k pairs): degrees of freedom k - 1, noncentrality d_z * sqrt(k).
For k = 3, 4, 5, 6, 8, 10, 12 report the smallest d (unpaired) and d_z (paired) giving power 0.80, to three decimals. State the method you used for the t distribution function.

## Part C: break-even SD
Four printed means (counts per field, two groups, 3 animals per group, values read from plots, so approximate): quantity P: group 1 = 53, group 2 = 87; quantity C: group 1 = 170, group 2 = 77.
- Effects on the natural-log scale: e_P = ln(87/53); e_C = ln(77/170); and for the index I = C / P in each group, e_I = ln( (77/87) / (170/53) ).
- Break-even SD = |effect| x fraction / d_unpaired(k), for fractions 1, 0.5, 0.25 and k = 5, 6, 8, 10, 12, using your Part B unpaired d. Report as a table with two decimals.

## Part D: litters
Rounded UP to whole litters, litters needed = ceil(N / m) where m = knockouts per litter.
- m = 1.75 (conditional cross). N = 8, 16, 24, 40.
- m = 7 x 0.065, 7 x 0.051 and 7 x 0.195 (7 pups per litter; knockout frequencies 6.5 %, 5.1 %, 19.5 %). N = 8, 16, 24, 40.
- Probability that a litter of 7 contains at least one knockout at each of the three frequencies: 1 - (1 - f)^7.

## Part E: animal budget
Stage 1 has cells with knockout / control counts: 8/8, 8/8, 8/8, 8/8 and one satellite cell 8/4 (five cells). Stage 2 has cells 8/8, 8/8 and a satellite 8/4. Report totals of knockouts, controls and animals per stage, and Stage 1 litters at m = 1.75, Stage 2 litters at the three frequencies of Part D.

## Part F: zero-event bound
One-sided exact 95 % upper bound on a proportion when 0 of n events are seen: 1 - 0.05^(1/n), for n = 6, 8, 10, 12 (three decimals).

At the end of RESULT_BLIND_RECOMPUTE.md add one line: the harness figure of tokens and tool uses for this run if you can see it, else "not visible".
