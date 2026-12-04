# RESULT ADV-445: synthesis v2.1 and operator page v2.1, the ADV-442 correction list applied (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and allele-class level only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug, vector or oligonucleotide in this folder. No mandate bound, `mandate_watch` not touched, SCI_CODEX not contacted, Codex dossiers not opened, the held ADV-407 worktree and the sealed ADV-174/ADV-175 material not read, RP-045 not touched, no outside contact, no spend, no delegate, no refusal and no challenge page in this window. Own worktree `sci-adv445-20261204`, merged with development/main at the start (05afc06e9) and again at a957db6d9 (ADV-444). The order file `assignments/ADV-445.md` was not on my start SHA (the host's first push was refused); I read it from the host's checkout and the host's message confirmed its landing at 5f72ae892. Duplicate check by content: grep over the tracked md and tsv of `advisor_pilot_20261113/` for "v2.1", "V2_1", "v2_1": no synthesis or page v2.1 (the hits were unrelated files); the window did not stop.

Files: `SYNTHESIS_V2_1_ADV445_SCI_20261204.md`, `OPERATOR_PAGE_V2_1_ADV445_20261204.md`, `CHANGE_RECORD_ADV445_SCI_20261204.md` (every K item and the source line of every changed sentence), `PREDICTIONS_ADV445_FIXED_BEFORE_THE_RECOUNT.md`, `receipts/recount_k3_adv445.py` and `.output.txt`. Originals in `adv439_cumulative_synthesis_v2_sci_20261204/` are unedited. No file outside this folder is edited.

## Decision first

1. **The page can go to the operator as v2.1.** All 15 K items accepted (0 rejected); K1, K2 and K15, the three that had to be fixed before sending, are applied: the page carries one order (the ADV ruling, with the interference test as a zero-animal parallel row); decision 2 is no longer "mark the drafts ready" (the drafts are drafts, 2 of 14 wording items are repaired by dated rulings, 12 are left to the authors, the reader had seen the author's counts, and readiness is an ADV ruling); the GO action sends only the RNA brief and the replacement brief until the pup and slice "Current values" boxes of ADV-440 are written (ADV-443, running, not on main).
2. **Recount by script (K3):** reached 69 to 65 (A 11, C 58 to 54), non-null reached 62 to 58, in-class 4 to 3 = 5.2 percent (the narrowing removes L08 in NSE, SPL, MWW, MSD). Same as the K list; the script ran before the old numbers were reused, but I had read the K list's figures first (declared in the predictions file), so it confirms the K list and is not an independent blind recount.
3. **Two things beyond the list:** the page quoted the joint plan v1.2.1 and index v3.1; ADV-441 landed and carries v1.3 and v3.2, so the count block cites v1.3 and marks the slice sizing basis PROVISIONAL (ADV-440, ADV-441). And K11 is added as premise P17, UNMEASURED, with the limit that the ADV-423 matrix has no age column.
4. **One detail the sources disagree on, not settled:** ADV-412 prints the organoid arm's reading time as week 7 in section 1 item 5 and week 16 in the R3 row and the later correction; P17 prints both.
5. **Limits:** the page is 7,136 bytes against 6,958 for v2 (+2 percent), one page by the v2 standard; no blind reader was used (not ordered), so the v2.1 text is read by me only, and each changed sentence has its source line in the change record. K9 and K12 are carried from the K list for the search strings and ADV-386 (named in the change record). The 12 "unapplied wording items" statement rests on ADV-441's GO action line, not on re-reading addendum v2 and index v3.2.

## Predictions scored (`PREDICTIONS_ADV445_FIXED_BEFORE_THE_RECOUNT.md`)

| # | Prediction | Outcome |
|---|---|---|
| 1 | counts 69/58/62/4 to 65/54/58/3 = 5.2 percent | **Held** (not blind; declared) |
| 2 | K1, K2, K15 accepted; K14 by deletion | **Held** |
| 3 | K13: nine rows | **Held** (nine rows counted; split 4 and 5) |
| 4 | K11 as P17 UNMEASURED plus a limit | **Held**; one source inconsistency found |
| 5 | v1.3 changes the page's quoted plan; replacement 64 to 75 only if arm carried; 14 items still partly unapplied | **Held** |
| 6 | ADV-443 not landed | **Held** (checked after the second fetch) |
| 7 | page needs one cut | **Held in part**: two blocks compressed; length still +2 percent over v2 |
| 8 | no new MEASURED, no amount | **Held** (grep of the page and record for mg, dose, regimen found nothing) |
| E-A / E-B | E-A (faithful carry with lost caveats): 12 or more of 15 accepted in full; E-B counterexample (three or more rejected) | **E-A held**: 15 of 15 accepted, 2 with a reasoned detail; no K item read its source more narrowly than the source allows |

## Validation rule (research decisions only)

- **Decision named:** whether the operator page goes to the operator as v2.1, and with which decisions (the register of first contact; the kind of laboratory first).
- **Minimum useful result:** a dated v2.1 synthesis and page with each K item accepted or answered, each changed sentence tied to a source line, the K3 counts recomputed by script. Delivered.
- **GO action:** ADV rules the page ready and sends it; the order in force goes into the portfolio rows by dated lines; the RNA brief and the replacement brief may go in the register the operator chooses; the pup and slice briefs after ADV-443's boxes; the partner drafts after ADV rules their readiness.
- **NO-GO consequence:** ADV-365 and ADV-375 pages stand as the operator-facing order and v2.1 stays a dated pointer; v2 (which carries two orders) must not be sent.
- **Inconclusive use:** if ADV judges v2.1 not one page, cut the dropped-or-narrowed paragraph and the counts block first, keeping the order in force and the two decisions.

## Cost (measured)

`session_model_census.py --json --dir <own project folder>` before the closing commit (later writes not counted): 56 turns, claude-sonnet-5-5 on 56 of 56 turns, effort read back high on 56 of 56, first-turn context 32,321, peak context 157,115, cache creation 146,410, cache read 5,267,435, output 39,007. No delegate. No spend.
