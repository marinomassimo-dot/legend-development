# Predictions ADV-463, fixed 2026-12-04 before any recount and before any v1.5 file exists

Hypothesis level, research use only. Not medical advice. No dose, amount or concentration; no individual detail.

Read before this file (content only, no recount yet): the assignment; plan v1.4 (sheet and Tables A, B, C); index v3.4 and its Annex; results ADV-462, ADV-460B, ADV-452/452B, ADV-458, ADV-456; brief v1.3 Sections 8 (counts, Tables 1 to 4) and 6 (GO gate). Inputs frozen by sha-256 prefix: sheet v1.4 1fe899aa2bffd242; Table A f9988023182a2de7; Table B 32a617e4c7142b03; Table C 768366bc73de3c9c; index v3.4 46a6e6736da5966c.

## Question
After the four landings (index v3.4, brief v1.3, addendum A1 v1.1 and the T4 block, the narrowed reach basis), which cells of the sheet differ from them, and can the sheet be made to agree without touching any other cell or any id?

## Two explanations for the stale sheet
- **E1, local.** The stale statements sit in the places the assignment names (sixth row, PQ3, L9, SC14) plus the cells that quote their numbers (D24).
- **E2, spread.** The v1.1 sixth-row figures (20 rows; k = 4 / 5 / 8; INT line numbers of v1.1; "function readout") and the "stored lysate / undissected" reading of the remainder are repeated in more places than the assignment names (header, section 0 item 9, A.2 prose, B.3, Limits, Table A, Table B, Table C).

## Predicted observables (a grep of the v1.4 text, then a diff check of v1.5 against v1.4)
1. Counting the sheet and the three tables, the v1.4 text carries the v1.1 sixth-row counts or the old remainder reading in **8 to 14 distinct cells or paragraphs** (E2); E1 predicts 5 or fewer. I expect E2.
2. Condition counts for the sixth row: after qualification 138 / 184 / 230 / 276 / 322 / 368 at k = 3 to 8 (k = 7 is new); in all with qualification 48 to 56: 186-194 / 232-240 / 278-286 / 324-332 / 370-378 / 416-424; independent runs 10 / 12 / 14 / 16 / 18 / 20. The v1.4 row prints k = 3, 4, 5, 6, 8 only and a qualification of 48 only (one candidate control).
3. By my own quadrature (written before opening the brief's script), the whole-allele product at true ratio 1.00 reproduces the brief's printed Table 3 cells: 35 rows, k = 3, SD 0.06: 0.54; k = 4, SD 0.08: 0.75; k = 5, SD 0.10: 0.72; k = 6, SD 0.12: 0.62; k = 7, SD 0.12: 0.87; k = 8, SD 0.15: 0.55 (each within 0.01). The v1.4 row's "k = 3 product 0.70 at SD 0.06 and 0.13 at 0.08" belongs to the 20-row basis and will not match the 35-row basis (expect 0.54 and about 0.05).
4. The smallest k per spread on 35 rows is 4 / 5 / 6 / 7 / above 8 at SD 0.06 / 0.08 / 0.10 / 0.12 / 0.15, against the v1.4 row's 4 or 5 / 8 (20 rows: "k = 4 at 0.08, 5 at 0.10, 8 at 0.12").
5. The operator page v3.1 numbers that the sheet reproduces: all counts of its choices 3 to 5 and the reach statement (88 of 110, 81, 3 = 3.7 percent, 23 = 21 + 2). The sheet v1.4 carries **no** cell-reach statement at all (the matrix is not in the sheet); I expect that to be the finding for "restate the reach": it is added, not rewritten. The one place I expect a difference is the qualification range (page: 48; brief v1.3: 48 to 56) and k = 7 (absent from the page).
6. The T4 block adds +24 / +32 / +40 / +48 / +56 / +64 conditions at k = 3 to 8 and +2 constructs; A1 full arm +48 / +64 / +80 / +96 / +112 / +128 and +4 constructs; both +72 to +192; independent runs unchanged except A1 own stage (13 and 19 at k = 3 and 5).
7. SC rows touched: SC14 (rewritten) only among the sharing rows that depend on the remainder. SC21 to SC24 are re-read for A1 and T4 and expected **unchanged**; SC22 may gain one list line. No verdict flips; the 12 kept and 16 rejected stand.
8. New ids: two (D26 = the late-stage A1 arm choice, D27 = the T4 block). None renumbered; the 40 Annex codes and PQ1 to PQ8 all resolve in the new sheet.
9. Diff check: every cell of v1.4 not named in a change list is byte-identical in v1.5 (0 unexpected differences); the sheet text differs in a bounded list of paragraphs.
10. Blind delegate (index v3.4 plus the new sheet extract only): resolves at least 90 percent of the 48 keys (40 codes plus PQ1 to PQ8); 0 to 3 BLOCKING; the likely complaint is a pointer to a sheet section absent from its input and the PQ3 second clause (the spare-cortex question), which the index does not carry.

## Counterexamples
- To E2: if only the assignment's named cells and D24 change (5 or fewer places).
- To prediction 3: a cell outside 0.01 of the brief's printed values; then my quadrature or my reading of "one-row reach" differs from the brief's and the product column is not reproduced (the brief's own script is then opened and the difference reported).
- To prediction 7: a verdict that flips for a row that A1 or T4 touches.
- To prediction 8: a code in the Annex that has no row in the new sheet.

## Validation rule (research decisions only)
- **Decision named:** whether sheet v1.5 replaces v1.4 as the current joint sheet beside index v3.4, brief v1.3 and operator page v3.1.
- **Minimum useful result:** the sixth row, D24, PQ3, L9 and SC14 agree with the sources; two new decision ids with counted options; the reach statement on one basis; a byte-identity diff check; one blind resolution read.
- **GO action:** mark v1.5 the current sheet; the package copy of the index and the sheet extract then name the same question 3.
- **NO-GO consequence:** a disagreement the blind reader or the diff check finds keeps v1.4 current with a dated line listing the cells.
- **Inconclusive use:** the cell list and the disagreement list stay as the record.
