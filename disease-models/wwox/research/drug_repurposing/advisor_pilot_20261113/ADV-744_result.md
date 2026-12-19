# ADV-744 — result: the false «77 or 79» hedge removed

Actor `orchestrator`, 2026-12-19. Landed as `BATCH_20261219_010` (MINOR, `WM_v8.3` → `WM_v8.4`), candidate [`CC-20261219-IT-ADV744-HEDGE-01`](../../commit_candidates/CC-20261219-IT-ADV744-HEDGE-01.md).

**The check ADV asked for.** I read `PMID42422765.json` entries[40]. The proposition and the snippet say the low-dose arm reaches 0 at about day 77. The `contradicts_locator.what_changed` carries, in order: the first correction («everything else … reproduced, including the LD extinction at ~day 79») and then «SECOND CORRECTION (2026-10-24, blind audit OVERSHOOT on shape): the low-dose arm is a staircase (… 0 at about day 77), not '100 percent to about day 18 then 0 at about day 79'». The second correction supersedes the first on that point, so ADV's reading holds and I proceeded. One qualification: the first correction's sentence is not itself struck out, so a reader of that field alone can still see 79; I read it as history inside the entry, as ADV did.

**Places, each checked against the list before editing.**
| Place | State found | Done |
|---|---|---|
| mechanism_intervention_map.md item 1 (L201) | hedge sentence present | removed |
| dismech_legend_evidence_crosswalk_v2.md L563 | present | removed |
| therapeutic_canonical_repair_package.md L335 | present | removed |
| therapeutic_repair_candidates.md L259 | present | removed |
| therapeutic_translation_second_pass.md L544, L586 | present, both | removed, both |
| tx007_genotype_class_ceiling_20260921.md (L222-223 on ADV's list, found at L227) | present | removed |
| tx007_dose_challenge_20260922.md L113 | present | removed |
| tx007_dose_unit_forensics_20260922.md L417 | present | removed |
| tx007_window_and_ceiling_20260921.md L94, L120 | present, both | removed, both |
| claim_registry_current.md L224 | present (my batch 008) | clause replaced by «the current value is about day 77» and a note that the adjudication block, dated 2026-10-21, predates the second correction and still says about day 79; through the batch route |
| claim_registry_current.md L273 | **no hedge**: batch 009 gives only the plateau values (76 to 77% against 71 to 72%), no day figure | untouched |

The ADV list said thirteen; I found twelve hedge sentences (eleven in analysis notes, one in the registry), because L273 never carried one. None was already free of the hedge except L273, which did not decline an instruction: it never had a day figure to hedge. The line numbers of the tx007 files were off by a few; I located each by content.

**Not touched, and why.** `tx007_regional_wwox_forebrain_cerebellum_20260922.md` L575 («carried, neither chosen») is an unrelated n=5 versus n=4 note. Result files and candidate files of earlier batches keep their wording as records; the two that state the hedge (`ADV-739_result.md`, `CC-…-FIG3B-01.md`) and the batch 008 history note got a dated correction line instead of a rewrite. The `claim_registry_current.md` adjudication block (about day 79, dated 2026-10-21) was **not** edited, because the brief limits this to the clause removal; it is the one remaining place that says 79 and the bracket now says why.

**Labelled inferred.** The reading that the first correction's day 79 is history rests on the order and wording of the entry's own field; no panel was opened.
