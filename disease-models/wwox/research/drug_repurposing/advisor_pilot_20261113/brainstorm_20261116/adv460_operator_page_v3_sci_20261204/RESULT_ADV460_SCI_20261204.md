# RESULT ADV-460 (SCI, 2026-12-04): operator page v3

Hypothesis level; research decisions only; not medical advice; no dose, regimen, concentration or amount of any drug; no individual detail. No mandate bound or touched; SCI_CODEX not contacted; the held ADV-407 worktree, the frozen RP-045 prediction and the sealed ADV-174/175 material not read; no outside contact, no spend, no refusal or challenge met. Own worktree `sci-adv460-20261204`, merged with main ee0a924b2 before reading. v2.1 and every earlier file are unedited.

## Headline
`OPERATOR_PAGE_V3_ADV460_20261204.md` exists: five choices with what each answer changes in mice, litters and cell conditions and a stated fallback, five lines of change since v2.1, a "rely on / conditional" block that carries the corrected laboratory-map facts, a "not needed" line and the validation rule. One receiver read fixed three real defects (below); the fixed text was not re-read (one delegate allowed). The page is still over one printed page: about 660 words outside the table and the source list, plus the table (about 560 words); a reader asked to cut would cut the history lines and the literature record in row 2.

## Duplicate check by content
2026-12-04, before writing: `find` for `*operator_page*` and grep for "operator page v3" / "OPERATOR_PAGE_V3" over `disease-models`: only v2, v2.1, the ADV-375 page, a blind-input copy, two portfolio rows that mention the page as pending, and the assignment. No v3 existed.

## One finding the page needed and the assignment did not state
The assignment's "95 of 110 cells reached" is on the **matrix as first printed** (sterol line with seven kinds). v2.1 uses the **narrowed** sterol line (65 of 88). Own script `receipts/recount_basis_adv460.py` (output beside it) on the held cell files: printed basis 69 of 88 and 95 of 110; narrowed basis 65 of 88 and **88 of 110** (81 reached outside the null column; 58 before). The narrowing of the new columns is my reading (the sterol line then reaches only deletion, NMD-sensitive nonsense and frameshift), not a held statement. The page quotes 88 with its basis and 95 with its basis and warns not to compare them. Added reached cells on the narrowed basis: 23, of which 21 conditional and 2 unconditional (the generic seizure line, A in all three new columns): the assignment's "every added cell conditional" is therefore true of the gene-specific lines only. In-class WWOX data: 3 of 81 (3.7 percent; v2.1 had 3 of 58).

## Predictions against outcomes (`PREDICTIONS_ADV460_FIXED_BEFORE_THE_RECOUNT_AND_THE_READ.md`)
| # | Prediction | Outcome |
|---|---|---|
| A | E1 (basis only) gives 65 and 88 of 110 (0.75) | **HELD** exactly; E2 refuted (L08 cells are the whole difference) |
| P1 | receiver names the choices and what it would answer (0.85) | HELD: answers choice 1 first, picks Assess, amount-only arm, 22 per arm |
| P2 | at least one undefined term (0.80) | HELD, many: the page leans on v2.1 vocabulary (pup panel, slice, interference test, reach, floxed, Cre); added "terms are those of v2.1" and defined reach, equivalence, receptor type |
| P3 | "conditional" read as experimental conditions (0.60) | **NOT MET**; the misreads were others: "reached" as efficacy, "0 mice" as no animal work in the programme, "costs 4" as money |
| P4 | fallback read as consent (0.50) | **HELD**: "8 per arm" read as an approved design; page now says "a pilot-sized reading, not an approved design" |
| P5 | one untraceable number (0.40) | HELD, two: "186" meaning two things (qualification total and 138 plus 48) and "88 to 110 cells" against "23 added" |
| Length | body at most about 450 words | **MISSED** (about 660); explanation E2 (numbers in the table, prose short) was only partly achieved: the table cells carry the length |

## The receiver read (one delegate, `legend-delegate`, sonnet, effort medium as dispatched)
Input only `delegate_input/PAGE.md` (the first version of the page; sha256 prefix 51e0f7aa9ab625f9); report `delegate_output/RECEIVER_READ_REPORT.md`; 31,209 subagent tokens, 2 tool uses, about 48 s (harness). Disposition:
| Finding | Class | Done |
|---|---|---|
| "88 to 110 cells is +22 but 23 cells added" | real defect (cells added vs reached cells added) | fixed: "23 reached cells added" |
| "each added mouse per arm costs 4" unexplained | real defect | fixed: two comparisons, two groups each |
| "186" is both the qualification total and 138 plus 48 | real defect | fixed: "138 becomes 186, 230 becomes 310", 48 of qualification stated |
| "No research line waits" against "nothing is sent" | misread | fixed: only partner-facing sending waits on choice 1 |
| fallback read as approval; "accepted as a draft" read as approved | misread | fixed (wording) |
| "0 mice" read as no animal work anywhere | misread | fixed ("cell work, no mice in (a) and (b)") |
| "chance 0.16" read as chance a study is right | misread | fixed ("equivalence shown in about 1 trial in 6") |
| "oligodendrocyte receptors" unnamed | gap | fixed (AMPA type) |
| unexplained jargon (pup panel, slice, floxed, Cre, c.410G>A, P47T) | v2.1 vocabulary | not defined again (repetition of v2.1 is forbidden); "terms are those of v2.1" added |
| cut the sources section, history lines, row 2 record, absences paragraph, rule block | not applied | the source list is required by the order, the corrected facts are required on the page, the rule is required; length stays a limit |
| the reader could not rebuild 76 mice and 23 litters from the page | not applied | they are the plan's own counts (A.3, A.4 of the plan); not rebuilt on the page by design |
One reader of the same model family; the fixed text was not re-read.

## Limits
Counts are the plan's, the addendum's and the brief's own (recomputed by their authors by script, not by me except the matrix basis recount); the narrowed-basis count of the new columns rests on my reading of the sterol narrowing; matrix reach is "could apply", with no effect implied; "95 of 110" and "88 of 110" are cell counts of lines by allele kind, not alleles or patients; absence statements carry their strings, corpus and dates in the sources named, not repeated in full; the partner package is a pending pointer (adv459 not on main); one reader.

## Validation rule (research decisions only)
- **Decision named:** whether page v3 becomes the single current operator page, replacing v2.1.
- **Minimum useful result:** the open choices put in plain words with counts and fallbacks; the corrected laboratory facts carried; one receiver read. Met, with the length target missed.
- **GO action:** send v3 to the operator in place of v2.1; record the choices' answers by dated lines in RP-015 and RP-040 when given.
- **NO-GO consequence:** v2.1 plus its dated lines remain the page; the three defects fixed here would still need carrying to it.
- **Inconclusive use:** if the operator cannot read the page in one sitting, cut the "what changed" lines and row 2's record to a pointer, as the receiver proposed.

## Dated line
2026-12-04: ADV-460 operator page v3 (SCI). Prediction: basis difference 95 against 88 of 110, page about 450 words. Observed: 88 of 110 on v2.1's basis reproduced by script; page about 660 words; receiver found 3 real defects (fixed) and several misreads (fixed in wording); the fixed text not re-read.

## Cost (measured)
`session_model_census.py --json --dir <own project folder>` before this file: claude-sonnet-5-5 on 50 of 50 turns, effort high, first-turn context 32,058, peak context 164,083, cache creation 153,377, cache read 5,021,625, output 44,459. One delegate: 31,209 tokens, 2 tool uses, about 48 s. No spend. No receipts or cards were added (no repurposing_view check owed); the receipts folder holds one script and its output.
