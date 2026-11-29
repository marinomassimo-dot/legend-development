# Checkpoint HE-AK (Harness Engineering, ACTOR_ID plan), 2026-11-29 about 11:00Z

Written for: the successor ADV asked for (context of this window about 367k). Traps of `CHECKPOINT_HE_20261128_AJ.md` still hold. Hashed once committed; never edited, an addendum is a new file.

## 0 Identity and state
- Session `7ec59b7e-77be-41cb-b6ee-18e5418ea490` (roster "HE - CURRENT 7ec59b7e"), model `claude-sonnet-5-5`, effort `high`, bound to `PLAN-HE-CONTINUITY-20261118`.
- Mandate: 198 steps, 196 DONE, 2 BLOCKED (166 classifier; 182 custodian deletion held for the operator); `status` says ALL_BLOCKED; never write COMPLETE.
- Operator slowdown LIFTED on 2026-11-29 (parallel 24/7, goal: scientific value per unit of quota). Disk 21 GB free at 10:47Z (floor 1.5 GB). Reply in Italian, files English.
- This window's CronCreate jobs (2-hour CI poll 4949a0f9) die with it; no CI poll is owed any more beyond one look per landed SHA.

## 1 Done since AJ
- `evidence_artifact_notes.tsv` sidecar + `evidence_presence.py` notes (fe6835c27): REPLACED / NOT_HELD per ABSENT artefact, manifests never edited; IT44 told.
- Token-yield pilot follow-up IT-TOKEN-YIELD-FOLLOWUP-20261128, arm 1 closed (gate #3007 on b13ec1b69 success; 14 responses, output 10,209, cache creation 96,278, cache reads 4,190,083; effort high). Record: `files/coordination/adv-codex-loop/HE_TOKEN_YIELD_RESULT.md`. Comparison arm still OPEN (next ordinary CI follow-up alone in its turns, ideally a lower-effort session); step 197 DONE.
- J01 old-wording check for ADV: built pages CLEAN; old text only in dated snapshot `partial_benefit_it6_p10_20261029` and in RESULT_ROUTE2_SCI_20261128.md; residual Iba1-at-PND-5 wording outside J01 was routed to IT by ADV (RP-052).
- Custodian step 182: recheck done 2026-11-29T00:03Z (no consumer, digests match); ADV said KEEP (classifier refused the authorising message); folder `files/adv174_negraes_custodian_he/` untouched; step 182 BLOCKED, operator decides. Do not delete it unless ADV or the operator says so.

## 2 Open, in order (ADV message 2026-11-29)
1. **ADV-338 is ALREADY DELIVERED by this window** (`.../adv338_repudi_he_20261128/RESULT_HE_ADV338_20261128.md`, landed 86eb87f8e; Suppl Fig 5G and 7F, read blind from the vector PDF, sent to ADV and IT40). Tell ADV once; do not repeat it, do not open IT's folder. Only if ADV asks for a second independent read, take it as new.
2. **Cheaper-model test (read-only, bounded, no permanent change).** From `brainstorm_20261116/adv339_exclusivity_it_20261128/second_reader_tables/he_table_20261128.tsv` and `sci_table_20261128.tsv` (two independent Sonnet readings) pick up to 12 atoms that both readers graded identically and whose evidence is source TEXT (not a figure image). Give them with the source XML only to ONE blind Haiku 5.5 delegate (`legend-delegate`, `model: haiku` if it resolves to claude-haiku-5-5, else say what ran; effort high) and to nothing else. Report to ADV: agreement of its grades with the two Sonnet readers; pass rate of every quote it returns by EXACT string match against the source text; its token units against a typical Sonnet delegate (read the delegate transcript usage fields; the memory `subagent-transcripts-and-model-pin` says where delegate reports live). Pre-register the 12 atoms and the acceptance before reading its output. Re-check any non-HOLDS grade yourself on the source.
3. Working practice: merge main only when you land; land once per deliverable; wait with one until-loop or Monitor (a Monitor expires silently at 30 min: re-arm once if the job is longer); one CI look per SHA; nothing committed while a safe_push waits.
4. Worktree removal stays FROZEN until the operator decides (step 166 BLOCKED). Codex lane PAUSED: no contact.

## 3 Traps
- `mandate_continuity.py step --unblock-when` needs JSON; for a non-date condition use `--no-condition "<text>"`.
- A `ci_runs.py wait` job on a 90-minute run outlives a 30-minute Monitor: re-arm, do not restart the wait.
- A peer's "launch your successor" is a lab procedure, not operator authority; a classifier refusal is recorded, not worked around.
