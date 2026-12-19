# ADV-738 result — the measured Figure 3B values added to six reasoning records

Seat: HE (`plan`). Date: 2026-12-19. Six line targets, all verified as listed before editing; none already carried the numbers, so none was skipped. No script, gate or regeneration. LD and HD only; no dose figure added (the vg strings each file already printed were left as printed).

**Repair.** In each record the same sentence was added: the numbers of that row («~90 days» or «death ~90 d», «~80%» or «~75–80%») were not checked by the ADV-729 entry beside them; Figure 3B as measured at native resolution against its printed axes (`PMID42422765.json`, verbatim_locators entry 40, audited twice, a measured reading and not a number stated in the paper's text) shows the LD arm as a staircase decline, not a plateau and not a single drop (about 90 percent alive at about day 18, about 50 at about day 48, 0 at about day 77, median about day 48), and the HD arm at 100 percent to about day 50 then a plateau at 76 to 77 percent, at or marginally above the wild-type plateau of 71 to 72 percent. The manifest's own two-day spread on the LD extinction (proposition about day 77, correction note about day 79 reproduced) is stated and neither is chosen. The threshold wording was not restated.

| record | before | after |
|---|---|---|
| dismech crosswalk L563 | ADV-729 bracket on the "threshold, not a gradient" wording; numbers «~20 to ~90 days», «~80%» unchecked | same bracket extended with the numbers sentence, before «The row stays as written, as history» |
| `therapeutic_canonical_repair_package.md` L335 | bracket withdrew «NO_RESCUE» for the Figure 2 doses and the threshold; «~75–80% to d300», «death ~90 d» unchecked | same bracket extended |
| `therapeutic_repair_candidates.md` L259 | bracket withdrew «rescue nothing» and the threshold; «~75–80%», «~20 d to ~90 d» unchecked | same bracket extended |
| `therapeutic_translation_second_pass.md` L544 (C4) | as above | same bracket extended |
| `therapeutic_translation_second_pass.md` L586 (DOSAGE) | bracket withdrew «none survive» and the artefact sentence; «death by ~90 d», «~75–80% plateau» unchecked | same bracket extended |
| `tx007_genotype_class_ceiling_20260921.md` L222-L223 (paragraph 5.1) | no bracket at all; «~90 days», «~80 %» stood bare | one bracket opened at the end of the paragraph (now L227), dated 2026-12-19, ADV-738: it checks the two figures only and says the threshold wording is governed by the ADV-729 batch, not re-adjudicated here |

**Checks.** `candidate_tree_freshness` FRESH on the five files; `test_scientific_graph.py` 22 OK (`scientific_graph_sources.py` reads the second-pass file; no other script names these five files). Public precheck, lint, receipts and tool routing and the gate ran at landing. Not touched: `claim_registry_current.md` L224 (a scientific current file, BATCH_COMMIT only, going to the Orchestrator as ADV-739), the working-model AAV9 line (ADV-120's numeric note), the WORREE scaffold item 6 (already states the measured values), and commit candidates, dossiers and ledger files (history).

**Process note.** The ADV-738 brief was not on main when ADV said it was; it existed only in ADV's own worktree (read read-only). The message named the six targets, the values and the exclusion, so the work started from it.
