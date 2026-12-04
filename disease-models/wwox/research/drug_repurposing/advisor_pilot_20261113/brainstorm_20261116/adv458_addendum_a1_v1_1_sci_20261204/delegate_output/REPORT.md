# Diff-only read of A1 v1.1 (delegate report)

Scope: BRIEF, the diff, the v1.1 file (context lines), the script and its output. I ran only the given script with python3 -I (calibration reproduces draft 1; v1.1: 8064 combinations, 0 without outcome, 0 acceptance violations).

## 1. Repairs applied as described
- R1 YES. A7 step 3: "if D or U is ADVERSE on any statement, or Q4 is NOT SHOWN -> X8"; X8 row: "a CONFIRMED shortfall with D or U ADVERSE on any statement". Script: 396 combinations NO_BRANCH -> X8.
- R2 YES. Step 4: "LOW with at least one ratio reached ... -> X2 (a LOW product that reaches no ratio gives X9)"; step 5 lists it; X2 row "at least one ratio reached". Script: 2 combinations X2 -> X9.
- R3 YES. "at spreads of 0.08 and 0.10 (at 0.12 both columns need 7)"; matches the table in the file (0.12: 7 / 7; 0.08: 5 vs 4; 0.10: 6 vs 5).
- R5 YES. V3a: "...and the pellet-sensitivity control PC raises pellet share by at least 0.10 on Q2 (both parts, as in the brief)".
- R6 YES. V4 sentence: "wherever X2, X3 or X6 or a line of Section A8 asks for Q3 EQUIVALENT ... it is read on the additive expectation whenever V0 reads above N"; X3 row "(Q3 on the additive expectation when V0 reads above N)"; A8 X3 line "Q3 EQUIVALENT read on the additive expectation when V0 reads above N". (See wording note W1.)
- R7 YES. A3 "Pelleted is also not yet aggregated ... nuclear or chromatin-associated"; A4 label "PELLETED does not say aggregated"; X6 and A8 X6 relabelled "pelleted". PMID 11719429 is the Bednarek row (nuclear localisation), so the citation is supported by the file. Remark: "fractionation by compartment, or a lysis that releases nuclei" is a method hint, small but beyond the bare R7 wording (W3).
- R8 YES. New table row for PMID 37974179 plus source row S18; absence statement: "PMID 11896615, tabled above, is not among these eight, and the route by which it entered the table is not recorded here". The eight listed PMIDs count 8. 11896615 was recorded as a disclosure, not added to the query line (reasonable; the brief's alternative).
- R9 YES. "Tyr287 (c.859-861) lies in exon 8, deleted by the exons 6 to 8 product and kept by the exon 7 product ... unknown and not tested here". Coordinates check: exon 8 = c.792-1056 (the file's own geometry); codon 287 = c.859-861; the exon 7 deletion c.606-791 does not touch it. "claim" changed to "result" (harmless).
- R10 YES. "in the held record ... GTA (valine), synonymous with the wild-type codon 202 (GTG), so the product equals p.Pro203_Arg264del exactly (c.606_791del and c.607_792del are different cDNA that give the same protein); the laboratory still reads the junction from its own sequence (AV2)". Consistent with the file: codon 202 = c.604-606, first two bases + c.792; residues 203-264 = c.607-792.

## 2. V3b clause in the eight places: YES in all
1 terms V3b ("for every statement or line ... per-molecule Tier-2 signal ... a reading on Tier 1 alone is reported as a Tier-1 finding and does not count"). 2 A3 S row ("V3a passed and V3b passed on the per-molecule Tier-2 signal"; I row likewise as counterexample). 3 A7 step 4 first sentence. 4 sentence after step 5. 5 X2, X3, X6, X7 rows. 6 A8: X1,X2 line (both cells), X3 line (both cells), X6 line. 7 A11 minimum useful result and inconclusive use. 8 A9 item 7 (Tier-1-only configuration; also referenced in step 4 and X7).
Remaining places resting on V3b without the per-molecule wording: none found. The only uses of "V3a and V3b" without it are step 1 ("not needed for the product's own labels"), which is not a no-effect reading. The A8 X6 lead cell ("held, with the finding named") carries no condition but depends on the outcome X6, which is gated.

## 3. Paths to a no-effect reading that skip V3a, V3b per-molecule or Q4 EQUIVALENT
None. Trace: X0/X1 exit first; step 3 takes every confirmed in-band or Q3-only shortfall (and above-band goes to X9 by its own sentence); step 4 sends V3a-not-passed or V3b-not-per-molecule (including Tier-1-only) to X7 before any of X6, X3, X2; X6, X3, X2 each require Q4 EQUIVALENT in the text; anything else falls to X9. Q4 NOT EQUIVALENT with nothing confirmed ends in X9 for all three.
Observation, not a path around the gate (pre-existing in draft 1): X6 does not require the rows to be EQUIVALENT, so a PELLETED product with some row NOT SHOWN or a not-yet-repeated SIGNAL goes to X6 (step 4 precedes step 5). The A8 X6 wording is "not shown affected to R*", which is weaker than a no-effect statement, and the acceptance test as stated is met. See W2.

## 4. Script against the text
Faithful. `new` follows steps 1-5 in order: X0; X1; step 3 (q4 != EQUIV -> X8, else X4 if Q1a/Q1b/Q2 else X5); above-band-only -> X9; `not v3a or v3b != "PM"` -> X7 (Tier-1-only configuration cannot have PM, so also X7); PELLETED and Q4 EQUIV -> X6; X3; X2 with rows ALL4 or REACHED_SOME; else X9. `headers_new` matches the table rows. No class of disagreement found. Not modelled (abstracted into the rows flag, so unchecked by the script): the "all four ratios" detail inside X3, the additive expectation for Q3, and the above-band wording. The count X6 = 12 includes rows NS_OR_SIGNAL, which confirms the observation in 3. The script's "classes" of change (1, 2, 3, 3b, E1) cover all changes; E1 (PELLETED with Q4 not EQUIV: X6 -> X9, 24 combinations) is the declared X6 choice and is reasonable (stated and required by the acceptance test).
Draft 1 comparison uses "V3 passed = V3a and V3b on Tier 1 or Tier 2", a fair reading of brief 1.1.

## 5. Additions beyond the list
No ticket id added (ADV-416, ADV-447 etc. were already in draft 1); no dose, concentration or amount; no individual-level detail (the Dong row is a published case, identifiers allowed). The Dong row summarises abstract content (breakpoints by gap PCR and Sanger; different deletion on the other allele); I cannot check this against the abstract from this folder. Small items beyond the bare list: the compartment-reading hint in A3 (W3); X6 requiring Q4 EQUIVALENT (declared choice; judged acceptable and necessary for the acceptance test); the intro paragraph on versions 1.2 and 1.3 of the brief (provenance text, not science).

## 6. Wording leaks
- W1. The V4 sentence says it applies wherever "X2, X3 or X6 or a line of Section A8" asks for Q3 EQUIVALENT; only X3 and its A8 line carry the parenthetical; X2 ("all rows EQUIVALENT"), X6 and the A8 X2 line do not. Not contradictory (the V4 sentence governs), but the tie is stated in two forms.
- W2. Step 5 lists "a SIGNAL not yet repeated" under X9, yet a PELLETED product with a SIGNAL and nothing confirmed is taken by step 4 to X6 (pre-existing; X6 states "not shown affected"). A reader could expect X9.
- W3. R7 hint "fractionation by compartment, or a lysis that releases nuclei" is a method suggestion not asked for; harmless but is an addition.
- No stale "aggregate" label found for X6 (renamed "pelleted" in X6 rows, A8 and A3). "aggregates the added copy" in X4 and "inactive aggregate" in A3 are about the added copy and the generic descriptor, not stale. Intro still says "written against 1.1" while the V3b clause is that of 1.3; this is stated openly, not a leak.

BLOCKING defects (a path to a no-effect reading without the conditions, or a repair not applied): 0; wording defects: 3 (W1, W2, W3; all minor, none changes an outcome).
