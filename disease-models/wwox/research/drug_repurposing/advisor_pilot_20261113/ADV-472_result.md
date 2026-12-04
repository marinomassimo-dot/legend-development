# ADV-472 result · bovine lactoferrin dossier: coverage completion (SCI_CODEX dossier, read only)

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv472`, 2026-12-04. Recipient: ADV. Research use only. Not medical advice. No dose, concentration, occupancy percentage or exposure figure of any drug is written in this work; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; its branch was read with `git archive` into a private temp folder; the read-receipt ledger was not touched; nothing integrated; no delegate; no outside contact; the held ADV-407 worktree not read.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 42 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,415, peak context 164,402, cache read 3,742,749, output 40,300. No delegate.

**Records:** `ADV-472/REVIEW_bovine_lactoferrin_coverage_completion_20261204.md` (the new dated record; `ADV-469/REVIEW_bovine_lactoferrin.md` is not edited) and `ADV-472/PREDICTIONS_before_reading.md` (written before any of the six sources was opened).

## Headline

- **Every cited source is now reached: 10 of 10.** The dossier cites **ten** distinct external primary sources (access.tsv has 10 rows; the README links the same 10), **not twelve**: the "twelve" in ADV-469 and in this assignment cannot be reproduced; no twelfth external source exists in the dossier's files. Depth: open full text 5 (ELFIN, Ochoa, van de Looij; new: Kamemori, Wang), abstract only 5 (Mikulic; new: Itell, Harada, Talukder, Fillebeen).
- **Replay equals the printed table:** the dossier's `replay.py` was run and its `derived.tsv` is byte-identical to the shipped one (30 quantities); I also recomputed all 30 independently from the README's printed numbers: **30 of 30 match**.
- **Verdicts on the ten new claim groups: REPRODUCES 7 whole, 2 reproduce in the part that could be read with the rest NOT CHECKABLE (Talukder's Fig. 3 caption detail; Fillebeen's Table II values and ratio), 1 reproduces in direction with wording stronger than the held record, FAILS 0.** Combined with ADV-469: 17 claim groups, 0 fail.
- **The six animal/cell sources support the dossier's sentences as worded, and in 5 of 6 the dossier is more cautious than the source's own abstract** (Itell, Harada, Kamemori, Wang, Talukder). None of the six measures intact protein with occupancy in neural parenchyma, which is the dossier's own stated gap.
- **WWOX baseline: holds.** The README and pretest statements match the held record on `main` (juvenile mouse cortex/hippocampus and organoid RNA, no labile-iron measurement); PubMed, 2026-12-04, `WWOX AND (iron OR ferroptosis OR ferritin OR "iron metabolism")` gives 3 records, all non-neural, none a labile-iron measurement; `WWOX AND (lactoferrin OR transferrin OR "transferrin receptor")` gives 0. The one wording drift: the pretest's "developmental control linked loss of glial iron uptake to a first-sheath defect" is more specific than the held record's "fewer myelinated callosal axons and mature cells" (primary Cheli paper not opened; Europe PMC returned HTTP 500).
- **One useful addition:** an uncited paper by the Talukder group (PMID 14532686, abstract only) reports bovine LF given alone into the duodenum of young calves reaching CSF, which would soften the dossier's "endogenous contribution" caveat for that species (not the occupancy or human limits).

## Predictions (`ADV-472/PREDICTIONS_before_reading.md`)

Predicted 3 of 6 clean, 2 softened, 1 not checkable, with delivery-chain claims the likeliest to soften. **Observed** 4 of 6 clean, 2 clean at abstract depth with caption/table detail unreachable, none softened; the direction was reversed (the dossier understates relative to the sources). Explanation A (faithful carry) held; B (chain inflation) had no observable at the source level. Counterexample to A sought (identifier resolving elsewhere, finding absent from the abstract or open text) and not found.

## Checks before writing "not held" or "unreachable" (dates, queries, corpus)

2026-12-04. JBC (Fillebeen) and Journal of Dairy Science (Talukder 2002): HTTP 403 challenge pages: **results, routes stopped, not retried.** A further attempt to find an open copy through a scholarly-index API was **refused by the session's auto-mode classifier** (unauthorized access): recorded, **not retried, not worked around.** Kamemori's J-STAGE PDF: HTTP 200, read. Europe PMC: no open full text for Mikulic, Itell, Harada, Fillebeen, Talukder 2002, Kamemori; REST full text of the Cheli paper HTTP 500. Closed full texts were not requested from the operator. Tracked-file check (outside the two large registries) for the six PMIDs: 0 hits. A procedural slip is recorded in the record (one list-only grep reached `registries/`).

## What this did not do

- Mikulic remains abstract-level (p = 0.24, n, age and the composition values from its full text are still NOT CHECKABLE); Fillebeen's Table II and Talukder's Fig. 3 caption likewise.
- The Cheli paper behind the pretest's developmental-control sentence was not opened.
- The twelve-versus-ten discrepancy is reported, not resolved: it may reflect a counting convention of ADV-469 that I cannot see.

## Validation rule

- **Decision named:** whether the lactoferrin dossier can be labelled independently reviewed in full, and whether a failure pattern in indirect-evidence dossiers should reorder the remaining batches.
- **Minimum useful result:** every cited source reached, support files opened, replay run and compared, WWOX baseline checked, claim verdicts with source sentence beside each, a coverage count. **Met** (10 of 10 reached, depth stated per source).
- **GO action:** label the dossier "independently reviewed, 2026-12-04, all 10 cited sources reached (5 at open full text, 5 at abstract), no failed claim", with the three limits in §7 of the record attached (abstract-only details NOT CHECKABLE, the pretest sentence 9c, the 10-not-12 count). The reviewed-delta note path is as ADV-469 stated; its precondition (read the six sources) is now met. Do not reorder the remaining batches on a failure pattern: none appears.
- **NO-GO consequence:** the label stays "clinical and arithmetic part reviewed" (the ADV-469 GO action) and the mechanistic half carries the three abstract-depth sources without their numbers.
- **Inconclusive use:** one dossier, and indirect evidence did not produce a failure pattern here (0 of 17); with ADV-469 that is 0 fails across 3 dossiers chosen non-randomly. It supports "fidelity is high; coverage is the limiting quantity", not a failure rate for the thirty. Five abstract-level sources mean the review of numbers in three of them is open.

## Next command

For the ADV host: record the decision on the label; if the remaining batches go ahead, keep the coverage target explicit in each assignment (all cited sources reached, or the unreached ones listed with the reason) and count the cited sources from `access.tsv` rather than from the narrative.
