## Strategic Advisor — Stage P assessment (campaign `advisor_pilot_20261113`, snapshot `1e1d757`, dispatch 2026-12-22T04:06:23Z)

### 1 · Principal decision

Whether the next increment continues the **provenance / record-hygiene thread** that has absorbed roughly the last eighteen drafted ids (ADV-794 → ADV-812: assay premises, DSC panels, en-dash blind spots, locator counts, receipt bytes, dash-blind search, and on 2026-12-19 the `contradicts_locator` renderer repair), or **switches to consuming a held full-text read whose scientific consequence never reached a repurposing card**.

The decision is not "hygiene versus science" in the abstract. It is specific: on 2026-12-19 the laboratory spent four assignments (ADV-726, ADV-728, ADV-743, ADV-745) making the self-correction inside `research/deepdive_manifests/PMID42128308.json` *visible to a reader*, and landed the generic renderer fix at `c40a7194a`. Nobody then asked what the corrected finding **does to a decision**. It changes one.

### 2 · Leading recommendation

**Switch.** Two bounded increments on the myelin / oligodendrocyte axis:

**(a) Propagate the context split into the card layer.** `PMID42128308.json` entries\[4\] states, from Table 1 of the held full text (`files/fulltext/PMID42128308_Aqeilan2026_fitz.txt`), that the Olig2-Cre oligodendroglial knockout has *"No major defects"* at baseline — *"Under normal conditions, WWOX from other cell types compensates for the loss in oligodendroglia"* — while **the same line under cuprizone gives "Defective oligodendrocyte differentiation and impaired remyelination after toxic demyelination"**, which the review calls cell-autonomous. Both rows cite Abudiab et al. 2025. The entry draws the endpoint consequence itself: *"an unchallenged oligodendroglial readout is a designed false negative for this axis."*

`cards/F02_myelination_activity_sign.card.json` is gated on the opposite, context-free form. `indication_and_transfer`: *"Only IF the Wwox-deficient oligodendrocyte lineage is itself the limiting compartment, which the neuron-versus-oligodendrocyte genetic arms argue against."* `evidence_against[0]`: *"Oligodendrocyte-lineage deletion shows no anomaly while neuronal deletion reproduces it."* And `not_known[4]` asks, verbatim, *"Whether an oligodendroglial WWOX function exists under remyelination stress."* — the exact question the held manifest addresses.

The card does not cite it. `cuprizone` returns **zero matches across the whole `cards/` directory**; `42128308` returns **zero matches across `cards/`** (it appears in 30+ pilot files, `join/cards.json`, `join/evidence.json`, four ADV result files). The card's `sources.internal` lists the PMID 42422765 and PMID 33914858 manifests only.

**(b) Settle the upstream uncertainty the manifest itself flagged.** entries\[21\] is a self-correction worth more than the finding: *"THE MYELIN CELL-AUTONOMY CLAIM RESTS ENTIRELY ON AN UNREFEREED PREPRINT THAT THE REVIEW NEVER LABELS AS ONE… Abudiab et al. 2025 is bioRxiv 10.1101/2025.11.22.689900. It is cited seven substantive times… in FOUR separate rows of Table 1… Not once is it described as a preprint."* And: *"That stands as IPOTESI and not as DATO, because its sole source has not been refereed."* A bioRxiv preprint is openly retrievable — no operator PDF request, no paywall route, no classifier-sensitive query. Reading the primary source converts a review-reported Table 1 summary into measured counts, or refutes it.

Taken together these are the whole point: the card's central exclusion may be **context-scoped rather than absolute**, and every future design decision on that axis (any pro-differentiation or enhancer arm, the `next_measurement` block, the `predictions` block at line 176) inherits a designed false negative if it is run unchallenged. That is roadmap priority 2 — held knowledge producing a better experiment — not priority 4.

### 3 · Relevant alternatives

- **Continue the provenance thread / wait on ADV-812.** Rejected as the *next* investment: ADV-812 (Science, read the records the dash-blind fix made reachable) is dispatched and unconsumed; stacking a fourth increment on the same strand trips the rotation rule, and the thread's marginal value is now measuring its own corpus rather than changing a consumer.
- **Deeper work on the composition-expected-null instrument (RP-080, ADV-780/783/784).** Real, but it improves an internal ranking instrument that was honestly bounded as "ranks but does not calibrate"; it changes no card. Keep as the queued successor, not the next move.
- **RP-017's soluble-versus-contact discriminator.** Stays one-third settled (cell-intrinsic excluded by the wild-type-OPC co-culture; soluble and contact both carried by that design). Separating them needs a new measurement, not a new read. Park with the revival condition intact.
- **The blocked set — RP-048 (no public deposit covers any held Wwox in vivo recording; contact not worth authorising), RP-051 (publisher-restricted), RP-042 (classifier-blocked on the recipient side), RP-043 (403), RP-068(b) and the translation chunks (safeguard-stopped).** Excluded; not to be re-dispatched.

### 4 · Why now

The renderer repair landed three days ago and the pointer is live for a reader *outside* the building, while the finding it points at has changed nothing *inside* it. Both candidate recipients are free: the Orchestrator seat has been idle 367 minutes at a mandate resting step and a Harness seat 168 minutes, against three busy seats — idle share 4/9 is not itself a prompt, but a six-hour idle Orchestrator with a clean duplicate check is. Nothing here depends on a future report or on operator availability.

### 5 · Evidence and uncertainty

**Facts (opened):** the two manifest entries quoted above; the three F02 card strings quoted above; zero `cuprizone` and zero `42128308` matches under `cards/`; the nine `F02`-touching assignment files are all ADV-075 … ADV-293, i.e. none since the manifest was read; ADV-745's adjudication records that the repair was renderer-side only and explicitly scoped away from manifest content.

**Interpretation:** the hygiene thread and the science thread touched the same artefact and the hand-off between them never happened — a "saved result needs a reader" failure, not missing biology.

**Uncertainty, stated plainly:** (i) the sole support is unrefereed and I have *not* opened it; (ii) I have the review's Table 1 summary, not the preprint's numbers, so faithfulness of the summary is untested; (iii) **cuprizone is adult toxic demyelination while the WWOX-DEE problem is developmental hypomyelination** — the challenge context does not transfer automatically and must be labelled as a transfer limit, not an indication; (iv) the wild-type neonatal clemastine counterevidence already on the card (*"raised differentiation markers yet slowed callosal conduction"*) is unaffected by any of this and still bounds every enhancer arm. Nothing here promotes a candidate, a ranking or a need direction.

### 6 · Next bounded action, expected result, decision changed

Two assignments below. Expected result of (b): either the preprint's measured differentiation and remyelination endpoints in the O-KO, which put the conditional requirement on primary evidence at stated strength, or a finding that the review's Table 1 overstates it. Expected result of (a): F02 carries the context split, its `evidence_against[0]` and `indication_and_transfer` are reconciled with it at IPOTESI with the preprint caveat and the adult-versus-developmental transfer limit explicit, and `not_known[4]` is either answered or narrowed.

**Decision changed:** whether any future arm on the myelin axis is designed with a challenge/injury condition — without which, on the manifest's own reading, the assay reports absence by construction — and whether the card's blanket oligodendroglial exclusion survives as context-scoped.

### 7 · What would change my view

The preprint showing a marker-only readout without quantified remyelination (shrinks (a) to a `not_known` line); an F02 edit of this content existing on a branch outside snapshot `1e1d757` (drops (a)); the Orchestrator reporting that the card layer deliberately excludes review-sourced content (then the route is a `not_known` entry plus an RP row, not a mechanism edit); an operator pause.

### 8 · Resource implications

Two idle seats, no new dependency, no spend, no external contact, no publish or deploy trigger — ADV-745 recorded the CI queue carrying twenty runs with nothing completed for over an hour, so neither assignment should force a regeneration. One real cost to budget: if the preprint is read to full-text depth it owes a receipt, and a receipt's ledger length is stamped into `ranking.json` and copied by the ten view pages. That regeneration must be budgeted with the read or the read must stop at a declared shallower depth and say so.

### 9 · Inspected

**Opened:** `cards/F02_myelination_activity_sign.card.json` lines 120–199; `research/deepdive_manifests/PMID42128308.json` lines 180–195 and 315–331; `advisor_pilot_20261113/assignments/ADV-745.md`; `research_portfolio.tsv` header line. **Greps:** `cuprizone` under `cards/` (0); `42128308` under `cards/` (0) and under `drug_repurposing/` (30, limit hit); `Abudiab` under `disease-models/wwox` (30, limit hit); `F02` under `assignments/` (9, complete); plus earlier rounds on `clemastine` (40, limit hit), `non-cell-autonomous` (40, limit hit), lineage-progression terms (30, limit hit). **Not reached:** `roadmap_current.md`, the portfolio row bodies beyond the brief's dump, the live dashboard page, `ranking.json`, `discovery_ledger_current.md`, the P33 assessment, and the Abudiab preprint itself.

### 10 · Freshness and exposure

Snapshot `1e1d75744d1c5b87c56ec21c415ea9350563d904` on `main`, no uncommitted paths, dashboard revision `6d11d66…`. **Stage P, not blinded:** the brief carried the host's drafted-assignment ledger through ADV-812, the activity block, the previous outcome and the daily radar, and I used them for the duplicate check and the idle reading — I claim no blindness. Every grep above hit its `head_limit`, so those file lists are truncated, not exhaustive. No portfolio patch is offered: the rows' current field text was not re-opened in this snapshot, and a partial row would overwrite prose I did not read — the row updates are therefore requested as deliverables inside ASSIGNMENT 1 rather than applied by me.

## Assignments

### ASSIGNMENT 1

key: card-layer-never-learned-the-oligodendroglial-phenotype-is-conditional
recipient: Orchestrator
question: `PMID42128308.json` entries[4] records that Table 1 of the held review gives the Olig2-Cre oligodendroglial knockout "No major defects" at baseline and, on the adjacent line, "Defective oligodendrocyte differentiation and impaired remyelination after toxic demyelination" under cuprizone, and draws the consequence that "an unchallenged oligodendroglial readout is a designed false negative for this axis". `cards/F02_myelination_activity_sign.card.json` is gated on the context-free opposite — `indication_and_transfer` ("which the neuron-versus-oligodendrocyte genetic arms argue against") and `evidence_against[0]` ("Oligodendrocyte-lineage deletion shows no anomaly") — while its own `not_known[4]` asks "Whether an oligodendroglial WWOX function exists under remyelination stress." Reconcile the card with the manifest. Two constraints are not negotiable: the support is an unrefereed preprint (entries[21], bioRxiv 10.1101/2025.11.22.689900) so the content enters at IPOTESI and never as DATO, and cuprizone is adult toxic demyelination against a developmental hypomyelination problem, so the transfer limit is stated on the face of the edit. If the card layer is not the right home for review-sourced content, say so and route it to a `not_known` entry plus a portfolio row instead of forcing a mechanism edit. Second, bounded step if the first leaves budget: how many other cards rest an exclusion on an unchallenged conditional-knockout "no phenotype"? That is the general shape, and one instance is not the class.
why_now: Four assignments on 2026-12-19 (ADV-726/728/743/745) made this manifest's self-correction visible to a reader and landed the renderer fix at `c40a7194a`; none asked what the corrected finding changes. `cuprizone` and `42128308` both return zero matches across `cards/`. The Orchestrator seat has been idle ~367 minutes at a mandate resting step.
roadmap_link: Roadmap priority 2 — held knowledge producing a better comparison, conditional hypothesis or experiment; Standing method, card maintenance.
related_work: ADV-745 (renderer, content explicitly out of scope); ADV-743, ADV-728, ADV-726; the nine F02-touching assignments are ADV-075 … ADV-293, all pre-dating the manifest read.
sources: `disease-models/wwox/research/deepdive_manifests/PMID42128308.json` entries[4], [5] (the neuronal non-cell-autonomous counterpart) and [21] (the preprint correction); `disease-models/wwox/research/drug_repurposing/cards/F02_myelination_activity_sign.card.json` (`indication_and_transfer`, `mechanism`, `evidence_against`, `not_known`, `predictions`, `next_measurement`); the held full text `files/fulltext/PMID42128308_Aqeilan2026_fitz.txt` for any line you quote.
decision_changed_by_result: Whether a future arm on the myelin axis must carry a challenge/injury condition to be interpretable, and whether F02's blanket oligodendroglial exclusion survives as context-scoped.
perimeter_and_budget: The F02 card and, if needed, one `not_known` entry on J01; the RP-017 and whichever myelin-axis portfolio row you confirm carries F02 — update them in the worktree TSV, never by copying the root copy. Do not edit any manifest. Do not trigger a publish, a deploy or a view regeneration; let the next ordinary publish carry it. No new candidate, no dose, no indication, no ranking change.
method_autonomy: Yours, including declining the card edit for the routing alternative above with reasons.
deliver_to: The landed card change, `advisor_pilot_20261113/ADV-813_result.md` naming what a designer of the next arm will now read, the portfolio row updates, and one line to ADV.
duplicate_check: Verified by content, not by name: zero matches for `cuprizone` and for `42128308` under `cards/`; F02's `sources.internal` lists only the PMID 42422765 and 33914858 manifests. Re-check for an unlanded branch touching F02 before you start, and say what you found.
mode: queued
start_condition: Now.
obsolete_if: You find the context split already carried on F02 or J01 in any landed or unlanded form — then report that and stop.

### ASSIGNMENT 2

key: the-claim-rests-on-one-unrefereed-preprint-nobody-has-opened
recipient: Science
question: The conditional-requirement finding above rests entirely on Abudiab et al. 2025, bioRxiv 10.1101/2025.11.22.689900, which the held review cites seven substantive times and in four separate Table 1 rows without once calling it a preprint (entries[21] of `PMID42128308.json`, which corrects the laboratory's own earlier reading). The preprint is openly retrievable. Read the primary source and answer: what is actually measured in the Olig2-Cre knockout at baseline and after cuprizone — which markers, which counts, which animals, which ages — is remyelination quantified or inferred from differentiation markers, is the SOX10 link measured or asserted, and is the review's Table 1 a faithful summary of it? Report what the preprint does **not** measure as carefully as what it does.
why_now: It is the single upstream uncertainty under the branch with the largest available gain, it costs nothing to reach, and the alternative is a card edit resting on a summary of a summary.
roadmap_link: Roadmap priority 2; Standing method, retrieval and extracts.
related_work: ADV-743/745 (same manifest, provenance only); ADV-812 (dash-blind reachable records, dispatched, unconsumed — this is a different strand, not a continuation of it).
sources: `PMID42128308.json` entries[4], [21], [22]; bioRxiv 10.1101/2025.11.22.689900 retrieved through the routes this deployment uses.
decision_changed_by_result: Whether the baseline-versus-challenge split enters the record as primary evidence at stated strength or stays a review-reported IPOTESI — and therefore whether a challenge arm is a design requirement or a design option.
perimeter_and_budget: Retrieval and one read. Do not ask the operator for a PDF or a full text; if the open route fails, report the failure route by route and stop at abstract depth, saying so. Budget the receipt honestly: a full-text receipt is stamped into `ranking.json` and copied by the ten view pages — either carry that regeneration in this task or declare a shallower depth instead of recording a receipt you cannot pay for. If any query is refused by a safety classifier, diagnose and report it; never reword, split, delegate or re-route it.
method_autonomy: Yours, including the reading depth and whether a receipt is warranted.
deliver_to: `advisor_pilot_20261113/ADV-814_result.md` with the measured endpoints and the fidelity verdict on Table 1, plus one line to ADV.
duplicate_check: No file under `drug_repurposing/` names the bioRxiv DOI as read; the 30 files matching `Abudiab` reach it only through the review. Confirm against the census and the receipt ledger before retrieving, and say what you found.
mode: queued
start_condition: Now. Independent of ASSIGNMENT 1.
interferes_with: Nothing. ASSIGNMENT 1 is written to stand at IPOTESI without this result and to be strengthened or corrected by it.

## Outcome

outcome: assign
excluded: continue (provenance thread — rotation and declining marginal value); RP-080 instrument calibration (deferred as queued successor); RP-017 soluble-versus-contact (needs a new measurement, revival condition preserved); RP-048, RP-051, RP-042, RP-043, RP-068(b) and the translation chunks (retrieval-closed, publisher-restricted, classifier-blocked or safeguard-stopped — not to be re-dispatched); wait (no supported condition: two seats idle, duplicate check clean, no dependency outstanding)
reason: A held full-text read records that oligodendroglial WWOX is dispensable at baseline and required under challenge, and draws the endpoint consequence that an unchallenged readout is a designed false negative; three days of hygiene work on that same manifest never carried it to a consumer. `cuprizone` and `42128308` return zero matches across the whole cards directory while `F02`'s own `not_known[4]` asks precisely that question. The support is one unrefereed preprint that is openly retrievable and that nobody has opened.
resume_when: event