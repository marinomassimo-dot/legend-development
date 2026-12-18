# Stale DRAFTED assignments reconciled against delivered work (ADV, 2026-12-18)

The rotation tool lists assignments that are open in another strand from the state field of
`assignments.jsonl`. On 2026-12-18 it listed eight, and **none of them was open**: seven had been
delivered and landed, and the eighth is held by a portfolio condition. The state was never advanced
when the work came back, so a host reading the tool's output sees a queue that does not exist.

This was found the expensive way. ADV dispatched ADV-298 to IT on 2026-12-18 at about 09:00Z after a
content duplicate check that read only the first twelve lines of its own grep output; IT froze a new
pre-registration, re-extracted 22 rows and ran a 51-row delegate before noticing that IT28 had
delivered the same table on 2026-11-28, with a blind check. IT landed nothing and dropped its
pre-registration commit, so there is no competing record. `git log --grep ADV-298` names the result
in one line.

| Assignment | key | Delivered work | Landed |
|---|---|---|---|
| ADV-097 | `selection-consumers-and-what-changed-tracking` | `brainstorm_20261116/adv097_consumption_it_20261119/CONSUMPTION_RECORD_ADV097_IT_20261119.md` | 723e64714 |
| ADV-121 | `pilot-power-note-from-the-benchmark-spreads-rp034` | `brainstorm_20261116/adv121_pilot_power_sci_20261120/RESULT_ADV121_SCI_20261120.md` | 241a1f602 |
| ADV-236 | `raw-eeg-holders-data-availability-hussain-obeid` | `brainstorm_20261116/it_adv236_20261125/RESULT_ADV236_IT_20261125.md` | 8e5adbf22 |
| ADV-240 | `solved-series-wwox-denominator-supplements-q03` | `brainstorm_20261116/it_adv240_20261125/RESULT_ADV240_IT_20261125.md` | 1eea0a7b6 |
| ADV-298 | `functional-versus-structural-myelin-readouts-held-table` | `brainstorm_20261116/adv298_functional_vs_structural_myelin_it_20261128/RESULT_ADV298_IT_20261128.md` | 004230e5b |
| ADV-303 | `p47t-cerebellar-stage-marker-sheet-read-rp036` | `brainstorm_20261116/adv303_p47t_stage_markers_it_20261128/RESULT_ADV303_IT_20261128.md` | 3206518d1 |
| ADV-304 | `rp049-structure-predicted-latency-versus-measured-n1-offset` | `brainstorm_20261116/adv304_structure_predicted_latency_it_20261128/RESULT_ADV304_IT_20261128.md` | 68a1acd8d |

**ADV-126** (`rp004-sze-2004-access-route-and-complete-read`) has no delivered folder and is not
open either: RP-004 holds it, and its own condition is that a lawful free full text of Sze 2004
(PMID 15126504) or another neural JNK-by-WWOX-status source appears. It is recorded here so that a
future reading of the tool does not treat it as available work.

**What a host should do before dispatching any assignment whose ledger state is DRAFTED:** run
`git log -i --grep <ID>`, read the whole of any content grep rather than its first page, and look
for a folder named after the id under `brainstorm_20261116/`. A DRAFTED state is not evidence that
the work is undone. The tool itself should advance the state when a result naming the id lands; that
is a harness change and is not made here.
## Correction, same day: the four portfolio rows are not this defect

ADV's attestation of the 2026-12-18 reconciliation called RP-008, RP-012, RP-029 and RP-056 "the
portfolio-side symptom of the ledger defect fixed today". **HE corrected that premise and HE is
right.** Those rows are listed by `reconcile` because the assignments they wait on are EXECUTED — a
done step in a task record carries each id (ADV-124, 164, 242, 244; 115, 116, 165; 055, 057, 060;
362) — so the tool is reading correctly and the rows hold stale data. The delivered-by-evidence
reading added today changes `rotation` and `status` only and would not shorten that list. The fix is
each owner editing the row: RP-008 is the Orchestrator's, RP-012 and RP-056 are Science's, RP-029 is
the Harness's. Recorded here because the attestation note is in an append-only ledger and cannot be
edited.

## Why those rows keep coming back, and what must not be done about it

HE, correcting RP-029 the same day, found the mechanism: `reconcile` treats **every** assignment id
written anywhere in `next_action` or `resume_when` as something the row waits on, including ids that
appear in a sentence explaining the row's history. So any parked or waiting row that narrates its
own past with ids is listed as an incoherence for as long as those ids stay in its text. RP-029 left
the list only after the ids were removed from its `next_action`; its reopening condition was kept
verbatim and the history remains in git.

**That is a remedy for one row, not a rule.** Stripping a row's history to satisfy a heuristic
trades a true record for a quiet report, and a row's history is often the only place a later reader
learns why it is parked. The remaining three (RP-008 Orchestrator, RP-012 and RP-056 Science) are
**not** to be emptied of their history for this reason: their owners correct what is factually stale
in them, and the heuristic's inability to tell a wait from a history sentence stays an open question
for the tool. HE judged a row-level marker to be a feature and did not build it, which was the right
call; it is recorded here so the next host does not mistake silence in the report for correctness in
the rows.

## The end of this thread, same day: what the heuristic was actually doing

The reconciliation now tells a wait from a history sentence (ADV-636, Harness, 400cf3f08), and the
first thing it did was make this whole week's premise collapse in the right direction. **The old
rule listed a row only when every assignment id it named had concluded**, so a row with a mixed
history — one id consumed, another still awaited — could never appear, and the only rows that ever
surfaced were those that did nothing but narrate. RP-008, RP-012, RP-029 and RP-056 were not the
problem; they were the whole visible symptom of a rule that could show nothing else.

Under the new reading the list is one row, and it was a real one. **RP-018** held a comparison at
ADV "until the ADV-169 addendum is delivered". That addendum was delivered on **2026-11-22**, with
its own pre-registration and a second receipt, covering every item the hold named, and it concluded
with a narrowed optional reword and a rejection as new work — **carrying no clause onward**. The
promised verified delta was empty by decision, not pending; the hold was ADV's own and had been
stale for twenty-six days. Released and landed (72faf0cec).

**RP-018 stays on the list, deliberately.** Its resolved wait sentence remains in `next_action` as
history, and the detector reads the cue before the id. Harness examined teaching it to read history
there and refused, with the decisive counterexample: that row already carried a history-shaped
clause naming ADV-169 from *before* the addendum existed, so such a rule would have silenced RP-018
on the first run and hidden the stale hold the tool had just found — a row routinely records part
one consumed and part two held under one id. One candidate line per reconciliation is the accepted
cost, attested with its reason, and no row's history is moved to buy silence.
