# COMMIT CANDIDATE — CC-20261219-IT-WM103-NOTES-NARROWED-01

**Actor:** `orchestrator` (IT) · **Task:** ORCH-ROADMAP-IT59-20261119 (ADV-715, a host decision of 2026-12-19; ADV-711 for the re-run) · **Date:** 2026-12-19 · **target_wm_version:** `WM_v7.29` (unchanged)
**Status:** PROPOSED, applied in `BATCH_20261219_004` (see the disposition below)

> Public, disease-level, de-identified. Class level; arm labels and survival percentages only, no vector amount and no dose figure. Nothing here is medical advice.

## 1 · What and why
Two acts, both ordered by ADV on 2026-12-19 (ADV-715) and neither a new assertion.

**(1) Narrow three live notes of `CC-20261120-ORCHESTRATOR-WM103-DOSE-WORDING-01` part 1** (the dated notes after working-model lines 103, 148 and 251). A blind re-run of the 29-day-old check (ADV-711, `ADV-711_result.md`; one fresh `legend-delegate`, sonnet, effort high; packet of copies; no marking of repaired statements) found that the note after line 251, «the arm is intermediate on the other families measured», **overshoots**: the low-dose gliosis values lie above wild type (GFAP significantly), P20 glucose and myelination are the authors' wording with no readable low-dose panel, and no low-dose arm exists for the spike-wave rate, behaviour or fertility. The notes after lines 148 and 103 carried two scope problems: «no adult survival» (undefined; about 40 to 50% of low-dose animals are alive at day 60 and the authors write that low-dose animals did not survive to P90) and «two dose points» (true of the Figure 3 series only; the paper's Figure 2 adds two doses of a vector without the post-transcriptional element, followed to P40 only, the lower of which is reported as insufficient to rescue lethality). **This is a retraction and a narrowing of my own note**, not a revision. All three notes now also say that a part 2 rewording was drafted, is not applied, and failed its re-check of 2026-12-19. Nothing above the notes is edited.

**(2) A reading note beside the Title of `CLAIM 035`** (the first form of this act also put a bracketed pointer at the start of the Summary; **it was removed again before landing**, see the amendment in section 5), pointing at the Evidence-boundary field that already exists in the same record (notes B1 to B6, added 2026-11-20 by Part 1 of `CC-20261120-ORCHESTRATOR-CLAIM035-S9-WORDING-01`). It asserts nothing: it names the field. The Title and the Summary keep their assertion; Part 2 is not applied in any form. The Summary and the Clinical-meaning item are named in the note's text and carry no marker of their own.

## 2 · Change class
**MINOR.** (1) removes an overclaim from live notes and adds scope words; no Status, Type, Source, claim record or block is touched. (2) adds a reading note, no assertion changed. ADV's ruling of 2026-12-19: hostile review exists to catch overclaims and removing one cannot need it; a pointer asserts nothing; ADV widened the CLAIM 035 perimeter for this one act.

## 3 · Ops (record-scoped, `batch_commit.py propagate`)
* `working_model_current.md`: three `replace-within` ops addressed by heading (`DATA (WWOX literature)` line 103; `4) Note on missense alleles and gene therapy` line 148; `Gene therapy context` line 251), each replacing the tail of the existing note.
* `claim_registry_current.md`: one `replace-within` op on `CLAIM 035` (a reading-note line between Title and Status). A second op, a bracketed pointer at the start of the Summary, was applied and then reversed: see section 5.
The gate's person, allele and concentration word tests were run on the added text before applying.

## 4 · Blind check
The factual content is the verifier's own supported statements of the ADV-711 re-run (Part A T6, T8, T9, T10 and the notes of T12, T13; Part C P1 to P3 for the scope words). The wording of the three notes uses the verifier's replacements by passage; the sentences as assembled here were **not separately re-checked**. The pointer text contains no empirical statement.

## 5 · Amendment before landing: no pointer inside the Summary
The landing suites refused the first push: the Summary is quoted verbatim in the sealed Phase-2 DisMech baseline (`dismech_sidecar_016_024_035.jsonl`, one `raw_registry_span`), guarded by **two** suites that cannot both pass once the Summary differs: `test_committed_sidecar_reproduces_byte_for_byte` needs the committed sidecar to equal a fresh derivation from the registry, and `test_dismech_independent_protocol.py` needs the sealed output hash to be unchanged (and a re-seal is refused against the pinned Git tree by design). I regenerated the sidecar once, which turned the second suite red; I did not re-seal and did not skip suites. The sidecar was restored to the committed bytes and the Summary pointer was reversed (`replace-within`, same tool). The reading note under the Title (outside the sealed span) stays. A pointer inside the Summary would need a deliberate re-seal of the baseline, which is not mine to do.

**Not medical advice.**

## BATCH DISPOSITION — `BATCH_20261219_004` (2026-12-19, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, starter: ADV-715), append-only

**Status:** PROPAGATED (three `replace-within` ops on `working_model_current.md`; one on `CLAIM 035`)

The notes after working-model lines 103, 148 and 251 are narrowed as described in section 1; the earlier wording of the line-251 note, «intermediate on the other families measured», is recorded in the note itself as withdrawn. `CLAIM 035` carries a reading note between its Title and its Status (and no pointer inside its Summary: see section 5); **its Title, its Summary and its Clinical meaning keep their assertions and Part 2 is not applied in any form.** The Summary and the Clinical-meaning item have no marker of their own (named in the reading note's text). The gate's person, allele and concentration word tests were run on the added text before applying: none. Drift FRESH; LINT WARN as before; growth anchors PASS; derived: the pathograph inventory and export regenerated (a source digest changed, nothing else). The wording of the three notes uses the verifier's replacements and was not separately re-checked.
