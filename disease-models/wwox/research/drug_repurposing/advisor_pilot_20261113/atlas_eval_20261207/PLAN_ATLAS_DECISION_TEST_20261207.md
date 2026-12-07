# Atlas decision test (round 2), pre-registered 2026-12-07 by ADV

Operator order (2026-12-07): the next Atlas test must answer ONE concrete question.

**Question: does using the Atlas lead a reader to find a piece of evidence that changes the experiment it chooses?**

Round 1 (`ATLAS_EVAL_RESULT_20261207.md`, corrected after ADV-593) measured tokens and use. It did not measure whether the Atlas changes a decision. This round measures only that. Tokens, time and answer quality are recorded but are not the outcome.

## Unit and outcome

- Unit: one decision, answered by one fresh window per arm (sonnet, effort medium, no delegate, own scratch folder, same brief except the access lines).
- Arm A: Atlas available (CLI `scientific_graph.py`, with `--kind` on every `search` because the kind-less search crashes; MCP `legend_map` if configured; the published Atlas pages).
- Arm B: no Atlas; repository files by grep, read and the ordinary registries only. The brief forbids the Atlas by name.
- Each arm answers in a fixed form, at most 250 words: (1) the ONE experiment it would run first (system, groups, readout, timing); (2) the two alternatives it rejected and why; (3) the evidence it relied on, as record or file identifiers, with the sentence of each that mattered; (4) any evidence that argued against its choice.
- Outcome per decision, judged by one blind grader who sees the two answers shuffled and unlabelled:
  - **CHANGED**: the two arms choose different first experiments AND the grader, opening the cited sources, finds that the choice of the arm that cited the decisive record is better supported, or equally supported by a record the other arm never had.
  - **REFINED**: same experiment, but one arm adds a record that changes its design (group, timing, readout, control).
  - **SAME**: same choice, no material evidence difference.
  - **WORSE**: the Atlas arm cites a record that does not support what it is said to support (checked at source).
- "Found only by the Atlas": a cited record counts only if the arm B transcript never opened it (checked by file path in B's tool calls, counts and paths only).
- Primary result: the number of decisions CHANGED or REFINED through a record that arm B never opened, out of 3. Secondary: WORSE count, tokens, wall time (reported, not claimed as saving).

## The three decisions (real open choices, portfolio rows on main)

1. **RP-054**: the first discriminating readout in Wwox-null pups before first seizure (OPC stage ratio at P7-P8, anticonvulsant arm before onset): which single experiment first, among the readouts the portfolio and briefs name.
2. **RP-024**: whether a use-dependent NMDAR pore blocker deserves the first discriminating slice experiment, against d-APV and the GluN2B modulator arm: which first.
3. **RP-047**: the one genotype-by-compound factorial that should come first in a WWOX-deficient preparation, with the concentration measured: which compound and readout.

Each brief gives the row identifier and the question only; it gives no hint about which records matter and no answer key exists. The grader opens sources; the grader does not see the other arm's transcript.

## Frozen predictions (written before any window runs)

- P1: at least one of the three decisions is CHANGED or REFINED through a record arm B never opened: probability 0.45.
- P2: the Atlas arm's decisive records, when they exist, are contrary or qualifying links (`!`, `~`) rather than supporting ones: 0.6.
- P3: at least one WORSE (unsupported citation) in the six answers: 0.3.
- P4: the Atlas arm uses fewer tokens: 0.5 (round 1: no price-weighted saving).
- A result of 0 changed or refined decisions out of 3 is reported as "no decision effect shown at n = 3", not as proof of none; with n = 1 per cell no effect size is claimed.

## What would change what we do

- 0 of 3 and no WORSE: the Atlas stays a navigation aid; improvement work (search fix, context pack, token budget) is not prioritised by this test.
- 1 or more CHANGED/REFINED through an Atlas-only record: the improvement list goes to the Strategy Lead with that record named as the proof case, and the rerun of the quality grades is justified.
- Any WORSE: the cited-record check becomes a required step in the Atlas answers.

## Run order and limits

Six arm windows, started three at a time (memory guard 5 GB available, one build at a time); one grader window after all six finish; one independent recount of counts (as ADV-593 did) only if the headline is quoted outside the repository. No outside contact, no spend; a response-level safety stop is recorded and not retried. Transcripts are private working files: only counts and paths are committed.
