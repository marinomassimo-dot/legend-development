# Delegate brief: blind recompute of four small tables (ADV-382, SCI, 2026-12-03)

You are an independent verifier. Hypothesis-level arithmetic only. Python standard library only (run with `python3 -I`). Do not read any file in the repository except this brief. Write your script and your result under `OUTDIR` (given in the dispatch), nothing elsewhere. No outside contact, no spend. No drug, amount or concentration is involved. Use only the inputs below; state every assumption you add; report numbers, not prose.

## Table A: Mg unblock fraction
B(V) = 1 / (1 + (Mg / 3.57) * exp(-0.062 * V)), V in mV, Mg in mM. Compute B at V = -79.25, -75.51, -73.62, -60, -50, -40, -30 mV for Mg = 1.3. Report B, the fold over the value at -73.62 and the fold over the value at -79.25. Also, for Mg = 1.0 and 2.0: the fold of B(-73.62) over B(-79.25), and the folds of B(-50) and B(-40) over B(-73.62).

## Table B: cells to state a block fraction
A block fraction is measured per cell; the between-cell SD is taken as 3.9 * sqrt(5) percentage points (an SEM of 3.9 from n = 5 cells). For a 95 percent two-sided confidence interval with half-width h = 3, 5 and 10 percentage points, find the smallest number of cells n such that t(0.975, n-1) * SD / sqrt(n) <= h, using the exact Student t quantile (compute it; do not use a table you remember), and also the normal approximation ceil((1.96 * SD / h)^2).

## Table C: bursting slices per arm to end a hypothesis
Among slices that burst at baseline, k fall silent under a block. Rule: hypothesis E1 is rejected when k <= floor(0.40 n). If E1 is true each slice falls silent with probability q1; if the alternative E2 is true each falls silent with probability q2. For q1 = 0.60, 0.70, 0.80 and q2 = 0.00, 0.10, 0.20 find the smallest n from which, for every n up to n + 9, both hold: P(k <= floor(0.40 n) | n, q1) <= 0.05 and P(k <= floor(0.40 n) | n, q2) >= 0.80 (exact binomial). Report a 3 x 3 table. Mirror table: the smallest n from which, for every n up to n + 9, both hold: P(k > floor(0.40 n) | n, q2) <= 0.05 and P(k > floor(0.40 n) | n, q1) >= 0.80.

## Table D: slices and animals
Let nb be the number of bursting slices needed per arm (use nb = 9 and nb = 13). A fraction 36/42 of knockout slices burst, so the knockout slices to cut per arm are ceil(nb / (36/42)). Each arm needs its own slices. For a design with a arms, a = 3, 4, 5, 7, 9: total slices = a * (slices per arm); animals at a yield of 42/24 = 1.75 slices per animal = ceil(total / 1.75); animals if every animal supplies one slice per arm = slices per arm. Report a table.

## Output
`RESULT_BLIND_RECOMPUTE.md` (tables A to D, assumptions, the line "I did not read the repository") and `compute.py`. At the end say whether any step was ambiguous in this brief.
