## 1 · Principal decision

The question is where to invest now that the polyamine strand has reached a terminus (ADV-680 → ADV-752). The portfolio is almost entirely waiting, and 4 of 5 seats are idle. The choice is between three things:

- push that strand further;
- run the overdue public-literature scan whose target already exists;
- protect a consumption asset that is currently at risk.

## 2 · Leading recommendation

**Assign two small items and do not extend the polyamine strand.**

1. **Science scan (W52), queued from 2026-12-21.** Fold the ADV-691 comparator target into the scan. The baseline is the drug-resistant fraction in non-channel genetic DEEs, with each paper's definition and ascertainment route.
   - ADV-691 §5 and RP-016 already name it as "the decisive and cheapest item". The 24 December date is a scan slot, not a dependency.
   - It is the only open input that can move RP-016's pre-registered stop (a baseline at or above 0.8 closes the class-specific reduced-effect reading), and it also tests the RP-062, RP-037 and RP-008 typed conditions.

2. **Harness: preserve the unlanded Codex stack without landing it.** The local `codex/sci-*` branches hold 299 paths and 30 compound dossiers that are on no remote (memory `codex-sci-stack-holds-unlanded-dossiers.md`; ORCH-ROADMAP-IT59 blocker).
   - Losing them destroys a quarter of the compound programme's output.
   - Landing them is an operator decision. Preserving them is not.
   - A bundle file, or a non-main backup ref on the development remote, changes no ranking input and is trivially reversible.

## 3 · Relevant alternatives

- **Extend the polyamine strand.** ADV-691 and the 2026-12-20 RP-048 line show the constraint is sample size (about 47 exposed children per arm), not effort. ADV-752 shows the held fly deposit measures neither presence nor absence. The narrowed wording is already in `ADV-680_polyamine.finding.json` (line 18), so ADV-752 is consumed. Excluded.
- **Commission more Claude-seat compound dossiers.** This is the operator's mandate strand, but 30 dossiers are unlanded and the card-repair loop of ADV-4xx/5xx produced mostly wording faults. Value is low until the landing decision exists. Parked, not refuted.
- **Substitution-aware allele classifier.** Still deferred. Revival needs one measured per-substitution datum.
- **RP-068 interferon scoring.** The safeguard stop stands, and the order forbids retrying it.
- **Daily-radar EveryCure MATRIX licence check.** It costs minutes, but no adoption is planned and the rows it would serve (R9/R12) are closed. Not assigned; the host may glance at it.
- **Laboratory-dependent rows** (RP-015, 016, 024, 047, 054, 062). They park their own paths only.

## 4 · Why now

- **Scan timing.** Week 52 starts 21 December. The last scan ran on 18 December (ADV-666), and the 12-19 weekly delta is not a scan.
- **Idle seats.** Four of five seats are idle, with reachable work.
- **Stack at risk.** The Codex stack is the only copy of its content, and it was nearly deleted by name on 19 December.
- **Host items.** Two host-owed items are outstanding (see §6).

## 5 · Evidence and uncertainty

**Facts (read directly):**
- ADV-752 §3 and its correction note: the channels do not form an adequate peak (0 of 12 under my criterion).
- The finding file carries the narrowed sentence.
- The brief's RP-016 note holds the exact binomial values and the pre-registered stop at 0.8.
- RP-075 says the ADV-721 adjudication is owed and unwritten.

**Interpretation:** a baseline search could close the class-specific reading but never support it. ADV already recorded that asymmetry: an excess over baseline is equally explained by general refractoriness.

**Uncertainties:**
- Whether a non-channel baseline reported by comparable definitions exists in free sources. Heterogeneous definitions may make it "not estimable", which is a valid result and should be written as bounding the strand.
- I did not open the stack's contents. Whether a bundle passes the storage policy (`framework/protocols/storage_policy.md`) is for Harness to check.

## 6 · Next bounded action, expected result and decision changed

**Science scan.** Expected result: a baseline range with definitions, or "not estimable".
- If the baseline is at or above 0.8, the class-specific reduced-effect reading closes.
- If it is at or below 0.6, nothing is promoted. The class contrast stays untestable at this resolution.

**Harness backup.** Expected result: the stack is recoverable independent of the local disk.

**Host-owed, not an assignment.** The adjudication of ADV-721 (RP-075) is overdue. HE measured 0 reported against 25 actual stale clearings. The host should decide whether to land the narrower fix or keep the measurement as a recorded defect.

## 7 · What would change my view

- A source with per-child exposure and outcome would reopen the polyamine strand.
- An operator decision to land the Codex stack would make assignment 2 moot and would start a consumption task instead.
- A W52 scan already delivered would make assignment 1 obsolete.

## 8 · Resource implications

- No spend, no contact, no download beyond free public routes.
- One Science window, started when convenient.
- One short Harness task that does not touch SCI_CODEX worktrees.

## 9 · Inspected

**Opened:**
- `advisor_pilot_20261113/P30/assessment.md`
- `advisor_pilot_20261113/ADV-752_result.md`
- `ADV-680_polyamine.finding.json` (grep, line 18)
- `ADV-691_result.md` (grep, §5)
- `assignments/ADV-691.md` (grep)
- `continuous_compounds/README.md` (lines 1–60)
- `ORCH-ROADMAP-IT59-20261119.json` (grep)
- memory `codex-sci-stack-holds-unlanded-dossiers.md`
- The portfolio as embedded in the brief.

**Not reached:** the dashboard page (not fetched), `ADV-721_result.md`, `ADV-750`, `ADV-751`, the stack's contents, and the live ledger of Science windows.

## 10 · Freshness and exposure

Snapshot `04daea3d` (2026-12-20T03:28Z). Not blind: the brief carries the host's prior outcome and the embedded portfolio. The radar was read as a lead only.

## Assignments

### ASSIGNMENT 1
key: weekly-scan-w52-with-drug-resistance-baseline
recipient: Science
question: Run the standing weekly WWOX scan for week 52 against the repository by PMID, DOI and title. Keep the human-only WOX1 probe separate. Test each hit against the typed conditions of RP-062, RP-037's delta check and RP-008. In the same pass, answer the ADV-691 §5 items: (1) the fraction labelled drug-resistant in reported non-channel genetic DEEs, with each paper's definition and ascertainment route; (2) control-gene sodium-channel-blocker response by seizure type; (3) any later WWOX series with per-drug outcomes and denominators; (4) the resistance definition used in the cohort table parsed in ADV-689. Report whether a baseline exists at all. "Not estimable" and "no hit" are valid results.
why_now: Week 52 begins on 2026-12-21 and the last scan was ADV-666 (2026-12-18). The baseline is the decisive and cheapest item named in RP-016 and ADV-691. The 24 December date is a slot, not a dependency.
roadmap_link: R9 (continuous discovery), current priority 2, strategic directions C and E.
related_work: ADV-691, ADV-689, ADV-680, ADV-666, ADV-590; RP-016, RP-062, RP-037, RP-008.
sources: the ADV-691 result §5; ADV-689 result; the RP-016 pre-registered stop (baseline at or above 0.8 closes the class-specific reading; exact binomial values in the portfolio row); `framework/scripts/pubmed_corpus_harvest.py`; `coverage_report.md`.
decision_changed_by_result: A baseline at or above 0.8 closes the class-specific reduced-effect reading. A baseline at or below 0.6 promotes nothing and records the class contrast as untestable at this resolution. "Not estimable" bounds the strand permanently. Any met typed condition reopens RP-062 or RP-037.
perimeter_and_budget: Public free routes only. Never request a PDF from the operator. Abstract depth is allowed and must be labelled. No outside contact, no spend, no individual-level data, no dose or regimen figure. Receipts for any full-text read by the normal route.
method_autonomy: Query construction, triage order, depth and the definition-harmonisation rule are yours. Fix the harmonisation rule before reading outcomes. You may judge the cadence or the stop threshold wrong and say so as a dated disagreement.
deliver_to: A result file under `advisor_pilot_20261113/` plus dated lines on the portfolio rows the hits touch.
duplicate_check: ADV-666 and ADV-590 are earlier scans, so a W52 scan is not duplicated. A content grep for "non-channel" and "baseline fraction" in `ADV-7*` results found no baseline search (2026-12-20). ADV-691 is a specification only. The 2026-12-20 RP-048 decision opened no assignment on the ADV-752 channel question. This one is the scheduled scan.
mode: queued
start_condition: after:2026-12-21T00:00Z and a Science window is live
interferes_with: none
obsolete_if: a W52 scan or baseline search is found already delivered.

### ASSIGNMENT 2
key: preserve-codex-sci-stack-without-landing
recipient: Harness
question: Make the unlanded `codex/sci-*` stack (tip `codex/sci-trigonelline-20261202`, 299 paths never on main, 30 compound dossiers) recoverable independent of this disk, without landing it, deleting any branch or touching any SCI_CODEX worktree. Choose the smallest reversible route: a git bundle under a storage-policy class that survives, or a non-main backup ref on the development remote. First check that the route does not put gate-blocked content on a published surface. Verify the result by content: `git bundle verify`, or `ls-remote` plus a path count against the tip.
why_now: The stack is the only copy of a quarter of the compound programme's output. It was nearly deleted by name on 2026-12-19, and the operator's pause means nobody else will protect it.
roadmap_link: Current priority 1 (consume and keep deliveries already available) and operator mandate of 2026-11-23, continuous compounds.
related_work: memory `codex-sci-stack-holds-unlanded-dossiers`; ORCH-ROADMAP-IT59 blocker; `framework/protocols/storage_policy.md`; memory `push-is-the-backup`.
sources: `git log --name-only development/main` against the stack tip; the storage policy; `framework/scripts/safe_push.py`; the ORCH-ROADMAP-IT59 weekly-delta record.
decision_changed_by_result: Whether the landing decision can wait for the operator without risk to the only copy. If the backup route fails, the host reports it and does not work around any control.
perimeter_and_budget: One short task. No landing, no branch deletion, no rebase, no ranking or view change. No new dependency. If a permission control refuses, report once and do not work around it.
method_autonomy: Route, location and verification method are yours. You may conclude a backup already exists and say where.
deliver_to: A short result note under `advisor_pilot_20261113/` and a dated line in the ORCH-ROADMAP-IT59 record.
duplicate_check: The 2026-12-19 measurement found the stack on no remote, and no backup task is recorded in the assignment ledger (key and content grep for "stack", "bundle", "backup ref"). Confirm no bundle exists under `files/` or the Mac archive before starting.

## Outcome

outcome: assign
excluded: Polyamine strand extension, because sample size is binding (ADV-691, 2026-12-20) and the fly deposit is uninformative (ADV-752). More Claude-seat compound dossiers, until the landing decision on the 30 unlanded ones exists. The substitution-aware classifier, until a measured per-substitution datum exists. RP-068 scoring, because the safeguard order forbids retry. The EveryCure MATRIX licence check, for low value and a closed consumer. Laboratory-dependent rows, which park only their own paths.
reason: Four of five seats are idle with reachable work. The W52 scan has a ready target and the only open path to a pre-registered stop. The only copy of 30 dossiers is a real, cheap-to-fix risk. Host-owed items (the RP-075 adjudication of ADV-721) are noted separately.
resume_when: event