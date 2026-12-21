# CHECKPOINT IT 2026-12-19 (window 58) — for a successor, shortest form

Public edition, class level, no dose, no individual. Mandate `ORCH-ROADMAP-IT59-20261119` is ALL_BLOCKED (95 done; [5] idle rest and [86] operator item). Worktree `.claude/worktrees/it_58_20261212`, branch `task/it58-delta`. Not a summary of the day: only what a fresh window would otherwise rediscover.

## Open thread
**ADV-727 / `BATCH_20261219_006` (MAJOR, `WM_v8.0`)**: CLAIM 035's S9-independence withdrawn, carried to CLAIM 016, WM BLOCK 1 and row 035, `DL-MECH-064`, needs row, 15 analysis notes, derived surfaces; sealed bytes committed first, baseline re-sealed (rev.23, absorbed CLAIM 016 and CLAIM 035 only). If `git log` on `development/main` does not show the batch, finish it: merge `development/main`, local gate, `safe_push.py development main --expect-sha <sha> --serialize` via nohup, read the REVIEW-on-added list, report to ADV with the CI state. Result file: `advisor_pilot_20261113/ADV-727_result.md`.

## Owed, and to whom
* **ADV-729 (next, after batch 2 lands; brief `advisor_pilot_20261113/assignments/ADV-729.md`, self-contained):** (A) correct the four editable living records that say no treated arm survives at the two Figure 2 doses (claim registry L251 with L250 resting on it; `therapeutic_repair_candidates` L257; `therapeutic_translation_second_pass` L542; `therapeutic_canonical_repair_package` L333) and append dated correction records where the two append-only places persist it (`PMID42128308.json` L142 feeding the pathograph; `fulltext_read_receipts.jsonl` L77, whose hash chain halts LEGEND if hand-edited; use the receipt tool, never an edit); leave `PMID42395553.json` L62 as history; (B) batch 1 with its follower table from ADV-728 (landed `2f81d641e`: 427 files with a hit, 85 living, ten superseded living records get a dated line), Status of CLAIM 011 to «in observation», MINOR for both pieces. Do not regenerate the ten view pages unless the registry change requires it. ADDITION (ADV, from ADV-730's replay, verified by ADV on the files): `cards/C04_aav9_endpoint_families.card.json` L767 and `.packet.json` L533 list weight among «the endpoints that are not dose-graded»: the same withdrawn premise, on the built pages (card, packet, join, view regeneration: count that cost into batch 1; the ten view pages are otherwise clean). The paper's own manifest `PMID42422765.json` L917 upheld «weight is not dose-graded» because the quote reproduces the absence of an asterisk: absent marker = untested, not not-graded (the inverse of today's error). Separately queued AFTER ADV-729, not inside batch 1: the K01 candidate name still says «mimic» as the direction control (tell ADV if it should go to another seat). Not started.
* **Mirror (RP-022): an ex-post consultation on `BATCH_20261219_006` is OWED, not waived** (ADV's amendment: §21d carries both sentences; they reconcile on timing). Packet: `ADV-723_result.md` (two blind rounds), `ADV-723_followers.tsv`, `ADV-727_result.md`, the candidate. No Mirror session is live (`mandate_watch.py route --to Mirror` UNRESOLVED).
* **Batch 1 (dose family: WM 103/148/251, mirror row 011, CLAIM 011 weight leg, Status move to «in observation», the flag pointer) is NOT mine to apply yet**: ADV-728 (harness seat) builds its follower table; it comes back to IT. Under hostile review by HE. Do not apply from `ADV-723_result.md` alone.
* Operator items untouched: deletion of remote branches and of ~30 local `codex/sci-*` branches (step [86]); nothing deleted (ADV-628 clause). RP-043 re-check due 2026-12-21; RP-016 comparator search 2026-12-24.

## What only I hold
1. **The followers table method (`ADV-723_followers.tsv`, 231 files).** Eight S9 patterns over all 22,743 tracked files after normalising dashes and hyphenated line breaks (the stem list alone misses forms; ADV-712). It measures the **S9 family only**. It leaves **unmeasured the whole dose/threshold family** (0 of its lines mention it): batch 1 has no measured follower list until ADV-728 delivers one; the harness seat's context search already found 17 living files and four analysis notes asserting the withdrawn premise, two of which state the opposite of the held text for the higher Figure 2 dose. Also unmeasured: other languages beyond the patterns, JSON/TSV values whose line text was not inspected by me for «different sense» (I classed by path), and `PAPER 056`'s two weak-form lines (not opened).
2. **The two PROPOSED candidates after the batch.** `CC-20261120-ORCHESTRATOR-CLAIM035-S9-WORDING-01` part 2: **SUPERSEDED** by `CC-20261219-IT-S9-CLAIM035-CORRECTION-01` (disposition appended; not applied twice). `CC-20261120-ORCHESTRATOR-WM103-DOSE-WORDING-01` part 2: **still PROPOSED**, unchanged; batch 1 will supersede it when it lands.
3. **The supplement's P90 labelling (not reconciled).** Supplement Figure S5 (and S7I) label LD-arm tissue «P90» with two LD lanes outside the «Dead» bracket and an untreated-KO lane at the same label; Figure 3B and the main text say LD did not survive to P90 (curve at zero by about day 77 to 79). Cannot be resolved from the held bytes (needs the authors: outside perimeter); **carried as a stated caveat in the dose text, not as a correction.** Other readings to keep: Figure 2B treated arms are plotted only to about day 25 and 27 (the «followed to P40» phrase in live notes came from a reading nobody checked on the plot); the two lower Figure 2 doses are doses of the same construct (preparations not stated the same); the weight panel cannot decide dose-grading (no test, no n).

## Habits that paid today (labels and sequence)
Label each statement «measured today» or «inferred, untested». Use `git show development/main:<path>`, never the root checkout. A new receipt moves the ledger length, so ranking and views must be regenerated; coverage and the join feed each other, so stop at the order coverage, ranking, join, views and leave the one-line flip to `task_close`. A partial receipt does not clear the unread-premise ratchet, and a file name «PMID<digits>.json» matches its pattern. Sealed Phase-2 sidecar: regenerate with its own tool, commit sealed bytes first, then `reseal_dismech_baseline.py --check`, name exactly the blocks drifted.

## Stop condition
No executable step except the ones above; do not invent work.

---

# Weekly delta intervention, 2026-12-19 (operator mandate, write-authorised) — what was verified, what changed

Reference of the review `c41a4e353`; main re-derived at `50fa31cfe` when the work began (288 commits later) and re-merged before landing. Public edition, class level, no individual datum, no dose.

## 1 · Transfer integrity (root to worktree)
* **Defect reproduced in the landed correction, and repaired inside it.** `root_carry.py` verified by presence of added lines. Five shapes ended with the primary reverted and exit 0: a deleted line, an edit to a line that occurs elsewhere, a binary change (each "ALREADY", nothing carried), an appended block that repeats earlier lines (arrived without them) and an insertion (moved to the end). Now: exact file when the worktree did not move on the path; three-way merge in memory when it did; a named CONFLICT with nothing written otherwise; verification by count. `git apply --3way` route removed. Five tests added (they fail on the previous tool), one for the census (both counts instead of a net figure). Record: addendum in `advisor_pilot_20261113/ADV-667/ADV-667_result.md`.
* **Recovered registrations, checked:** portfolio 76 rows, no id twice, no gap; RP-037, RP-056, RP-064 present, and the figures of RP-056 and RP-064 occur in the sources they name; the evening meeting close of 2026-12-18 is in its record. **Nothing back-filled:** the sixteen ids without a `DRAFTED` row (ADV-648 to ADV-663, none later) keep their briefs, and `strategic_advisor.py registration` names them; a row written now would carry a false time.
* The primary held one row at the time of the check (`ADV-746` SENT, the host's in-flight cycle): not touched.

## 2 · ADV-680 (polyamines and sodium-channel drug response)
Already delivered and adjudicated (ADV-680, with ADV-682, ADV-684 and ADV-696 behind it): transcripts only, no polyamine measured in any mammalian or human WWOX model, so not measured rather than absent. [Corrected 2026-12-20: as first written this said «any WWOX model», which is false: the held fly deposit is a WWOX model, and ADV-752 measured its acetylspermidine channels from the held raw files (0 of 12 pooled QCs adequate, references 12 of 12), an inadequate measurement and not a null. ADV narrowed the same universal in the finding file; this line follows it.] **Added:** one classified finding, `HYPOTHESIS`, limits shown, conditional on a measurement of acetylated polyamines in a WWOX-loss neural model (`advisor_pilot_20261113/ADV-680_polyamine.finding.json`, RP-048). No compound linked, no ranking input, nothing transferred from another epilepsy model. `continuous_compounds/spermidine` untouched (ADV's curator decision stands).

## 3 · Evidence quality and independence (ADV-675 to ADV-681)
* The distinct-paper count beside the assertion count reaches the coverage record (1,065 rows carry the fields; 10 have a pertinent assertion) and the ten built pages (no null row). No group count exists, by decision, and the page says author overlap is not counted.
* **One defect:** the page printed the reading depth as `complete_fulltext_read x15` beside "1 distinct paper": fifteen is the number of assertions of the card at that depth, a different population from the seven pertinent ones, and it read as fifteen reads. The row now says the count is per assertion, not per paper or per read; pages regenerated.
* The graph keeps one paper node per PMID, the reading depth on each assertion, and declared inputs per finding; no ordering or score in it depends on a number of reads (read in `scientific_graph.py` and `scientific_graph_sources.py`).
* Figure and panel references: `ADV-676_check.py` re-run on this tree: 13 of 13 driving numbers have their panel named (11 in a cited manifest entry, 9 in a cited receipt, 0 in neither). No new reading task opened.

## 4 · Scientific queue (only what the canonical text supports)
* **RP-064 active to waiting:** its own text says STRAND CLOSED, no window assigned, with a revival condition. Content unchanged: reach cannot order the classes.
* **RP-068 active to waiting:** the TBK1 premise is unsourced (part a) and the scoring is blocked on the provider route (part b); no work is in hand.
* **RP-005:** a dated line in `outcome` (not in `next_action`, which carries a reviewed correction's digest): ADV-286 C1 closed UNRESOLVED on 2026-12-12, sealed predictions unopened; C2's reopening condition stays on RP-043 (re-check 2026-12-21).
* **RP-048:** pointer to the graph finding. **Unchanged because coherent:** RP-056, RP-070, RP-073 (waiting; RP-073 and the plan carry the ADV-664 NARROW verdict and its premise corrections), ADV-673 on RP-043 (direction agrees, premise not supported: an observation, not a validation of the intervention).
* **Round 313 of the Codex dynamic ranking:** bytes unchanged since 2026-12-05. A round 314 exists, dated 2026-12-15 (one compound entered; the scores of the other 115 are unchanged). Nothing written there; the Codex seat is paused and was not contacted.

## 5 · Gene Compass
The SLC16A7 row states the dependence on the quantification method (hippocampal direction unresolved between counts and FPKM); `test_isoforms.py` runs 12 tests as a script. The skill was not edited. ADV-664 is consumed in the plan and on RP-073.

## 6 · Regressions and tests that could pass on nothing
* Gate runs: 50 in the window read, 38 success, 12 in progress, 0 failed.
* `empty_population_census.py` on this tree: 3 loops without a population assertion remain, each safe by construction as ADV-662 recorded (the glob includes the test's own file, or the set is asserted just above); 3 optional comparands, optional by design.
* **Obsolete test assumption, repaired:** two join tests required one batch id in the hot working-model header for ever, so the first MAJOR bump broke them by construction; they now accept the header or the history notes.

## 7 · Branches and worktrees
* **Removed, nothing lost (each tip an ancestor of main):** the 3 historical remote branches; 109 local branches without a worktree. Names and tips: `weekly_delta_20261219_removed_refs.tsv` (a ref can be recreated from its tip).
* **UNIQUE, local only, must not be deleted:** the 30 `codex/sci-*` branches are one stack (tip `codex/sci-trigonelline-20261202`, base 2026-11-29) holding **30 compound dossiers whose paths were never on main** (299 paths), contained in no remote ref. Its last commit records the operator's pause of that line. The residual item "delete about 30 local `codex/sci-*` branches" would destroy them. Landing them changes ranking inputs and a paused seat's output: operator decision.
* ALREADY IN MAIN by content, kept (another seat's refs): 29 `codex/atlas-recovery-*`, `archive/wwox-scientific-graph-20261218`, two `codex/english-*`.
* SUPERSEDED, kept (main holds a later form of every path; line-level identity not proven for derived files): `task/it40-adv337`, `task/it40-adv337b`, `task/it42-old`, `task/it42b`, `task/it43`, three `task/sci-bk-*`, `task/adv369-rna-brief-sci`, four small `codex/*`.
* HISTORICAL, no action: `backup/vps-main-2026-09-25` (311 commits, never to be pushed), `codex/meeting-cross-runtime-20261123`. Local only by rule: `runtime/agent-card-local`.
* In flight, not mine: `codex/external-research-kit`, `codex/scientist-resume-20261215`, `task/adv-746`, `task/he-checkpoint-746`, `task/adv-lean-context`.
* Worktrees: 20, none removed (disk 63 GB free; the clean detached ones may belong to windows that can still be resumed).

## 8 · Governance
No rule, gate or lease added. Removed: one transfer route (`git apply --3way`), a net figure that hid edits, a header pin that every future batch would have had to feed.

## BATCH COMMIT REPORT — `BATCH_20261221_001` (2026-12-21, IT, ACTOR_ID `orchestrator`)

**Why a batch at three.** `growth_anchors.py check` raised a backlog of six at the trigger of five, and the host recorded on `RP-081` that only a successor launch could clear it. Three of the six were already closed on 2026-12-19 in a shape the counter does not read (two statuses beginning «PART 2 SUPERSEDED», one «CLOSING DISPOSITION» heading); each gained an append-only closing block (commit `dbc0ba73a`). The three left were the host's of 2026-12-20. Three is under the trigger; the batch ran anyway because two of them correct a current ledger, one of them the stated basis of a therapeutic hypothesis.

### Summary
- Type: MANUAL. WM version: `WM_v8.4`, preserved (no working-model, claim, paper or literature record changed).
- Candidates: 2 propagated, 0 superseded, 0 deferred, 1 not integrated.
- Pre-flight LINT: WARN, 0 BLOCK. Post-propagation LINT: identical output. Receipt chain OK (4,207). `growth_anchors.py check` PASS, backlog empty.
- Snapshot `backup/20261221_1956`; pre-batch commit `27a3ff1b2daa8d86a6e0e70cbbfa8c10e8418e44`. The ledger is outside the snapshot by design; its route was the base-qualified `git checkout`.

### Files modified
- `disease-models/wwox/research/discovery_ledger_current.md`: 2 lines added, 0 removed (`git diff --numstat`), one at the end of `DL-MECH-173`, one at the end of `DL-BIO-009`.
- `framework/state/state_manifest_current.md` (section 4 fields and the LINT id), `framework/state/state_history.md` (scope and candidates, top of the chronicle), the three candidates (their disposition blocks).

### Files unchanged
- The four registries, `working_model_history.md`, the therapeutic hypotheses ledger, every card, packet, ranking and view file. The pathograph was regenerated and came out byte-identical.

### Key changes
1. **`DL-MECH-173`.** The Causal statement's «is lower than 10,000 random sets» read as none below; four were at or below. Dated line, the Causal statement not edited. Measured today: only a count of 4 gives an add-one tail of 0.0005 on 10,000 draws, and the source table's upper tail of 0.9996 agrees. Not measured today: the draw itself was not re-run (the earlier re-measurement is ADV-756's).
2. **`DL-BIO-009`, consequence 2.** «the neuronal bioenergetic deficit documented in organoids and MEF» is withdrawn as a basis of `HYP-20260709-01`; the hypothesis and its recalibration stand. An independent reader (sources only, eight statements) found: the resting potential is in Repudi 2021 *Brain* Fig 7B, n = 3 against n = 4, internal solution not stated, read by the paper as delayed development; no bioenergetic quantity measured in a WWOX-deficient organoid in either organoid paper; the only organoid item touching energy metabolism is Steinberg 2021's transcript-level enrichment call (2 against 4 samples, whole organoid, its figure not held); the measured deficit of Abu-Remaileh 2014 is in mouse embryonic fibroblasts and that paper measures no neural tissue. The proposed line was narrowed in three places from those verdicts (see the candidate's disposition). Not read by the verifier: figure images, the Steinberg appendix and the Abu-Remaileh supplement.

### Not integrated
- `CC-20261220-ADV-GPD2-STATISTICS-01`: GPD2 is in no current scientific file, so there is nothing to append to; sections 1 and 2 belong in `flavin_recovery_20261220/` by the ordinary route (the host routes them), sections 3 and 4 name unopened sources. No number of it was re-derived here.

### Recommended next action
- One, and it is the host's: route sections 1 and 2 of the GPD2 candidate to the owner of the flavin package.
