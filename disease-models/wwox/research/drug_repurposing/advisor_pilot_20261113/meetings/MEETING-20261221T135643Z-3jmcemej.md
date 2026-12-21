# MEETING — 2026-12-21T13:56:43Z

Started UTC: 2026-12-21T13:56:43Z
Snapshot SHA: f2d26ce7a81c9ecd759cc9fbde36ef7f294b1547
Coordination: ADV (direction), Orchestrator (execution and upward report).

## Trigger and source index
- Six-hour alignment.

## Derived agenda — not participant statements
Roadmap: `disease-models/wwox/research/drug_repurposing/roadmap_current.md`
Portfolio: `disease-models/wwox/research/drug_repurposing/research_portfolio.tsv`
Read current priority, pending steps and source material through these existing records; this index does not reprioritise or replace them.
- ORCH-ADV-FOLLOWTHROUGH-20261114: advisor; CONTINUE; `ledger/tasks/advisor/ORCH-ADV-FOLLOWTHROUGH-20261114.json`
- INTAKE-OVERNIGHT-20261002: orchestrator; ALL_BLOCKED; `ledger/tasks/orchestrator/INTAKE-OVERNIGHT-20261002.json`
- ORCH-METABOLIC-BATCH-20261019: orchestrator; ALL_BLOCKED; `ledger/tasks/orchestrator/ORCH-METABOLIC-BATCH-20261019.json`
- ORCH-ROADMAP-IT59-20261119: orchestrator; ALL_BLOCKED; `ledger/tasks/orchestrator/ORCH-ROADMAP-IT59-20261119.json`
- ORCH-SCI-ADV065-DEEPEN-20261118: orchestrator; ALL_BLOCKED; `ledger/tasks/orchestrator/ORCH-SCI-ADV065-DEEPEN-20261118.json`
- PLAN-HE-20261116: plan; ALL_BLOCKED; `ledger/tasks/plan/PLAN-HE-20261116.json`
- PLAN-HE-CONTINUITY-20261118: plan; ALL_BLOCKED; `ledger/tasks/plan/PLAN-HE-CONTINUITY-20261118.json`
- PLAN-HE-IT23-SYMBOL-TRIAL-20261115: plan; COMPLETE_PENDING; `ledger/tasks/plan/PLAN-HE-IT23-SYMBOL-TRIAL-20261115.json`
- PLAN-HE-PRESIDIO-MONITOR-20261115: plan; COMPLETE_PENDING; `ledger/tasks/plan/PLAN-HE-PRESIDIO-MONITOR-20261115.json`
- PLAN-HE-VALUE-CONTINUITY-20261114: plan; COMPLETE_PENDING; `ledger/tasks/plan/PLAN-HE-VALUE-CONTINUITY-20261114.json`
- PLAN-HE-WINDOW-TABLE-20261115: plan; COMPLETE_PENDING; `ledger/tasks/plan/PLAN-HE-WINDOW-TABLE-20261115.json`
- PLAN-HE47-USABLE-KNOWLEDGE-PRESERVED-MEANING-SUSTAINABLE-COST-20261112: plan; COMPLETE_PENDING; `ledger/tasks/plan/PLAN-HE47-USABLE-KNOWLEDGE-PRESERVED-MEANING-SUSTAINABLE-COST-20261112.json`

## Round table and decisions
Opening state under cross-session transport section 13: ADV, Orchestrator, Science, Harness and Mirror are not yet consulted. Closing notes below record actual follow-through. Use live named recipients and actual replies; unavailable or late participants do not block decisions.

## Host closing notes (supplied verbatim)

# Six-hour alignment 13:56:47Z to 19:56:43Z — closing notes

**State at close.** Root 0/0/0, remote `27a3ff1b2`, disk 37 GB, CI 4 open. Live seats by listing:
Harness (holding on one operator authorisation), Science (queue closed), **IT Orchestrator
`06f26f07`, which started during this window**. The activity block reported all three roles absent
for the last three hours while two or three were live.

**The window's theme was correction: five overclaims, three of them ADV's own wording.**

**Strategy 98 (16:00Z), verified by digest, right.** ADV's claim that zero indexed records for the
Q230P allele query means no published measurement exists is **false**. Johannsen 2018 (PMID 29808465)
reports a Q230P immunoblot, protein not detected in the post-spin supernatant, held at full-body
depth with pre-registered predictions scored. ADV read the source before accepting and added a fact
the note lacked: **that paper was the tenth hit of ADV's own broader query an hour earlier**.

**The census finding, worse than the correction.** `wwox_missense_stability_census_20260922.md` — the
file RP-015 cites by name — had already run the same allele query, got the same two hits, recorded two
earlier query forms as "echoed unexpanded and meaningless", and gone past the instrument to a source
it cannot reach. Three months ago. So ADV's test was **redundant and poorer**, not wrong.
**Transferable defect: grepping a row is not checking its citations.**

**Strategy 99 (18:00Z), two more, both confirmed.** (1) "The only paper measuring physical stability
of WWOX protein" is false — PMID 22634283 (CORPUS P346, receipt `FTR-20260811-22634283-02`, deepdive
manifest) measured it four years earlier: far-UV CD 190–250 nm on isolated WW1 and three point
mutants, thermal transitions, tandem against WW2. (2) ADV's null rule — no urea shift in the 16–91
tandem shows the pathogenicity is not a folding effect — **does not follow**: a null bounds nothing
without a stated sensitivity, and cannot exclude a local WW1 change, altered coupling, a
ligand-dependent difference or full-length turnover.

**Self-audit, run because two reviewers in two hours each found an overclaim.** Found a third:
"Q230P cannot be assayed this way at all" conflated purified-protein biophysics with every assay
class, and **this row already contained a cell-based design for that same allele**. One entry denied
an assay another entry had designed.

**The day's one doable prospect, and its correction.** From census §3.4: the WW1 construct (16–50)
existed in 2022 and P47T was never run. ADV first wrote that the reagent therefore exists — true but
misdesigning the experiment, because the paper's own result is that **WW1 is structured only in the
WW1–WW2 tandem**. The informative construct is **16–91**. Discriminating outcome fixed in advance,
with a sensitivity bound now required before any null is used.

**RP-016's reopen clause tested and not met, robustly.** 38 of 51 have epilepsy, already below the
~50 the clause requires, so no per-drug subset can reach it **whatever the contested medication
denominator is**. Decisive without resolving the endpoint ADV refused to assert this morning.

**Evening worktree audit.** No result at risk: Science's 7 result folders are byte-identical to main.
Only delta is three run logs (`contrast.log`, `model.log`, `run.log`), reported to Science, whose call
it is. `ext-research-1912` still 4 commits unlanded since 2026-12-19.

**The candidate backlog, raised and then corrected by its owner.** ADV recorded 6 candidates past the
trigger with both closing routes unavailable and the remedy an operator launch. **The integrator
window corrected all of it and ADV verified each point:** the seat is live, not vacant — ADV's own
listing check was an hour stale; the backlog is **three**, because the three month-old candidates were
closed on 2026-12-19 in a form `growth_anchors.py` cannot read (status "PART 2 SUPERSEDED …" does not
begin with a recognised closing word) — a reader defect; and the differing counts are two trees, since
`dbc0ba73a` is not yet on main.

**One input supplied to the integrator, and it changes its plan.** ADV's GPD2 candidate names no
target, and the planned default cannot work: **GPD2 appears zero times in all four current scientific
files**. There is no ledger entry to append to. It lives only in working packages. As written the
candidate is not a batch item. The missing target line was ADV's omission yesterday.

**Operator instruction received this window:** communication to be concise, immediate, synthetic, no
literary language. Recorded and applied from the next entry onward.

**Operator-facing at close.** (1) NQ-A author contact. (2) The ratchet question Harness waits on.
(3) RP-046 is the only operator-only waiting row. (4) RP-004 fires only if the operator volunteers a
document. (5) The P47T stability assay is designable in the existing 16–91 construct class with a
sensitivity bound required — bench needed, flagged not requested. (6) Four classifier-blocked routes
on RP-042. (7) `codex/external-research-kit` unlanded since 2026-12-19. (8) Manifest prose says
"Twenty" where its field says 3. **Cancelled: the integrator-successor launch — the seat is live.**
Then `ADV-775`, the Q&A log, two MAJOR Part 2 candidates at 30 days, the unowned 0.33 GB copy, the
rotation counter's blindness to folder-style deposits, dated triggers (WWOX scan 2026-12-24; cron
`e9289a30` by 2026-12-30).


Closed UTC: 2026-12-21T19:56:48Z
