# COMMIT CANDIDATE — CC-20261125-ORCHESTRATOR-ADV280-281-WORDING-01

**Actor:** `orchestrator` (IT) · **Task:** ORCH-ROADMAP-IT59-20261119 (step IT23; ADV-280, ADV-281, ADV-238 remainder) · **Date:** 2026-11-25 · **target_wm_version:** `WM_v7.29` (unchanged)
**Origin of the findings:** `advisor_pilot_20261113/brainstorm_20261116/adv280_next_ten_held_partials_sci_20261125/RESULT_ADV280_INC1_SCI_20261125.md` (CLAIM 033 reserve, PMID 36926521) and `adv239_influence_audit_sci_20261125/` (organoid GAD2 table, `out/unit_values_adv239.tsv`).
**Status:** PROPOSED; unparked 2026-12-19 by ADV-706 (it needs no decision; the 'stays queued' header was mine and the brief of ADV-704/705 kept it out of two batches); applied in `BATCH_20261219_003` (see section 5). Card, investigation, ledger and note wording of the same window was placed by the ordinary route (`it_adv280_281_238_20261125/RESULT_IT23_20261125.md`) and is not part of this candidate.

> Public, disease-level, de-identified. Hypothesis level; nothing here is medical advice. Reference genotype class only.

## 1 · CHANGE CLASS
**MINOR.** Two source-description limits on existing claims. No conclusion, grade, status or number changes.

## 2 · Proposed sentences (English)
| Claim | Sentence |
|---|---|
| `CLAIM 033` (reserve on the WWOX western in PMID 36926521) | «The RT-PCR was run on blood and its product was sequenced; the western used fibroblasts (two samples, one lane each: a control and individual 11); the loading control is drawn as actin (43 kDa) although the supplementary methods also state that vinculin was used as the cytoplasmic loading control; the supplementary methods name fibroblasts from a healthy donor and from individual 13, not individual 11, so the source of the blotted individual 11 fibroblasts is not listed.» |
| `CLAIM 005` (GAD2 in the week-15 organoid) | «GAD2 transcript is higher on average in knockout organoids than in controls; the libraries overlap: one control lies above two of the four knockouts (4 knockout against 2 control).» |

## 3 · What this does NOT do
No claim, grade or ranking change; no new measurement. The wording of cards, investigations, the discovery ledger and the R1 note is not claim text and is not carried here.

## 4 · Blind check (IT, 2026-11-25)
Two blind verifiers (`legend-delegate`, sonnet, effort high stated in the dispatch). The CLAIM 033 sentence was judged by verifier A (verdict SHOULD ADD; the first draft said the methods list no source, but they name a healthy donor and individual 13, not individual 11; the sentence above is the repaired one, which the verifier supplied from the supplementary methods and Supp Fig S5G, by eye). The CLAIM 005 sentence was judged by verifier B (SUPPORTED against the organoid CPM table; overlap and the 4 against 2 counts reproduce). Reports: `it_adv280_281_238_20261125/VERIFIER_REPORT_AS_DELIVERED_A_IT_20261125.txt` and `..._B_IT_20261125.txt`. The repaired CLAIM 033 sentence was written from the verifier's own text, not newly composed.

**Check 3 (2026-12-19, ADV-706; the 2026-11-25 verification was 24 days old).** One fresh `legend-delegate` (sonnet, effort high; one delegate; packet of copies and a written rule to open nothing outside it; its Write tool refused the report file, so the text came back in its hand-back and is held with the packet in job tmp, not committed). Verdicts: CLAIM 033 sentence, clause by clause: blood RT-PCR with sequencing of its product SUPPORTED_WITH_LIMIT ('blood' is attached to the transcript PCR in the main text and the sequencing is of that product); western on fibroblasts SUPPORTED ('one lane each' not verifiable from the packet: the figure image was not in it); vinculin statement and the healthy-donor and individual-13 fibroblast sentence SUPPORTED (the only individual number in the supplementary methods is 13); 'drawn as actin (43 kDa)' not verifiable from the packet. **The two figure-only clauses were then read by the Orchestrator (not blind) on the held supplementary figure image of the individual 11 panel: the western panel has two lanes (a control and the individual 11 sample), a WWOX band at 46 kDa and an actin band at 43 kDa.** CLAIM 005 sentence SUPPORTED_WITH_LIMIT (4 knockout and 2 control values; mean higher in knockout; one control above two knockouts; the table does not state the scale); the sentence now says what the overlap is, in the verifier's own terms. **Wording change at apply time:** the person word of the first draft (a word in the gate's person list) was replaced by 'individual 11', which the same paragraph already uses, and 'used blood RNA' became 'was run on blood and its product was sequenced'.

## BATCH DISPOSITION — `BATCH_20261219_003` (2026-12-19, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, starter: ADV-706), append-only

**Status:** PROPAGATED (two record-scoped ops on `claim_registry_current.md`: `CLAIM 033` and `CLAIM 005`)

Both sentences are source-description limits and add no conclusion, grade or status (`CLAIM 033` in observation; `CLAIM 005` consolidated baseline, an additive qualifier of the kind added to `CLAIM 019` this morning). Applied with the wording of section 2 as amended by check 3 in section 4: a person word of the gate's list became 'individual 11', which the paragraph already uses, and the blood RT-PCR clause and the overlap clause say what the verifier found. **The gate's person, allele and concentration word tests were run on the added text before applying: no person word, no allele, no concentration figure.** Drift FRESH; LINT WARN as before (pre-existing only); growth anchors PASS; receipts chain OK; no derived surface depends on either sentence. The wording of the three other parked candidates was not touched.
