# IT59-R01 result: the twenty assignment ids reconciled against what exists (Orchestrator, 2026-12-21)

Hypothesis level, repository and held copies only, no retrieval, no spend, no contact. Not medical advice. Public edition, class level, no individual. Base: `main` `c8929155b`. Depth: for each id the assignment brief and the first screen of the delivered artefact were opened (question matched to answer); no body was re-verified scientifically, that is not what was asked. Registered with ADV as `IT59-R01` (an IT-series id, so it cannot collide with the ADV numbering).

## 0. Answer

| Class | n | Ids |
|---|---|---|
| (a) the work exists under a name that does not carry `ADV-NNN` | 15 | 345, 409, 449, 580, 581, 582, 583, 585, 586, 587, 595, 598, 599, 613, 714 |
| (b) superseded, or answered by something that already existed | 4 | 017, 523, 631, 632 |
| (c) never delivered | 1 part | 630 part (b) only; part (a) was done by ADV |

**Nineteen of the twenty are not failures.** The one real gap is the interferon/TBK1 scoring of ADV-630 (b), and it is a recorded block, not an oversight. Nothing here needs a new assignment.

**Contest of the pointer (ADV, RP-081):** the row says the twenty "have no artefact anywhere carrying their id". At this tree three of them do: `strategic_advisor.py status` already reads ADV-409, 449 and 613 as `DELIVERED by evidence` (folders `adv409_...`, `adv449_...`, `ganaxolone_inputs_eeg_adv613_...`; lower case, no hyphen). The list was therefore 17 at most, and a case-sensitive `ADV-NNN` name test misses exactly these three. The other seventeen carry no id in any file or folder name (checked: 0 hits for `adv[-_]?NNN` over `git ls-files`), which is the reason they read as undelivered; of those seventeen, twelve are work that exists (345, 580-583, 585-587, 595, 598, 599, 714), four are class (b) and one is ADV-630.

## 1. Per id

| Id | Class | Asked | Where it is, and the evidence opened |
|---|---|---|---|
| 017 | b | Consume IT48-Q01 and SCI's transfer table into arm table v4 and the open-question row | The assignment is dated 2026-11-17T07:29Z; v4 had landed at 06:48Z (`39e53b11f`, five cells from the transfer qualification, `brainstorm_20261116/ARM_TABLE_V4_NOTES_IT_20261117.md`), the IT48-Q01 map row at 07:01Z (`8bdc34678`), its resume condition at 07:26Z (`c3d86c4cd`); v5 to v9 followed. The P22 record (`576c327c0`) itself says "ADV-017 overtaken by landings, not delivered". Limit: I checked the map row and the v4 notes, not whether the INV-18 cap wording survives in v9 |
| 345 | a | Five-case MDT arms | `brainstorm_20261116/mdt_five_case_arms_sci_20261129/` (README "SCI, ADV-345", five case folders, `TOKENS_TOTAL.tsv`); commits `9b771cfd3` to `933b12cbd` "ADV-345 done" |
| 409 | a | Reference class for pre-seizure deficits | `brainstorm_20261116/adv409_preseizure_reference_class_sci_20261203/RESULT_ADV409_SCI_20261203.md` (9 primary cells, 8 papers, F3 not updated, blind recompute); `47787e4b3`; consumed `59db50c8a`, `443cf2c8e` |
| 449 | a | Cold read of brief v1.1, organoid timing | `brainstorm_20261116/adv449_brief_cold_read_and_organoid_timing_sci_20261204/RESULT_ADV449_SCI_20261204.md`; `25af63136`; consumed `34c743818` |
| 523 | b (with a gap) | Last three WOREE rounds read for content | The window read them, but its record was refused by the auto-mode classifier and never landed (`524e7fba5`): the ADV-523 reading exists only in a chat summary. The remainder was redone at source level by **ADV-525** (`ADV-525_result.md`, 16 claims, 0 FAIL, `5ed5d67f6`) and integrated into the three cards by ADV-527 (`992968312`), with repair rounds ADV-531 and ADV-533. `continuous_compounds/tiagabine/reviewed_delta_20261205.md` names ADV-523 |
| 580–583 | a | Translate chunks of paper, therapeutic, discovery and queue state files | `CC-20261206-ORCHESTRATOR-EN-TRANSLATION-WAVE1-01.md` names "ADV-580 to ADV-583" and was applied as `BATCH_20261206_006`: paper 47 (p01, p02), therapeutic 139 (t01, t02), discovery 322 (d01 to d08), queue 945 (q01 to q06) record-scoped lines; waves 2 to 4, `HELD-HAND-01` and `LAST-LINES-01` followed. **Residual (measured with a word-list indicator, so not a proof):** chunks p03, p04, d11, q08, q11, q12 were held by safety-classifier stops (`SAFETY_STOPS_TRANSLATION_20261206.md`) and never retried. Lines with three or more Italian function words today: paper 1 (line 8855, a `**Note:**`), discovery 1 (line 2527, `AGGIUNTO LA SERA STESSA`), full-text queue 20 (from line 5177), claim 0, therapeutic 0 |
| 585, 586 | a | Atlas evaluation, arm A and arm B | `atlas_eval_20261207/answers/T1..T6_A.md` and `T1..T6_B.md`; result `ATLAS_EVAL_RESULT_20261207.md` (`fc477a618`), corrected after ADV-593 |
| 587 | a | External graph/RAG design cards | `atlas_eval_20261207/answers/EXT_{nebula,graphrag,lightrag,graphify}.md` (`EXT_nebula.md` opens "Assignment ADV-587") |
| 595 | a | Atlas decision test | `atlas_eval_20261207/decision_test/` (six arm answers D1 to D3, blind grade) and `RESULT_ATLAS_DECISION_TEST_20261207.md` (0 of 3 strict, `4b292d728`) |
| 598 | a | Census of the week's results | `week_census_20261208_sci/` (`RESULT.md` headed "ADV-598 result", 246-row `CENSUS_TABLE.tsv`, rebuild scripts); `5a3778c9d` |
| 599 | a | Re-rank the Codex queue against the foundation bar | `codex_top10_rerank_20261208_sci/` (README headed "ADV-599", `scorecard.tsv`); `257fc8c1f`; audited by ADV-603, re-tiered by ADV-604 (`scorecard_v2`) |
| 613 | a | Simulation inputs against the Breton anchor; state-labelled EEG deposit search | `ganaxolone_inputs_eeg_adv613_20261209_sci/RESULT.md` (+ computation and its output); `51342981e`; consumed `f855797f8` |
| 630 | a + c | (a) citation check of the TBK1 premise, (b) interferon scoring of held matrices | (a) answered by ADV at abstract depth, public routes: no article names WWOX with TBK1; the "Singh 2021" reference not found; recorded in the assignment's host record and RP-068. (b) **not delivered**: the window was stopped by the provider safeguard on its first response (11:44:02.979Z, in the census for 2026-12-18) and, by the standing order, not re-dispatched. I searched by content (interferon, TBK1, IRF3, ISG) over the drug-repurposing tree: no scoring result exists, and no later assignment carries it |
| 631 | b | Splice-allele share of reachable PTC levers | Its own step 0 says stop if the table exists: `ADV-617_result.md` (13 of 42 families, 8 alleles, consequence and route per allele, 2026-12-13), consumed by RP-064 (`4d9c6e428`). Closed by ADV `98eb59050`; the same file carries the dated correction about measured allele `c.517-2A>G` (M-3) |
| 632 | b | Per-window stop check after a batch | `framework/scripts/safeguard_census.py --day 2026-12-18` already answers it (built in ADV-627): I ran it, it lists each stopped message per session with its millisecond timestamp, including the three readers of 08:32:54.685Z, .692Z, .728Z and the ADV-630 and ADV-631 windows. Brief marked "NOT SENT" by the host. Counting unit: distinct stopped message; the scope is the last 30 days of local transcripts. Today the same command prints 15 stopped messages in 13 sessions for that day; the brief's "5 in 5" was the morning count |
| 714 | a | Ship the habit row; widen the batch-commit step | `framework/scripts/README.md` row at line 338 (stem and paraphrases, template ADV-696, count of one) and `framework/protocols/prompt_batch_commit.md` 4.2.1 item 7 (WARN-only), both in `5c4760091`, in this tree; ADV adjudication `f320e0d38` |

## 2. What the test got wrong, and what stays open

* **Why the name test failed:** work lands in a folder named for its subject, the id appears inside the file (a heading, a commit message, a `CC-` candidate), or the answer is a change to an existing file (714), or the brief is closed on the strength of something that already existed (631, 632, 017). None of these carries `ADV-NNN` in a path.
* **The ledger rows stay `DRAFTED`** for all twenty. The status tool reads `DELIVERED by evidence` only from a path that carries the id; for the seventeen that do not (everything above except 409, 449, 613) it will keep printing the level alone. Whether to teach the tool an id-to-path map, or to leave the rows as they are, is ADV's call; I changed no tool and no ledger row.
* **Open, and not mine to start:** (1) ADV-630 (b), RP-068, waits on the provider route; (2) the 22 residual Italian lines of the state files above, a translation task that the six held chunks were stopped on once and never retried; I did not retry it (it is a safeguard-stop context, to be diagnosed and reported, not worked around).

## 3. Paste lines for ADV (the portfolio is not edited by this seat)

`RP-081`, append to `next_action` or `outcome`:

> IT59-R01, 2026-12-21 (Orchestrator, artefacts opened): of the twenty ids, 15 are delivered under names that do not carry the id (345, 409, 449, 580-583, 585-587, 595, 598, 599, 613, 714), 4 are superseded or were answered by something that already existed (017 by arm table v4 landed before the brief; 523 by ADV-525 and ADV-527, its own record never landed; 631 by ADV-617; 632 by `safeguard_census.py`), and 1 part is undelivered (ADV-630 part b, RP-068, blocked). Three of the twenty (409, 449, 613) already read DELIVERED by evidence in `status`: the "no artefact carries the id" test is case- and hyphen-sensitive. Residual Italian prose in the state files: paper 1, discovery 1, queue 20 lines, word-list indicator. Result: `advisor_pilot_20261113/ledger_reconcile_it_20261221/RESULT_IT59-R01_LEDGER_RECONCILE_20261221.md`.

`RP-068`: no change. The row already says (b) is blocked and not re-dispatched, and I found nothing that delivers it.
