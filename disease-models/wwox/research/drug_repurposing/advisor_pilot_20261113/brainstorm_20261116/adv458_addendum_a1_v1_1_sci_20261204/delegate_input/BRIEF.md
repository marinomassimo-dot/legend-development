# Brief: diff-only read of a revised design addendum (hypothesis level)

Hypothesis-level research documentation about a cultured-cell measurement design. No treatment guidance, no individual-level information, no dose or amount of anything. You contact nobody outside and read only the files in this folder.

## What you have
- `DIFF_A1_DRAFT1_VS_V1_1.txt`: unified diff of draft 1 against version 1.1 of the addendum (only changed lines).
- `ADDENDUM_A1_V1_1_...md`: version 1.1 in full, for context of the changed lines.
- `enumerate_outcomes_v1_1.py` and `OUTPUT_ENUMERATION_A1_V1_1.txt`: a script that models the ordered procedure of Section A7 (draft 1 and version 1.1) over every combination of conditions, and its output.

## What the revision was meant to do (and nothing else)
Ten repairs:
R1 a confirmed in-band shortfall of the added copy with D or U adverse on a different statement had no branch in A7 (fell to the catch-all X9): it must go to X8.
R2 a LOW product that reaches no ratio became X2 by vacuous truth: it must require at least one ratio reached, else X9.
R3 the sentence "28 rows needs one more run at 0.08, 0.10 and 0.12" is false at 0.12 (7 versus 7).
R5 V3a omitted the pellet-sensitivity control (PC raises pellet share by at least 0.10 on Q2).
R6 the additive reading of V4 was not tied to Q3 equivalence in X3 and the Section A8 lines.
R7 PELLETED may mean nuclear or chromatin-associated, not aggregated.
R8 PMID 37974179 (a published exons 6-8 deletion case) was in the query line but in no table row; PMID 11896615 tabled but not in the query line.
R9 Tyr287 (Ack1 site named in the abstract of PMID 16288044) lies in exon 8, deleted by the exons 6-8 product and kept by the exon 7 product.
R10 the exon 7 junction codon is GTA (Val), synonymous with wild-type GTG, so the product equals p.Pro203_Arg264del exactly.
(R4 is the clause below.)
One clause (ruling): any GO or no-effect reading that depends on V3b needs the interference positive control (the depressor) shown on the PER-MOLECULE Tier-2 signal (the quantity Q3 tests: WW1 partner engagement per total tag A), not on Tier 1 alone. Eight places need it: terms V3b line; A3 reading S row; A7 step 4 first sentence; the sentence after step 5; the X2, X3, X6, X7 rows; the A8 no-effect lines of X2, X3, X6; A11 minimum useful result and inconclusive use; and a line for the Tier-1-only configuration.
Acceptance test: every combination falls in exactly one outcome; no outcome is a no-effect reading (X2, X3, X6) without V3a, V3b on the per-molecule Tier-2 signal and Q4 EQUIVALENT.
One edit beyond the list was made on purpose: X6 now needs Q4 EQUIVALENT (otherwise the acceptance test fails). Judge it as a stated choice, not as a defect in itself.
Constraints on the text: register stays open and neutral; no internal ticket ids added; no scientific claim beyond the list; no dose, concentration or amount; no individual-level detail.

## What I ask (report in `REPORT.md`, written to the output folder given in the dispatch)
Use only the diff, the full file for context and the script. For each point, answer YES / NO with the line quoted:
1. Is each of R1, R2, R3, R5, R6, R7, R8, R9, R10 applied in the changed lines, and is each one applied as described (not more, not less)?
2. Is the V3b clause present in all eight places? List any place where a no-effect or "stable, inert" reading still rests on V3b without the per-molecule wording.
3. Does the changed text introduce any path to a no-effect reading (X2, X3, X6, or an A8 line) that skips V3a, V3b per-molecule or Q4 EQUIVALENT? Trace the A7 text yourself before opening the script.
4. Does the script model the version 1.1 text of A7 faithfully (compare its `new` function with the A7 steps and the table rows)? Name any combination class where script and text disagree.
5. Does the changed text add anything scientific beyond the list, a ticket id, an amount, a figure of dose or concentration, or individual-level detail? (A published paper's identifiers are allowed.)
6. Wording leaks: any sentence in the changed lines that contradicts another sentence of the file, or leaves a stale label.
Finish with one line: BLOCKING defects (a path to a no-effect reading without the conditions, or a repair not applied): N; wording defects: N. Do not propose new science. Be brief.
