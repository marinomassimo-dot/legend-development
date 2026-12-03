# Delegate brief: blind recompute of count tables from one coded table (ADV-408, SCI, 2026-12-03)

You are an independent verifier. Arithmetic only. Python standard library only (run with `python3 -I`). Read only this brief and the file `INPUT_TABLE.tsv` in the same folder (path given in the dispatch); read no other file in the repository. Write your script and result under `OUTDIR` (given in the dispatch), nothing elsewhere. No outside contact, no spend. The table is a coded literature table; no compound, dose or concentration is involved. State every assumption you add.

## The table
`INPUT_TABLE.tsv`, tab-separated, 48 rows. Columns: `row, pmid, tier, stratum, family, block, timing, outcome, depth, counted`. `counted` is Y (primary), S (sensitivity only) or N (not counted). Only rows with counted = Y enter the primary tables. A row is unique by (pmid, stratum, block); verify that and report if it is not.

## Definitions
- Strata: `G`; `A` = `A-LowMg` plus `A-other`; `O`. Report A, A-LowMg, A-other, O, G separately for each block class `AMPAR`, `NMDAR`, `BOTH`.
- Outcome categories: abolished, reduced, unchanged, increased.
- Mapping M1: reduction-or-abolition = abolished + reduced; persistence = unchanged; rise = increased. Mapping M2: reduction-or-abolition = abolished only (persistence = reduced + unchanged).
- Exact Clopper-Pearson 95 percent interval for k of n (compute it from the binomial distribution yourself; do not use a library table).

## Tables to produce
1. For every block class and stratum above (counted = Y): n, count of each outcome, M1 k/n with its exact interval, M2 k/n with its exact interval.
2. The same for tier T1 only, strata A and O.
3. Stratum A, depth split: abstract versus body, for AMPAR and NMDAR.
4. Family collapse: rows with `family` = F1 and block AMPAR (counted = Y) are one research family; replace them by one single row carrying their common outcome if all agree (else the modal outcome, tie = reduced), and recompute the AMPAR stratum A line (M1, M2, n, outcomes).
5. Paper-level: one count per (pmid, block) over all counted = Y rows (strata ignored); if a paper has several outcomes for that block, use the modal outcome, tie = reduced; give n, outcome counts, M1 and M2 with intervals for AMPAR, NMDAR, BOTH.
6. Sensitivity: counted = Y plus counted = S, AMPAR and NMDAR (n, outcomes, M1, M2 with intervals).
7. Shrunk prior for AMPAR, in each stratum cell with n of at least 5 (strata A, A-LowMg, A-other, O): prior over (reduction-or-abolition, persistence, rise) = (0.6, 0.3, 0.1) under M1; posterior mean = (n0 x prior + counts) / (n0 + n) for n0 = 5 and n0 = 10. Cells with n below 5 are reported as "not informative".

## Output
`RESULT_BLIND_RECOMPUTE.md` (tables 1 to 7, assumptions, the line "I read only the brief and INPUT_TABLE.tsv") and `compute.py`. At the end say whether any step was ambiguous in this brief.
