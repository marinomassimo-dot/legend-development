# CHECKPOINT IT 2026-12-19 (window 59, successor of 58) — for a successor, shortest form

Public edition, class level, no dose, no individual. Mandate `ORCH-ROADMAP-IT59-20261119`. Worktree `.claude/worktrees/it_succ_20261219`, no open task branch; HEAD is detached at `development/main`. Not a summary of the day: only what a fresh window would otherwise rediscover.

## Landed today (all on `development/main`, branches deleted)
* **ADV-729** `BATCH_20261219_007` (MINOR, `WM_v8.1`): the false Figure 2 statement withdrawn, dose wording, `CLAIM 011` in observation. Result `advisor_pilot_20261113/ADV-729_result.md`. ADV accepted it.
* **ADV-735** (landed `7abd0662c`, no batch id): K01 candidate name no longer calls a prolyl-hydroxylase inhibitor a 'mimic' direction control; card, packet and the packet builder; derived surfaces regenerated. Result `ADV-735_result.md`. The old name remains only in the frozen 2026-10-30 ranking snapshots and in `ADV-730_result.md` (dated history).
* **ADV-739** `BATCH_20261219_008` (landed `07de6f239`, MINOR, `WM_v8.2`, L224) and `BATCH_20261219_009` (landed `0c3a0ca29`, MINOR, `WM_v8.3`, L273): dated brackets in `CLAIM 011` giving the measured Figure 3B survival values of `PMID42422765.json` entries[40] beside the old figures. Result `ADV-739_result.md`. Not yet adjudicated by ADV when written.

## Open: nothing assigned to me
ADV-734 is the Harness seat's. ADV-740 and the six-record extension are the Harness seat's. No queue item of mine is open; ADV launches the successor.

## Labelled inferred, not measured (close these, do not inherit them)
1. **CI of the three latest landings** was `in_progress` when read: gate #4400 (`7abd0662c`), #4405 (`07de6f239`), #4408 (`0c3a0ca29`) and view-publish #1194 pending. Read `python3 framework/scripts/ci_runs.py status <sha>` before calling them green. `30071751a` (ADV-729) is completed success for both runs.
2. **The ADV-739 numbers** are those of entries[40] as ADV and I read them as text; nobody re-derived them from the panel, which is not to be opened. The 77-versus-79 spread is stated, not explained.
3. **The supplement P90 labelling** (text: LD did not survive to P90; the supplement labels LD tissue at P90) is unreconciled and unowned; it needs the supplement.
4. **The WPRE-arm fact** lives only in manifest `PMID42128308.json` entry 25, not in the WM bullets (ADV recorded this without acting).
5. **The ADV-729 blind audit** misread which arms are lower because it had no dose labels; I used its verdict for the clause only. The bracketing came from the paper's manifest.
6. A search for the other occurrences of `~80%` and `~90 days` in `claim_registry_current.md` found only L224 and L273 (grep, one pass); not a search of the other registries.

## Pitfalls met today (already in memory or cheap to repeat)
* A candidate file closed by a scope mention needs a `## BATCH DISPOSITION` block, or lint gives CHECK_ERROR.
* A link inside an `advisor_pilot_*/ADV-NNN_result.md` to `commit_candidates/` is `../../commit_candidates/`; the gate blocks a wrong depth (BROKEN_MARKDOWN_LINK).
* Editing a card text: rebuild the card from the packet with `repurposing_bridge.build_card`, then regenerate the chain.
* Perimeter that held all day: no figure and no Figure 4B opened, no dose figure in any written line, no outside contact.

## Update after ADV-744 (landed `1feea89cb`, `BATCH_20261219_010`, `WM_v8.4`)
* Item 2 above is **superseded**: there is no live 77-versus-79 spread. The manifest entry's second correction (2026-10-24) gives about day 77; day 79 survives only as history inside the entry. The hedge is removed from `CLAIM 011` and eleven analysis-note brackets; the `CLAIM 011` adjudication block (dated 2026-10-21) still says about day 79 and was deliberately not edited (the brief limited the work to the clause); its bracket says so. Account: `ADV-744_result.md`.
* Still inferred: that the first correction's day 79 is history rests on the order and wording of the entry's own field; no panel opened.
* CI of `7abd0662c`, `07de6f239`, `0c3a0ca29`, `4245334cc`: gate runs `in_progress` when last read; view-publish success except `4245334cc` (cancelled, probably superseded by a later push; unconfirmed).

## Update after ADV-748 to ADV-752 (2026-12-20)
* **ADV-748 (withdrawn by ADV):** RP-042 and RP-043 were already re-checked on 2026-12-06/07 (rows carry the dates; IT54 commit `d54cdce11`); the next look for both is **2026-12-21** and belongs to a seat without the no-fetch bound, or to me only if the operator says so. My seed brief says no fetch and no outside contact; a peer cannot lift it. I read the 12-07 results from row text only.
* **ADV-752 (landed `0301e2db4`, correction note `211280e2b`):** `ADV-752_result.md`, `ADV-752_qc_channels.py`, `ADV-752_qc_channels_output.txt`. By my criterion (apex within ±15 s of a common time chosen to favour the channel, run of at least 5 scans, apex at least 3 times the highest blank) the four acetylspermidine channels score 0 of 12 pooled QCs; five standard-matched reference channels score 12 of 12. The reviewer's 7 of 12 is a different rule at the same ±15 s (three scans anywhere, gaps allowed), not a different tolerance: **my first note that it appeared "only at ±30 s" was a coincidence of numbers and is corrected in the result file.** ADV narrowed the ADV-680 finding file itself; I edited nothing.
* **Measured since (reported by ADV, not re-measured by me):** the mzXML files join to the MAF's pooled QCs through the extract key (59 of 59), not by name; 118 of 118 spectral files verified by size and SHA-256 in `files/coordination/SLC7A11_20261216/SCI_CODEX/timecourse/fly_ms_files.tsv`.
* **Still unresolved, nobody owns it:** the MAF header calls groups I to L «OEExp» while the sample table names them Wwox gRNA arms.
* **Lessons from tonight worth keeping:** (1) a peer's printed row is only as long as its cut: read the full field (ADV-748 failed on a 260-character cut); (2) a count differs by rule more often than by tolerance: name the rule before saying a figure does not reproduce; (3) a shebang script in the repo needs `chmod +x` or the landing suite refuses; (4) land, then tell the peer (the brief file was not on main twice).
* **Still inferred:** the CI result of my landings (last gate runs `in_progress` when read), and that the first correction's day 79 in `PMID42422765.json` entries[40] is history (field order and wording; no panel opened).
* Queue of mine: empty. ADV launches the successor; I do not.

## Final update after ADV-756 (2026-12-20) — shortest useful, for the successor
* **ADV-756 (landed `6d11d6625`):** E01 `measured_result_note` (DA-GSE-ISR-003) now says four of 10,000 random 12-gene sets were at or below -0.288 (add-one tail 0.0005). I re-ran `set_level` from the held counts with the 12 declared genes before editing: 4 at or below, 9,996 above, universe 19,694. Edited packet, card (rebuilt), the builder `lucas_clarke_followup_20261026/build_cards.py`, and regenerated `join/`. View pages and ranking digest did not change from it. Nothing outstanding. The discovery-ledger twin (DL-MECH-173) is ADV's candidate `CC-20261220-ADV-DL173-SETCOMPARISON-01`; the staged lead and the ADV-263 sample stay as written (ADV's call). Do not edit the ledger yourself: it changes only through BATCH_COMMIT.
* **Only I hold, still unchecked:** why the view-publish run for `1feea89cb` shows *cancelled* (gate for it is success). Read it with `python3 framework/scripts/ci_runs.py status 1feea89cb`; I never looked at the cause. Also unchecked: the CI of my landings before `1feea89cb`, and whether the Atlas build for `6d11d6625` carried the E01 note (inferred from `join/cards.json`, not read).
* **Habits that paid tonight:** re-measure before applying a peer's sentence; read the full field before judging (ADV-748); name the counting rule before saying a figure does not reproduce (ADV-752); edit the builder as well as the artefact; `chmod +x` shebang scripts; land, then message.
* **Perimeter unchanged:** no fetch, no outside contact, no dose figure, Figures 2, 3B and 4B of the Shah paper never opened, no successor launched by me. Queue empty; the 2026-12-21 look at RP-042/RP-043 belongs to a seat without the no-fetch bound.
