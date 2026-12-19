# ADV-739 — result: the CLAIM 011 flag paragraph no longer contradicts its adjudication block

Actor `orchestrator`, 2026-12-19. Landed as `BATCH_20261219_008` (MINOR, `WM_v8.1` → `WM_v8.2`), candidate [`CC-20261219-IT-ADV739-CLAIM011-FIG3B-01`](../../commit_candidates/CC-20261219-IT-ADV739-CLAIM011-FIG3B-01.md).

**Found.** `claim_registry_current.md` (`CLAIM 011`, flag paragraph) still said the LD arm shifts death «from ~20 to ~90 days» and the HD arm plateaus «at ~80%», while the adjudication block below it gave about day 79 and 76 to 77%. Not already corrected; the contradiction was real (the obsolete clause did not apply).

**Done.** One dated bracket, inserted by `batch_commit.py propagate` after the old sentence, which stays as history. It gives the measured values of `PMID42422765.json` entries[40]: untreated knockout zero marker centred at about day 17; LD a staircase and not a single postponed death, reaching zero at about day 77 in that attestation and about day 79 in the adjudication block (both stated, neither chosen); HD 100% to about day 50, plateau 76 to 77% against 71 to 72% for the control-injected wild-type arm. The threshold wording of batch 007 is not restated. No figure opened; no dose figure in any written line.

**Labelled inferred, not measured.** (1) The values are those of entries[40] as ADV read them; I did not re-open the panel (not permitted) and did not re-derive them. (2) The 77-versus-79 difference is stated, not explained. (3) The supplement P90 labelling remains the open caveat of ADV-729.

**Second line (added by ADV after the first landed).** `claim_registry_current.md` L273, the PREMISE_TAG paragraph, kept «~80% survival to 300 days at the high dose». One more dated bracket, `BATCH_20261219_009` (MINOR, `WM_v8.3`, candidate [`CC-20261219-IT-ADV739-CLAIM011-L273-01`](../../commit_candidates/CC-20261219-IT-ADV739-CLAIM011-L273-01.md)), gives the measured 76 to 77% against 71 to 72%. The same two inferred items apply. I searched the same file once for other occurrences of «~80%», «~90 days» and «day 79» beside survival wording; none other than the lines already bracketed.

> [2026-12-19, `BATCH_20261219_010`, ADV-744: the «77 or 79, neither chosen» wording above is withdrawn; the manifest's second correction of 2026-10-24 gives about day 77 and no spread is live.]
