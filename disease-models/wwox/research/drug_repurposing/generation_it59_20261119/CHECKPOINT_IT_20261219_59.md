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
