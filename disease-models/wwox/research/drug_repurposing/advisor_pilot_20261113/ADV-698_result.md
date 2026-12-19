# ADV-698 / ADV-699 — result

Orchestrator (ACTOR_ID `orchestrator`), 2026-12-19. Landed on `main` as `b34f13972` (merge of the batch commit `280b33ebf`); publication `gate=PASS verified=ls-remote`. CI for the landing commit: `Public release gate` #4299 in progress at the time of writing; `Publish the shareable view` #1087 completed success.

## ADV-699 — the exact sentence added to LEGEND_CORE section 17

Two lines are added (the sentence and a blank line); 21d and 21e are not edited. Verbatim:

> **Who starts it (existing authority, none created):** the weekly and threshold triggers are conditions that `growth_anchors.py check` reports and nothing fires, so a batch begins when the Orchestrator starts it — it decides "whether a candidate is ready" and `CANONICAL_BATCH_COMMIT` under gates 0–5 (`roles/orchestrator.md`; §21d), on `main` as §21e leaves writable — usually on an ADV host assignment recorded as `MANUAL` with that assignment named as the starter, and crossing the threshold means only that the next batch propagates the candidates or records why not.

It records what `roles/orchestrator.md` and 21d/21e already say and grants nothing: it states that nothing fires the threshold, who decides, and that the usual starter is an ADV assignment recorded `MANUAL`.

## ADV-698 — BATCH_20261219_001

Population: the five candidates filed 2026-12-19 (`ADV-TX003FAM3`, `ADV-CARDRECEIPT`, `ADV-KDPMID`, `IT-MTBLS12344-HELD`, `IT-NOTHELD-MISMATCH`). Duplicate check against `BATCH_20261218_004`: none of the five had a disposition. Drift `FRESH` before and after the last merge; snapshot `backup/20261219_1200` taken first; LINT WARN before and after (pre-existing warnings only). The older four candidates and the two MAJOR Part 2s were not touched.

**All five PROPAGATED.** Dispositions are appended in each candidate; scope and keys are in `state_history.md` section 4 and `state_manifest_current.md` section 4 (5 candidates propagated, MANUAL, starter ADV-698).

| Candidate | Applied | Held or varied |
|---|---|---|
| TX003FAM3 | correction note in the TX-003 entry; ledger notes (family-3 safety line, CMA/lysosome line); qualifiers at N-11 and the constraint line of the mechanism map | proposal 2 re-examined in the batch: "much better profiles" is a comparative statement against proteasome inhibitors only; stays, with a dated note; not carried into strategies |
| CARDRECEIPT | panel pointers in the `locator` of 10 assertions (8 of 9 in C04, E02, G01), cards rebuilt by the bridge | **variant**: `receipt` not repointed (read as one id by the join and the checker); where only a range is named (C04 GLU10 and WT) or no receipt names the panel (E02, G01) the note says so |
| KDPMID | `A-KD-1` source now carries PMID 36537114; coverage reads 2 distinct papers, 0 naming no paper; the shared-patient caution and the no-inference-at-count-time caution travel with it | `assertions_naming_no_paper` not renamed (as briefed) |
| MTBLS12344-HELD | holdings notes in PMID42909904 manifest, PAPER 567, LIT-0838; E03 card and packet no longer say "not publicly retrievable" | the candidate's "standard-matched" was **not** written: no column names a standard match; written as "MSI:1 in all rows". Not applied, outside the targets: E04 (card, packet) and ranking `units.tsv` / `unit_caveats.tsv` say pyruvate and lactate "could not be read" while the held file has an L-lactate row; they need a reading decision |
| NOTHELD-MISMATCH | notes on PAPER 177, 179, DL-BIO-095, DL-METH-098, DL-MECH-011, four manifests; `ADV-698_holdings_note_PMID33914858.md` beside the delivered documents | **PAPER 204 not applied** (already superseded by its own 2026-10-20 reading update); the seven delivered or frozen copies of the 33914858 sentence and the delivered report stay as written; paper-registry line 120 untouched (different object) |

Regeneration, in order: card bridge, join, coverage, ranking (37 interventions, order unchanged; the diet unit keeps position 6 in G3), the view in five languages for both sources, shareable package. Suites run green: structured data, documented commands, section references, stop policy, release surface, deep-dive manifests (208, 5 skipped), cards-early, repurposing view (242, rc 0). `copied_card_sentences.py` against the parent: 8 replaced texts, 0 still held.

## Verified blind versus inferred

Re-derived by one blind verifier (sonnet, effort high; second-reader rule of 2026-11-25): that all ten "not held" statements are false now; that three copies of the MTBLS12344 assignment file exist (two byte-identical, one JSON under a `.tsv` name), 14 rows, 12 distinct metabolites, MSI:1 in 14 of 14, no pyruvate, no polyamine, L-lactate present; the ten receipt gaps and the manifest entries naming each panel; that PMID 36537114 is Chong 2023. **The verifier lapsed once:** for V1 item 4 it displayed lines from forbidden ADV-685/645/689 files, so item 4 is only partly independent.

Inferred, not verified: "held since" dates are file times and can be bulk-copy times (an upper bound); whether the 33914858 sentence meant the retrieval route or the holdings; the manifest artefact `S_fig_p12_170dpi.png` for D01 is not on disk (not in the edit set).

## Gate review on the added lines

The push reported 22 REVIEW lines on added lines (292 on the tree). They are whole-line flags on regenerated view pages and the shareable package (data lines that embed card text) and on one manifest line I appended a note to. For the one line checked in detail, the shareable package line 542, the concentration pattern matches the same 6 strings before and after the change, so none comes from my text; the person-noun flags come from existing card wording on lines that were rewritten. I did not check each of the 22 against the old tree one by one.
