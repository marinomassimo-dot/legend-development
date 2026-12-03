# Blind recompute brief (counts only)

You receive one table, `INPUT_TABLE.tsv` (tab-separated, 19 rows, same folder as this brief). Read only this brief and that table. Do not open any other repository file, do not search the web, do not guess what the rows are about. You are checking arithmetic, not biology. Write your answer to `RESULT_BLIND_RECOMPUTE.md` in this same folder. Write your own small script in this folder or compute by hand; do not look for any other script.

## Columns
`id`, `paper` (anonymous letter), `species`, `stratum` (N or G), `tier` (P1, P2 or L), `class` (readout class), `pup` (sub-label, `-` for none), `outcome` (`deficit`, `none`, `opposite`, `mixed`, `altered-other`), `autonomy` (A, X, U), `depth` (abstract or body), `counted` (Y = primary, L = sensitivity only), `flagged` (Y/N), `unit_stated` (Y/N), `blind_stated` (Y/N), `gap_days` (number or `-`).

## Definitions
- **Primary cells** = rows with `counted` = Y. "Sensitivity (tier L added)" = rows with `counted` in {Y, L}.
- **Direction denominator** of a group = number of cells with outcome in {deficit, none, opposite, mixed} (`altered-other` is excluded from this denominator).
- **Direction share, lower** = deficit / direction denominator (mixed counted as not deficit). **Direction share, upper** = (deficit + mixed) / direction denominator.
- **Any-difference share** = (deficit + opposite + altered-other) / all cells of the group.
- Every proportion is reported as `k/n = value [low, high]` with the exact two-sided Clopper-Pearson 95 percent interval (3 decimals). If n = 0 write `n/a`.
- Paper-level check: for each (paper, class) pair among primary cells take the modal outcome; if two or more outcomes tie for the mode, code `mixed`; then apply the same shares to these (paper, class) cells.

## What to compute
1. Totals: rows, counted tally, primary cells, primary papers, species counts, and for tier-L-added: cells and papers.
2. The shares above (counts of each outcome, direction lower, direction upper, any-difference) for the primary cells: all; by class (neuronal, interneuron, oligo, astro, metabolic, signalling); by stratum (N, G); by depth (abstract, body); by autonomy (A, X, U); by tier (P1, P2).
3. For `pup` = PUP-int: primary, and with tier L added. Also say how many primary cells have each of the other `pup` labels (PUP-oligo, PUP-sig, PUP-sterol).
4. Sensitivities: primary plus tier L; primary with `flagged` = Y removed; primary tier P1 only; tier-L rows alone.
5. The paper-level check described above.
6. Reporting among primary cells: number with `unit_stated` = Y, number with `blind_stated` = Y, number with both, number of tier P2, and for the cells with a numeric `gap_days` the sorted gap values and the number at most 3.
7. Mapping check. Using q = 0.5 s + 0.015 (1 - s) for a pass probability q from an effect-existence share s, give s for q = 0.30, 0.35, 0.25, 0.25 (s = (q - 0.015) / 0.485), then the any-of-four probability by independence 1 - (1-0.30)(1-0.35)(1-0.25)(1-0.25), and the ratio 0.50 divided by that value.

State at the end of the file which numbers you computed by script and which by hand, and anything in the table that looked inconsistent or ambiguous to you (for example a row that could be read two ways). Report the numbers only; do not interpret them.
