# Delegate brief: blind recompute of four small tables (ADV-373, SCI, 2026-12-02)

You are an independent verifier. Hypothesis-level arithmetic only. Python standard library only (run with `python3 -I`; numpy is available but use it only if you must). Do not read any file in the repository except this brief. Write your script and your result under `OUTDIR` (given in the dispatch), nothing elsewhere. No outside contact, no spend. No drug, amount or concentration is involved.

Use only the printed inputs below. State every assumption you add. Report numbers, not prose.

## Table A: events and minutes in one slice
Two windows of equal length (baseline, then a drug window) in the same slice. Events are counted in each; N = total events in both. If the true event rate in the drug window is (1 - r) times baseline, the share of events falling in the drug window is p = (1 - r)/(2 - r). Test: the conditional exact binomial test of H0 p = 0.5, two-sided alpha 0.05 (reject when the count in the drug window is at or below the largest k with 2 x P(X <= k | N, 0.5) <= 0.05). For r = 0.25, 0.50, 0.75, 0.90 find the smallest N from which power is at least 0.80 for every N up to N + 20. Report N, the expected baseline events N/(2 - r), and the minutes of baseline needed at 2.29 events per minute and at 0.84 events per minute (minutes = baseline events divided by the rate).

## Table B: bursting slices per arm
Among slices that burst at baseline, the observed fraction that falls silent under a partial block is compared with 0.30. Rule: "G rejected" if the observed silent count k is at least ceil(0.30 n). Null noise rate q0 (share silent for other reasons): 0.05 and 0.10. For true silent fraction q = 0.40, 0.50, 0.60 find the smallest n from which, for every n up to n + 9, both hold: P(count >= ceil(0.30 n) | n, q0) <= 0.05 and P(count >= ceil(0.30 n) | n, q) >= 0.80 (exact binomial). Report a 2 x 3 table.

## Table C: cells per type for a difference of two group means
Two-sided alpha 0.05, power 0.80, equal group sizes. Per-group n = 2 x ((z_(0.975) + z_(0.80)) x SD / delta)^2 + z_(0.975)^2 / 4, rounded up. Differences delta (percentage points): 10, 15, 20. SD inputs:
- PV: group mean 28.1, SEM 3.0, n = 7 (the SD is SEM x sqrt(n)).
- SST: group mean 26.7, SEM 6.3, n = 6.
- Mierau: two groups with n = 10 and n = 15 differ by 14 points and the 95 percent bootstrap interval of the difference is 0 to 34; take the standard error of the difference as (34 - 0)/(2 x 1.96) and the common within-group SD as that standard error divided by sqrt(1/10 + 1/15).
Report the three SDs and a 3 x 3 table.

## Table D: slices per arm
Same formula as Table C, with SD taken as (i) 0.07 x sqrt(6) and 0.10 x sqrt(6) and (ii) 0.07 and 0.10, and delta = 0.10, 0.15, 0.20 (units: fraction of baseline). Report slices per arm for each (SD, delta) cell.

## Output
`RESULT_BLIND_RECOMPUTE.md` (tables A to D, assumptions, the line "I did not read the repository") and `compute.py`. At the end say whether any step was ambiguous in this brief.
