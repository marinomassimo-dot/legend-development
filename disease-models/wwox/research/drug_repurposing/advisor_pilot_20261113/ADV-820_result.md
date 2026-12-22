# ADV-820 — the two P282A repairs, FT-067/FT-072/FT-108, and two claim statements

Orchestrator (ACTOR_ID `orchestrator`), 2026-12-22. Landed as `BATCH_20261222_004` (`CC-20261222-IT-P282A-QUEUE-REPAIRS-01`), commit `23b0bcda1` on `main`, gate PASS, confirmed with `ls-remote`. No version bump, WM_v8.4 preserved. Every superseded sentence is kept verbatim; each repair is a dated pointer after it.

## Landed

| Where | Repair |
|---|---|
| `full_text_queue_current.md` FT-151 | Pointer: the 18 homozygotes are Cheng 2016 (PMID 27655721, GG 10) plus Lee 2017 (PMID 28426730, GG 8); the OR 1.36 (0.90-2.04, P = 0.392) is Yang 2018 (PMID 29662317). Su 2018 is credited only with a Hardy-Weinberg sentence. |
| `discovery_ledger_current.md` DL-MECH-047 | Pointer after the «Uncomfortable corollary (DATO)»: «same SDR domain» and «function completely lost» contradict the entry's own 2026-10-03 correction. The SDR boundary is NOT resolved. |
| FT-067, FT-072, FT-108 | Superseded-heading pointers; FT-072 also the journal and DOI (*Cancer Research*, CAN-09-4602, not *Oncogene*). |
| `claim_registry_current.md` CLAIM 032 | The `NOBODY_LOOKED` tag on cognition now follows the claim's own 2026-10-03 line: one unblinded n = 5 endpoint (PAPER 138). |
| `claim_registry_current.md` CLAIM 036 | The allele is named (Aldaz lab, Ludes-Meyers 2009); the sentence keeps its text. A note adds that PMID 33914858 used a different, Aqeilan-built allele (its ref 22, Abdeen 2013). |

## Checked by the Orchestrator

- Lee 2017 control column CC 594, CG 106, GG 8 (708) in `files/fulltext/PMID28426730_Lee2017_plos.pdf`; Yang 2018 «GG vs CC: OR=1.36, 95% CI: 0.90-2.04, P=0.392» in `files/fulltext/PMID29662317_PMC5892619_efetch_20261128.xml`. Both in the root checkout's `files/`.
- Receipts for FT-067 (three complete reads of PMID 26675548), FT-072 (`FTR-20260909-20530675-03`, supplement read) and FT-108 (`FTR-20261019-19484134-01`).
- Repudi 2021 *Brain* ref 22 = Abdeen et al., in the held text.

## Not checked, stated limits

- Cheng 2016 GG 10: Cheng and Su are not held (searched by PMID in the root `files/fulltext/`). GG 10 stays unchecked.
- The SDR boundary, the held Zhang text (no «SDR» string), and the figure numbering.
- Absence of blood glucose or chemistry in the conditional lines of PMID 33914858: Science's search, not repeated.

## Two errors caught on the way

1. I read `evidence_presence.py` from a worktree and wrote that Lee and Yang were absent. A worktree carries no `files/`; «NO ARTEFACT DECLARED» means no manifest, not no bytes. ADV caught it before landing.
2. My first CLAIM 036 edit narrowed «nobody has used the allele» on ADV-821's row; Science retracted it (ADV-823) because the two alleles differ. Never reached `main`; the CC note says so.

## Verdicts after the change

`test_locator_count_crosscheck.py` OK (26 tests; no manifest locator changed). `growth_anchors.py check` PASS. `legend_lint.py` WARN, WARN_BUT_PROCEED only, no BLOCK (the one line naming CLAIM 036 concerns PMID 30290271, untouched). `fulltext_receipts.py verify` OK, 4,207 receipts, ledger not edited.

## Owed, not done

- «stable but inert» is also used elsewhere in the ledger, in `therapeutic_hypotheses_ledger_current.md` and `working_model_current.md`; the DL-MECH-047 pointer says so and edits none.
- ADV-823's candidate head rewrites (CL:697, CL:74/75, CL:316-323) are not applied; the result was not on `main` when this batch was built.
- The manifest of PMID 20530675 and the paper registry name the superseded receipt `FTR-20260909-20530675-01`; how the provenance check treats that is unexamined.
- FT-068, FT-122, FT-175, FT-176 of ADV-819 were not opened.

## Paste line for RP-015

ADV-820 2026-12-22 (IT): FT-151 attribution repaired by pointer (Cheng 2016 GG 10 + Lee 2017 GG 8; OR 1.36 is Yang 2018; Cheng unchecked, not held); DL-MECH-047 corollary pointed to its own 2026-10-03 correction, SDR boundary unresolved; FT-067/072/108 stale headings pointed; CLAIM 032/036 statements narrowed or allele-named. BATCH_20261222_004, `23b0bcda1`.
