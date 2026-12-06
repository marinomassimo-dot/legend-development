# sviluppo_lettori.md

> **Translation note, 2026-12-06 (ADV-576, operator order).** The Italian prose of this ledger was translated
> into English sentence for sentence; code blocks and inline code are unchanged. The byte-identical archived
> original stays in git history at commit `ece82d93d`.

## Purpose

Cumulative register of the ideas useful for developing the **Scientists / readers of LEGEND** that emerged from the Tier-1 reviews.

This file does not replace the forensic reports on the individual repositories. It serves to record, incrementally:

- patterns useful for LEGEND's Scientists;
- elements that become stronger after new reviews;
- elements that weaken or turn out to be undemonstrated;
- decisions still open;
- emerging incremental design;
- separation between truly scientific activities and activities that should be deterministic software.

**Cumulative rule:** earlier conclusions are not deleted. When a review changes the strength of a pattern, a new note with the updated state is added.

---

# 0. Initial LEGEND baseline — before the new reviews

## Current Scientists

LEGEND uses three Scientists with a substantially common scientific profile, kept in parallel mainly to increase the speed of reading and analysis.

The value to preserve is not the permanent identity `Scientist A / B / C`, but the principle:

> **several equivalent Scientists can work in parallel on the same large corpus to increase scientific throughput.**

Common capabilities already considered precious:

- reading the full text;
- attention to figures, tables and details;
- separation between **datum / inference / hypothesis**;
- tracking of the analysed full texts;
- data curation;
- cross-paper inference;
- output compatible with DisMech criteria;
- scientific paraphrase;
- verbatim support / precise source where required;
- search for contradictions;
- preservation of provenance;
- parallel scientific work coordinated by the Orchestrator.

## Architectural problem not to be confused with the value of the Scientists

The earlier reviews of LEGEND showed that the problem is not the parallelism of the Scientists.

The problem is tying:

`Scientist identity = permanent branch = permanent worktree = permanent runtime topology`

The emerging design must therefore preserve:

`N Scientist equivalenti in parallelo`

while eliminating, if possible:

`N identità Git permanenti`.

---

# 1. Review 01 — Robin

Analysed repository: `Future-House/robin`

## 1.1 New useful ideas for the LEGEND Scientists

### A. Scientific fan-out by question, not only by document

Robin distributes work mainly as:

`scientific question → parallel research task`

rather than:

`paper → fixed reader`

This suggests that LEGEND should not limit itself to a pipeline:

`paper 1 → Scientist 1`

`paper 2 → Scientist 2`

but should also allow:

`mechanistic question → bounded parallel research branches`.

### Implication

The generalist Scientist should be able to receive either:

- a document to read deeply;
- a scientific question to explore across several sources.

**State:** EMERGING.

---

### B. Functional specialisation distinct from simple parallelism

Robin separates different scientific functions:

- literature research;
- deep review;
- computational analysis;
- ranking/evaluation;
- synthesis.

This suggests that LEGEND can keep a broad **General Scientist Pool** and, at the same time, add specialists or specialist modes.

### Emerging design

```text
GENERAL SCIENTIST POOL
    S1 S2 S3 S4 ...

SPECIALIST MODES / WORKERS
    Hostile Reviewer
    Evidence Verifier
    Curator
    Mechanism Synthesizer
    Computational Scientist
    Experimental Scientist
```

It is not necessary for every specialisation to become a permanent actor.

**State:** STRONGER.

---

### C. Scientific judgment + deterministic aggregation

Robin separates well:

`LLM scientific comparison`

from:

`deterministic BTL aggregation`.

Transferable principle:

> **the agent judges what requires reasoning; the software aggregates what can be computed deterministically.**

Possible LEGEND applications:

- ranking of hypotheses;
- ranking of therapeutic candidates;
- priority among mechanisms;
- aggregation of pairwise comparisons;
- consensus scoring.

**State:** STRONGER.

---

### D. Bounded parallelism

Robin demonstrates strong parallelism without unlimited agentic recursion.

This weakens the idea that every Scientist must necessarily be able to create an arbitrary hierarchy of subagents.

### Implication

The Scientist can have:

`missing need → bounded branch → result → reintegration`

but:

- limited depth;
- limited budget;
- limited concurrency;
- no recursive swarm as default.

**State:** STRONGER.

---

### E. Hierarchical scientific compression

Robin avoids sending the whole corpus to every step.

Pattern:

`retrieval/query-specific evidence → local report → synthesis → hypothesis → deeper targeted analysis`

For thousands of papers this is fundamental.

### Implication for Scientists

Each Scientist should work with **relevant local context**, not with LEGEND's entire scientific estate.

The system should retrieve only:

- assigned paper;
- pertinent evidence packets;
- related claims/mechanisms;
- relevant contradictions;
- task objective;
- applicable lessons.

**State:** STRONGER.

---

### F. Multi-trajectory scientific analysis

Robin uses several independent analyses of the same dataset and then consensus/meta-analysis.

This suggests a form of parallelism different from the simple division of the corpus:

> **several Scientists can independently analyse the same problem when the uncertainty or the scientific importance justifies it.**

Possible policy:

- ordinary paper → 1 deep reader;
- critical paper → 2 blinded readers;
- critical mechanistic claim → independent verification;
- important dataset → multiple trajectories.

**State:** EMERGING / BENCHMARK.

---

### G. Closed scientific loop

Pattern Robin:

`literature → mechanism → hypothesis → experiment → result → next hypothesis`

This broadens the future role of the LEGEND Scientist.

The Scientist should not be only a reader/curator, but be able to enter a loop:

- read;
- infer;
- formulate hypotheses;
- propose tests;
- use computational tools;
- interpret results;
- reopen the scientific model.

**State:** STRONGER.

---

### H. Three semantically different reviews

From the Robin forensic report emerges the need to distinguish:

1. **Ranking review**
   - “Is A better than B?”

2. **Evidence verification**
   - “Does the source really support this claim?”

3. **Hostile scientific review**
   - “Does the scientific interpretation hold up against falsification and alternative explanations?”

These functions must not be merged.

**State:** STRONGER.

---

### I. Full-text completeness must not be entrusted to a second Scientist

Robin shows an important gap: it cannot prove that it has entirely covered a closed corpus.

For LEGEND, the lesson is not to add an agent that mechanically checks the reading.

The check of:

- expected documents;
- pages;
- figure;
- tables;
- supplements;
- parsing;
- hash;
- DOI/PMID;
- locator;

must be **deterministic software**.

The Reviewer must instead check:

> “Did the Scientist scientifically understand what was available?”

**State:** STRONGER.

---

### J. Persistent prose is not enough as scientific memory

Robin keeps useful but mostly narrative reports.

LEGEND must maintain a more structured scientific memory:

`paper → evidence → claim → mechanism → hypothesis → review`.

**State:** STRONGER.

---

## 1.2 What Robin weakens

### Weakened idea: many permanent actors = better science

Robin does not support this equivalence.

Its effectiveness derives from:

- decomposition;
- specialization;
- bounded fan-out;
- tools;
- deterministic aggregation;
- closed-loop experimentation.

Not from the number of permanent identities.

**State:** WEAKER.

---

### Weakened idea: every Scientist must have recursive subagents

Not demonstrated.

A bounded and predefined fan-out can be more stable.

**State:** WEAKER / UNRESOLVED.

---

# 2. Review 02 — AutoScientists

Analysed repository: `mims-harvard/AutoScientists`

## 2.1 New useful ideas for the LEGEND Scientists

### A. Horizontal parallelism is a valid scientific primitive

AutoScientists uses several equivalent workers per role:

- Analyst ×3;
- GPU workers ×6.

This directly reinforces LEGEND's idea of keeping several equivalent Scientists to increase speed and throughput.

### Implication

The future design should make explicit:

```text
ScientistPool(size=N)
```

where N is a deployment and workload parameter, not a semantic property of the role.

Examples:

- N=3 today;
- N=10 with a larger corpus;
- N=50 if runtime, budget and synthesis layer allow it.

**State:** STRONGER.

---

### B. Generalist Pool + Specialist Pool

AutoScientists combines:

- equivalent workers;
- functionally different roles.

This reinforces the design that emerged from Robin:

```text
ORCHESTRATOR
      │
GENERAL SCIENTIST POOL
      │
      ├─ paper reading
      ├─ evidence extraction
      ├─ inference
      └─ hypothesis generation

SPECIALIST MODES / WORKERS
      ├─ hostile review
      ├─ evidence verification
      ├─ computation
      ├─ curation
      ├─ synthesis
      └─ experiment design
```

**State:** STRONGER.

---

### C. Scientific teams organised around falsifiable hypotheses

AutoScientists does not organise work only by “domain”.

It forms teams around hypotheses and reorganises them when the evidence weakens them.

### Implication for LEGEND

After the individual reading of the papers, equivalent Scientists could be temporarily grouped around:

- mechanism;
- contradiction;
- therapeutic target;
- phenomenon;
- falsifiable hypothesis.

Specialisation can therefore be **temporary and task-driven**, not a matter of identity.

**State:** STRONGER.

---

### D. Self-regroup without continuous microrouting by the Orchestrator

AutoScientists allows the scientific workers to react to stagnation and negative results.

This reinforces the principle:

> the Orchestrator authorises objective, budget, priority and review floor; the Scientists decide locally how to explore the task scientifically within those limits.

### Implication

Possible local actions of the Scientist:

- request a capability;
- open a bounded subtask;
- change micro-strategy;
- propose a new hypothesis;
- ask for a second reader;
- ask for a computational analysis;
- re-form a temporary group.

Without changing:

- scope;
- authority;
- canonical state;
- human gate;
- maximum budget.

**State:** STRONGER.

---

### E. Dynamic work claiming

AutoScientists uses queues and workers that take the available work.

For thousands of papers this is better suited than static partitioning:

`50 paper / 5 Scientist = 10 ciascuno`.

Preferable design:

```text
READY_PAPERS
    ↓
atomic claim
    ↓
next available Scientist
```

Advantages:

- papers of different length;
- faster workers do not stay idle;
- recovery from failure;
- elastic scaling.

**State:** STRONGER.

---

### F. Dead-end memory

AutoScientists preserves:

- winning patterns;
- exhausted directions;
- failed experiments;
- hypotheses falsificate.

This reinforces an important requirement for LEGEND Scientists:

> **do not repeat scientific work already shown to be useless unless new evidence justifies revival.**

Possible structure:

```text
LESSON / DEAD_END
evidence
context
reason
conditions
reopen_if
```

To be combined with the dismissal/revival already present in LEGEND.

**State:** STRONGER.

---

### G. LIST first → selective READ

AutoScientists uses a context-economy strategy:

> first inventory/search, then read selectively what is needed.

This is very important for thousands of publications.

It does not mean reading the assigned papers superficially.

It means:

- do not load all the global memory into every Scientist;
- retrieve only what the current task needs;
- once a paper is assigned, read it deeply according to protocol.

### Principle

> **global knowledge selective; assigned evidence exhaustive.**

**State:** STRONGER.

---

### H. Falsification must be part of the Scientist's work

AutoScientists makes explicit:

- hypothesis;
- prediction;
- falsification;
- experimental result;
- KEEP/DISCARD.

For LEGEND this suggests that a good hypothesis should contain at least:

```text
HYPOTHESIS
PREDICTION
FALSIFICATION CONDITION
SUPPORTING EVIDENCE
CONTRADICTORY EVIDENCE
NEXT TEST
```

This makes inference more scientifically operational.

**State:** STRONGER.

---

### I. Computation specialist ≠ generic Scientist

The GPU worker shows that some activities may deserve a specialised execution mode.

For LEGEND:

- bioinformatics;
- statistical analysis;
- structural analysis;
- omics;
- simulation;
- model execution;

can be handled by:

`Scientist(mode=computational)`

or by dedicated capabilities.

It is not necessarily needed to create distinct permanent actors.

**State:** STRONGER.

---

### J. Monitor/watchdog is not a Scientist

AutoScientists confirms that worker health, stale claims, retry and queue status are operational mechanics.

For LEGEND:

- stale task detection;
- retry;
- task lifecycle;
- timeout;
- worker health;
- restart;
- queue accounting;

must become **software/runtime**, not a cognitive role.

**State:** STRONGER.

---

### K. Model quality can be a variable of the role

AutoScientists documents that weaker models may fail to carry out complex agentic responsibilities correctly.

It implies that LEGEND should separate:

```text
ROLE
MODEL
PROVIDER
HARNESS
```

and benchmark which model is needed for:

- deep reading;
- hostile review;
- synthesis;
- evidence verification;
- routine classification.

Not all tasks necessarily require the same model.

**State:** EMERGING / BENCHMARK.

---

## 2.2 What AutoScientists weakens

### Fixed roster as a scaling model

`3 Analyst + 6 GPU` works in the native case but is not a good general primitive.

For LEGEND:

`ScientistPool(size=N)` is preferable.

**State:** REJECT fixed roster.

---

### Permanent named Scientist identities

AutoScientists shows that workers of the same role are broadly fungible.

This further weakens the idea that `Scientist A/B/C` should be permanent architectural primitives.

The value is in the **common contract + instance identity**, not in the name.

**State:** WEAKER.

---

### Shared context as proof of independent review

AutoScientists has falsification and peer discussion, but not a true independent hostile review.

Therefore:

> peer criticism ≠ independent hostile review.

**State:** STRONGER distinction.

---

# 3. Emerging incremental design after Robin + AutoScientists

## 3.1 Provisional scientific topology

```text
                              ORCHESTRATOR
                                   │
                    objectives / priority / budget
                                   │
                          SCIENTIFIC TASK POOL
                                   │
                  ┌────────────────┴─────────────────┐
                  │                                  │
        GENERAL SCIENTIST POOL                SPECIALIST LAYER
                  │                                  │
        S1 S2 S3 S4 S5 ...              ┌───────────┼────────────┐
                  │                      │           │            │
          deep paper reading        Reviewer     Curator      Compute
          evidence extraction       hostile      evidence     bioinfo
          inference                 verifier     schema       statistics
          hypothesis                    │           │            │
                  │                      └───────────┼────────────┘
                  │                                  │
                  └──────────────────┬───────────────┘
                                     ▼
                            HIERARCHICAL SYNTHESIS
                                     │
                                     ▼
                           MECHANISMS / HYPOTHESES
                                     │
                                     ▼
                            EXPERIMENT / TOOL LOOP
                                     │
                                     ▼
                              NEW EVIDENCE
```

---

# 4. General Scientist — emerging contract

Every General Scientist should share a common core.

## Common scientific capabilities

- deep full-text reading;
- inspect Methods;
- inspect Results;
- inspect figures;
- inspect tables;
- inspect supplementary material where available;
- evidence extraction;
- exact provenance;
- data curation;
- observation/data identification;
- author interpretation identification;
- agent inference;
- hypothesis generation;
- contradiction detection;
- cross-paper reasoning;
- uncertainty recording;
- falsifiability;
- structured scientific output;
- tool use;
- request bounded specialist assistance.

## Must not manage

- process lifecycle;
- retry;
- worker health;
- task queues mechanically;
- filesystem bookkeeping;
- page-count completeness;
- hash checks;
- duplicate file checks;
- runtime recovery.

---

# 5. Scientist pool — emerging design

## Principle

> **same contract, many instances.**

Not:

```text
Scientist A
Scientist B
Scientist C
```

as different semantic roles.

But:

```text
ScientistContract
    ↓
Instance 001
Instance 002
Instance 003
...
```

Possible fields:

```text
ACTOR_ID
INSTANCE_ID
SESSION_ID
TASK_ID
MODE
MODEL
PROVIDER
HARNESS
CAPABILITIES
INDEPENDENCE_GROUP
BUDGET
REVIEW_REQUIREMENT
```

## N is parametric

```text
ScientistPool(size=N)
```

N depends on:

- corpus;
- budget;
- API rate limits;
- runtime;
- urgency;
- synthesis capacity;
- review capacity.

---

# 6. Specialist layer — emerging design

## Possible specialists

### Hostile Reviewer

Function:

- search for alternative explanations;
- causal overreach;
- contradictions;
- unsupported claims;
- confounders;
- missing controls.

Preferably:

- fresh context;
- different independence group;
- possibly a different model.

Not necessarily permanent.

---

### Evidence Verifier

Function:

- reopen the source;
- check that the passage really supports the claim;
- verify relevant figures/tables;
- produce SUPPORT / PARTIAL / DOES_NOT_SUPPORT.

Ephemeral and selective.

---

### Curator

Function:

- normalisation;
- schema;
- ontology mapping;
- entity resolution;
- claim normalization.

Much of the work must be hybrid:

`software/schema + scientific judgment`.

---

### Computational Scientist

Function:

- code execution;
- statistics;
- omics;
- simulations;
- structural analysis;
- quantitative validation.

It can be:

`Scientist(mode=compute)`

plus specialist capabilities.

---

### Mechanism / Synthesis Scientist

Function:

- integrate many readings;
- build mechanisms;
- preserve minority evidence;
- identify contradictions;
- produce cross-paper inference.

It could become the main bottleneck on large corpora.

Requires benchmark.

---

# 7. Full-text completeness — emerging design

## Deterministic gate

Every document should have a manifest similar to:

```text
paper_id
DOI
PMID
source_hash
page_count
pages_available
pages_processed
figure_count
figures_available
tables_count
supplements_expected
supplements_available
parse_status
reader_task
reader_status
```

Software must be able to say:

> were all the expected artifacts made available to the Scientist?

It must not claim to say:

> did the Scientist understand them scientifically?

This second question remains agentic.

---

# 8. Evidence package — emerging design

For a scientifically important claim:

```text
claim_id
paper_id
epistemic_type
paraphrased_claim
verbatim_support
locator
figure/table/panel
source_hash
scientist_id
confidence
contradictions
review_status
```

Possible epistemic types:

```text
OBSERVATION
AUTHOR_INTERPRETATION
AGENT_INFERENCE
HYPOTHESIS
NEGATIVE_RESULT
CONTRADICTION
```

---

# 9. Review architecture — emerging design

Three separate functions.

## Ranking

Agentic judgment + deterministic aggregation when possible.

## Evidence verification

Fresh independent verification on selected claims.

## Hostile review

Fresh independent scientific falsification of the important interpretations.

### Risk-based review

Not everything must receive double cost.

Possible policy:

```text
ordinary paper
→ one deep Scientist
→ deterministic completeness

high-impact paper
→ one deep Scientist
→ fresh evidence verifier

major mechanism
→ synthesis
→ hostile reviewer

high-risk therapeutic conclusion
→ independent review
→ possible second model
```

---

# 10. Parallelism — emerging design

Three distinct types.

## 10.1 Throughput parallelism

Many equivalent Scientists analyse different papers/tasks.

It serves speed.

## 10.2 Hypothesis diversity

Different teams/Scientists explore competing explanations.

It serves to avoid local scientific minima.

## 10.3 Replication / verification

Two or more Scientists independently examine the same object.

It serves robustness.

These three types must not be confused.

---

# 11. Task claiming — emerging design

Current preference:

```text
READY_TASK
    ↓
atomic claim
    ↓
next eligible Scientist
```

rather than permanent partitions.

The task can be:

- paper;
- evidence verification;
- mechanism synthesis;
- contradiction analysis;
- computation;
- hostile review;
- experiment proposal.

---

# 12. Context architecture — emerging design

Principle:

> **global knowledge selective; assigned evidence exhaustive.**

The Scientist must not receive:

- whole repository;
- whole history;
- thousands of papers;
- the whole governance.

It must receive:

- Task Contract;
- assigned paper/evidence;
- tools;
- claims correlate;
- prior contradictions;
- relevant lessons;
- relevant mechanism state.

For the assigned paper, however, it must be able to do complete deep reading.

---

# 13. Experience / dead-end memory — emerging design

Errors and failures must not accumulate automatically in the Scientist prompt.

Preferred classification:

```text
failure / lesson
   ↓
DETERMINISTIC BUG → test + code fix
INVARIANT → kernel rule
SCIENTIFIC DEAD END → searchable scientific memory
CONTEXTUAL LESSON → retrievable lesson
NOISE → log only
```

For science:

```text
dead_end
supporting evidence
why rejected
conditions
reopen_if
```

---

# 14. Open questions after two reviews

## UNRESOLVED — Elastic Scientist Pool

Robin does not fully demonstrate it.

AutoScientists supports equivalent workers but a fixed roster.

Further convergence is needed.

---

## UNRESOLVED — Permanent specialist vs Scientist mode

It is not yet demonstrated which specialists deserve a permanent contract.

Current tendency:

- General Scientist → permanent contract;
- Hostile Reviewer → ephemeral mode;
- Evidence Verifier → ephemeral mode;
- Curator → mode/hybrid;
- Compute → mode/capability;
- Synthesis → possibly dedicated mode/worker.

---

## UNRESOLVED — Same model vs different model reviewer

To be benchmarked:

- same model + fresh context;
- different model + fresh context.

Independence of context appears more fundamental than mere model diversity, but this is not yet proven.

---

## UNRESOLVED — One paper per Scientist vs question-driven exploration

Probable combination:

### corpus coverage layer

`paper → deep reader`

### scientific discovery layer

`mechanistic question → parallel research branch`.

The two patterns seem complementary.

---

## UNRESOLVED — Hierarchical synthesis topology

For 5,000 papers there cannot be a single final synthesis call.

What is probably needed:

```text
paper
→ claim
→ topic/mechanism cluster
→ intermediate synthesis
→ higher-order mechanism
→ disease model
```

But the best topology still has to emerge from the next reviews.

---

# 15. Cumulative pattern ledger

| Pattern | State after Robin | State after AutoScientists | Cumulative state | Evidence |
|---|---|---|---|---|
| Multiple equivalent Scientists | EMERGING | STRONGER | **STRONGER** | AutoScientists |
| Elastic `ScientistPool(N)` | EMERGING | PARTIAL | **UNRESOLVED but favored** | AutoScientists fixed roster |
| Generalists + specialists | STRONGER | STRONGER | **STRONGER** | Robin + AutoScientists |
| Fixed named permanent Scientists | WEAKER | WEAKER | **WEAKER** | both |
| Permanent worktree per Scientist | not supported | not supported | **REJECT direction** | prior LEGEND evidence |
| Query-driven scientific fan-out | STRONG | complementary | **STRONGER** | Robin |
| Dynamic work claiming | partial | strong pattern | **STRONGER** | AutoScientists |
| Hypothesis-driven teams | partial | strong | **STRONGER** | AutoScientists |
| Self-regroup | limited | strong | **STRONGER** | AutoScientists |
| Recursive unbounded subagents | weak | unnecessary | **WEAKER** | both |
| Bounded delegation | strong | strong | **STRONGER** | both |
| Specialized compute role | strong | strong | **STRONGER** | both |
| Hostile reviewer | absent | partial/distributed | **NEEDED but not natively solved** | both |
| Evidence verifier | partial | absent | **NEEDED** | both |
| Deterministic full-text completeness | absent | absent | **STRONGER requirement** | both fail |
| Evidence packet | absent/partial | absent | **STRONGER requirement** | both fail |
| Epistemic typing | absent/partial | hypothesis only | **STRONGER requirement** | LEGEND advantage |
| Persistent structured claim store | absent | absent | **STRONGER requirement** | both fail |
| Hierarchical synthesis | strong | experimental analogue | **STRONGER** | Robin + AutoScientists |
| LIST/selective READ | implicit | strong | **STRONGER** | AutoScientists |
| Multi-trajectory analysis | strong | multiple workers/experiments | **STRONGER / BENCHMARK** | both |
| Agent judgment + deterministic aggregation | strong | metric-driven | **STRONGER** | both |
| Closed hypothesis→experiment loop | strong | very strong computationally | **STRONGER** | both |
| Dead-end memory | limited | strong | **STRONGER** | AutoScientists |
| Monitor/watchdog as agent | no need | exists but mechanical | **REJECT as Scientist role** | AutoScientists |
| Runtime/task recovery as software | favored | clearly applicable | **STRONGER** | AutoScientists |
| Risk-based independent double reading | plausible | absent | **UNRESOLVED / BENCHMARK** | neither implements |
| Different-model review | plausible | unproven | **UNRESOLVED / BENCHMARK** | neither proves |

---

# 16. Current provisional Scientist design

> **This is an incremental hypothesis, not a frozen architecture.**

```text
ORCHESTRATOR
    │
    │ objectives / priority / budget / review floor
    ▼
SCIENTIFIC TASK POOL
    │
    ├───────────────────────────────────────┐
    │                                       │
    ▼                                       ▼
GENERAL SCIENTIST POOL                SPECIALIST MODES
N interchangeable instances          on demand
    │                                       │
    ├─ deep reading                         ├─ hostile review
    ├─ evidence extraction                  ├─ evidence verification
    ├─ curation                             ├─ computation
    ├─ inference                            ├─ advanced curation
    ├─ hypothesis                           ├─ synthesis
    └─ tool use                             └─ experiment design
    │                                       │
    └──────────────────┬────────────────────┘
                       ▼
                STRUCTURED RESULTS
                       │
             deterministic gates
                       │
                       ▼
             HIERARCHICAL SYNTHESIS
                       │
                       ▼
             MECHANISMS / HYPOTHESES
                       │
                 hostile review
                       │
                       ▼
                 scientific state
                       │
                       ▼
             experiment / next question
```

---

# 17. Current strongest Scientist principles

1. **Maintain multiple equivalent Scientists for throughput.**
2. **Make Scientist count elastic rather than structurally fixed.**
3. **Share one strong General Scientist contract.**
4. **Use specialist modes/workers only where specialization has measurable value.**
5. **Do not turn runtime mechanics into Scientist responsibilities.**
6. **Deep-read assigned evidence exhaustively; retrieve global context selectively.**
7. **Separate data/observation, author interpretation, agent inference and hypothesis.**
8. **Require evidence packets for important claims.**
9. **Track deterministic document completeness separately from scientific understanding.**
10. **Use independent review selectively according to scientific risk.**
11. **Distinguish ranking, evidence verification and hostile scientific review.**
12. **Allow bounded Scientist-local delegation within authorized scope.**
13. **Use dynamic task claiming to maximize throughput.**
14. **Preserve failed hypotheses/dead ends and define revival conditions.**
15. **Organize temporary teams around scientific hypotheses when useful.**
16. **Let software aggregate, schedule, retry and validate mechanical facts.**
17. **Keep computational outputs separate from their scientific interpretation.**
18. **Support hypothesis → experiment → result → revised hypothesis loops.**
19. **Design context for thousands of papers through hierarchical synthesis.**
20. **Treat every current conclusion as revisable by future Tier-1 evidence.**

---

# 18. Update protocol for future Tier-1 reviews

For every subsequent repository review append a new section:

```text
# Review NN — <repository>

## New Scientist patterns
## Patterns strengthened
## Patterns weakened
## New specialist roles
## New deterministic-software candidates
## Scaling implications
## Review implications
## Evidence/provenance implications
## Context/token implications
## Scientific-loop implications
## Changes to provisional design
## New unresolved questions
```

Then update the **Cumulative pattern ledger** without deleting prior states.

Use state vocabulary:

- **EMERGING**
- **STRONGER**
- **WEAKER**
- **UNRESOLVED**
- **BENCHMARK**
- **REJECT**
- **ADOPT CANDIDATE**

Where a later repository contradicts an earlier conclusion, record both:

```text
Previous state:
New evidence:
Updated state:
Reason:
```

Do not silently overwrite history.


# 19. Review 03 — DisMech

Analysed repository: `monarch-initiative/dismech`

## 19.1 New useful ideas for the LEGEND Scientists

### A. Structured scientific memory is a central primitive, not a mere final output

DisMech strongly reinforces a point that Robin and AutoScientists left weak: the Scientist's work should not end mainly in prose/reports, but in **machine-readable and reusable scientific state**.

Native pattern:

```text
research artifact
→ exact evidence
→ structured disease entity
→ atomic pathophysiology node
→ causal edge
→ mechanistic hypothesis
→ review
→ canonical KB
```

For LEGEND this implies that every deep-reading task should produce something that can be integrated incrementally into a structured memory, not only a narrative synthesis.

**State:** STRONGER.

---

### B. Exact snippet + provenance must become standard for the important claims

DisMech uses EvidenceItem with:

- reference;
- exact snippet;
- SUPPORT / REFUTE / NO_EVIDENCE;
- evidence source;
- explanation;
- optional images.

This strongly reinforces LEGEND's requirement to keep:

```text
paraphrased scientific claim
+
verbatim support
+
source identity
+
locator/provenance
```

The forensic report shows, however, that DisMech does not always guarantee a complete forensic locator such as page/panel/supplement.

So the LEGEND design should **keep DisMech's strong point and tighten it on full-text locators**.

**State:** STRONGER.

---

### C. SUPPORT / REFUTE as native polarity

DisMech does not keep only evidence in favour.

It can represent:

```text
SUPPORT
REFUTE
NO_EVIDENCE
```

This is very useful for LEGEND.

It implies that the Scientist should not produce only “findings”, but also structured negative evidence.

### Emerging design for evidence packet

```text
claim_id
source_id
epistemic_type
polarity:
    SUPPORT
    REFUTE
    NO_EVIDENCE
evidence_source
verbatim
locator
explanation
```

**State:** STRONGER.

---

### D. Evidence-source typing

DisMech distinguishes at least:

- HUMAN_CLINICAL;
- MODEL_ORGANISM;
- IN_VITRO;
- COMPUTATIONAL;
- OTHER.

This reinforces an important point for the LEGEND readers: not all evidence must enter the mechanism with the same epistemic weight.

For the future Scientist contract it is worth including at least:

```text
EVIDENCE_SOURCE
```

separate from:

```text
EPISTEMIC_TYPE
```

Example:

```text
epistemic_type = OBSERVATION
evidence_source = MODEL_ORGANISM
```

are two different axes.

**State:** STRONGER.

---

### E. Edge-specific evidence

One of the strongest scientific lessons of DisMech:

> two well-supported nodes do not automatically demonstrate the causal link between them.

Therefore:

```text
Node A supported
Node B supported
```

does not imply:

```text
A → B supported
```

For LEGEND this suggests making the **causal edge** a scientific object with its own evidence.

### Implication

The Mechanism/Synthesis Scientist must distinguish:

- evidence for entity/state A;
- evidence for entity/state B;
- evidence for relation A→B.

**State:** ADOPT CANDIDATE / STRONGER.

---

### F. Atomic mechanistic decomposition

DisMech tends to separate biological events into atomic nodes instead of condensing many transformations into a single sentence.

This is very useful for LEGEND because it facilitates:

- contradiction detection;
- edge review;
- provenance;
- incremental update;
- machine-readable pathograph;
- hypothesis reopening.

### Emerging rule

> **A complex mechanistic claim must be decomposable into atomic events + explicit relations.**

**State:** STRONGER.

---

### G. Mechanistic hypotheses as persistent objects

DisMech keeps hypotheses with:

- stable ID;
- status;
- description;
- evidence;
- subtype applicability;
- notes.

This reinforces the requirement not to leave hypotheses scattered in prose.

For LEGEND:

```text
HYPOTHESIS_ID
STATUS
PREDICTION
FALSIFICATION
SUPPORTING_EVIDENCE
REFUTING_EVIDENCE
NEXT_TEST
REOPEN_CONDITION
```

should become a reusable object.

**State:** STRONGER.

---

### H. Proposed experiment as a structured scientific object

DisMech represents an experiment with:

- model system;
- perturbation;
- assay;
- readout;
- controls;
- decision criterion;
- would_support;
- would_refute.

This broadens the Robin/AutoScientists lesson on the falsification loop.

The future Scientist should not limit itself to:

> “X would need to be verified”.

It should be able to produce:

```text
EXPERIMENT
model
perturbation
controls
readouts
decision_rule
would_support
would_refute
```

**State:** STRONGER.

---

### I. Fresh hostile review after deterministic validation

This is perhaps DisMech's strongest contribution to the design of LEGEND reviewers.

Pattern:

```text
candidate scientific model
→ deterministic schema/reference/ontology validation
→ fresh-context hostile scientific reviewer
→ repair
→ independent PR review
```

Principle:

> **The Reviewer must not spend tokens redoing the checks that software already knows how to do.**

It must concentrate on:

- biological plausibility;
- causal overreach;
- missing mechanisms;
- source-to-claim semantic support;
- wrong scientific ontology concept despite valid CURIE;
- under-consumption;
- model completeness.

**State:** ADOPT CANDIDATE / VERY STRONG.

---

### J. Producer ≠ validator becomes much stronger

Robin had ranking separation.
AutoScientists had metric/execution separation.
DisMech demonstrates a form better suited to LEGEND:

```text
Curator/Scientist
→ deterministic validators
→ fresh reviewer
→ canonical decision
```

This reinforces:

> **canonical scientific synthesis should not be self-certified by its producer.**

**State:** STRONGER.

---

### K. Research-first curation

DisMech imposes a sequence:

```text
research first
→ persist report/citations
→ consume scientifically
→ curate structured model
```

This is useful because it prevents the Scientist from building the model directly from the model's memory.

For LEGEND it can become:

```text
SOURCE SURFACES
→ EVIDENCE PACKETS
→ SYNTHESIS
```

not:

```text
prompt
→ disease model
```

**State:** STRONGER.

---

### L. Persist research artifacts before canonical synthesis

DisMech keeps:

- research reports;
- citation sidecars;
- provider artifacts;
- reference cache;
- history;
- hypotheses.

This reinforces an important separation:

```text
RAW / RESEARCH ARTIFACT
≠
CANONICAL SCIENTIFIC MODEL
```

For LEGEND:

- scientific inputs and derived evidence must remain inspectable;
- the synthesis must not erase the previous level.

**State:** STRONGER.

---

### M. Provider abstraction

DisMech can change deep-research provider while keeping a relatively stable downstream surface.

This suggests that the LEGEND Scientist should not be tied to a specific provider.

Design:

```text
SCIENTIFIC ROLE
≠ MODEL
≠ PROVIDER
≠ RETRIEVAL ENGINE
```

The provider becomes a parametric capability.

**State:** STRONGER.

---

### N. Ephemeral equivalent workers are compatible with rigorous curation

DisMech uses equivalent, task-scoped general-purpose curators.

This reinforces what had already emerged from AutoScientists:

> the value is in the common contract and in the scientific task, not in the permanent name of the worker.

**State:** STRONGER.

---

### O. Hierarchical synthesis with preserved provenance

DisMech compresses:

```text
research output
→ exact evidence
→ structured nodes
→ edges
→ hypotheses
```

without relying only on summary prose.

This is very useful for large corpora.

LEGEND's future fan-in should therefore synthesise **structured evidence packets**, not thousands of raw PDFs or narrative summaries.

**State:** STRONGER.

---

### P. Structured curation can be the fan-in point among many readers

After Robin and AutoScientists the problem remained open:

> what do 50 deep readers do after reading 50 papers?

DisMech offers a promising answer:

```text
N reader outputs
→ common evidence/claim schema
→ atomic mechanism graph
```

So structured memory can become the interface between:

- horizontal reading;
- cross-paper synthesis;
- review;
- incremental updates.

**State:** EMERGING / STRONGER.

---

### Q. Continuous research: scientific object persists, worker does not

DisMech keeps:

- disease YAML;
- hypotheses;
- research artifacts;
- Git history.

This reinforces:

> **persist the scientific object, not the conversational worker.**

For LEGEND, the Scientist can die after the task if:

- evidence packet;
- claims;
- hypotheses;
- review;
- provenance;
- status;

are persisted.

**State:** STRONGER.

---

## 19.2 What DisMech weakens or leaves undemonstrated

### Bounded-corpus completeness remains unresolved

DisMech is very strong downstream, but does not demonstrate:

```text
50 supplied PDFs
→ 50/50 fully read
```

So three reviews out of three do not resolve this point.

The need for a deterministic corpus layer of our own becomes even stronger.

**State:** STRONGER REQUIREMENT.

---

### Deep-research report ≠ exhaustive corpus reading

A provider can produce an excellent report and still not have included a critical paper.

Therefore:

> **retrieval quality ≠ bounded-corpus completeness.**

**State:** STRONGER distinction.

---

### Horizontal pool per paper still not demonstrated end-to-end

DisMech demonstrates up to 8 equivalent workers for disease tasks, but not an elastic paper-reader pool.

So `ScientistPool(N)` remains a strongly favoured design, but not yet fully validated by a repo.

**State:** UNRESOLVED but increasingly supported.

---

### Permanent specialist hierarchy further weakened

DisMech does a great deal with:

- generalist curator;
- skills;
- provider;
- validators;
- fresh reviewer.

This further weakens the need to create many permanent specialists.

**State:** WEAKER.

---

# 20. Update of the incremental design after Robin + AutoScientists + DisMech

## 20.1 Updated provisional scientific topology

```text
                                  ORCHESTRATOR
                                       │
                        objective / priority / budget
                                       │
                               SCIENTIFIC TASK POOL
                                       │
                  ┌────────────────────┴─────────────────────┐
                  │                                          │
                  ▼                                          ▼
        GENERAL SCIENTIST POOL                         SPECIALIST MODES
        N ephemeral instances                         fresh / on-demand
                  │                                          │
        ┌─────────┼──────────┐               ┌───────────────┼──────────────┐
        │         │          │               │               │              │
        ▼         ▼          ▼               ▼               ▼              ▼
   deep read   evidence   inference      hostile        evidence       computational
              extraction  hypothesis     reviewer       verifier       scientist
        │
        ▼
   EVIDENCE PACKETS
        │
        ├── exact snippet
        ├── locator
        ├── SUPPORT/REFUTE
        ├── evidence source
        ├── epistemic type
        └── provenance
        │
        ▼
  ATOMIC CLAIM / MECHANISM LAYER
        │
        ├── nodes
        ├── edge-specific evidence
        ├── contradictions
        └── hypotheses
        │
        ▼
 HIERARCHICAL SYNTHESIS
        │
        ▼
 DETERMINISTIC VALIDATION
        │
        ▼
 FRESH HOSTILE REVIEW
        │
        ▼
 CANONICAL SCIENTIFIC STATE
        │
        ▼
 EXPERIMENT / NEXT QUESTION / DELTA UPDATE
```

---

# 21. General Scientist contract — update after DisMech

## Common capabilities now more clearly supported

Every General Scientist should be able to:

1. deep-read assigned full-text evidence;
2. inspect Methods, Results, figures, tables, supplements when available;
3. extract exact evidence;
4. record precise source identity;
5. classify evidence polarity:
   - SUPPORT;
   - REFUTE;
   - NO_EVIDENCE;
6. classify evidence source:
   - human;
   - model organism;
   - in vitro;
   - computational;
   - other;
7. distinguish:
   - observation;
   - author interpretation;
   - agent inference;
   - hypothesis;
8. identify negative evidence;
9. detect contradictions;
10. create atomic mechanistic claims;
11. avoid bundling unsupported causal steps;
12. attach evidence to causal edges separately from nodes;
13. generate stable hypotheses;
14. specify predictions/falsification conditions;
15. propose structured experiments;
16. use provider/tool capabilities;
17. produce machine-readable output;
18. persist provenance;
19. request fresh independent review when policy requires;
20. leave enough state for another Scientist to continue without its conversational history.

---

# 22. Evidence packet — update after DisMech

Cumulative conceptual schema:

```text
EVIDENCE_PACKET
    paper_id
    PMID
    DOI
    source_hash

    source_surface:
        page
        section
        figure
        panel
        table
        supplement

    verbatim_support
    paraphrased_claim

    epistemic_type:
        OBSERVATION
        AUTHOR_INTERPRETATION
        AGENT_INFERENCE
        HYPOTHESIS
        NEGATIVE_RESULT
        CONTRADICTION

    polarity:
        SUPPORT
        REFUTE
        NO_EVIDENCE

    evidence_source:
        HUMAN_CLINICAL
        MODEL_ORGANISM
        IN_VITRO
        COMPUTATIONAL
        OTHER

    directness:
        DIRECT
        INDIRECT
        UNASSESSED

    entity_context
    method_context
    limitations
    scientist_id
    review_status
```

**Note:** DisMech substantially reinforces polarity, evidence source, exact snippet and claim→evidence linkage. LEGEND should add stricter locator/surface completeness.

---

# 23. Mechanism representation — new emerging design

DisMech reinforces the need to separate:

```text
NODE EVIDENCE
```

from:

```text
EDGE EVIDENCE
```

Possible structure:

```text
MECHANISM_NODE
    node_id
    biological_event
    context
    evidence[]

MECHANISM_EDGE
    source_node
    relation
    target_node
    edge_evidence[]
    confidence
    contradictions[]
```

### New emerging rule

> **No causal edge may inherit support merely because its endpoint nodes are separately supported.**

**State:** ADOPT CANDIDATE.

---

# 24. Review architecture — update after DisMech

## Stage 1 — deterministic verification

Software verifies:

- schema;
- identifiers;
- quote exactness;
- source hashes;
- locator validity;
- ontology existence;
- corpus completeness;
- task state.

## Stage 2 — fresh scientific review

Reviewer verifies:

- semantic source support;
- biological plausibility;
- missing mechanisms;
- overclaim;
- causal edges;
- entity appropriateness;
- contradictory evidence;
- under-consumption;
- synthesis completeness.

## Stage 3 — risk-based additional review

Only for critical outputs:

- blinded second read;
- different-model reviewer;
- human adjudication.

### Reinforced principle

> **Do not spend reviewer tokens rechecking deterministic facts.**

---

# 25. Synthesis architecture — update after DisMech

Design now more concrete:

```text
PAPER
  ↓
EVIDENCE PACKET
  ↓
CLAIM / ATOMIC EVENT
  ↓
MECHANISM CLUSTER
  ↓
CAUSAL PATHOGRAPH
  ↓
MECHANISTIC HYPOTHESIS
  ↓
EXPERIMENT
```

### Advantage

It allows:

- thousands-paper scaling;
- local updates;
- contradiction insertion;
- edge review;
- provenance;
- incremental re-synthesis;
- selective context retrieval.

---

# 26. Continuous research — update after DisMech

Persistent memory should be organised around scientific objects:

```text
SOURCE
EVIDENCE
CLAIM
NODE
EDGE
HYPOTHESIS
EXPERIMENT
REVIEW
```

not around sessions.

When new papers arrive:

```text
NEW SOURCE
→ evidence packet
→ match affected claims/nodes/edges/hypotheses
→ reopen only relevant synthesis
```

Dependency mapping should be software; the scientific meaning remains agentic.

**State:** STRONGER.

---

# 27. Cumulative pattern ledger — update after DisMech

| Pattern | Robin | AutoScientists | DisMech | Cumulative state |
|---|---|---|---|---|
| Multiple equivalent Scientists | partial | strong | equivalent curators 1–8 | **STRONGER** |
| Elastic ScientistPool(N) | absent | fixed roles | bounded 1–8, not paper pool | **UNRESOLVED but strongly favored** |
| Generalists + specialists | strong | strong | strong via modes/tools/reviewer | **STRONGER** |
| Fixed permanent named Scientists | weak | fixed implementation but fungible | ephemeral workers | **WEAKER** |
| Permanent specialist hierarchy | unnecessary | unnecessary | mostly absent | **WEAKER / likely reject** |
| Query-driven fan-out | strong | hypothesis-driven | search-driven/provider | **STRONGER as complementary mode** |
| Paper-level dynamic claiming | absent | experiment queue analogue | absent | **BUILD candidate / unresolved implementation** |
| Hypothesis-driven teams | partial | very strong | structured hypotheses | **STRONGER** |
| Self-regroup | limited | strong | not central | **STRONGER but not universal** |
| Bounded delegation | strong | strong | strong/capped | **STRONGER** |
| Recursive swarm | unnecessary | unnecessary | absent | **WEAKER** |
| Hierarchical synthesis | strong | experimental analogue | strong structured fan-in | **STRONGER** |
| Structured scientific memory | weak | experimental memory only | **very strong** | **STRONGER / ADOPT candidate** |
| Exact verbatim evidence | weak | absent | **strong** | **STRONGER requirement** |
| SUPPORT/REFUTE polarity | weak | KEEP/DISCARD experiment analogue | **native strong** | **STRONGER / ADOPT candidate** |
| Evidence-source typing | absent | absent | **native strong** | **EMERGING / ADOPT candidate** |
| Epistemic typing observation/inference/hypothesis | partial | hypothesis strong | partial | **LEGEND remains stronger; keep** |
| Edge-specific evidence | absent | absent | **strong** | **EMERGING / ADOPT candidate** |
| Atomic mechanistic nodes | absent | hypothesis teams | **strong** | **EMERGING / ADOPT candidate** |
| Stable hypothesis objects | partial | hypotheses + teams | **strong** | **STRONGER** |
| Structured experiment object | closed loop | executable experiments | **strong schema** | **STRONGER** |
| Fresh hostile reviewer | absent | distributed falsification | **strong/runtime demonstrated** | **STRONGER / ADOPT candidate** |
| Evidence verifier | partial | absent | **strong hybrid** | **STRONGER** |
| Producer ≠ validator | ranking separation | metric separation | **strong candidate/reviewer separation** | **STRONGER** |
| Deterministic full-text completeness | absent | absent | absent | **CRITICAL BUILD requirement** |
| Full-text surface inventory | absent | absent | absent/partial provider | **CRITICAL BUILD requirement** |
| Research-first workflow | strong retrieval | task/experiment first | **strong** | **STRONGER** |
| Persist raw research artifacts | run artifacts | logs/results | **strong** | **STRONGER** |
| Provider abstraction | limited | model/runtime separation partial | **strong multi-provider** | **STRONGER** |
| LIST/selective READ | progressive | strong | skills/cache/report selective | **STRONGER** |
| Multi-trajectory analysis | strong | parallel workers | possible providers/review | **BENCHMARK / STRONGER** |
| Agent judgment + deterministic aggregation | strong | metric feedback | validators + reviewer | **STRONGER** |
| Dead-end memory | limited | strong | hypotheses/history/refute | **STRONGER** |
| Runtime watchdog as Scientist role | not needed | monitor exists | deterministic tooling preferred | **REJECT** |
| Risk-based double reading | plausible | absent | absent | **UNRESOLVED / BENCHMARK** |
| Different-model review | plausible | unproven | fresh context, model diversity unproven | **UNRESOLVED / BENCHMARK** |
| Source→claim dependency index | absent | absent | partial via structured KB, no full delta engine | **EMERGING / BUILD candidate** |
| Scientific object persists; worker ephemeral | partial | strong pattern | **strong** | **STRONGER** |

---

# 28. Patterns strengthened specifically by convergence of all three reviews

## 28.1 General Scientist should remain broad

None of the three reviews supports a future architecture composed only of narrow specialist personas.

Convergence favors:

> **broad General Scientist contract + specialist modes/tools on demand.**

---

## 28.2 Multiple equivalent Scientists are useful, but identities should be fungible

AutoScientists and DisMech strongly support equivalent worker replication.

Robin does not contradict it.

Convergence:

> **horizontal parallelism is useful; permanent identity is not the reason it works.**

---

## 28.3 Deterministic software should own mechanical guarantees

All three reviews reinforce:

- scheduling;
- aggregation;
- validation;
- completeness;
- retries;
- worker lifecycle;
- source identity;

as software responsibilities.

---

## 28.4 Independent scientific judgment belongs after deterministic validation

Robin had incomplete review separation.
AutoScientists had distributed falsification.
DisMech demonstrates the clearest production pattern.

Current strongest design:

```text
Producer
→ deterministic validation
→ fresh independent hostile reviewer
```

---

## 28.5 Scientific memory must outlive the Scientist

Robin's prose memory is insufficient.
AutoScientists' dead-end/experiment memory is useful.
DisMech shows the strongest machine-readable scientific persistence.

Current direction:

> **scientific state lives in structured durable objects; agents are replaceable processors.**

---

# 29. New unresolved questions after DisMech

## UNRESOLVED — How much LinkML/ontology structure should LEGEND adopt?

DisMech demonstrates large value from structured schema and ontology normalization.

Open question:

- minimal schema;
- richer DisMech-like schema;
- graph model;
- hybrid.

Need benchmark against complexity and maintenance cost.

---

## UNRESOLVED — Should directness become mandatory?

DisMech supports directness but does not populate it universally.

LEGEND could make:

```text
DIRECT
INDIRECT
UNASSESSED
```

mandatory for important evidence.

Needs evaluation.

---

## UNRESOLVED — What exact source locator is sufficient?

DisMech exact snippet is strong but does not universally require:

- page;
- section;
- paragraph;
- panel;
- supplement.

LEGEND's exhaustive-reading goal likely needs a stronger locator contract.

---

## UNRESOLVED — How hierarchical should synthesis become?

DisMech gives strong schema-level hierarchy but mostly one curator performs fan-in.

At 5,000 papers, likely need several synthesis levels.

Still to benchmark against later Tier-1 repos.

---

## UNRESOLVED — Worktree isolation for ephemeral readers

DisMech shows task-scoped worktree isolation can work productively.

LEGEND's permanent worktree model failed operationally.

Open question:

> when is an ephemeral worktree actually needed for a read/curation task versus a simpler task sandbox?

Do not infer that worktree itself should disappear in every circumstance.

---

# 30. Current strongest Scientist design after three reviews

> **Still provisional. Updated by cumulative evidence.**

```text
ORCHESTRATOR
    │
    ▼
SCIENTIFIC TASK POOL
    │
    ▼
GENERAL SCIENTIST POOL (N elastic)
    │
    ├─ deep full-text reading
    ├─ figure/table/supplement scientific inspection
    ├─ evidence extraction
    ├─ SUPPORT / REFUTE
    ├─ evidence-source typing
    ├─ observation/inference/hypothesis separation
    ├─ atomic mechanistic claims
    ├─ edge-specific reasoning
    ├─ contradiction detection
    ├─ hypothesis generation
    └─ structured experiment proposal
    │
    ▼
EVIDENCE / CLAIM STORE
    │
    ▼
HIERARCHICAL MECHANISM SYNTHESIS
    │
    ▼
DETERMINISTIC VALIDATORS
    │
    ▼
FRESH HOSTILE REVIEWER
    │
    ▼
CANONICAL SCIENTIFIC STATE
    │
    ├─ mechanisms
    ├─ contradictions
    ├─ hypotheses
    ├─ experiments
    └─ provenance
    │
    ▼
NEXT SCIENTIFIC TASKS / COMPUTE / DELTA UPDATE
```

Parallel runtime support beneath:

```text
task claiming
completeness
source hashing
worker lifecycle
retry
provider limits
context retrieval
```

should be software.

---

# 31. Current top Scientist takeaways after three Tier-1 reviews

1. **Keep many equivalent General Scientists for speed.**
2. **Make N elastic and independent from role semantics.**
3. **Do not bind Scientist identity to permanent Git topology.**
4. **Use specialist modes only where scientific function genuinely differs.**
5. **Fresh hostile reviewer is now strongly supported.**
6. **Evidence verification should be hybrid: software exactness + agent semantic judgment.**
7. **Full-text completeness must be deterministic and external to Scientist self-report.**
8. **Every important claim should preserve exact source support.**
9. **Evidence should carry polarity: SUPPORT / REFUTE / NO_EVIDENCE.**
10. **Evidence source and epistemic type are separate dimensions.**
11. **Mechanistic nodes and causal edges need separate evidence.**
12. **Avoid bundled causal claims.**
13. **Hypotheses should be persistent objects with falsification conditions.**
14. **Experiment proposals should be structured and decision-oriented.**
15. **Research artifacts should survive separately from canonical synthesis.**
16. **Structured machine-readable scientific memory is preferable to report-only memory.**
17. **Workers may be ephemeral if scientific objects/provenance persist.**
18. **Use hierarchical fan-in for thousands of papers.**
19. **Global context should be selective; assigned evidence exhaustive.**
20. **Provider/model/tool choice should be parametrized, not fused to Scientist role.**
21. **Do not let reviewer tokens duplicate deterministic validators.**
22. **Preserve negative and contradictory evidence rather than collapsing it.**
23. **Use dynamic task claiming for heterogeneous paper lengths.**
24. **Separate throughput parallelism, hypothesis diversity and replication.**
25. **Keep current conclusions revisable as more Tier-1 reviews arrive.**


# 32. Review 04 — Gemma Curation Agents

Analysed repository: `PavlidisLab/gemma-curation-agents-v1.1`

## 32.1 New useful ideas for the LEGEND Scientists

### A. Deterministic-first + selective semantic escalation

This review strongly reinforces a principle that had already emerged, but is implemented here in a particularly clean way:

```text
deterministic scan / resolver / validator
→ semantic residue
→ specialist agent only if needed
→ review only if disputed
```

The most transferable point for LEGEND is:

> **do not use a Scientist to solve what software can solve first; use the agent on the semantically ambiguous residue.**

Examples:

- sample structure;
- ontology exact match;
- duplicate detection;
- deterministic assignment constraints;
- source status;
- convergence bookkeeping;
- idempotency;
- watchdog;
- retry/resume.

**State:** STRONGER / ADOPT CANDIDATE.

### B. Per-item explicit state

Gemma keeps an explicit state for every unit of work (`GseState`).

For LEGEND, the natural counterpart is:

```text
PaperTaskState
StudyState
EvidenceTaskState
ReviewTaskState
```

This is useful for parallelism, resume, drop-out of completed items, failure isolation, selective reprocessing and incremental update.

**State:** STRONGER.

### C. Cross-item batching

Gemma demonstrates that high throughput can be obtained without necessarily creating N permanent Scientists:

```text
many independent work items
→ one batched model request
```

For LEGEND this suggests distinguishing `SCIENTIST IDENTITY` from `MODEL EXECUTION BATCHING`.

**State:** EMERGING / BENCHMARK.

### D. Converged-item dropout

Gemma stops spending resources on settled/converged items.

```text
OPEN
→ resolved
→ removed from later expensive rounds
```

For LEGEND, uncontroversial claims, validated papers, stable evidence packets and certain ontology mappings should not keep receiving additional review.

**State:** STRONGER.

### E. Bounded specialist fan-out

When the specialisation has clear semantic boundaries, it can be a bounded module and not a recursive hierarchy.

**State:** STRONGER.

### F. Challenger → Responder → Arbiter

Pattern:

```text
candidate
→ challenger
→ responder
→ arbiter only if disagreement remains
```

Interesting because the cost grows only with uncertainty. To be benchmarked against a simple fresh hostile reviewer.

**State:** EMERGING / BENCHMARK.

### G. Strong model only on disagreement

Gemma uses selective escalation:

```text
LOW-UNCERTAINTY
→ cheap/deterministic path

HIGH-UNCERTAINTY
→ stronger model / independent review
```

**State:** STRONGER.

### H. Gold-blind comparison

The clean-slate comparison proposal reduces anchoring and contamination.

Possible LEGEND uses:

- critical paper double read;
- major mechanism synthesis;
- blind benchmark;
- reviewer calibration.

**State:** EMERGING / BENCHMARK.

### I. Source accounting as explicit state

Gemma keeps `paper_is_fulltext` and `paper_status.jsonl`.

For LEGEND the requirement must be stronger:

```text
expected
retrieved
fulltext
pages
figures
tables
supplements
failures
```

**State:** STRONGER.

### J. Human full-text fill as explicit HUMAN_REQUIRED

The `--pause-for-papers` pattern is particularly useful:

> **missing inaccessible source = explicit HUMAN_REQUIRED retrieval boundary, not silent degradation.**

**State:** ADOPT CANDIDATE.

### K. Selective section retrieval is task-dependent

Gemma favours Methods/Materials/Results for its own task.

For LEGEND it must not be copied as a universal rule: the deep mechanistic reader must keep access to the complete paper.

> **section filtering is a capability, not a universal Reader rule.**

**State:** STRONGER distinction.

### L. Supplement token hygiene

The attachments must all be inventoried, but prose, numeric tables, images and raw datasets may require different pipelines.

**State:** STRONGER.

### M. Exact evidence schema

`FindingEvidence` reinforces the convergence towards structured evidence objects with quote, source, location, context, URL and highlight spans.

> **exact evidence should be a structured object, not a citation string.**

**State:** STRONGER.

### N. Ontology resolver chain with escalation

Pattern:

```text
exact deterministic match
→ dense/specialized resolver
→ agentic fallback only if needed
```

**State:** ADOPT CANDIDATE.

### O. Central common validation chain for all emitters

Pattern:

```text
many emitters
→ one invariant layer
```

It avoids bypasses and diverging rules between Scientist and skill.

**State:** VERY STRONG / ADOPT CANDIDATE.

### P. Content-idempotent writes

Fingerprint/content identity avoid logical duplicates on retry.

Applicable to evidence packets, claims and review records.

**State:** STRONGER.

### Q. Watchdog liveness as software

> **worker liveness must be runtime software.**

**State:** STRONGER / REJECT agent role.

### R. Resume fail-closed

Gemma also shows an anti-pattern: malformed state that can be treated permissively.

For LEGEND:

```text
CORRUPT_STATE
→ explicit block/recovery
```

never silent fresh/drop.

**State:** REJECT pattern / new guarantee.

### S. Extra review concentrated on uncertainty

Possible policy:

```text
high confidence + deterministic validation
→ accept for synthesis

uncertain / conflict / high impact
→ independent review

still unresolved
→ arbiter / human
```

**State:** STRONGER.

## 32.2 What Gemma weakens or leaves undemonstrated

### General Scientist Pool is not demonstrated by the repo

Gemma obtains throughput with stage concurrency, batch API and specialist modules. The generalist pool remains useful for LEGEND, but it is not the only scaling technique.

**State:** UNRESOLVED implementation choice.

### Universal multi-agent debate is weakened

Debate seems useful above all on the contested residue.

**State:** WEAKER universal debate.

### Selective Methods/Results reading is not a general best practice

**State:** REJECT as universal Reader policy.

### Fail-soft corruption handling is not acceptable for canonical science

**State:** REJECT.

# 33. Update of the incremental design after four reviews

```text
SCIENTIFIC TASK POOL
        │
        ▼
PER-ITEM STATE
        │
        ├── deterministic preprocessing
        ├── source status
        ├── ontology/entity resolution
        ├── completeness
        └── task-local context
        │
        ▼
GENERAL SCIENTIST / SPECIALIST MODE
        │
        ▼
STRUCTURED EVIDENCE / CLAIM OUTPUT
        │
        ▼
COMMON VALIDATION CHAIN
        │
        ├── schema
        ├── locator
        ├── source
        ├── ontology
        ├── duplicate/idempotency
        └── state integrity
        │
        ▼
UNCERTAINTY ROUTER
        │
        ├── settled → synthesis
        │
        └── disputed
                ↓
        challenger / fresh reviewer
                ↓
        responder if needed
                ↓
        arbiter / human only if unresolved
```

# 34. Review architecture — update after Gemma

```text
Stage 0 — deterministic validation
Stage 1 — ordinary scientific producer
Stage 2 — risk classifier / uncertainty detector
Stage 3 — fresh reviewer or challenger only if needed
Stage 4 — responder only if dispute is meaningful
Stage 5 — arbiter / human only if still unresolved
```

> **Review depth should scale with uncertainty and consequence, not be fixed for every scientific object.**

# 35. Context/token architecture — update after Gemma

```text
GLOBAL STATE
→ retrieve only relevant slice

ASSIGNED PAPER
→ inspect deeply

SPECIALIST
→ receive only task-relevant context

REVIEWER
→ receive candidate + necessary evidence

ARBITER
→ only disputed packet
```

Additions:

- batch equivalent calls;
- drop settled items;
- strongest model only for residue;
- supplement size gating;
- no whole-corpus context.

**State:** STRONGER.

# 36. Failure semantics — update after Gemma

Silent degradation can be tolerated only for optional, non-load-bearing metadata.

It must be forbidden for:

- source missing;
- evidence missing;
- corrupt state;
- claim dropped;
- unparsed critical paper.

Explicit failure states:

```text
FAILED_RETRIEVAL
FAILED_PARSE
INCOMPLETE_SURFACE
CORRUPT_STATE
REVIEW_UNRESOLVED
HUMAN_REQUIRED
```

# 37. Cumulative pattern ledger — update after Gemma

| Pattern | Robin | AutoScientists | DisMech | Gemma | Cumulative state |
|---|---|---|---|---|---|
| Multiple equivalent Scientists | partial | strong | equivalent curators | not native | **STRONGER but not sole scaling pattern** |
| Elastic ScientistPool(N) | absent | fixed | bounded | absent | **UNRESOLVED / favored for large corpus** |
| Per-item explicit state | partial | task/experiment state | disease/task state | **very strong** | **STRONGER** |
| Cross-item batching | partial | parallel workers | multi-disease dispatch | **strong** | **EMERGING / ADOPT candidate** |
| Generalists + specialists | strong | strong | strong | specialist-heavy | **STRONGER** |
| Bounded specialist fan-out | strong | bounded | skills/providers | **strong static five** | **STRONGER** |
| Recursive swarm | absent | unnecessary | absent | absent | **WEAKER / likely reject** |
| Dynamic claiming | absent | experiment queue | absent | absent | **BUILD candidate at large scale** |
| Converged-item dropout | partial | task completion | partial | **strong** | **EMERGING / ADOPT candidate** |
| Risk-based review | partial | partial | strong | **strong selective debate** | **STRONGER** |
| Challenger/responder/arbiter | absent | distributed falsification | reviewer loop | **strong** | **EMERGING / BENCHMARK** |
| Gold-blind comparison | absent | independent workers | fresh reviewer | **clean-slate proposer** | **EMERGING / BENCHMARK** |
| Strong model only for residue | implicit | model quality matters | fresh reviewer | **explicit escalation** | **STRONGER** |
| Fulltext source status | weak | absent | partial | **paper_status** | **STRONGER but completeness still missing** |
| Deterministic corpus completeness | absent | absent | absent | partial only | **CRITICAL BUILD requirement** |
| Human retrieval gate | absent | absent | possible manual | **pause-for-papers** | **ADOPT candidate** |
| Section-selective retrieval | strong | selective state | selected evidence | **strong task-specific** | **STRONGER as optional capability** |
| Universal selective sections | n/a | n/a | n/a | task-specific | **REJECT as universal rule** |
| Supplement token hygiene | partial | n/a | provider dependent | **strong** | **STRONGER** |
| Exact evidence object | partial | absent | strong | **strong** | **STRONGER** |
| Evidence polarity | weak | KEEP/DISCARD analogue | strong | absent general | **STRONGER from DisMech remains** |
| Edge-specific evidence | absent | absent | strong | absent | **ADOPT candidate remains** |
| Ontology normalization | absent | limited | strong | **very strong** | **STRONGER** |
| Deterministic-first resolver chain | partial | partial | strong | **very strong** | **ADOPT candidate** |
| Common invariant/validation chain | partial | metric gates | strong validators | **very strong** | **VERY STRONG / ADOPT candidate** |
| Idempotent writes | not central | partial | Git/state | **strong content fingerprint** | **STRONGER** |
| Resume | limited | strong | partial | **strong but permissive corruption** | **ADOPT with fail-closed hardening** |
| Watchdog | partial | monitor | software preferred | **strong watchdog** | **STRONGER** |
| Corrupt-state silent fallback | n/a | n/a | n/a | present | **REJECT** |
| Hierarchical synthesis | strong | experimental | structured | absent cross-paper | **STRONGER overall** |
| Structured scientific memory | weak | experiment memory | strong | curation state only | **STRONGER from DisMech** |
| Provider abstraction | limited | model/runtime | strong | provider-specific | **STRONGER but not universal** |
| Worker ephemeral | yes | yes-ish | yes | yes | **STRONGER** |
| Permanent specialist personas | unnecessary | unnecessary | unnecessary | absent | **WEAKER / likely reject** |
| Review only unresolved items | partial | partial | risk based | **strong** | **STRONGER** |

# 38. New open questions after Gemma

## UNRESOLVED — Can model batching replace some Scientist multiplicity?

Benchmark:

```text
N Scientist sessions
vs
batched equivalent task calls
```

on deep-reading quality, context isolation, latency and cost.

## UNRESOLVED — Challenger/responder/arbiter vs simple hostile reviewer

Compare quality, token cost, anchoring and false-positive review rate.

## UNRESOLVED — Uncertainty routing

Define measurable rules for:

```text
SETTLED
DISPUTED
HIGH_IMPACT
NEEDS_REVIEW
```

## UNRESOLVED — Selective section retrieval vs full deep read

To be tested with ablation on the LEGEND workload.

# 39. Current top Scientist takeaways after four Tier-1 reviews

1. Keep a broad General Scientist contract.
2. Scale with equivalent workers where useful, but do not assume worker multiplicity is the only throughput primitive.
3. Treat model batching as a separate runtime optimization.
4. Maintain explicit per-item scientific state.
5. Use deterministic preprocessing before agentic interpretation.
6. Route only semantic residue to models.
7. Use bounded specialist modules, not recursive swarms.
8. Use one common deterministic validation chain for all emitters.
9. Drop settled items from later review rounds.
10. Escalate expensive models only on uncertainty/disagreement.
11. Keep source availability and degradation explicit.
12. Missing inaccessible full text should become explicit HUMAN_REQUIRED when required for completeness.
13. Do not use task-specific section filtering as universal deep-reading policy.
14. Inventory supplements deterministically and control token-heavy formats by modality.
15. Evidence must be a structured object with exact support.
16. Keep ontology/entity normalization mostly deterministic-first.
17. Use challenge/response/arbitration only where its incremental value beats simpler review.
18. Maintain content-idempotent scientific writes.
19. Worker liveness/watchdog belongs to software.
20. Resume/recovery must fail closed on corrupt scientific state.
21. Spend independent review on uncertain/high-impact outputs.
22. Preserve producer ≠ validator on canonical scientific conclusions.
23. Preserve structured machine-readable scientific memory.
24. Keep workers ephemeral when durable scientific objects survive.
25. Continue collecting patterns broadly now; adoption remains surgical later.


# 40. Review 05 — CORAL

Analysed repository: `Human-Agent-Society/CORAL`

## 40.1 New useful ideas for the LEGEND Scientists

### A. Fungible General Scientist Pool + temporary specialisation

CORAL strongly reinforces the pattern:

> **equivalent workers for throughput + temporary specialisation when needed.**

The configuration allows:

```text
agents.count = N
```

or heterogeneous assignments with different model/runtime/role.

The useful point for LEGEND is:

```text
GENERAL SCIENTIST POOL
N fungible workers
```

with specialisations expressed as:

- role;
- posture;
- lane;
- ephemeral subagent;
- tool/capability.

Not as permanent identities.

**State:** STRONGER.

---

### B. Lane ≠ posture

CORAL distinguishes:

- **lane** = which problem/technique one is working on;
- **posture** = what kind of contribution one is producing.

This distinction is useful for LEGEND because it avoids turning every temporary function into a permanent role.

Example:

```text
Scientist instance
lane = WWOX mitochondrial mechanism
posture = Researcher
```

then:

```text
same Scientist contract
lane = same mechanism
posture = Reviewer
```

or another fresh instance.

**State:** EMERGING / ADOPT CANDIDATE.

---

### C. Deep Researcher as ephemeral specialist

CORAL implements a specialised `deep-researcher` that can be invoked when a knowledge gap emerges.

Pattern:

```text
parent Scientist
→ targeted research need
→ deep-researcher
→ raw sources + research note
→ grounding check
→ reintegration
```

For LEGEND this reinforces the design:

> research specialists can be **ephemeral modes**, not permanent actors.

**State:** STRONGER.

---

### D. Librarian: separate housekeeping from semantic curation

CORAL also introduces a `librarian`.

The useful lesson is not “create a permanent Librarian agent”.

It is:

- indexing;
- dedup candidates;
- note organization;
- schema checks;
- file layout;

→ software.

Only:

- ambiguous semantic merge;
- conflicting scientific note interpretation;

→ curator/Scientist.

**State:** STRONGER.

---

### E. Immutable raw-source persistence

One of CORAL's strongest patterns:

```text
source
→ save raw
→ synthesize
→ review
```

The raw source should not be lost or overwritten by the synthesis.

For LEGEND:

```text
RAW SOURCE
≠ EVIDENCE PACKET
≠ CLAIM
≠ SYNTHESIS
```

and all load-bearing levels must be recoverable.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### F. Deterministic grounding checker

CORAL adds `check_grounding.py` for checks such as:

- orphan findings;
- broken source links;
- broken coverage links;
- missing raw-source metadata;
- high-confidence note without review.

This reinforces:

> **grounding structure should be linted deterministically.**

The Reviewer must not check:

- existing link;
- raw source present;
- mandatory metadata;
- review artifact present.

**State:** STRONGER.

---

### G. Independent per-claim grounding review

The Synthesis Reviewer verifies every substantive claim against the raw sources and assigns:

```text
grounded
partially-grounded
inferred
contradicted
unverifiable
```

This is very interesting for LEGEND because it adds a review more granular than a simple “report approved”.

Possible mapping:

```text
CLAIM
→ fresh reviewer
→ SUPPORT STATUS
```

with supporting quotes.

**State:** STRONGER / ADOPT CANDIDATE.

---

### H. High-confidence claim should require review artifact

CORAL introduces a particularly interesting rule:

> a high-confidence output should have separate evidence/review.

For LEGEND:

```text
confidence = HIGH
```

could require:

```text
review_status = VERIFIED
```

or a different evidence threshold.

**State:** EMERGING / BENCHMARK.

---

### I. Structured note graph

CORAL keeps structured frontmatter with elements such as:

- claim;
- status;
- confidence;
- based_on;
- evidence;
- supersedes;
- refutes;
- next.

This strongly reinforces the direction that already emerged with DisMech:

> **scientific memory should be graph-like and lineage-aware.**

Particularly useful:

```text
supersedes
refutes
based_on
```

so as not to lose evolution and contradictions.

**State:** STRONGER.

---

### J. Supersede / refute instead of overwrite

CORAL prevents a new synthesis from erasing the past.

Pattern:

```text
old claim
→ superseded_by new claim
```

or:

```text
claim A
↔ refutes
claim B
```

This is very important for LEGEND:

> **scientific state should evolve non-destructively.**

**State:** ADOPT CANDIDATE.

---

### K. Consolidation heartbeat

CORAL uses a knowledge-consolidation heartbeat.

When several related notes exist:

```text
3+ related notes
→ synthesis
→ connections
→ open questions
```

For LEGEND this suggests a possible **synthesis trigger policy**:

- do not synthesise after every single paper;
- synthesise when:
  - cluster reaches threshold;
  - contradictions appear;
  - new high-impact evidence arrives;
  - mechanism neighborhood changes materially.

**State:** EMERGING / BENCHMARK.

---

### L. Persistent open questions

CORAL maintains `_open-questions.md`.

This is a very strong pattern:

> **scientific uncertainty must be a persistent artifact, not only text inside a conclusion.**

For LEGEND:

```text
OPEN_QUESTION
reason
supporting evidence
blocking uncertainty
next evidence needed
```

**State:** STRONGER.

---

### M. Contradiction preservation

CORAL reinforces the convergence already seen in DisMech:

- `refutes`;
- contradicted;
- open questions;
- do-not-merge contradictions.

Therefore:

> **contradictions should remain first-class unresolved scientific state.**

**State:** STRONGER.

---

### N. Exact-commit grader separation

CORAL has a very strong pattern for computational science:

```text
candidate
→ exact commit
→ isolated grader
→ score/feedback
```

The producer cannot retroactively modify what is being evaluated.

For LEGEND this is very useful when the Scientist produces:

- code;
- analysis;
- computational experiment;
- statistical output;
- model.

**State:** STRONGER / ADOPT CANDIDATE for computational work.

---

### O. Grader error ≠ candidate failure

CORAL separates:

```text
EVALUATOR FAILURE
```

from:

```text
SCIENTIFIC CANDIDATE FAILURE
```

This distinction is essential.

An error of the reviewer/tool/runtime must not automatically become:

> “hypothesis false”.

**State:** STRONGER.

---

### P. Computational hypothesis loop

CORAL offers a very strong loop:

```text
hypothesis
→ implementation / computational experiment
→ exact candidate
→ grader
→ score / diagnostics
→ reflect
→ next hypothesis
```

This reinforces Robin and AutoScientists on the point:

> Scientist should be able to progress from literature inference to executable computational falsification.

**State:** STRONGER.

---

### Q. Reflect / consolidate / pivot triggers

CORAL uses explicit triggers for:

- reflect;
- consolidate;
- pivot on plateau.

For LEGEND this suggests that not all iterations must be free.

The runtime can activate a specific scientific prompt when:

```text
plateau detected
contradiction density rises
queue stalls
enough evidence accumulated
```

**State:** EMERGING / BENCHMARK.

---

### R. Raw sources + notes reduce conversational memory dependence

CORAL demonstrates well:

> **knowledge should live outside the model context.**

Agents can restart/resume and recover:

- raw sources;
- research notes;
- synthesis;
- experiments;
- attempts.

This reinforces:

```text
worker ephemeral
scientific memory durable
```

**State:** STRONGER.

---

### S. Equivalent worker count is deployment policy

CORAL really supports `count=N`.

This is one of the clearest confirmations of our design:

> **N must not be a semantic property of the Scientist role.**

It can be:

```text
N=3
N=10
N=50
```

as a function of:

- workload;
- provider capacity;
- synthesis capacity;
- review capacity;
- budget.

**State:** STRONGER.

---

### T. Mixed model/runtime pool

CORAL allows heterogeneous workers:

- stronger model for research/synthesis;
- cheaper model for implementation/execution;
- runtime diversification.

For LEGEND:

```text
ROLE
≠ MODEL
≠ RUNTIME
```

and the selection can be task-dependent.

**State:** STRONGER.

---

### U. Process runtime stronger than scientific task allocation

CORAL demonstrates an important point:

- process spawning;
- worktrees;
- restart;
- heartbeat;
- grader;

are mature.

But paper allocation remains soft/advisory.

This reinforces:

> **runtime scalability and scientific workload scalability are separate problems.**

**State:** STRONGER distinction.

---

### V. Advisory claims are insufficient at corpus scale

CORAL uses soft/advisory claims.

For 50 or 5,000 papers this is not enough.

What is needed:

```text
READY
→ atomic CLAIMED
→ IN_PROGRESS
→ DONE / FAILED / STALE
```

**State:** STRONGER BUILD requirement.

---

### W. Figure-loss visibility is useful even before figure understanding exists

CORAL states explicitly that figures/equations can be lost and uses placeholders.

This is an important pattern:

> **known missing surface must remain visible.**

For LEGEND:

```text
FIGURE_PRESENT
FIGURE_NOT_PARSED
FIGURE_NOT_INSPECTED
```

is better than pretending the paper has been read in full.

**State:** STRONGER.

---

## 40.2 What CORAL weakens or leaves undemonstrated

### Search-driven coverage ≠ corpus completeness

CORAL `_coverage.md` measures research dimensions, not papers.

This further reinforces:

> **conceptual coverage ≠ document coverage.**

**State:** STRONGER distinction.

---

### Warm-start all-agent research can duplicate tokens

Many agents doing a research warm start can search the same sources.

So the initial parallelism must be benchmarked against:

- overlap;
- duplicate retrieval;
- marginal coverage.

**State:** BENCHMARK.

---

### Synthesis Reviewer is not yet a universal hostile review

It is strong for grounding, but is not equivalent to:

- alternative mechanism attack;
- causal falsification;
- missing biology search.

So the three review functions remain distinct.

**State:** STRONGER distinction.

---

### Soft claim coordination does not scale

For a small team it can work.

For 50/500/5000 papers, no.

**State:** REJECT at scale.

---

### Generic web search does not replace a biomedical retrieval substrate

CORAL has WebSearch/WebFetch but does not natively integrate PubMed/PMC/HPO/Monarch etc.

This reinforces:

> **runtime tool flexibility ≠ scientific substrate quality.**

**State:** STRONGER distinction.

---

# 41. Update of the incremental design after five reviews

```text
                         ORCHESTRATOR
                              │
                              ▼
                    SCIENTIFIC TASK POOL
                              │
                              ▼
                     PER-ITEM STATE
                              │
               ┌──────────────┼───────────────┐
               │              │               │
               ▼              ▼               ▼
       source manifest   deterministic    relevant context
       completeness      preprocessing    retrieval
               │              │               │
               └──────────────┼───────────────┘
                              ▼
                    GENERAL SCIENTIST POOL
                      N fungible instances
                              │
                              ├── deep reading
                              ├── evidence extraction
                              ├── inference
                              ├── hypothesis
                              └── optional specialist delegation
                              │
                              ▼
                      RAW SOURCE STORE
                              │
                              ▼
                      EVIDENCE PACKETS
                              │
                              ▼
                      CLAIM / NOTE GRAPH
                 based_on / refutes / supersedes
                              │
                              ▼
                    COMMON VALIDATION CHAIN
                              │
                              ▼
                      UNCERTAINTY ROUTER
                 ┌────────────┴────────────┐
                 │                         │
                 ▼                         ▼
              settled                 high-risk/disputed
                 │                         │
                 ▼                         ▼
             synthesis              fresh verifier/reviewer
                 │                         │
                 └────────────┬────────────┘
                              ▼
                    HIERARCHICAL SYNTHESIS
                              │
                              ├── mechanism
                              ├── contradiction
                              ├── open questions
                              └── hypotheses
                              │
                              ▼
                  COMPUTE / EXPERIMENT LOOP
                              │
                              ▼
                      exact candidate
                              │
                              ▼
                         grader
                              │
                              ▼
                  reflect / consolidate / pivot
```

---

# 42. Review architecture — update after CORAL

We now have four distinct review semantics:

## 42.1 Grounding verification

```text
Does the source support the claim?
```

The CORAL Synthesis Reviewer reinforces this function.

## 42.2 Hostile scientific review

```text
Is the interpretation scientifically defensible?
```

DisMech remains the strongest reference.

## 42.3 Ranking / evaluator

```text
Which candidate performs better?
```

Robin/CORAL support this function well.

## 42.4 Computational falsification

```text
Does the hypothesis survive an executable test?
```

CORAL/AutoScientists/Robin reinforce this function.

These four functions must not be merged into a single “Reviewer”.

---

# 43. Knowledge architecture — update after CORAL

New cumulative design:

```text
RAW SOURCE
→ EVIDENCE PACKET
→ CLAIM
→ CLAIM LINKS
    based_on
    supports
    refutes
    supersedes
→ MECHANISM NODE
→ MECHANISM EDGE
→ HYPOTHESIS
→ EXPERIMENT
→ REVIEW
```

Open questions and contradictions remain first-class.

---

# 44. Scaling architecture — update after CORAL

Convergence:

## 50 papers

- N generalists;
- dynamic queue;
- bounded review;
- local synthesis.

## 500 papers

- hierarchical synthesis;
- source/claim index;
- batching;
- risk-based review;
- stronger dependency mapping.

## 5,000 papers

- deterministic corpus layer mandatory;
- elastic pool;
- provider backpressure;
- sharded synthesis;
- structured memory;
- incremental delta engine.

### New principle

> **process parallelism is easy; scientific state fan-in is the real scaling problem.**

---

# 45. Cumulative pattern ledger — update after CORAL

| Pattern | Robin | AutoScientists | DisMech | Gemma | CORAL | Cumulative state |
|---|---|---|---|---|---|---|
| Multiple equivalent Scientists | partial | strong | equivalent curators | not native | **strong configurable pool** | **STRONGER** |
| Elastic ScientistPool(N) | absent | fixed | bounded | absent | **configurable count** | **STRONGER but scientific queue still missing** |
| Worker identity as role semantics | unnecessary | fungible | ephemeral | ephemeral | fungible | **WEAKER / reject permanent identity** |
| Temporary specialization | strong capabilities | teams | modes/tools | bounded specialists | **roles/postures/subagents** | **STRONGER** |
| Lane ≠ posture | n/a | partial | n/a | n/a | **explicit** | **EMERGING** |
| Per-item explicit state | partial | strong | task/disease | very strong | note/focus/attempt state | **STRONGER** |
| Raw source persistence | partial | limited | strong research artifacts | paper context/status | **strong immutable raw** | **VERY STRONG** |
| Exact evidence object | partial | absent | strong | strong | reviewer quotes/raw links | **STRONGER** |
| Grounding checker | partial | metric checks | validators | common chains | **explicit check_grounding** | **STRONGER** |
| Independent per-claim grounding | partial | absent | semantic review | partial | **strong Synthesis Reviewer** | **STRONGER** |
| Hostile scientific review | weak | falsification | **strong** | candidate challenge | partial posture | **STRONGER overall** |
| Ranking/evaluation | strong | metric | review-driven | eval package | **exact-commit grader** | **STRONGER** |
| Computational falsification | strong loop | strong | proposed experiment | absent | **strong** | **STRONGER** |
| Open questions as persistent state | partial | dead ends | gaps/hypotheses | stuck items | **strong** | **STRONGER** |
| Contradiction preservation | partial | falsified hypotheses | REFUTE | debate/stuck | **refutes/open questions** | **STRONGER** |
| Supersede instead of overwrite | partial | memory | Git/history | rerun state | **explicit supersedes** | **EMERGING / ADOPT candidate** |
| Consolidation trigger | hierarchical | regrouping | synthesis | stage fan-in | **heartbeat consolidate** | **EMERGING / BENCHMARK** |
| Dynamic paper claiming | absent | task queue analogue | absent | absent | advisory only | **CRITICAL BUILD requirement** |
| Advisory claims | n/a | stronger queue | issue claim | futures | **soft claim** | **REJECT at scale** |
| Cross-item batching | partial | parallel | dispatch | **strong** | process/runtime parallelism | **STRONGER** |
| Mixed model pool | partial | model matters | provider abstraction | model tiers | **strong assignments** | **STRONGER** |
| Strong model only for residue | implicit | partial | reviewer | strong | researcher stronger model pattern | **STRONGER** |
| Fulltext completeness | absent | absent | absent | absent | absent | **CRITICAL BUILD requirement** |
| Figure completeness | absent | absent | partial | absent | explicitly missing | **CRITICAL BUILD requirement** |
| Human retrieval gate | absent | absent | possible | strong pause | not native | **ADOPT candidate remains** |
| Hierarchical synthesis | strong | team synthesis | structured | absent cross-paper | **strong notes→synthesis** | **STRONGER** |
| Structured scientific memory | weak | experiment memory | strong | curation state | **structured note graph** | **STRONGER** |
| Biomedical ontology normalization | absent | limited | strong | strong | absent | **VALUE CONFIRMED but repo-dependent** |
| Common invariant chain | partial | metric gates | validators | **very strong** | grounding/checks | **VERY STRONG** |
| Watchdog/restart software | partial | monitor | software | watchdog | **strong AgentManager** | **STRONGER** |
| Exact-commit evaluation | n/a | experiment metrics | no | no | **strong** | **EMERGING / ADOPT computationally** |
| Evaluator failure ≠ candidate failure | implicit | partial | review separate | audit state | **explicitly strong** | **STRONGER** |
| Process scalability ≠ scientific scaling | implicit | partial | provider bottleneck | batch bottleneck | **very clear** | **STRONGER distinction** |

---

# 46. New open questions after CORAL

## UNRESOLVED — Should lane/posture be explicit Scientist parameters?

Potential fields:

```text
TASK_LANE
POSTURE
```

Need test whether this improves diversity without adding cognitive overhead.

---

## UNRESOLVED — How often should synthesis heartbeat run?

Candidates:

- after N papers;
- after evidence density threshold;
- after contradiction appears;
- after mechanism cluster changes.

Needs empirical benchmark.

---

## UNRESOLVED — Per-claim grounding review threshold

Potential policy:

```text
HIGH confidence
CAUSAL
THERAPEUTIC
CONTRADICTORY
LOAD-BEARING
```

→ mandatory fresh verification.

Need optimize cost/benefit.

---

## UNRESOLVED — Multi-island exploration

CORAL supports multi-island execution.

Potentially useful for:

- competing mechanism models;
- independent hypothesis teams.

But likely too complex for default LEGEND Reader.

**State:** WATCH only.

---

# 47. Current top Scientist takeaways after five Tier-1 reviews

1. Keep many fungible General Scientists for throughput.
2. Make worker count deployment policy, not role semantics.
3. Use temporary specialization via mode/posture/lane/capability.
4. Keep raw sources immutable and recoverable.
5. Persist scientific memory outside worker context.
6. Maintain per-item explicit state.
7. Use dynamic atomic work claiming at corpus scale.
8. Keep process runtime deterministic and separate from scientific allocation.
9. Make evidence packets structured and source-backed.
10. Add independent per-claim grounding for high-impact claims.
11. Keep grounding review distinct from hostile scientific review.
12. Keep ranking/evaluation distinct from scientific review.
13. Keep computational falsification as a separate scientific verification channel.
14. Preserve contradictions and open questions explicitly.
15. Prefer supersede/refute over destructive overwrite.
16. Use hierarchical synthesis for large corpora.
17. Consider synthesis triggers rather than continuous global resynthesis.
18. Use mixed models/runtimes only where benchmarked value exists.
19. Keep strongest models for high-uncertainty/high-value reasoning.
20. Keep housekeeping/indexing/liveness in software.
21. Do not use advisory claims for exhaustive 50/500/5000-paper work.
22. Process parallelism alone does not solve scientific scaling.
23. Full-text/figure/table/supplement completeness remains a critical missing primitive across all reviewed repos.
24. Scientific state fan-in is emerging as the principal scaling bottleneck.
25. Continue broad best-practice census now; final LEGEND adoption remains minimal and surgical.


# 48. Review 06 — Paperclip

Analysed repository: `paperclipai/paperclip`

## 48.1 New useful ideas for the LEGEND Scientists

### A. Durable task ownership must stay outside the Scientist

Paperclip very strongly reinforces:

```text
task identity
checkout
run ownership
locks
retry/recovery
blockers
idempotency
```

as a responsibility of the control plane, not of the reasoning agent.

For LEGEND this means that the Scientist should receive a task already defined and deterministically owned, without having to reason about:

- who owns it;
- whether it is a duplicate;
- whether it can be retried;
- whether the previous worker is dead;
- which run is authoritative.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### B. Immutable/hash-backed raw source

The LLM Wiki pattern:

```text
captured source
→ content hash
→ raw immutable source
→ source metadata
```

further reinforces CORAL and DisMech.

For LEGEND every source should have:

```text
SOURCE_ID
CONTENT_HASH
RAW_ARTIFACT
SOURCE_METADATA
```

independently of the model that will read it.

**State:** VERY STRONG.

---

### C. Source identity must be independent of the Scientist

Paperclip shows well that:

> the worker can change, but the source identity does not change.

This is a very useful principle:

```text
Scientist instance is replaceable
Source identity is durable
```

**State:** STRONGER.

---

### D. Incremental source-driven knowledge maintenance

The Wiki follows:

```text
new source
→ ingest
→ update entities/concepts/synthesis
→ preserve contradictions
→ revision metadata
```

This is useful for LEGEND because it confirms that scientific memory must be updatable incrementally, not rebuilt from scratch.

**State:** STRONGER.

---

### E. Revisioned scientific state

Paperclip maintains revision metadata and atomic page writes.

For LEGEND:

```text
CLAIM / SYNTHESIS
→ revision history
```

must be preferable to destructive overwrite.

**State:** STRONGER.

---

### F. Contradiction-preserving updates

Paperclip explicitly avoids silent overwrite of contradictions.

This reinforces the already strong pattern from DisMech/CORAL:

> **new evidence may refute or complicate old knowledge without deleting it.**

**State:** STRONGER.

---

### G. Source→entity→concept→synthesis hierarchy

The Wiki topology:

```text
raw source
→ source page
→ entity/concept
→ synthesis
```

reinforces the principle of hierarchical fan-in.

For LEGEND the scientific counterpart could be:

```text
source
→ evidence packet
→ claim
→ mechanism entity/edge
→ synthesis
```

**State:** STRONGER.

---

### H. Single knowledge-maintainer is an anti-pattern at scale

Paperclip has a single Wiki Maintainer that:

- reads;
- integrates;
- synthesizes;
- lints.

For high-rigor science this creates:

- correlated error;
- throughput bottleneck;
- producer=validator;
- synthesis bottleneck.

Therefore:

> **single long-lived producer+integrator+linter should not be copied.**

**State:** REJECT.

---

### I. Scientific independence is weaker than operational independence

Paperclip is extremely strong on:

```text
producer task
≠ control-plane validator
```

but weak on:

```text
producer scientific interpretation
≠ independent scientific validator
```

This reinforces a distinction that had already emerged:

> **operational correctness ≠ scientific validity.**

**State:** STRONGER distinction.

---

### J. Generic lint ≠ evidence verification ≠ hostile review

`wiki-lint` checks:

- contradictions;
- provenance;
- stale claims;
- weak links.

But it does not replace:

- evidence verifier;
- hostile scientific reviewer.

**State:** STRONGER distinction.

---

### K. End-to-end read instruction is not proof of completeness

The Wiki skill says “read end to end; do not skim”.

But this remains prompt-level.

For LEGEND:

> **declared deep-reading instruction ≠ deterministic reading receipt.**

**State:** STRONGER requirement.

---

### L. External preprocessing can dominate scientific quality

Paperclip receives `contents: string`.

So for PDFs:

```text
quality of parser / extraction
```

can matter more than the agentic wrapper.

This reinforces:

> **document substrate quality is a first-order scientific variable.**

For LEGEND the following must be benchmarked:

- PDF parser;
- JATS/XML;
- figures;
- tables;
- supplements.

**State:** STRONGER.

---

### M. Plugin/tool boundary is useful

Paperclip has a good capability boundary.

This reinforces the principle:

```text
Scientist role
≠ capability implementation
```

For LEGEND:

- PubMed;
- PMC;
- DOI resolver;
- ontology;
- statistics;
- figure parser;
- bioinformatics;

should be modular capabilities.

**State:** STRONGER.

---

### N. Generic task decomposition is reusable, scientific decomposition no

Paperclip can create child tasks, blockers and fan-in.

This is useful, but does not define:

- scientific child types;
- evidence semantics;
- bounded research recursion.

Therefore:

> **reuse decomposition mechanics, not generic task semantics as scientific protocol.**

**State:** STRONGER distinction.

---

### O. Blockers separate from hierarchy

Paperclip distinguishes child hierarchy and blockers.

This is useful for LEGEND:

```text
task A depends on B
```

must not imply that B is a “subordinate Scientist”.

Scientific dependency and organisational hierarchy are different things.

**State:** EMERGING / ADOPT CANDIDATE.

---

### P. Compact heartbeat/context deltas

Paperclip uses compact context/inbox-lite/cursor windows.

This reinforces:

> **worker should receive delta/context slice, not whole history.**

**State:** STRONGER.

---

### Q. Persistent application state ≠ portable scientific state

Paperclip Wiki state lives in folder + DB.

If only the repo is cloned, the knowledge state does not follow automatically.

For LEGEND:

> **scientific state must be explicitly exportable/portable, not merely durable on one deployment.**

**State:** STRONGER requirement.

---

### R. Scientific omission can hide behind runtime success

Paperclip confirms again:

```text
run = success
```

does not mean:

```text
all scientific evidence = processed
```

The dominant risk remains:

> **scientific omission without runtime failure.**

**State:** VERY STRONG.

---

### S. Dynamic pool needs shared compatible-task claim semantics

Paperclip has strong ownership, but not a true:

```text
READY_SCIENCE_TASKS
→ next compatible Scientist claims
```

So our idea of a pool still requires:

- capability compatibility;
- dynamic claiming;
- explicit task state.

**State:** STRONGER BUILD requirement.

---

### T. Manual agent cloning ≠ elastic Scientist Pool

Paperclip can duplicate agent config.

This is not equivalent to:

```text
ScientistPool(size=N)
```

with auto-scaling/load balancing.

**State:** STRONGER distinction.

---

## 48.2 What Paperclip weakens or leaves unresolved

### Markdown-only knowledge store does not scale as canonical science

Markdown is readable and excellent as a human surface.

But at 500/5000 papers:

- claim identity;
- dedup;
- dependency graph;
- ontology;
- evidence links;

require a stronger structure.

**State:** REJECT as sole canonical store.

---

### Single-maintainer semantic integration does not scale

**State:** REJECT.

---

### Generic plugin flexibility does not prove scientific quality

Plugin modularity is useful, but:

> more available tools ≠ better science.

**State:** STRONGER benchmark requirement.

---

### Provider-neutral runtime does not imply provider-neutral scientific quality

**State:** UNRESOLVED / BENCHMARK.

---

# 49. Update of the incremental design after six reviews

```text
SCIENTIFIC SOURCE LAYER
    │
    ├── stable source ID
    ├── content hash
    ├── raw artifact
    └── document-object inventory
    │
    ▼
SCIENTIFIC TASK LAYER
    │
    ├── durable task ID
    ├── atomic claim
    ├── blocker/dependency
    ├── retry/recovery
    └── worker compatibility
    │
    ▼
GENERAL SCIENTIST POOL
    │
    ├── fungible worker
    ├── bounded context
    ├── mode/posture
    └── tools/capabilities
    │
    ▼
EVIDENCE / CLAIM LAYER
    │
    ├── evidence packet
    ├── epistemic type
    ├── source polarity
    ├── claim identity
    ├── refutes
    ├── supersedes
    └── revision history
    │
    ▼
COMMON VALIDATION
    │
    ▼
RISK / UNCERTAINTY ROUTER
    │
    ├── evidence verifier
    ├── hostile reviewer
    └── computational evaluator
    │
    ▼
HIERARCHICAL SYNTHESIS
    │
    ▼
PORTABLE SCIENTIFIC STATE
```

---

# 50. Cumulative pattern ledger — update after Paperclip

| Pattern | Robin | AutoScientists | DisMech | Gemma | CORAL | Paperclip | Cumulative state |
|---|---|---|---|---|---|---|---|
| Fungible generalists | partial | strong | curators | not native | strong | configurable generic agents | **STRONGER** |
| Elastic ScientistPool(N) | absent | partial | bounded | absent | partial | manual clone only | **UNRESOLVED but favored** |
| Durable task ownership | partial | task claims | partial | stage state | strong runtime | **very strong** | **VERY STRONG** |
| Atomic paper claiming | absent | task analogue | absent | absent | absent/advisory | absent shared-pool | **CRITICAL BUILD** |
| Blockers separate from hierarchy | n/a | partial | n/a | n/a | partial | **strong** | **EMERGING** |
| Immutable raw source | partial | weak | strong | partial | **strong** | **strong hash-backed** | **VERY STRONG** |
| Source hash identity | weak | absent | partial | content fingerprints | partial | **strong** | **STRONGER** |
| Source→knowledge hierarchy | strong | partial | strong | local proposal | strong notes | **strong wiki** | **STRONGER** |
| Contradiction preservation | partial | dead ends | REFUTE | debate | strong | **strong** | **VERY STRONG** |
| Revision history | partial | experiment history | Git/history | run merge | supersede | **page revisions** | **STRONGER** |
| Producer≠scientific validator | weak | partial | strong | strong candidate review | grounding selective | weak | **NEEDS explicit review layer** |
| Generic lint | n/a | n/a | validator | strong | grounding | **wiki-lint** | **useful but not review** |
| Evidence verifier | partial | absent | strong | partial | strong grounding | absent | **STRONGER requirement** |
| Hostile reviewer | weak | falsification | strong | candidate challenge | partial | absent | **STRONGER requirement** |
| External document substrate importance | PaperQA strong | low | provider | BioLit | parser/tool | **very clear** | **VERY STRONG** |
| Plugin/tool modularity | limited | capability layer | strong | modules | strong runtime | **strong** | **STRONGER** |
| Permanent specialist actors | unnecessary | unnecessary | unnecessary | absent | temporary | wiki maintainer anti-pattern | **WEAKER / reject** |
| Single semantic integrator | not central | teams | curator | proposer | synthesis task | **single maintainer** | **REJECT at scale** |
| Markdown-only canonical state | reports | logs | structured YAML | JSONL | structured notes | **Wiki Markdown** | **REJECT alone** |
| Incremental update | weak | experiment memory | partial | resume | strong qualitative | **strong source-driven** | **STRONGER** |
| Portable scientific state | weak | partial | Git artifacts | run files | run state | deployment-local folder+DB | **STRONGER requirement** |
| Runtime success ≠ scientific completeness | yes | yes | yes | yes | yes | **yes** | **VERY STRONG** |
| Context deltas / bounded windows | hierarchical | selective | structured | strong | strong | **strong** | **STRONGER** |

---

# 51. New open questions after Paperclip

## UNRESOLVED — Should scientific state be DB-first, files-first, or hybrid?

Paperclip shows benefits of files + DB.

DisMech shows strong structured files.

Need benchmark for:

- portability;
- diffability;
- query speed;
- scale;
- human audit.

---

## UNRESOLVED — How much task-state detail should be visible to Scientist?

Paperclip suggests most runtime state should stay hidden.

Likely only:

```text
task objective
constraints
source state
review requirements
```

Need minimal effective interface.

---

## UNRESOLVED — How should capability compatibility affect claiming?

At scale:

```text
task requires:
    vision
    statistics
    bioinformatics
```

Pool claiming should match worker/tool profile.

Need deterministic capability matcher.

---

# 52. Current top Scientist takeaways after six Tier-1 reviews

1. Keep Scientist workers fungible.
2. Keep N separate from role semantics.
3. Make task ownership deterministic.
4. Add dynamic compatible-task claiming.
5. Keep blockers/dependencies separate from organizational hierarchy.
6. Make raw scientific sources immutable and hash-backed.
7. Separate source identity from worker identity.
8. Persist revision history.
9. Preserve contradictions and supersession.
10. Keep scientific memory incremental.
11. Keep scientific memory portable, not only deployment-durable.
12. Treat document preprocessing quality as first-order science infrastructure.
13. Keep tool/plugin capability separate from Scientist reasoning contract.
14. Do not confuse control-plane correctness with scientific validity.
15. Do not confuse lint with evidence verification or hostile review.
16. Keep independent evidence verification for high-impact claims.
17. Keep hostile review selective and independent.
18. Avoid single producer+integrator+linter topology.
19. Avoid Markdown as sole canonical scientific state at large scale.
20. Keep context deltas small and task-relevant.
21. Keep runtime details hidden from Scientist where possible.
22. Keep scientific omission visible as an explicit failure class.
23. Preserve hierarchical source→evidence→claim→synthesis structure.
24. Continue benchmarking specialist modes vs simple generalists.
25. Final adoption remains surgical: maximum gain, minimum harness.

# 53. Review 07 — ATHENA

Analysed repository: `mims-harvard/ATHENA`

## New cumulative patterns

- **Strong General Scientist + dynamic capability discovery:** `scientific need → discover capability → invoke tool → reintegrate result`. **VERY STRONG / ADOPT CANDIDATE**.
- **Progressive disclosure of capabilities:** many capabilities available, few resident in context. **VERY STRONG**.
- **Database-specific Scientist roles:** to be avoided; EuropePMC, Semantic Scholar, PubTator, OpenTargets, Monarch, ChEMBL, EFO are tools/capabilities. **REJECT permanent tool-specific roles**.
- **Shallow intra-task branching:** `parent → CallAgent(subquestion) → child → structured result → parent reintegration`. **STRONGER**.
- **Task-conditioned specialization:** the children are equivalent mini-Scientists; specialisation derives from subquestion/plan/tools/backend. **STRONGER**.
- **Parent-owned reintegration:** the child does not directly promote canonical knowledge; the parent remains responsible for the scientific transition. **ADOPT CANDIDATE**.
- **Deep recursive trees:** ATHENA documents depth=2 with ~25 agents and >10 minutes on a single question. **REJECT as scaling architecture**.
- **Two distinct parallelisms:** `ScientistPool(N)` for the corpus; bounded sibling branches for local complexity. **VERY STRONG distinction**.
- **Free-form child answer:** weak as fan-in at scale; prefer structured result/evidence/uncertainty/contradictions. **ADOPT CANDIDATE**.
- **Context compaction:** operationally useful but scientifically dangerous; compress active context without destroying durable evidence. **VERY STRONG**.
- **Citation allowlist:** the model can cite only sources registered in the trace; to be extended to source ID + valid locator + evidence packet. **ADOPT CANDIDATE**.
- **Citation validity ≠ evidence validity:** a valid source does not imply semantic support for the claim. **VERY STRONG distinction**.
- **Substrate attribution:** ToolUniverse provides much of the biomedical power; ATHENA adds adaptive sequencing, capability choice, delegation and reintegration. **STRONGER**.
- **Capability health first-class:** the Tool_RAG race shows that the system can continue after having lost a critical capability. `CAPABILITY_REQUIRED + unavailable → DEGRADED/BLOCKED`, never silent fallback. **VERY STRONG / ADOPT CANDIDATE**.
- **Silent capability degradation:** new class of scientific failure. **REJECT**.
- **Shared lazy-init safety:** capability registry/retrieval must be initialised and health-checked deterministically before parallelism. **ADOPT runtime invariant**.
- **Strong harness, light Scientist prompt:** extensive capabilities under the hood, minimal active surface in context. **VERY STRONG**.
- **Permanent Planner:** further weakened; local planning can remain in the General Scientist. **WEAKER / likely reject**.

## Incremental design after seven reviews

```text
SCIENTIFIC TASK
      ↓
GENERAL SCIENTIST
      ├─ direct reasoning
      ├─ capability need → dynamic capability retrieval → tool
      └─ subanalysis need → shallow ephemeral branch
                              ↓
                     structured result
                              ↓
                     parent reintegration
                              ↓
                  evidence / claim store
```

Parallelism:
- `ScientistPool(N)` = corpus scale;
- bounded sibling CallAgents = local complexity.

## Capability architecture

```text
CAPABILITY REGISTRY
metadata / schema / provider / health / cost / latency / permissions
        ↓
Scientist identifies need
        ↓
retrieve minimum relevant capability descriptions
        ↓
execute
        ↓
structured result
```

> **Capability discovery should be dynamic; capability health should be deterministic.**

## Context architecture

```text
DURABLE STATE
raw sources / evidence / claims / contradictions / hypotheses
        ↓
TASK CONTEXT RETRIEVER
        ↓
small active context
        ↓
Scientist
```

## New failure states

- `CAPABILITY_REQUIRED_BUT_UNAVAILABLE`
- `CAPABILITY_DEGRADED`
- `TOOL_DISCOVERY_FAILED`
- `TOOL_EXECUTION_FAILED`
- `SUBAGENT_FAILED`
- `CONTEXT_COMPACTION_LOSS_RISK`

> **A system that continues without a required scientific capability is degraded, not successful.**

## Ledger delta ATHENA

| Pattern | Cumulative state |
|---|---|
| Strong broad General Scientist | **STRONGER** |
| Dynamic capability discovery | **VERY STRONG** |
| Progressive tool disclosure | **VERY STRONG** |
| Permanent tool-specific Scientist | **REJECT** |
| Shallow intra-task branching | **STRONGER** |
| Deep recursive branching | **REJECT** |
| Parent-owned reintegration | **STRONGER** |
| Global Scientist Pool separate from recursion | **VERY STRONG requirement** |
| Local parallel siblings | **STRONGER** |
| Structured branch return | **ADOPT CANDIDATE** |
| Context compaction with durable provenance | **ADOPT with hardening** |
| Durable evidence outside context | **VERY STRONG requirement** |
| Citation allowlist | **EMERGING / ADOPT CANDIDATE** |
| Capability health state | **VERY STRONG requirement** |
| Silent capability degradation | **REJECT** |
| Shared lazy-init safety | **ADOPT runtime invariant** |
| Permanent Planner | **WEAKER / likely reject** |
| Search-driven open research | **KEEP as discovery mode** |
| Exhaustive corpus completeness | **CRITICAL BUILD requirement** |
| Independent evidence review | **SELECTIVE REQUIRED layer** |
| Hostile review | **SELECTIVE REQUIRED layer** |

## Open questions after ATHENA

1. How much autonomy to give to capability selection: broad read-only access vs task allowlist?
2. What is the minimal structured child-return schema that is useful without stiffening the reasoning?
3. What is the optimal branch width: 1/2/4/8?
4. How much context compaction can we tolerate without reducing scientific recall?

## Current top Scientist takeaways after seven Tier-1 reviews

1. Keep the General Scientist broad and capable.
2. Let the Scientist recognize missing scientific needs.
3. Retrieve capabilities dynamically instead of preloading every tool/skill.
4. Keep active context small even if capability universe is large.
5. Treat database/retrieval specialists as tools, not agents.
6. Allow shallow bounded intra-task subanalyses.
7. Keep child workers ephemeral and task-conditioned.
8. Keep parent responsibility for reintegration.
9. Return structured child results, not only free-form prose.
10. Separate global corpus parallelism from local subagent parallelism.
11. Use ScientistPool(N) for corpus throughput, not recursive trees.
12. Reject deep recursive swarms as default architecture.
13. Keep durable evidence outside conversational context.
14. Use context compaction only over reconstructable durable state.
15. Use source/citation allowlists as deterministic anti-fabrication gates.
16. Do not confuse citation validity with evidence validity.
17. Treat capability health as explicit deterministic state.
18. Never silently continue after loss of a required scientific capability.
19. Initialize shared capability infrastructure safely before parallel use.
20. Keep Planner as a function/mode unless benchmark proves a separate actor helps.
21. Keep tool execution separate from scientific interpretation.
22. Preserve independent evidence verification as a separate selective layer.
23. Preserve hostile scientific review as a separate selective layer.
24. Search-driven discovery remains valuable but does not prove corpus completeness.
25. Final LEGEND adoption remains surgical: minimum patterns, maximum measured scientific gain.


# 61. Review 08 — ARIS

Analysed repository: `wanshuiyin/Auto-claude-code-research-in-sleep` (`ARIS`)

## 61.1 New useful ideas for the LEGEND Scientists

### A. Execution / generation ≠ acceptance

ARIS makes particularly explicit a distinction that had already emerged in other reviews:

```text
generated / executed
≠
accepted
```

A task can be `done` without being `accepted`.

For LEGEND this is very important because the Reader/Scientist can:

- read;
- extract;
- propose;
- execute;
- synthesise;

without this automatically meaning:

> “scientifically valid / promoted”.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### B. Type-A vs Type-B judgments

ARIS distinguishes conceptually:

- **Type-A** = facts/mechanics verifiable deterministically;
- **Type-B** = scientific or merit judgments that require a real independent evaluation.

This is a potentially very useful pattern for LEGEND.

Examples:

```text
Type-A
- source exists
- result file exists
- DOI resolves
- hash matches
- task completed
- number present in raw output

Type-B
- evidence supports claim
- mechanism is defensible
- result is novel
- interpretation is not overclaimed
```

### Principle

> **Type-A may be accepted by software; Type-B must not self-acquit.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### C. Fan-out ≠ jury

ARIS is one of the clearest repos on this point.

Same-family shards can increase:

- breadth;
- throughput;
- candidate generation.

But they must not be treated as an independent jury.

Therefore:

```text
N same-family Scientists
→ breadth / replication

≠

independent validation
```

For LEGEND this reinforces:

> **parallelism and validation are separate dimensions.**

**State:** VERY STRONG.

---

### D. Cross-family / fresh-context reviewer

ARIS uses external/fresh-context reviewers for Type-B judgments.

This strongly reinforces the design:

```text
producer
→ deterministic pre-check
→ fresh independent reviewer
```

and, when useful:

```text
different model family
```

Model-family diversity is not automatically better, but ARIS demonstrates a real implementation of heterogeneous review.

**State:** STRONGER / BENCHMARK.

---

### E. Raw-artifact-first review

`paper-claim-audit` is particularly interesting because the reviewer receives:

- paper;
- raw results;

and not executor summaries.

This reduces anchoring and narrative contamination.

For LEGEND:

> **high-impact review should preferentially reopen raw evidence, not merely review the producer's prose.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### F. Zero-context verification

ARIS uses fresh/zero-context audit for some verifications.

This reinforces one of the questions already open:

```text
same model + fresh context
vs
different model + fresh context
```

ARIS strongly supports at least the component:

> **fresh context matters.**

**State:** STRONGER.

---

### G. Hostile attack + independent adjudication

`kill-argument` implements:

```text
fresh attacker
→ strongest rejection argument
→ separate fresh adjudicator
→ classify whether attack stands
```

This is a hostile-review pattern more sophisticated than a simple “critic”.

It could be useful for:

- major mechanistic synthesis;
- therapeutic implication;
- causal claim;
- experiment-driving hypothesis.

It must not be applied to every microfinding.

**State:** STRONGER / BENCHMARK.

---

### H. Review should be selective, not universal

ARIS spends cross-model/jury budget mainly on the Type-B judgments that matter.

This converges with Gemma:

> **review depth and independence should scale with consequence/uncertainty.**

**State:** VERY STRONG.

---

### I. Structured shard outputs

ARIS fan-out requires structured outputs with:

- `shard_id`;
- entries/candidates;
- `dedup_key`.

For LEGEND this reinforces the requirement:

> **parallel workers should return mergeable structured packets, not free-form prose.**

**State:** VERY STRONG.

---

### J. Mechanical dedup before expensive jury

Pattern:

```text
fan-out
→ union
→ mechanical dedup
→ expensive independent review
```

This is an excellent efficiency pattern.

For LEGEND:

- dedup findings;
- dedup claims;
- dedup candidate hypotheses;

before sending everything to the Reviewer.

**State:** ADOPT CANDIDATE.

---

### K. Three-tier fan-out fallback

ARIS implements a runtime-portable pattern:

1. true parallel Workflow;
2. Agent fan-out;
3. sequential fresh-context fallback.

The scientific semantics stay similar even if the level of parallelism changes.

This suggests:

> **scientific contract should not depend on one specific concurrency backend.**

**State:** STRONGER.

---

### L. Skill-first specialization

ARIS uses many specialisations as skills/modes:

- citation audit;
- paper claim audit;
- research review;
- kill argument;
- result-to-claim;
- proof checker;
- research wiki.

This strongly reinforces:

> **specialization should usually be a mode/skill, not a permanent actor.**

**State:** VERY STRONG.

---

### M. But too many always-on skills would be a mistake

ARIS has many skills available, but the value comes from the fact that they are invoked when needed.

For LEGEND:

> **large skill library is acceptable only with selective loading / invocation.**

This is consistent with ATHENA and with our goal of strong harness + light prompt.

**State:** VERY STRONG.

---

### N. Progressive reading as optional discovery optimization

DeepXiv uses:

```text
search
→ brief
→ head
→ section
→ full if needed
```

This is very efficient for **open discovery**.

But `/research-lit` has:

- max 20 local PDFs;
- first 3 pages.

So ARIS also provides a clear anti-pattern for our bounded corpus.

### LEGEND rule

> **progressive reading is useful in discovery mode, not as proof of exhaustive assigned-paper reading.**

**State:** STRONGER distinction.

---

### O. Discovery mode and corpus mode should be separate

ARIS makes it very evident that a good scientific system can have at least two modes:

```text
DISCOVERY MODE
search/prioritize/progressive read

CORPUS MODE
declared sources/exhaustive processing/completeness
```

A single protocol must not be forced to do both things.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### P. Research Wiki as project memory, not evidence kernel

ARIS Wiki keeps:

- papers;
- ideas;
- experiments;
- claims;
- edges:
  - extends
  - contradicts
  - supports
  - invalidates
  - supersedes
  - inspired_by
  - tested_by

It is very useful as project memory.

But it does not guarantee:

- exact literature locator;
- experiment/panel-level evidence;
- biomedical ontology.

Therefore:

> **project knowledge graph ≠ canonical evidence store.**

**State:** STRONGER distinction.

---

### Q. Failed-idea retention

ARIS keeps failed ideas in the memory/query pack.

This converges with the AutoScientists dead-end memory.

For LEGEND:

```text
FAILED_HYPOTHESIS
FAILED_DIRECTION
REOPEN_IF
```

should be persistent.

**State:** STRONGER.

---

### R. Compact query pack

ARIS uses a `query_pack.md` with a budget of ~8k chars.

This is a concrete example of **compressed working memory** separated from the complete knowledge store.

For LEGEND:

```text
full durable state
→ task-specific compact pack
→ Scientist context
```

**State:** STRONGER.

---

### S. Result existence pre-check before semantic review

`result-to-claim` first verifies deterministically that the evidence exists.

Only afterwards does it ask:

> what does it mean scientifically?

This is one of the cleanest patterns in the corpus.

```text
raw evidence exists?
→ deterministic YES/NO

does it support the claim?
→ independent scientific judgment
```

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### T. Raw computation ≠ interpretation

ARIS separates very well:

```text
raw result
→ deterministic existence/integrity
→ semantic result-to-claim review
→ scientific claim
```

This reinforces Robin/CORAL.

**State:** VERY STRONG.

---

### U. Citation audit must check context, not only existence

ARIS `citation-audit` distinguishes:

1. source exists;
2. metadata correct;
3. source actually supports the local sentence.

This is a very important pattern.

> **real citation ≠ correct citation.**

**State:** VERY STRONG.

---

### V. Scheduler/task manager belongs to software

Experiment queue shows once again:

- retry;
- OOM handling;
- stuck state;
- queue state;

as software.

For the LEGEND corpus Reader:

- task claiming;
- stale recovery;
- retry;
- worker liveness;

must be runtime.

**State:** STRONGER.

---

### W. Graceful degradation only for non-load-bearing optional sources

ARIS allows warn/skip for optional providers.

This is sensible in discovery mode.

But:

> **load-bearing completeness/review capability must fail closed.**

This distinction converges with ATHENA capability-health semantics.

**State:** VERY STRONG.

---

## 61.2 What ARIS weakens or leaves unresolved

### Search-driven literature workflow as corpus reader

Strongly weakened by the ARIS implementation itself:

- max 20 local PDFs;
- first 3 pages.

**State:** REJECT for corpus mode.

---

### Same-family multi-agent voting as independence

ARIS rejects it explicitly.

**State:** REJECT.

---

### Permanent specialist actors

Further weakened.

**State:** WEAKER / likely reject.

---

### Universal heavy review

ARIS suggests selective review for Type-B.

**State:** WEAKER universal review.

---

### Wiki summary as evidence kernel

**State:** REJECT as sole evidence store.

---

# 62. Update of the incremental design after eight reviews

```text
                 SCIENTIFIC WORK
                        │
                classify transition
                        │
          ┌─────────────┴──────────────┐
          │                            │
          ▼                            ▼
      TYPE-A                        TYPE-B
 deterministic                  scientific merit
 mechanics                         judgment
          │                            │
          ▼                            ▼
      software gate             candidate producer
                                       │
                                       ▼
                              deterministic pre-check
                                       │
                                       ▼
                              fresh independent jury
                                       │
                                  accept/reject
```

Parallelism:

```text
breadth fan-out
→ structured shards
→ mechanical dedup
→ independent jury only where needed
```

---

# 63. Discovery mode vs Corpus mode

## DISCOVERY MODE

```text
search
→ progressive retrieval
→ prioritize
→ synthesize
→ explore hypotheses
```

Optimization target:
- breadth;
- novelty;
- token efficiency;
- speed.

## CORPUS MODE

```text
declared corpus
→ manifest
→ every source assigned
→ exhaustive declared-surface processing
→ completion gate
→ synthesis
```

Optimization target:
- coverage;
- traceability;
- reproducibility.

### Principle

> **Do not force one reading policy to serve both discovery and exhaustive corpus curation.**

---

# 64. Review architecture — update after ARIS

Cumulative review spectrum:

```text
Type-A deterministic gate
        ↓
Evidence Verifier
        ↓
Hostile Reviewer
        ↓
Attacker + independent Adjudicator
```

Risk-based escalation:

```text
ordinary low-risk claim
→ deterministic validation only

important evidence claim
→ fresh evidence verifier

major mechanism/therapy claim
→ hostile review

load-bearing controversial conclusion
→ attack + adjudication
```

---

# 65. Context architecture — update after ARIS

```text
FULL SCIENTIFIC STATE
    raw sources
    evidence
    claims
    contradictions
    failed ideas
    experiments
          │
          ▼
COMPACT QUERY PACK
          │
          ▼
Scientist task context
```

The compact pack is a retrieval/view layer, never the authoritative store.

---

# 66. Cumulative pattern ledger — update after ARIS

| Pattern | Cumulative state after ARIS |
|---|---|
| Execution ≠ acceptance | **VERY STRONG / ADOPT CANDIDATE** |
| Type-A vs Type-B | **VERY STRONG / ADOPT CANDIDATE** |
| Fan-out ≠ jury | **VERY STRONG** |
| Same-family voting as independence | **REJECT** |
| Fresh-context review | **STRONGER** |
| Cross-family review | **STRONGER / BENCHMARK** |
| Raw-artifact-first review | **VERY STRONG / ADOPT CANDIDATE** |
| Attack + independent adjudication | **STRONGER / BENCHMARK** |
| Risk-based review | **VERY STRONG** |
| Structured shard outputs | **VERY STRONG** |
| Dedup before jury | **ADOPT CANDIDATE** |
| Runtime-portable fan-out | **STRONGER** |
| Skill-first specialization | **VERY STRONG** |
| Always-on skill overload | **REJECT direction** |
| Progressive reading in discovery | **KEEP** |
| Progressive reading as corpus completeness | **REJECT** |
| Discovery mode distinct from corpus mode | **VERY STRONG / ADOPT CANDIDATE** |
| Research Wiki as project memory | **KEEP** |
| Wiki as evidence kernel | **REJECT as sole source** |
| Failed-idea retention | **STRONGER** |
| Compact query pack | **STRONGER** |
| Result existence before interpretation | **VERY STRONG / ADOPT CANDIDATE** |
| Raw computation ≠ interpretation | **VERY STRONG** |
| Citation existence ≠ citation support | **VERY STRONG** |
| Scheduler/liveness/retry as software | **VERY STRONG** |
| Graceful degradation for optional sources | **KEEP** |
| Graceful degradation for load-bearing guarantees | **REJECT** |

---

# 67. New open questions after ARIS

## UNRESOLVED — Type-A / Type-B taxonomy for LEGEND

Need define a minimal list of transitions that are:

- deterministic;
- hybrid;
- scientific merit judgments.

Goal: avoid overengineering.

---

## UNRESOLVED — Different-model vs same-model fresh reviewer

ARIS adds strong evidence for heterogeneous review, but we still need benchmark:

```text
same model + fresh isolated context
vs
different model + fresh isolated context
```

on actual WWOX paper tasks.

---

## UNRESOLVED — Attack + adjudication threshold

Need determine when `kill-argument`-style review pays for itself.

Likely only:

- major mechanism;
- therapeutic recommendation;
- experiment-driving hypothesis;
- disputed high-impact conclusion.

---

## UNRESOLVED — Discovery/Corpus mode boundary

Need define exact switch conditions:

```text
task objective
corpus declared?
completeness required?
```

without burdening Scientist prompt.

---

# 68. Current top Scientist takeaways after eight Tier-1 reviews

1. Keep a broad General Scientist.
2. Keep specialist behavior mostly as selectively loaded skills/modes.
3. Separate discovery mode from exhaustive corpus mode.
4. Do not reuse progressive-reading shortcuts as corpus-completeness guarantees.
5. Keep execution/generation separate from acceptance.
6. Distinguish Type-A deterministic facts from Type-B scientific judgments.
7. Never let same-family fan-out masquerade as independent validation.
8. Use fan-out for breadth, not for jury authority.
9. Return structured shard outputs.
10. Deduplicate mechanically before expensive review.
11. Use fresh independent review selectively.
12. Prefer raw-artifact-first review for load-bearing claims.
13. Benchmark same-model fresh context vs different-model review.
14. Keep attack+adjudication only for the highest-risk conclusions.
15. Keep result existence/integrity checks deterministic.
16. Keep scientific interpretation separate from raw computation.
17. Audit whether a citation supports the local claim, not only whether it exists.
18. Preserve failed hypotheses and dead ends.
19. Use compact query packs as views over durable state, not as authoritative memory.
20. Keep runtime fan-out portable across concurrency backends.
21. Keep scheduler/retry/liveness in software.
22. Allow graceful degradation only for optional non-load-bearing capabilities.
23. Fail closed when a load-bearing scientific capability disappears.
24. Keep corpus completeness as a deterministic system guarantee.
25. Final adoption remains surgical: collect broadly now, benchmark later, implement only the minimum high-yield subset.


# 69. Review 09 — Medea

Analysed repository: `mims-harvard/Medea`

## 69.1 New useful ideas for the LEGEND Scientists

### A. Structured capability registry
Medea uses `tool_info.json` as an explicit registry of scientific capabilities with descriptions, import path, parameters and output.

For LEGEND this reinforces:
> **scientific capabilities should be explicit, inspectable and selectively loadable.**

**State:** VERY STRONG / ADOPT CANDIDATE.

### B. Capability registry + context checker registry
`tool_id_checker.json` separates:
- available capability;
- biological/contextual compatibility.

This is a very strong pattern:

```text
Scientist chooses capability
→ deterministic biological/context preflight
→ execute only if compatible
```

**State:** VERY STRONG / ADOPT CANDIDATE.

### C. LLM proposes required checks, software executes them
Medea uses a hybrid pattern:
- the model identifies which checks are needed;
- software runs deterministic checkers.

This is useful, but only if the absence of a required check is not interpreted as PASS.

**State:** STRONGER / HARDEN.

### D. Fail-open scientific validation is an anti-pattern
Medea auto-approves under some conditions:
- integrity verifier exhausted;
- malformed quality-review output;
- iteration ceiling.

For LEGEND:
> **validator failure must never become scientific approval.**

Correct states:
`UNKNOWN / UNVERIFIED / BLOCKED`.

**State:** REJECT.

### E. Real computational execution under scientific planning
Medea implements:
`objective → plan → code → subprocess → output → debug → quality check`.

This strongly reinforces:
> **scientific reasoning should be able to produce executable evidence, not only prose.**

**State:** VERY STRONG.

### F. Raw computation and interpretation are separable
Medea keeps code/output separate from the subsequent scientific interpretation.

For LEGEND:
```text
raw computation
≠
scientific interpretation
```

An execution receipt/hashes need to be added, but the conceptual separation is valid.

**State:** VERY STRONG.

### G. Bounded nested scientific reasoning
`scientific_reasoning_agent` allows a computation task to request supplementary literature with:
- call budget;
- cache;
- bounded invocation.

This is an excellent example of controlled local scientific autonomy.

**State:** STRONGER / ADOPT CANDIDATE.

### H. Specialist nested tool, not recursive swarm
The child is a literature specialist, not a general-purpose recursive tree.

This reinforces:
> **bounded specialist invocation can be useful without recursive multi-agent topology.**

**State:** STRONGER.

### I. Query cache as optimization, not scientific memory
The MD5 cache reduces repeated work inside the run, but is temporary.

Lesson:
> **retrieval cache ≠ durable scientific memory.**

**State:** STRONGER distinction.

### J. Partial-result survival
Medea saves the research plan before the computation/literature branch can fail.

This is a useful pattern:
> **valid upstream scientific work should survive downstream failure.**

**State:** ADOPT CANDIDATE.

### K. Coarse modality fan-out
Medea separates:
- computational branch;
- literature branch;
then does fan-in.

This suggests a parallelism complementary to the per-paper one:
> **different evidence modalities can progress independently and converge later.**

**State:** STRONGER.

### L. Modality-level redundancy ≠ independent paper replication
Computation/literature/backbone are different trajectories, but are not equivalent to two blinded readers of the same paper.

**State:** STRONGER distinction.

### M. Negative evidence ≠ technical failure
Medea tries to distinguish:
- no supporting literature;
- retrieval failure.

This is scientifically essential.

But the forensic report shows that retrieval errors can degrade into "no papers found".

For LEGEND:
```text
NEGATIVE_EVIDENCE
≠
FAILED_RETRIEVAL
```
must be typed deterministically.

**State:** VERY STRONG / HARDEN.

### N. Retrieval failure masquerading as no evidence is a critical failure
If a branch fails and downstream interprets it as an absence of literature, a false negative scientific conclusion is created.

New invariant:
> **technical absence must never be promoted to scientific absence.**

**State:** VERY STRONG.

### O. Per-paper judge failure can silently reduce corpus
PaperJudge failures are logged but the paper can be excluded and the system continues.

For LEGEND corpus mode:
> **failed paper assessment must remain an explicit incomplete task, not disappear from denominator.**

**State:** STRONGER requirement.

### P. Stateful validator leakage across samples
`ContextVerification._call_count` can accumulate across samples and weaken subsequent checks.

For LEGEND:
> **task-local scientific validation state must be isolated per task/run.**

**State:** VERY STRONG / ADOPT invariant.

### Q. Specialist classes do not require permanent identities
Medea has planning, literature, computation, auditing as modules, not as permanent actors with a long-lived identity.

This reinforces:
> **specialization ≠ permanent actor identity.**

**State:** VERY STRONG.

### R. Tool selection should be dynamic, tool registry static
Pattern:
- declared capability universe;
- dynamic selection per task.

Converges with ATHENA.

**State:** VERY STRONG.

### S. Lazy loading of tools/models
Medea uses lazy import/load to reduce overhead.

This is consistent with a light harness.

**State:** STRONGER.

### T. Code debugger context packing
`CodeDebug` preserves:
- full code;
- traceback tail;
- compact tool metadata;
- compressed context.

This is a good example of **task-specific context packing**.

**State:** ADOPT CANDIDATE.

### U. Rerank/top-N is excellent for discovery, dangerous for corpus mode
Medea does very aggressive early narrowing.

For open QA it is efficient.
For exhaustive corpus:
> **rerank/top-N must not decide whether a declared paper "counts as read".**

**State:** STRONGER distinction.

### V. Consensus panel ≠ evidence verification
Medea has auditor + panel + vote, but none of them reopens the primary source.

Therefore:
> **multi-model consensus does not substitute source-grounded verification.**

**State:** VERY STRONG.

### W. Hidden vote counts can reduce conformity
Panelists see viewpoints without popularity counts in the subsequent rounds.

This can reduce bandwagon effects.

**State:** EMERGING / BENCHMARK.

### X. Confidence-weighted voting is not calibrated evidence strength
Medea weighs votes by confidence.

This can be useful as a helper, but:
> model confidence ≠ scientific evidence strength.

**State:** WATCH / BENCHMARK.

### Y. Deterministic grounding warnings
When branches fail, Medea appends deterministic grounding warnings.

This is a small and strong pattern:
> **known degradation should be impossible for the final LLM to erase.**

**State:** ADOPT CANDIDATE.

### Z. Computational execution receipts are the missing minimum
Medea has real execution but lacks:
- code hash;
- environment;
- input hash;
- output hash.

For LEGEND:
> **real execution should emit a deterministic receipt automatically.**

**State:** STRONGER requirement.

## 69.2 What Medea weakens or leaves unresolved

- Specialist pipeline only: **WEAKER as corpus architecture**.
- General Scientist Pool: **still required for exhaustive corpus throughput**.
- Abstract-centric literature path: **REJECT as deep-reading substitute**.
- Panel consensus as validation: **REJECT**.
- Fail-open validator behavior: **REJECT**.
- Temporary cache/CSV as scientific memory: **REJECT**.
- Rerank/top-N as completeness mechanism: **REJECT**.

# 70. Update of the incremental design after nine reviews

```text
GENERAL SCIENTIST
      │
      ├─ understands objective
      ├─ selects capability
      │      ↓
      │  deterministic context/preflight checker
      │      ↓
      │  tool / computation
      │
      ├─ if knowledge gap:
      │      bounded specialist invocation
      │
      └─ returns typed evidence/result
             ↓
      durable evidence store
             ↓
      selective verification/review
```

Computational branch:

```text
scientific plan
→ generated code
→ deterministic execution
→ execution receipt
→ raw output
→ scientific interpretation
```

# 71. Capability/preflight architecture — update after Medea

```text
CAPABILITY REGISTRY
    │
    ├─ name
    ├─ schema
    ├─ provider
    ├─ inputs
    ├─ outputs
    ├─ health
    └─ compatibility requirements
          │
          ▼
Scientist selects capability
          │
          ▼
REQUIRED CHECKS
          │
          ▼
DETERMINISTIC PREFLIGHT
          │
    PASS / FAIL / UNKNOWN
```

Rule:
> **UNKNOWN must never be silently coerced to PASS.**

# 72. Failure semantics — update after Medea

New states/invariants:

- `FAILED_RETRIEVAL`
- `NO_EVIDENCE_FOUND`
- `FAILED_JUDGE`
- `UNVERIFIED_PLAN`
- `UNVERIFIED_ANALYSIS`
- `VALIDATION_STATE_LEAK`
- `CAPABILITY_CONTEXT_UNVERIFIED`

Rules:
1. technical failure ≠ negative evidence;
2. validator failure ≠ approval;
3. task-local validator state must reset;
4. dropped item remains incomplete in corpus denominator.

# 73. Cumulative pattern ledger — update after Medea

| Pattern | Cumulative state after Medea |
|---|---|
| Structured capability registry | **VERY STRONG / ADOPT CANDIDATE** |
| Context compatibility registry | **VERY STRONG / ADOPT CANDIDATE** |
| LLM selects checks, software executes | **STRONGER / HARDEN** |
| Validator failure → approval | **REJECT** |
| Real computational execution | **VERY STRONG** |
| Raw computation ≠ interpretation | **VERY STRONG** |
| Bounded nested specialist reasoning | **STRONGER** |
| Specialist invocation ≠ recursive swarm | **VERY STRONG distinction** |
| Retrieval cache | **KEEP as optimization only** |
| Cache as scientific memory | **REJECT** |
| Partial-result survival | **ADOPT CANDIDATE** |
| Modality-level parallelism | **STRONGER** |
| Modality redundancy ≠ paper replication | **STRONGER distinction** |
| Negative evidence ≠ technical failure | **VERY STRONG** |
| Retrieval failure masquerading as no evidence | **REJECT / critical failure class** |
| Per-item failure disappearing from corpus | **REJECT** |
| Task-local validator isolation | **VERY STRONG invariant** |
| Specialist class without permanent identity | **VERY STRONG** |
| Dynamic selection over static capability registry | **VERY STRONG** |
| Lazy tool/model loading | **STRONGER** |
| Task-specific context packing | **ADOPT CANDIDATE** |
| Rerank/top-N in discovery | **KEEP** |
| Rerank/top-N as corpus completeness | **REJECT** |
| Multi-model consensus as evidence verification | **REJECT** |
| Hidden vote counts | **BENCHMARK** |
| Confidence-weighted voting | **WATCH / BENCHMARK** |
| Deterministic degradation warning | **ADOPT CANDIDATE** |
| Computational execution receipt | **STRONGER requirement** |

# 74. New open questions after Medea

1. How much scientific planning must remain in the General Scientist vs being a separate mode?
2. Which biological/context preflight checkers are really high-yield for WWOX?
3. When does the multi-modal fan-out `literature + computation` really improve the result compared with a single Scientist with tools?
4. Does hidden-vote debate improve scientific accuracy or only diversity?
5. How much is a panel of 3 models worth compared with a single fresh hostile reviewer?
6. What is the minimum useful execution receipt without adding overhead?

# 75. Current top Scientist takeaways after nine Tier-1 reviews

1. Keep the General Scientist broad and tool-aware.
2. Make scientific capabilities explicit in a structured registry.
3. Separate capability availability from biological/context compatibility.
4. Let the Scientist identify needed capabilities; let software validate compatibility.
5. Never turn missing/failed validation into PASS.
6. Keep validation state isolated per task/run.
7. Preserve real computational execution as a first-class scientific capability.
8. Keep raw computation separate from scientific interpretation.
9. Emit deterministic execution receipts.
10. Allow bounded specialist literature/computation calls inside a task.
11. Do not use recursive general-purpose swarms.
12. Preserve valid upstream work when downstream branches fail.
13. Treat literature/computation as complementary evidence modalities.
14. Do not confuse modality redundancy with independent reading replication.
15. Encode negative evidence separately from retrieval failure.
16. A failed paper/judge cannot disappear from an exhaustive corpus denominator.
17. Keep specialization as mode/module rather than permanent identity.
18. Keep tools/models lazily loaded and selectively exposed.
19. Use task-specific context packing rather than whole-history context.
20. Use rerank/top-N aggressively in discovery mode, never as corpus-completeness logic.
21. Do not use multi-model consensus as substitute for source-grounded verification.
22. Surface known grounding degradation deterministically in final output.
23. Keep confidence aggregation secondary to actual evidence strength.
24. Keep corpus state, completeness and task ownership deterministic.
25. Final LEGEND adoption remains surgical: census broadly now; implement only primitives that survive measured ablation.


# 76. Review 10 — ARA

Analysed repository: `ARA-Labs/Agent-Native-Research-Artifact`

## 76.1 New useful ideas for the LEGEND Scientists

### A. Universal deep-reader contract per bounded source unit
ARA is the repo that most clearly demonstrates a **General Scientist/Compiler** capable of:
- reading the whole assigned input;
- inspecting appendices;
- extracting evidence;
- synthesising mechanisms;
- preserving negative evidence;
- producing a persistent artifact.

This reinforces our design:
> **one bounded source packet → one interchangeable General Scientist → one standard scientific artifact.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### B. Read every page + appendices as scientific protocol
The Compiler imposes full-page reading and appendices, with up to three coverage rereads.

This is closer to LEGEND's goal than the search-driven workflows.

But it remains prompt/protocol-level, not deterministic proof of attention.

Lesson:
> **keep the deep-reading obligation; externalize proof of document completeness to software.**

**State:** VERY STRONG / HARDEN.

---

### C. Figure/table exhaustive pass
ARA imposes an evidence ledger for every numbered figure/table, screenshot + Markdown, direct visual inspection, exact-vs-approximate distinction, confidence, axis/unit/log-scale awareness.

This is one of the patterns most directly useful to the LEGEND Reader.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### D. Exact vs approximate visual extraction
ARA imposes not fabricating numbers when a figure is qualitative or the value is not readable.

Possible output:
```text
EXACT
APPROXIMATE
UNREADABLE
```

with confidence.

**State:** VERY STRONG.

---

### E. Mechanism-oriented claim schema
ARA uses claims with:
- statement;
- Conditions;
- falsification criteria;
- Proof/evidence basis;
- dependencies;
- status.

This reinforces the idea of not stopping at a “paper summary”.

For LEGEND:
> **reader output should include reusable mechanistic claims, not only observations.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### F. Conditions + falsifier as default for hypothesis/causal claim
ARA makes scope and falsifiability explicit.

This converges with AutoScientists/DisMech/ARIS.

For LEGEND:
```text
CLAIM
CONDITIONS
FALSIFICATION
```

can be a high-yield minimum.

**State:** VERY STRONG.

---

### G. Load-bearing number grounding
ARA requires reopening the source and a verbatim matched line for load-bearing numbers.

This is a very pragmatic pattern:
> **not every sentence needs maximal forensic overhead, but load-bearing quantitative claims do.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### H. Evidence strictness can be risk-weighted
ARA implicitly suggests a good compromise with our “minimum harness” goal:
- stronger grounding for load-bearing numbers;
- lighter structure for less critical statements.

This supports:
> **evidence rigor should be concentrated where scientific consequence is high.**

**State:** STRONGER.

---

### I. Negative/dead-end preservation
ARA keeps:
- dead ends;
- refuted/weakened claims;
- unresolved conflicts;
- negative channel in Foresight.

This convergence is by now extremely strong.

**State:** VERY STRONG.

---

### J. Current understanding vs journey/history
Research Manager distinguishes:
```text
logic/ = current best understanding
trace/ = research journey/history
```

This is a very useful pattern:
> **current model can stay clean without deleting how we got there.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### K. Progressive crystallization
Tentative knowledge remains staging/history until it matures.

Pattern:
```text
observation
→ staging
→ closure/sufficient support
→ crystallize into current logic
```

For LEGEND this can avoid premature canonization.

**State:** STRONGER / BENCHMARK.

---

### L. Contradictions are preserved, not collapsed
ARA maintains conflict markers, unresolved decisions and contradiction reports.

**State:** VERY STRONG.

---

### M. Grounded inference vs speculative leap
Foresight explicitly distinguishes:
- grounded inference;
- speculative leap.

This is perfectly consistent with LEGEND's epistemic discipline.

**State:** VERY STRONG / KEEP.

---

### N. Negative-aware retrieval
Foresight also includes negatives/dead ends in retrieval.

This is important:
> **future reasoning should retrieve not only what worked, but also what failed/refuted a direction.**

**State:** STRONGER / ADOPT CANDIDATE.

---

### O. Artifact-local hostile review
Rigor Reviewer checks:
- causal overclaim;
- missing ablations/baselines;
- generalization;
- methodological rigor;
- contradictions;
- reproducibility;
- argument coherence.

It is one of the best hostile-review rubrics in the corpus.

**State:** VERY STRONG.

---

### P. Hostile review still needs original-source reopening for evidence verification
Rigor Reviewer spot-checks artifact-local evidence, not universally original paper bytes.

Therefore:
> **artifact hostile review ≠ original-source evidence verification.**

**State:** VERY STRONG distinction.

---

### Q. Kill-shot investigation gate
Research Fuzzer requires a “kill shot”: the action most likely to break the claim before the conclusion.

This is an elegant and light pattern to benchmark.

It could become a single mandatory question for high-impact claims:
> “What observation/experiment would most efficiently falsify this?”

**State:** EMERGING / ADOPT CANDIDATE.

---

### R. Persistent scientific artifact is a major Reader output
ARA does not produce only reports: it produces durable structured files with logic/evidence/trace.

This reinforces:
> **the Reader should leave reusable scientific state, not transient prose.**

**State:** VERY STRONG.

---

### S. Machine graph projection from human-readable artifact
`build_manifest.py` derives `manifest.json` from Markdown/YAML.

This suggests an interesting pattern:
> **human-readable scientific state can coexist with deterministic machine projection.**

DB-first is not necessarily needed.

**State:** STRONGER / BENCHMARK.

---

### T. Per-unit artifact + later corpus fan-in
ARA shows that the single paper can be turned into a rich artifact.

But it does not implement cross-ARA corpus synthesis.

This makes our likely map/fan-in more concrete:
```text
paper
→ per-paper structured artifact
→ normalized evidence/claims
→ corpus synthesis
```

**State:** VERY STRONG direction.

---

### U. Equivalent ephemeral workers fit naturally
The Compiler does not depend on permanent identities.

RE-Bench shows one equivalent child per bounded run.

This reinforces:
> **Compiler-like Reader instances can be fungible and ephemeral.**

**State:** VERY STRONG.

---

### V. Depth-one fan-out is enough for many bounded extraction tasks
RE-Bench uses one child per run, central collect/dedup/merge/scrub.

This is further evidence against recursive swarms.

**State:** VERY STRONG.

---

### W. Paginated no-truncation reading
RE-Bench documents a real failure: preview/truncation caused silent loss of tail data.

Pattern hardened:
```text
dump chunk to file
→ paginated Read
→ never skip chunk
```

For LEGEND PDF/full-text ingestion:
> **never rely on truncated previews for declared exhaustive reading.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### X. Progressive disclosure over durable artifact
ARA uses:
```text
PAPER.md
→ logic layers
→ details/evidence/code
```

Foresight retrieves only what is needed.

This is strongly consistent with “strong harness, light prompt”.

**State:** VERY STRONG.

---

### Y. One giant 50-paper Reader is implicitly discouraged
ARA's own progressive-disclosure design suggests that one monolithic Compiler over 50 papers risks:
- context overload;
- identity confusion;
- forgotten early evidence;
- source provenance complexity.

So for LEGEND:
> **bounded per-paper or per-source tasks + later hierarchical fan-in** is stronger than one giant reading session.

**State:** STRONGER.

---

### Z. Corpus fan-in is the real scaling bottleneck
ARA confirms an ever stronger convergence:
> **replicating readers is easier than merging their science without losing provenance/minority evidence.**

At 500/5000 papers, bottleneck:
- claim/entity normalization;
- contradiction matching;
- review routing;
- synthesis.

**State:** VERY STRONG.

---

## 76.2 What ARA weakens or leaves unresolved

### One Compiler over all 50 papers
**WEAKER / likely reject** as default exhaustive architecture.

### Prompt-only single-writer semantics
Research Manager's single-writer/append-only discipline must not be treated as a hard concurrency guarantee.

**REJECT as authority primitive.**

### Artifact-local review as universal evidence verifier
**REJECT equivalence.**

### Per-paper ARA as sufficient corpus architecture
Per-paper artifacts without cross-corpus normalized fan-in become an artifact library, not a disease model.

**REJECT as complete solution.**

### Permanent specialist identities
Again not supported.

**WEAKER / likely reject.**

# 77. Update of the incremental design after ten reviews

```text
CORPUS MANIFEST
      ↓
READY PAPER/SOURCE TASKS
      ↓
GENERAL SCIENTIST / COMPILER x N
      │
      ├─ full source reading
      ├─ appendices
      ├─ figures/tables
      ├─ observations
      ├─ negative evidence
      ├─ mechanistic claims
      ├─ conditions/falsifiers
      └─ structured artifact
      ↓
DETERMINISTIC COMPLETENESS + SOURCE VALIDATION
      ↓
NORMALIZED EVIDENCE / CLAIM FAN-IN
      ↓
CONTRADICTION / ENTITY / CLAIM INDEX
      ↓
SELECTIVE EVIDENCE VERIFIER
      ↓
SELECTIVE HOSTILE REVIEWER
      ↓
CORPUS SYNTHESIS
```

# 78. Reader output architecture — update after ARA

Minimum high-value output candidate:

```text
SOURCE
  id / hash / metadata

READING STATUS
  surfaces / completeness

OBSERVATIONS
  positive / negative

EVIDENCE
  verbatim / locator / figure/table
  exact|approximate|unreadable

CLAIMS
  statement
  conditions
  falsification
  dependencies
  evidence links
  status

CONTRADICTIONS
DEAD ENDS
OPEN QUESTIONS
```

This is much closer to a Reader artifact than to a summary.

# 79. Visual evidence architecture — update after ARA

```text
deterministic figure/table inventory
        ↓
render / crop
        ↓
Scientist visual inspection
        ↓
EXACT | APPROXIMATE | UNREADABLE
        ↓
structured evidence
```

Rule:
> **Unreadable is an admissible scientific state; invented precision is not.**

# 80. Scientific memory architecture — update after ARA

```text
CURRENT BEST MODEL
    logic/current
        │
        ├── claims
        ├── mechanisms
        └── constraints

HISTORY / JOURNEY
    trace
        ├── dead ends
        ├── pivots
        ├── contradictions
        └── revisions

STAGING
    tentative observations/inferences
```

Potentially useful, but must be simplified to avoid recreating heavy governance.

# 81. Cumulative pattern ledger — update after ARA

| Pattern | Cumulative state after ARA |
|---|---|
| Bounded-source universal General Scientist | **VERY STRONG / ADOPT CANDIDATE** |
| Full-page + appendix reading obligation | **VERY STRONG / HARDEN deterministically** |
| Exhaustive figure/table inspection | **VERY STRONG / ADOPT CANDIDATE** |
| Exact vs approximate visual evidence | **VERY STRONG** |
| Mechanism claims with Conditions/falsifier | **VERY STRONG / ADOPT CANDIDATE** |
| Load-bearing number verbatim grounding | **VERY STRONG / ADOPT CANDIDATE** |
| Risk-weighted evidence strictness | **STRONGER** |
| Negative/dead-end preservation | **VERY STRONG** |
| Current model vs history | **VERY STRONG / ADOPT CANDIDATE** |
| Progressive crystallization | **STRONGER / BENCHMARK** |
| Grounded inference vs speculative leap | **VERY STRONG / KEEP** |
| Negative-aware retrieval | **STRONGER / ADOPT CANDIDATE** |
| Artifact-local hostile review | **VERY STRONG** |
| Artifact hostile review = source verification | **REJECT equivalence** |
| Kill-shot/falsification gate | **EMERGING / ADOPT CANDIDATE** |
| Durable per-paper scientific artifact | **VERY STRONG** |
| Human-readable state + machine projection | **STRONGER / BENCHMARK** |
| Per-paper artifact → corpus fan-in | **VERY STRONG direction** |
| Equivalent ephemeral Compiler workers | **VERY STRONG** |
| Depth-one fan-out | **VERY STRONG** |
| Paginated no-truncation reading | **VERY STRONG / ADOPT CANDIDATE** |
| Progressive disclosure | **VERY STRONG** |
| One giant 50-paper context | **WEAKER / likely reject** |
| Corpus fan-in as scaling bottleneck | **VERY STRONG** |
| Prompt-only single-writer | **REJECT as hard guarantee** |

# 82. New open questions after ARA

1. How much of the Compiler contract really improves scientific recall compared with a simpler deep-reader prompt?
2. Does the mandatory figure/table ledger increase quality enough to justify the cost on every paper?
3. Must conditions + falsifier be mandatory for every claim or only for mechanistic/high-impact claims?
4. Can the current-model/history/staging pattern be reduced to 2 levels without losing value?
5. How much does a per-paper ARA-like artifact cost compared with a smaller EvidencePacket?
6. What is the minimum source-grounding rule: all claims or only load-bearing claims?
7. Does kill-shot before acceptance really improve falsification quality?
8. Is Markdown/YAML + derived manifest sufficient at 500/5000 papers or is DB/hybrid needed?

# 83. Current top Scientist takeaways after ten Tier-1 reviews

1. Keep one broad interchangeable General Scientist contract.
2. Make its natural unit a bounded source/paper packet, not an unbounded corpus.
3. Require deep full-source reading in corpus mode.
4. Verify document/surface completeness outside the model.
5. Treat figures and tables as first-class scientific evidence.
6. Preserve exact/approximate/unreadable distinctions for visual evidence.
7. Produce reusable mechanistic claims, not only summaries.
8. Attach Conditions and falsification to high-impact mechanistic claims.
9. Ground load-bearing quantitative statements strongly.
10. Concentrate forensic evidence overhead where claims are load-bearing.
11. Preserve negative results, dead ends and contradictions.
12. Separate current best model from scientific history without deleting either.
13. Distinguish grounded inference from speculative leap.
14. Retrieve failed/refuted directions when relevant to future reasoning.
15. Keep hostile review separate from original-source evidence verification.
16. Consider a lightweight kill-shot step for major claims.
17. Persist Reader output as durable structured scientific state.
18. Use human-readable artifacts with deterministic machine projections where useful.
19. Fan out bounded units to equivalent ephemeral Readers.
20. Prefer depth-one bounded fan-out over recursive swarms.
21. Never use truncated previews in exhaustive reading mode.
22. Use progressive disclosure over durable state to keep context small.
23. Avoid one monolithic 50-paper Reader context.
24. Treat corpus fan-in—not worker replication—as the primary large-scale scientific bottleneck.
25. Continue broad census now; final LEGEND integration remains minimal, surgical and ablation-tested.


# 84. Review 11 — Scholar Loop

Analysed repository: `renee-jia/scholar-loop`

## 84.1 New useful ideas for the LEGEND Scientists

### A. Stateless scientific workers
Scholar Loop uses substantially stateless agents while durable state lives in ledger/registry/skills.

For LEGEND:
> **worker context should be disposable; scientific state should survive externally.**

This strongly reinforces what had already emerged from CORAL, Paperclip, ATHENA and ARA.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### B. Strict structured I/O for agent outputs
`Agent` uses JSON schema + retry/postcheck.

For LEGEND this suggests that the handoffs between Scientist, Reviewer and runtime should have minimal, machine-checkable outputs.

**State:** VERY STRONG.

---

### C. Truth-producing boundary: producer cannot self-certify
The strongest pattern of the repo is:

```text
editable producer
→ artifact
→ pristine frozen evaluator
→ trusted measurement
```

For LEGEND:
> **a scientific producer should not be authoritative for the truth value of its own artifact/result.**

This converges strongly with ARIS, CORAL, DisMech.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### D. Validate the artifact, not the producer's report
Scholar Loop ignores the training stdout for the metric and evaluates the real model artifact with a frozen scorer.

Transferable lesson:
> **review the underlying artifact/source/result, not merely the narrative summary produced by the Scientist.**

**State:** VERY STRONG.

---

### E. Experimental truth boundary is much stronger than literature grounding
This repo makes a distinction very clear:
- computational result verification: strong;
- literature source support: weak.

For LEGEND:
> **truth boundary must be designed separately for each evidence modality.**

**State:** STRONGER distinction.

---

### F. Cheap-before-expensive evaluation
Scholar Loop uses smoke → verify → full.

For LEGEND it can translate into:
```text
cheap deterministic checks
→ selective semantic review
→ expensive hostile review only if needed
```

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### G. Multi-fidelity scientific evaluation
Not every candidate deserves the maximum cost.

This converges with Gemma risk-based review.

**State:** STRONGER.

---

### H. Persistent experiment ledger
`experiments.jsonl` keeps:
- hypothesis;
- config;
- result;
- fidelity;
- metric;
- verdict;
- parent;
- reasoning.

For LEGEND:
> **scientific attempts should form an appendable durable ledger, especially for computation/experiments.**

**State:** STRONGER.

---

### I. Verified numeric registry
Scholar Loop keeps trusted measurements separate from the prose writer.

This is a very useful pattern:
```text
measured fact store
≠
narrative scientific interpretation
```

**State:** VERY STRONG / ADOPT CANDIDATE for computational evidence.

---

### J. Numeric grounding audit before publication
The Writer should not be able to introduce numbers that do not exist in the registry.

For LEGEND:
> **all quantitative claims derived from computation should resolve to verified measured values.**

**State:** VERY STRONG.

---

### K. Debate panel is selection review, not truth verification
Critics decide whether an experiment is worth running.

This reinforces the separation:
- candidate triage;
- evidence verification;
- hostile review;
- evaluator.

**State:** VERY STRONG distinction.

---

### L. Persona debate should be selective
Innovator/Pragmatist/Contrarian can improve proposal diversity, but must not be used as proof.

**State:** BENCHMARK / selective only.

---

### M. Stateless specialist modes
Director, LitScout, Reasoner, Critic, Reflector, Advisor, Writer, Reviewer are task-scoped.

This reinforces:
> **specialization can be ephemeral and context-specific.**

**State:** VERY STRONG.

---

### N. Narrow role-specific context
Each role receives only the necessary context.

For LEGEND:
> **do not expose all durable state to every role.**

**State:** VERY STRONG.

---

### O. Reflection → skill memory
Reflector produces persistable lessons.

This can be useful for Metacognition/Scientist learning, but only if:
- provenance exists;
- stale lessons decay;
- relevance is ranked.

**State:** STRONGER / BENCHMARK.

---

### P. Deterministic skill relevance/decay
Scholar Loop does not load the whole history: it selects relevant lessons.

This is very consistent with ATHENA progressive disclosure.

**State:** VERY STRONG.

---

### Q. Skills are memory, not executable plugins
Important distinction:
- `SkillLibrary` = lessons/prompt memory;
- capability/plugin = executable tool.

For LEGEND:
> **do not conflate procedural memory with capabilities.**

**State:** STRONGER distinction.

---

### R. Governor as deterministic bounded-autonomy primitive
Cost/round/convergence stop conditions are software.

This reinforces:
> **budget and stopping criteria should not live only in agent judgment.**

**State:** VERY STRONG.

---

### S. Convergence/plateau as runtime signal
The Advisor can decide pivot/refine, but the governor measures limits/rounds.

For LEGEND:
> software may detect plateau; Scientist decides what it means scientifically.

**State:** STRONGER hybrid boundary.

---

### T. Parallelism should be applied to independent expensive work units
Scholar Loop parallelises smoke experiments, not every cognitive step.

This is an efficiency pattern:
> **parallelize where work units are naturally independent and mergeable.**

**State:** STRONGER.

---

### U. Same stateless-worker lifecycle can support future General Scientist Pool
The repo has no deep readers, but its lifecycle is compatible with:
```text
Scientist(task) → structured output → durable state
```

This reinforces our pool design.

**State:** STRONGER.

---

### V. Literature provider failure can silently degrade grounding
If arXiv/OpenAlex/S2 fail, the workflow can continue with less evidence.

For LEGEND:
> **retrieval degradation must become explicit scientific state.**

Converges with Medea and ATHENA.

**State:** VERY STRONG.

---

### W. Source string is not evidence
Scholar Loop can persist a `source` string without exact source text/locator/support verification.

This is a clear anti-pattern for biomedical science.

**State:** REJECT.

---

### X. Abstract/summary compression belongs only in discovery mode
`summary[:600]` is efficient for topic scouting, but scientifically insufficient for bounded deep reading.

**State:** REJECT for corpus mode / KEEP discovery only.

---

### Y. Experiment ledger memory is stronger than literature memory
This asymmetry is instructive:
> **durable state quality should be equally strong for literature evidence and computational evidence.**

**State:** STRONGER requirement.

---

### Z. Failure-preserving experiment semantics
Experiment failures are explicit:
- timeout;
- seed failure;
- missing artifact;
- modified scorer;
- killed run.

This is a better model than literature omissions that disappear.

For LEGEND:
> **scientific failure should stay typed and durable.**

**State:** VERY STRONG.

---

## 84.2 What Scholar Loop weakens or leaves unresolved

### Specialist-only pipeline for literature science
**WEAKER / not suitable** for exhaustive corpus work.

### Abstract/summary retrieval as evidence
**REJECT**.

### Persona critics as scientific truth authority
**REJECT**.

### Reflection skills without provenance
**BENCHMARK / harden**.

### Persistent Scientist persona
Again not supported.

**WEAKER / reject direction.**

# 85. Update of the incremental design after eleven reviews

```text
SCIENTIST / PRODUCER
      ↓
structured candidate artifact
      ↓
CHEAP DETERMINISTIC CHECKS
      ↓
artifact/source/result validation
      ↓
risk routing
   ┌───────────────┴───────────────┐
   │                               │
   ▼                               ▼
accept low-risk              independent reviewer
                                  ↓
                             hostile/jury if needed
```

For computation:

```text
hypothesis
→ executable artifact
→ frozen evaluator
→ verified registry
→ interpretation
```

For literature:

```text
paper
→ evidence packet
→ source-support verifier
→ claim
```

# 86. Truth-boundary architecture — update after Scholar Loop

Different evidence modalities need distinct validators:

| Evidence modality | Truth boundary |
|---|---|
| computational metric | frozen deterministic evaluator |
| source existence/hash | deterministic software |
| quote/locator integrity | deterministic software |
| claim supported by source | independent semantic verifier |
| mechanism defensibility | hostile scientific reviewer |
| final numeric prose | registry grounding audit |

### Principle
> **There is no single universal Reviewer; each truth-producing transition needs the cheapest validator capable of establishing its guarantee.**

# 87. Memory architecture — update after Scholar Loop

```text
DURABLE STATE
  evidence ledger
  claim store
  experiment ledger
  verified registry
  failed ideas
  skills/lessons
        ↓
RELEVANCE / DECAY / RETRIEVAL
        ↓
small task-specific context
```

# 88. Cumulative pattern ledger — update after Scholar Loop

| Pattern | Cumulative state after Scholar Loop |
|---|---|
| Stateless ephemeral workers | **VERY STRONG / ADOPT CANDIDATE** |
| Structured agent I/O | **VERY STRONG** |
| Producer ≠ validator | **VERY STRONG / ADOPT CANDIDATE** |
| Validate artifact, not producer narrative | **VERY STRONG** |
| Per-modality truth boundaries | **VERY STRONG** |
| Cheap-before-expensive validation | **VERY STRONG / ADOPT CANDIDATE** |
| Multi-fidelity evaluation | **STRONGER** |
| Persistent experiment ledger | **STRONGER** |
| Verified numeric registry | **VERY STRONG** |
| Numeric grounding audit | **VERY STRONG** |
| Debate as selection only | **VERY STRONG distinction** |
| Ephemeral specialization | **VERY STRONG** |
| Narrow role-specific context | **VERY STRONG** |
| Reflection→skill memory | **STRONGER / BENCHMARK** |
| Skill relevance/decay | **VERY STRONG** |
| Skill memory ≠ executable capability | **STRONGER distinction** |
| Deterministic governor | **VERY STRONG** |
| Plateau detection software + interpretation agentic | **STRONGER** |
| Parallelize independent expensive work units | **STRONGER** |
| Retrieval degradation explicit | **VERY STRONG requirement** |
| Source string as evidence | **REJECT** |
| Abstract summary as corpus evidence | **REJECT** |
| Failure-preserving experiment state | **VERY STRONG** |

# 89. New open questions after Scholar Loop

1. Can a simple `verified fact registry` improve literature quantitative grounding without adding too much schema?
2. Which Reader transitions deserve deterministic validation versus independent semantic verification?
3. Does multi-fidelity review improve quality/cost versus one fresh reviewer?
4. Are Reflector-derived skills helpful for Reader performance, or do they create stale cognitive bias?
5. What skill decay/relevance policy maximizes scientific freshness?
6. Should plateau/convergence trigger synthesis or new search automatically?

# 90. Current top Scientist takeaways after eleven Tier-1 reviews

1. Keep workers stateless/ephemeral whenever possible.
2. Persist scientific state outside worker context.
3. Require strict structured outputs at agent boundaries.
4. Never let the producer self-certify a truth-producing result.
5. Validate the underlying artifact/source/result rather than producer prose.
6. Define separate truth boundaries for literature, computation and synthesis.
7. Use the cheapest reliable validator first.
8. Escalate expensive review only for risk/uncertainty.
9. Preserve verified quantitative facts separately from narrative interpretation.
10. Ground all computational numbers against measured registry values.
11. Keep debate/critics as selection mechanisms, not evidence truth.
12. Keep specialist modes ephemeral and narrowly contextualized.
13. Keep memory bounded through relevance/decay rather than loading everything.
14. Separate learned skills/procedures from executable capabilities.
15. Keep budgets, rounds and hard stopping criteria deterministic.
16. Detect plateau mechanically; interpret/pivot scientifically.
17. Parallelize naturally independent work units, not every cognitive step.
18. Make retrieval/capability degradation explicit.
19. Never treat a source identifier/string as sufficient evidence.
20. Keep abstract-level compression confined to discovery mode.
21. Make literature evidence persistence as rigorous as computational evidence persistence.
22. Preserve failures as typed durable state.
23. Use stateless-worker lifecycle as substrate for the future General Scientist Pool.
24. Keep corpus completeness/task ownership deterministic.
25. Continue broad census now; final LEGEND changes remain surgical and ablation-tested.


# 91. Review 12 — ResearchOS

Analysed repository: `arnavbathla/ai-scientist` (`ResearchOS`)

## 91.1 New useful ideas for the LEGEND Scientists

### A. Deterministic Supervisor over durable scientific state

ResearchOS uses a deterministic Supervisor that chooses the next stage based on the persisted state.

Pattern:

```text
durable state
→ deterministic next action
→ bounded agent task
→ verifier
→ checkpoint
→ repeat
```

This is very strong for LEGEND because it separates:

- scientific reasoning;
- lifecycle/orchestration.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### B. Durable run/task/event/checkpoint model

PostgreSQL keeps:

- run;
- session;
- tasks;
- memories;
- checkpoints;
- events;
- sources;
- hypotheses;
- evidence;
- debates;
- rankings;
- final report.

This reinforces:

> **scientific state should survive worker death and not depend on conversation context.**

**State:** VERY STRONG.

---

### C. Redis lock + heartbeat + stale recovery

ResearchOS implements:

```text
one run owner
heartbeat
stale detection
requeue
```

For LEGEND:

- worker liveness;
- duplicate execution;
- stale recovery;

must be software.

**State:** VERY STRONG / ADOPT runtime pattern.

---

### D. Run-level scaling ≠ corpus-level Scientist scaling

BullMQ can scale independent runs, but does not create a ScientistPool inside a single run.

This distinction is very useful:

> **runtime worker concurrency does not imply scientific work-unit parallelism.**

**State:** VERY STRONG distinction.

---

### E. Strong run-level state model can be reused for paper-task state

`AgentTask` ha status, priority, parent relation.

The repo does not implement paper claiming, but demonstrates a base that could be adapted to:

```text
READY
CLAIMED
RUNNING
COMPLETE
FAILED
STALE
```

**State:** STRONGER / BUILD candidate.

---

### F. Hypothesis as first-class structured object

ResearchOS has one of the richest representations of hypothesis in the corpus:

- title;
- summary;
- mechanism;
- novelty rationale;
- testability;
- proposed experiment;
- risk;
- confidence/novelty/feasibility/impact/evidence scores;
- parentHypothesisIds;
- status.

This reinforces:

> **hypotheses should be durable objects with lineage, not only prose.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### G. Hypothesis lineage

`parentHypothesisIds` makes evolution/combination explicit.

For LEGEND:

```text
HYPOTHESIS
→ derived_from
→ revised_from
→ supersedes
```

can be very useful.

**State:** STRONGER.

---

### H. SupportType is useful but insufficient alone

ResearchOS uses:

- supports;
- contradicts;
- mixed;
- background;
- unsupported.

This reinforces the polarity model already seen in DisMech.

But the epistemic type of the content is missing.

Therefore:

> **support relation and epistemic type are orthogonal.**

**State:** VERY STRONG distinction.

---

### I. Pairwise scientific ranking + deterministic Elo

Pattern:

```text
pairwise model judgment
→ deterministic Elo aggregation
```

This can be useful for prioritisation of hypotheses.

It is not evidence verification.

**State:** STRONGER / BENCHMARK.

---

### J. Ranking should remain downstream of evidence quality

ResearchOS ranks hypotheses on summaries/mechanisms, not on full raw evidence.

For LEGEND:

> **do not rank weakly grounded objects with high confidence merely because ranking is structured.**

**State:** STRONGER requirement.

---

### K. Reflection / Proximity / Evolution are task profiles, not permanent actors

This repo confirms again:

- critique;
- clustering;
- evolution;
- synthesis;

can be ephemeral task modes.

**State:** VERY STRONG.

---

### L. DomainRetrievalAgent is really a tool service

ChEMBL, UniProt, AlphaFold retrieval do not require a Scientist identity.

This is a very clear example of avoidable over-agentization.

**State:** REJECT permanent retrieval agent.

---

### M. Structured DB state + Markdown/JSON projection

FinalReport keeps JSON + Markdown.

This reinforces a useful pattern:

> **canonical machine-readable state + human-readable projection.**

**State:** STRONGER.

---

### N. DB durability ≠ portable scientific state

If you clone the repo without the DB you lose all the science produced.

Therefore:

> **durability and portability are separate guarantees.**

For LEGEND export/snapshot/versioning is needed.

**State:** VERY STRONG distinction.

---

### O. Same-run continuation is real

`appendRunMessage()` can reopen a terminal run while keeping all the state.

This is a good pattern for:

- follow-up;
- new constraints;
- targeted continuation.

**State:** STRONGER.

---

### P. Continuation ≠ incremental scientific dependency update

There is no:

```text
new paper
→ affected claims
→ reopen mechanisms
```

So manual continuation and delta-aware science remain distinct.

**State:** VERY STRONG distinction.

---

### Q. Memory compaction with preserved identifiers

After many events, ResearchOS compresses older state while keeping essential IDs.

This is useful:

> **compress narrative/event history while preserving addressable scientific objects.**

**State:** STRONGER / ADOPT CANDIDATE.

---

### R. Bounded active context over large durable state

`buildContextBlock` uses importance/recentness with a char budget.

This converges strongly with ATHENA/ARA/Scholar Loop.

**State:** VERY STRONG.

---

### S. Skills injected globally can create prompt bloat

DB-backed Skills are injected into the model-agent prompts.

This highlights a potential anti-pattern:

> **capability/procedure library should not be globally injected by default.**

Better lazy/selective retrieval.

**State:** WEAKER global Skill injection.

---

### T. Operational failure visibility is strong

ResearchOS persists:

- model-agent failure;
- worker crash;
- source API failure;
- ranking failure;
- budget exhaustion.

This is a good pattern.

**State:** VERY STRONG.

---

### U. Scientific omission can still look successful

Despite the strong runtime, what is missing is:

- bounded corpus;
- full text;
- figures;
- exact quote;
- completeness.

Therefore:

> **runtime success can still conceal scientific incompleteness.**

Convergence by now absolute.

**State:** VERY STRONG.

---

### V. “Exact-ish quote” is an anti-pattern

VerificationAgent produces model-generated quotes without exact-match.

For LEGEND:

> **never call a quote exact unless software reopens and matches it.**

**State:** REJECT.

---

### W. Structural verifier ≠ scientific verifier

The task verifier checks for the presence of Evidence rows, not semantic correctness.

This is a very clear example of:

```text
output exists
≠
output is scientifically valid
```

**State:** VERY STRONG distinction.

---

### X. Completion floors are useful but must measure the right denominator

ResearchOS uses min floors:
- ≥3 hypotheses;
- evidence exists;
- ranking exists;
- evolution exists.

But none of these proves corpus coverage.

For LEGEND:

> **completion gates must be tied to declared scientific denominator, not only stage outputs.**

**State:** VERY STRONG / ADOPT principle.

---

### Y. Context efficiency should happen after extraction, not before inspection

ResearchOS saves tokens by selecting/truncating sources before the model reads them.

For corpus mode this is scientifically dangerous.

Principle:

> **compress after per-paper evidence extraction, not before full assigned-paper inspection.**

**State:** VERY STRONG.

---

### Z. Durable hypothesis loop can sit downstream of deep readers

The native loop:

```text
Generation
→ Reflection
→ Proximity
→ Verification
→ Ranking
→ Evolution
→ MetaReview
```

could be reused **after**:

```text
full paper
→ EvidencePacket
```

This is one of the best architectural implications of the review.

**State:** STRONGER / ADOPT CANDIDATE.

---

## 91.2 What ResearchOS weakens or leaves unresolved

### Specialist pipeline as corpus architecture
**WEAKER / reject as exhaustive Reader topology.**

### Run-level concurrency as ScientistPool
**REJECT equivalence.**

### Global Skill injection
**WEAKER / likely simplify.**

### Exact-ish quote
**REJECT.**

### Completion based on output counts
**REJECT as corpus completeness.**

### Database-only persistence as portability
**INSUFFICIENT.**

# 92. Update of the incremental design after twelve reviews

```text
CORPUS / SCIENTIFIC STATE STORE
        │
        ├── sources
        ├── tasks
        ├── evidence
        ├── hypotheses
        ├── reviews
        ├── rankings
        └── events/checkpoints
        │
        ▼
DETERMINISTIC SUPERVISOR
        │
        ▼
NEXT READY SCIENTIFIC TASK
        │
        ▼
EPHEMERAL SCIENTIST / SPECIALIST MODE
        │
        ▼
STRUCTURED OUTPUT
        │
        ▼
DETERMINISTIC VERIFICATION
        │
        ▼
SELECTIVE SEMANTIC REVIEW
        │
        ▼
PERSIST + CHECKPOINT
```

# 93. Completion architecture — update after ResearchOS

Completion must separate:

```text
PROCESS COMPLETION
all required stages ran
```

from:

```text
CORPUS COMPLETION
all expected papers/surfaces accounted for
```

from:

```text
SCIENTIFIC SUFFICIENCY
enough evidence to support current conclusion
```

These are distinct states.

**State:** VERY STRONG / ADOPT CANDIDATE.

# 94. Scientific state portability — update

ResearchOS demonstrates that:

```text
durable DB
≠
portable science
```

Target LEGEND should support at least:

```text
EXPORT / SNAPSHOT
source identities
evidence
claims
hypotheses
reviews
events needed for reproducibility
```

without requiring the original runtime DB instance.

# 95. Cumulative pattern ledger — update after ResearchOS

| Pattern | Cumulative state after ResearchOS |
|---|---|
| Deterministic Supervisor | **VERY STRONG / ADOPT CANDIDATE** |
| Durable task/event/checkpoint model | **VERY STRONG** |
| Lock/heartbeat/stale recovery | **VERY STRONG** |
| Run concurrency ≠ Scientist concurrency | **VERY STRONG distinction** |
| Paper-level READY/CLAIMED state | **BUILD candidate / critical at scale** |
| Structured Hypothesis object | **VERY STRONG / ADOPT CANDIDATE** |
| Hypothesis lineage | **STRONGER** |
| Support polarity | **VERY STRONG** |
| Support polarity ≠ epistemic type | **VERY STRONG distinction** |
| Pairwise judgment + Elo | **STRONGER / BENCHMARK** |
| Ephemeral task profiles | **VERY STRONG** |
| Retrieval agents as tools/services | **REJECT permanent actor** |
| Machine-readable canonical + human projection | **STRONGER** |
| Durability ≠ portability | **VERY STRONG requirement** |
| Same-run continuation | **STRONGER** |
| Continuation ≠ delta-aware update | **VERY STRONG distinction** |
| Memory compaction preserving IDs | **STRONGER / ADOPT CANDIDATE** |
| Small active context over durable state | **VERY STRONG** |
| Global Skill injection | **WEAKER / simplify** |
| Operational failure visibility | **VERY STRONG** |
| Runtime success ≠ scientific completeness | **VERY STRONG** |
| Model-generated exact-ish quote | **REJECT** |
| Structural verifier ≠ semantic verifier | **VERY STRONG distinction** |
| Completion floors | **KEEP process-level only** |
| Completion tied to corpus denominator | **VERY STRONG requirement** |
| Compress after extraction, not before inspection | **VERY STRONG** |
| Hypothesis loop downstream of evidence packets | **STRONGER / ADOPT candidate** |

# 96. New open questions after ResearchOS

1. How much of the Supervisor/state model is worth reusing versus an even smaller kernel?
2. Which minimal subset of task/event/checkpoint tables does LEGEND really need?
3. Does hypothesis lineage increase scientific utility or only auditability?
4. Does pairwise Elo ranking really improve the selection of hypotheses compared with direct scoring?
5. Which state export format makes the science portable without duplicating the DB?
6. Which Skills must be lazy-loaded and which zero-shot in the General Scientist?
7. Completion should stop on corpus coverage, scientific sufficiency, budget, or a combination?

# 97. Current top Scientist takeaways after twelve Tier-1 reviews

1. Keep scientific workers ephemeral.
2. Keep scientific state durable outside the model.
3. Use a deterministic Supervisor for lifecycle sequencing.
4. Keep task/event/checkpoint state machine-verifiable.
5. Keep lock, heartbeat, stale detection and recovery in software.
6. Do not confuse run-level worker scaling with ScientistPool scaling.
7. Make paper/source tasks explicit and claimable.
8. Keep hypotheses as durable structured objects.
9. Preserve hypothesis lineage where it helps audit/revision.
10. Keep evidence polarity separate from epistemic type.
11. Treat pairwise ranking as prioritization, not truth.
12. Keep specialist phases as task profiles, not permanent identities.
13. Convert retrieval/database “agents” into tools/services where possible.
14. Keep canonical machine state separable from human-readable reports.
15. Make durable scientific state portable/exportable.
16. Distinguish continuation from delta-aware incremental science.
17. Compact context while preserving addressable scientific IDs.
18. Load Skills/procedures selectively, not globally.
19. Preserve explicit operational failures.
20. Remember that operational success does not imply scientific completeness.
21. Never accept model-generated “exact-ish” quotes as exact evidence.
22. Keep structural verification separate from semantic scientific verification.
23. Separate process completion, corpus completion and scientific sufficiency.
24. Compress after evidence extraction, not before assigned-paper inspection.
25. Reuse strong hypothesis-generation/reflection/ranking loops only downstream of auditable full-text evidence.


# 98. Review 13 — llm4xray

Analysed repository: `zhantaochen/llm4xray`

## 98.1 New useful ideas for the LEGEND Scientists

### A. One strong Scientist owns a bounded local scientific loop

The strongest pattern of `llm4xray` is extremely simple:

```text
bounded scientific objective
→ Scientist observes
→ Scientist selects a tool
→ tool changes/measures world state
→ Scientist interprets
→ Scientist replans
→ repeat
```

There is no manager that microroutes every step.

For LEGEND:
> **a General Scientist should be able to locally own a bounded task end-to-end, within guardrails and authorised capabilities.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### B. Tool-first specialization

`llm4xray` does not create:

- Fitting Scientist;
- Crystallography Scientist;
- Motor Scientist;
- Image Scientist.

It uses deterministic tools.

This is one of the clearest confirmations of the principle:

> **if a specialized need can be solved by deterministic capability, call the tool instead of spawning another Scientist.**

**State:** VERY STRONG.

---

### C. Specialist identity encoded by prompt + capability bundle + environment

The “AI X-ray Scientist” is specialised through:

- domain prompt;
- tool vocabulary;
- experiment state;
- multimodal observations;
- simulator/live backend.

Not through a permanent identity.

For LEGEND this reinforces:
> **specialization can be task/profile/tool-driven rather than actor-driven.**

**State:** VERY STRONG.

---

### D. External scientific state queried on demand

The model does not receive the whole world serialised in the prompt.

It asks:

- scan;
- detector image;
- motor state;
- log;
- recent file;

when it needs it.

For LEGEND:
> **scientific state should live externally and be progressively disclosed to the Scientist.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### E. Progressive disclosure of world state

`llm4xray` is an excellent example of a small active context:

```text
current task
+ only requested scientific observation
```

instead of:

```text
all possible state
```

This converges with ATHENA, ARA, Scholar Loop and ResearchOS.

**State:** VERY STRONG.

---

### F. Virtual-first scientific development

The repo uses a virtual beamline/simulator before real deployment.

Generalisable pattern when a model/simulator exists:

```text
safe/cheap virtual environment
→ benchmark/reliability testing
→ live backend
```

For LEGEND:
- computational simulations;
- synthetic benchmark corpora;
- controlled scientific test harnesses;

can be used before real high-cost operations.

**State:** STRONGER / ADOPT CANDIDATE where applicable.

---

### G. Stable scientific interface across simulator/live backend

The same reasoning loop can move:

```text
virtual backend
↔
real beamline backend
```

behind similar capabilities.

This reinforces:
> **scientific reasoning contract should be backend-portable where possible.**

**State:** STRONGER.

---

### H. Hidden truth evaluator

In the simulator there is ground truth separate from the model belief.

The system can measure:

- alignment error;
- lattice error.

This is extremely important for benchmarking scientific agents.

For LEGEND:
> **when synthetic/known-truth tasks exist, evaluator truth must remain independent from producer reasoning.**

**State:** VERY STRONG / ADOPT BENCHMARK PATTERN.

---

### I. Repeated independent trajectories

The publication evaluates independent runs under perturbations.

This reinforces a principle that can become central in the Reader benchmarks:

```text
same scientific task
→ repeated independent trajectories
→ variance / success / failure distribution
```

A single good run is not enough.

**State:** VERY STRONG.

---

### J. Perturbation testing

The benchmarks introduce:

- random offsets;
- wrong nominal parameters;
- harder multi-grain conditions;
- reduced reasoning budget.

This is an excellent pattern for LEGEND benchmarks:

> **test robustness by changing the scientific conditions, not only by repeating the same clean task.**

**State:** VERY STRONG / ADOPT BENCHMARK PATTERN.

---

### K. Multimodal scientific observation

The Scientist works with:

- detector images;
- scan plots;
- state/logs.

This reinforces:
> **scientific evidence is not text-only; Reader architecture must treat images/figures/tables as first-class evidence.**

**State:** VERY STRONG.

---

### L. Prompt SOP is useful but insufficient for critical invariants

The long prompt encodes important procedures:

- inspect image;
- capture full peak;
- account for offsets;
- avoid implausible lattice changes.

But many are not machine-enforced.

For LEGEND:
> **expert procedure may live in prompt, but load-bearing invariants should move into software when checkable.**

**State:** VERY STRONG.

---

### M. One-agent simplicity avoids orchestration overhead

The repo does not have:
- planner chain;
- recursive agents;
- reviewers;
- role explosion.

The advantage is:
> **very low coordination overhead.**

For LEGEND this is an important reminder:
> **do not add an agent boundary unless it creates an independent scientific guarantee.**

**State:** VERY STRONG.

---

### N. No subagent delegation can be a strength

When computation is needed:
→ tool.

When observation is needed:
→ tool.

So the system avoids recursive branch explosion.

For LEGEND:
> **agent→agent delegation should be reserved for genuinely independent scientific judgment, not computational subroutines.**

**State:** VERY STRONG.

---

### O. Experimental closed-loop science

Pattern:

```text
goal
→ action
→ observation
→ interpretation
→ updated belief
→ next action
```

This is one of the most genuine scientific loops in the corpus.

For LEGEND it can be used downstream of the literature:

```text
literature-derived hypothesis
→ computation/experiment
→ result
→ interpretation
→ hypothesis update
```

**State:** VERY STRONG.

---

### P. Raw deterministic computation vs interpretation

The repo separates:
- simulation;
- fitting;
- motor state;
- lattice calculation;

from:
- scientific interpretation.

This converges strongly with Medea, Robin, CORAL, Scholar Loop.

**State:** VERY STRONG.

---

### Q. Producer vs outcome evaluator separation

The LLM produces the experimental state; deterministic metrics measure the result.

This is a strong form of:
> **producer ≠ evaluator**

but only outcome-level.

**State:** STRONGER.

---

### R. Evaluator capability isolation is weak

`reveal_true_offsets()` and the evaluator methods are in the same experiment object, callable via generic method dispatch.

So benchmark blindness is not hard-enforced.

For the LEGEND benchmark harness:
> **ground truth/evaluator capabilities must not be reachable by the producer.**

**State:** VERY STRONG / HARDEN.

---

### S. Generic `execute_code()` as normal bus is dangerous

Great flexibility, but a very bad authority boundary.

For LEGEND:
> **use restricted typed scientific capabilities, not unrestricted generic code execution as the default interface.**

**State:** REJECT as default scientific bus.

---

### T. Generic `call_method()` should be narrowed

Same problem:
- dynamic convenience;
- weak capability isolation.

Better:
```text
typed capability
declared input/output
permissions
health
```

**State:** STRONGER / HARDEN.

---

### U. Process-local session state is an anti-pattern for durable science

`sessions = {}` means that process death erases the working world state.

For LEGEND:
> **scientific state must survive runtime death.**

**State:** REJECT process-local canonical state.

---

### V. Local scientific autonomy can coexist with deterministic infrastructure

`llm4xray` demonstrates that the Scientist can be kept autonomous without making it manage:

- simulator physics;
- fitting math;
- environment mechanics.

This directly supports our goal:
> **scientifically free Scientist, mechanically strong harness.**

**State:** VERY STRONG.

---

### W. Sequential dependence should not be parallelized blindly

In the beamline loop every action depends on the previous observation.

This is a reminder that:
> **not all science should be parallelized just because parallelism is available.**

For LEGEND:
- paper reads can fan out;
- path-dependent local experiment loops often cannot.

**State:** STRONGER.

---

### X. Scientific unit type determines parallelism strategy

`llm4xray` clarifies three cases:

```text
independent papers
→ horizontal pool

one path-dependent experiment
→ mostly sequential local loop

independent benchmark trajectories
→ replicated parallel runs
```

**State:** VERY STRONG distinction.

---

### Y. On-demand evidence access is more important than global context

For a future Reader:
```text
Scientist receives bounded task
→ asks for exact source surfaces when needed
```

instead of loading the entire corpus.

**State:** VERY STRONG.

---

### Z. Architecture value may come more from scientific substrate than agent wrapper

The publication itself does not introduce a new agent algorithm.

The value derives largely from:
- simulator;
- scientific tools;
- multimodal observations;
- evaluator.

For LEGEND:
> **benchmark the harness/substrate, not only the prompt/persona architecture.**

**State:** VERY STRONG.

---

## 98.2 What llm4xray weakens or leaves unresolved

### Multi-agent hierarchy
Not necessary for its scientific success.

**State:** WEAKER / likely reject as default.

### Permanent specialists
Not supported.

**State:** WEAKER.

### Agent delegation for calculations
Strongly weakened.

**State:** REJECT.

### Process-local scientific memory
**REJECT.**

### Prompt-only critical scientific invariants
**WEAKER / harden where deterministic.**

### Generic unrestricted execution surface
**REJECT as production default.**

### Literature/corpus capabilities
Practically absent; the repo does not directly inform:
- evidence packet;
- corpus completeness;
- literature review.

**State:** NO SUPPORT / do not infer.

# 99. Update of the incremental design after thirteen reviews

```text
GLOBAL SCIENTIFIC RUNTIME
        │
        ├── deterministic task allocation
        ├── persistent state
        ├── capability registry
        ├── capability health
        ├── retries/recovery
        └── review routing
        │
        ▼
BOUNDED SCIENTIFIC TASK
        │
        ▼
ONE GENERAL SCIENTIST
        │
        ├── observes
        ├── reasons
        ├── selects tool
        ├── interprets
        └── replans
        │
        ▼
TYPED SCIENTIFIC CAPABILITIES
        │
        ├── retrieval
        ├── parsing
        ├── computation
        ├── statistics
        ├── simulation
        └── multimodal evidence
        │
        ▼
STRUCTURED RESULT
        │
        ▼
INDEPENDENT EVALUATOR / REVIEW
```

# 100. Parallelism architecture — update after llm4xray

```text
INDEPENDENT CORPUS UNITS
→ ScientistPool(N)

PATH-DEPENDENT LOCAL SCIENCE
→ one Scientist closed loop

RELIABILITY BENCHMARK
→ repeated independent trajectories
```

This three-way distinction should remain explicit.

# 101. Benchmark architecture — update after llm4xray

Potential LEGEND Reader benchmark:

```text
same paper/task
→ repeated independent Scientist runs
→ perturb:
   - context budget
   - model
   - tool availability
   - missing figure
   - misleading abstract
   - contradictory supplement
→ hidden/gold evaluator
→ measure robustness
```

Important metrics:
- scientific recall;
- false positive claims;
- contradiction detection;
- figure/supplement recovery;
- hypothesis diversity;
- run-to-run variance;
- tool-call cost;
- context sensitivity.

# 102. Capability architecture — update after llm4xray

Target:

```text
Scientist
   ↓
typed capability interface
   ↓
deterministic scientific substrate
   ↓
observation/result
```

Avoid:

```text
Scientist
   ↓
unrestricted execute_code/call_method
```

except sandboxed experimental contexts.

# 103. Cumulative pattern ledger — update after llm4xray

| Pattern | Cumulative state after llm4xray |
|---|---|
| One strong Scientist owns bounded local loop | **VERY STRONG / ADOPT CANDIDATE** |
| Tool-first specialization | **VERY STRONG** |
| Specialization by prompt+capability+environment | **VERY STRONG** |
| External scientific state queried on demand | **VERY STRONG / ADOPT CANDIDATE** |
| Progressive disclosure | **VERY STRONG** |
| Virtual-first development | **STRONGER where applicable** |
| Simulator/live backend parity | **STRONGER** |
| Hidden-truth evaluator | **VERY STRONG benchmark primitive** |
| Repeated independent trajectories | **VERY STRONG** |
| Perturbation testing | **VERY STRONG benchmark primitive** |
| Multimodal scientific evidence | **VERY STRONG** |
| Prompt SOP | **KEEP but harden critical checks** |
| Agent hierarchy | **WEAKER as default** |
| Agent delegation for deterministic operations | **REJECT** |
| Experimental closed loop | **VERY STRONG** |
| Raw computation ≠ interpretation | **VERY STRONG** |
| Producer ≠ outcome evaluator | **STRONGER** |
| Evaluator reachable by producer | **REJECT / harden** |
| Generic execute_code as default bus | **REJECT** |
| Generic unrestricted call_method | **HARDEN/NARROW** |
| Process-local canonical state | **REJECT** |
| Sequential dependency-aware execution | **STRONGER** |
| Unit-type-specific parallelism | **VERY STRONG** |
| Harness/substrate benchmark | **VERY STRONG** |
| Corpus/full-text/provenance architecture | **NO SUPPORT from repo** |

# 104. New open questions after llm4xray

1. How much of Reader performance comes from model intelligence vs evidence/tool substrate?
2. Can a single strong General Scientist with excellent tools outperform multi-agent Reader topologies?
3. Which Reader tasks are truly path-dependent and should remain single-loop?
4. What perturbation suite best measures robustness of scientific reading?
5. Can simulator-style hidden truth be created for literature benchmarks using synthetic/annotated corpora?
6. How should evaluator capabilities be isolated so producer cannot access gold truth?
7. Which domain SOP rules deserve deterministic enforcement versus prompt guidance?
8. What is the minimum typed capability boundary that preserves flexibility without unrestricted execution?

# 105. Current top Scientist takeaways after thirteen Tier-1 reviews

1. Keep one strong General Scientist capable of owning a bounded scientific task end-to-end.
2. Give it broad local autonomy inside deterministic system boundaries.
3. Use tools rather than specialist agents for deterministic scientific operations.
4. Encode specialization primarily through task/profile/capability bundles.
5. Keep external scientific state outside the model and retrieve it on demand.
6. Preserve progressive disclosure to keep context small.
7. Use simulator/virtual backends before expensive real operations where possible.
8. Keep scientific interfaces stable across virtual/live backends.
9. Use hidden-truth evaluators whenever known truth can be constructed.
10. Benchmark reliability using repeated independent trajectories.
11. Add controlled perturbations, not only clean repeated runs.
12. Treat multimodal evidence as first-class science.
13. Keep expert SOPs in prompt only where software cannot enforce the invariant.
14. Do not add agent boundaries that provide no independent scientific guarantee.
15. Reserve agent delegation for independent scientific judgment, not calculations.
16. Preserve adaptive experiment/computation loops downstream of literature-derived hypotheses.
17. Keep raw deterministic computation separate from interpretation.
18. Keep evaluator/gold capabilities inaccessible to producers.
19. Avoid unrestricted execute_code/call_method as default production interfaces.
20. Never keep canonical scientific state only in process memory.
21. Respect path dependence: not every scientific loop should be parallelized.
22. Distinguish corpus throughput, local path-dependent execution and benchmark replication.
23. Use on-demand exact evidence access rather than global corpus contexts.
24. Benchmark scientific substrate/harness separately from persona/model effects.
25. Continue the broad census; final LEGEND Reader should implement only the minimum ablation-proven subset.


# 106. Review 14 — AI-Scientist-v2

Analysed repository: `SakanaAI/AI-Scientist-v2`

## 106.1 New useful ideas for the LEGEND Scientists

### A. Ephemeral equivalent workers around durable scientific objects

The strongest pattern of AI-Scientist-v2 is:

```text
persistent task/result lineage
→ select bounded work units
→ ephemeral equivalent workers
→ structured result nodes
→ deterministic fan-in
```

The worker is not the durable scientific unit. These are:

- Node;
- Journal;
- stage;
- parent-child lineage.

For LEGEND:
> **Scientist identity should be disposable; scientific task/result identity should be durable.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### B. Horizontal parallelism with bounded equivalent workers

`ParallelAgent` uses `ProcessPoolExecutor(max_workers=N)` and equivalent workers.

This is one of the most concrete implementations of the pattern:

```text
ScientistPool(size=N)
```

even though the native task is an experiment-tree node and not a paper.

For LEGEND:
> **the mechanical pool pattern is reusable even if the scientific work unit changes from experiment node to paper/evidence task.**

**State:** VERY STRONG.

---

### C. N is deployment policy, not role semantics

`num_workers` is configurable and limited by the available GPUs.

This reinforces:
> **N should be runtime/deployment policy, not a semantic property of Scientist role.**

**State:** VERY STRONG.

---

### D. Bounded tree search

AI-Scientist-v2 avoids branch explosion with:

- `num_workers`;
- `num_drafts`;
- `max_debug_depth`;
- stage iteration ceilings;
- execution timeouts;
- `num_seeds`.

This is very important.

For LEGEND:
> **scientific branching may exist, but breadth/depth/budget must be explicit and bounded.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### E. Independent draft roots for diversity

Multiple draft roots allow exploration diversity without creating permanent teams.

For LEGEND this can inspire:

```text
high-value hypothesis task
→ K independent candidate trajectories
→ compare / retain diverse survivors
```

Not for every paper.

**State:** STRONGER / BENCHMARK.

---

### F. Selective replication after candidate importance is established

The best node is then subjected to multi-seed evaluation.

Pattern:

```text
many cheap candidates
→ select promising
→ replicate important candidate
```

For LEGEND:
> **redundancy should often be selective and importance-triggered, not universal.**

Applications:
- high-impact paper double read;
- major mechanistic claim;
- computational hypothesis.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### G. Real execution validates computational proposals

Generated Python is actually executed.

This strongly reinforces:

```text
proposed computation
≠
executed computation
```

For LEGEND:
> **computational claims should derive from actual execution artifacts, not LLM-described results.**

**State:** VERY STRONG.

---

### H. Raw result vs interpretation separated in persistent state

The system keeps:

- code;
- terminal output;
- `.npy`;
- metric;
- plot;

separately from:

- `analysis`;
- VLM interpretation;
- summaries.

This is a very strong scientific pattern.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### I. Node/Journal lineage

Parent-child lineage makes explicit how a scientific candidate evolves.

For LEGEND:
- hypothesis refinement;
- computation variants;
- alternative mechanism trajectories;

can use a similar lineage.

**State:** STRONGER.

---

### J. Centralized anti-duplication before parallel execution

Hyperparameter/ablation ideas are tracked centrally to avoid duplication.

For LEGEND:
> **dedup scientific work units before dispatching expensive workers.**

**State:** STRONGER / ADOPT CANDIDATE.

---

### K. Stage-local context

Workers receive:

- current task;
- stage;
- parent node;
- memory summary;
- relevant metric.

Not the whole global history.

This converges strongly with ATHENA, ARA, ResearchOS, Scholar Loop.

**State:** VERY STRONG.

---

### L. Hierarchical summaries reduce context burden

Journal summary + stage summaries + filtered writeup context are a form of hierarchical fan-in.

For LEGEND:
> **large corpus synthesis should operate on structured intermediate summaries/evidence packets, not raw whole-corpus context.**

**State:** VERY STRONG.

---

### M. VLM feedback on scientific plots

The repo uses a VLM to interpret experiment plots.

This reinforces:
> **visual scientific evidence should be independently inspectable by a vision-capable reasoning step.**

For the Reader:
- figures;
- panels;
- plots;

must be first-class.

**State:** VERY STRONG.

---

### N. PDF figure/caption review already exists—but only for generated manuscript

The repo shows a pattern that can be rewired:

```text
PDF
→ extract figures
→ VLM inspect
→ caption/reference review
```

For LEGEND it can become:
```text
source paper PDF
→ figure extraction
→ Scientist/VLM scientific interpretation
```

**State:** STRONGER / REUSE PATTERN, not native source evidence.

---

### O. Fresh manuscript reviewer

Final writer and reviewer are separate.

This reinforces:
> **fresh final review after synthesis is useful, but must reopen source evidence if the guarantee is evidence validity.**

**State:** STRONGER.

---

### P. Reviewer of prose ≠ evidence verifier

The repo makes this distinction very clear:

```text
generated manuscript
→ critic
```

is not equivalent to:

```text
claim
→ reopen original source
→ verify support
```

**State:** VERY STRONG distinction.

---

### Q. Producer≠validator is strongest in computation

Code producer:
→ actual Interpreter run.

Feedback/VLM:
→ separate evaluator paths.

This is much stronger than literature-side validation.

For LEGEND:
> **extend execution-backed truth boundaries to every modality where deterministic validation is possible.**

**State:** VERY STRONG.

---

### R. Fixed staged specialization does not imply permanent actor identity

Ideation, feedback, VLM, citations, writeup, review are task-scoped functions.

For LEGEND:
> **specialization should remain ephemeral unless persistent identity adds measurable scientific value.**

**State:** VERY STRONG.

---

### S. Parallel workers do not claim tasks from a durable queue

The manager centrally selects and `submit()`.

This is useful but not sufficient for corpus scale.

For LEGEND:
> **paper Scientist pool still needs atomic READY→CLAIMED semantics.**

**State:** STRONGER BUILD requirement.

---

### T. Central manager assignment may become fan-in bottleneck

The system has central Journal/manager selection.

A 500/5000 papers:
> **central selection/fan-in can saturate before worker pool.**

This converges with our bottleneck hypothesis.

**State:** VERY STRONG.

---

### U. Selective branch survival can erase minority science

Non-best branches can be:
- deprioritized;
- compressed;
- omitted from writeup.

For LEGEND:
> **negative/minority evidence must survive even if its producing trajectory loses ranking.**

**State:** VERY STRONG requirement.

---

### V. Citation search/abstract layer is discovery-only

Semantic Scholar provides abstract-level support.

For LEGEND:
> **abstract-level retrieval is excellent for discovery and novelty search, not for bounded corpus evidence.**

**State:** VERY STRONG distinction.

---

### W. Citation existence ≠ claim support

The repo can produce a polished manuscript + BibTeX, but without source-grounded verification.

This reinforces a convergence by now absolute.

**State:** VERY STRONG.

---

### X. Checkpoint writing is useful but restore semantics must be proven

`checkpoint.pkl` and `manager.pkl` are written.

But full fresh-process resume is not demonstrated in the trace.

For LEGEND:
> **checkpoint existence ≠ recovery guarantee.**

Need:
```text
kill process
→ fresh process
→ restore
→ same semantic state
```

**State:** VERY STRONG / BENCHMARK.

---

### Y. Run-directory persistence is durable but not canonical portability

Experiment artifacts survive on disk, but do not automatically become portable scientific state.

For LEGEND:
> **durable run folder should be exportable/replayable independently of local runtime.**

**State:** STRONGER.

---

### Z. Bounded delegation is preferable to recursive free-form agent trees

AI-Scientist-v2 has a delegated tree, but hard-bounded.

This is a good compromise:
> **allow bounded branch exploration only where the scientific search space benefits.**

**State:** VERY STRONG.

---

## 106.2 What AI-Scientist-v2 weakens or leaves unresolved

### Fixed worker count as scientific design
**REJECT.** N should remain parametric/deployment-controlled.

### Central manager assignment as large-corpus scheduler
**WEAKER at scale.**

### Abstract-level literature layer
**REJECT as corpus evidence.**

### Manuscript review as evidence verification
**REJECT equivalence.**

### Unrestricted generated code under normal OS authority
**REJECT as production default; sandbox required.**

### Best-path-only memory
**WEAKER; minority/negative trajectories must persist.**

# 107. Update of the incremental design after fourteen reviews

```text
DURABLE SCIENTIFIC TASK STORE
        │
        ├── task id
        ├── parent/lineage
        ├── priority
        ├── state
        └── output pointer
        │
        ▼
READY TASK QUEUE
        │
        ▼
EPHEMERAL GENERAL SCIENTIST POOL (N)
        │
        ├── equivalent workers
        ├── local context
        ├── bounded branch budget
        └── tools
        │
        ▼
STRUCTURED RESULT OBJECT
        │
        ├── evidence
        ├── raw execution
        ├── interpretation
        ├── uncertainty
        └── lineage
        │
        ▼
DETERMINISTIC FAN-IN / DEDUP
        │
        ▼
SELECTIVE REPLICATION / REVIEW
        │
        ▼
HIERARCHICAL SYNTHESIS
```

# 108. Replication architecture — update after AI-Scientist-v2

Three distinct redundancy regimes:

```text
A. exploration diversity
   multiple draft trajectories

B. robustness replication
   same promising candidate × multiple seeds/runs

C. independent scientific validation
   fresh reviewer / verifier
```

These must not be conflated.

# 109. Worker architecture — update

Target Scientist worker:

```text
ephemeral process/model instance
+
durable task ID
+
durable result object
+
optional parent lineage
```

No permanent Scientist name is scientifically required.

# 110. Cumulative pattern ledger — update after AI-Scientist-v2

| Pattern | Cumulative state after AI-Scientist-v2 |
|---|---|
| Ephemeral equivalent worker pool | **VERY STRONG / ADOPT CANDIDATE** |
| Durable work identity in task/result object | **VERY STRONG** |
| N as deployment policy | **VERY STRONG** |
| Bounded branch breadth/depth | **VERY STRONG / ADOPT CANDIDATE** |
| Independent draft roots | **STRONGER / BENCHMARK** |
| Selective replication after importance | **VERY STRONG / ADOPT CANDIDATE** |
| Real execution validates computation | **VERY STRONG** |
| Raw result ≠ interpretation | **VERY STRONG / ADOPT CANDIDATE** |
| Node/Journal lineage | **STRONGER** |
| Central anti-duplication | **STRONGER / ADOPT CANDIDATE** |
| Stage-local context | **VERY STRONG** |
| Hierarchical summaries | **VERY STRONG** |
| VLM scientific plot review | **VERY STRONG** |
| Source figure review pattern | **STRONGER / REWIRE candidate** |
| Fresh final reviewer | **STRONGER** |
| Reviewer prose ≠ evidence verifier | **VERY STRONG distinction** |
| Producer≠validator strongest via execution | **VERY STRONG** |
| Ephemeral specialization | **VERY STRONG** |
| Atomic dynamic claiming | **CRITICAL BUILD requirement** |
| Central fan-in bottleneck | **VERY STRONG scaling concern** |
| Minority evidence preservation | **VERY STRONG requirement** |
| Abstract-level discovery | **KEEP discovery only** |
| Citation existence ≠ source support | **VERY STRONG** |
| Checkpoint existence ≠ resume guarantee | **VERY STRONG / BENCHMARK** |
| Run-folder durability ≠ portability | **STRONGER requirement** |
| Bounded delegation | **VERY STRONG** |
| Recursive unbounded delegation | **REJECT** |
| Generated code without sandbox | **REJECT as production default** |

# 111. New open questions after AI-Scientist-v2

1. What is the optimal bounded branching policy for literature-derived hypothesis exploration?
2. Can `Node/Journal`-like lineage be simplified enough for claims/hypotheses without becoming heavy governance?
3. When should a high-impact paper/claim trigger selective replication?
4. Does independent draft diversity improve scientific novelty enough to justify extra cost?
5. How much central fan-in can one Synthesis Scientist handle before hierarchical sharding is required?
6. What checkpoint/recovery test should be mandatory before claiming resumability?
7. Can VLM figure-review logic materially improve Reader recall on source papers?
8. How should non-winning/minority branches be retained without flooding context?

# 112. Current top Scientist takeaways after fourteen Tier-1 reviews

1. Keep equivalent Scientist workers ephemeral.
2. Put durable identity in tasks/results, not worker names.
3. Make N a deployment/runtime policy.
4. Use bounded branch breadth/depth/timeout budgets.
5. Allow independent candidate trajectories only where diversity matters.
6. Replicate promising high-impact candidates selectively.
7. Require real execution for computational scientific claims.
8. Persist raw computation separately from interpretation.
9. Preserve parent/child lineage for evolvable scientific objects.
10. Deduplicate expensive work before parallel dispatch.
11. Keep worker context local and stage/task-specific.
12. Use hierarchical summaries/evidence packets for fan-in.
13. Treat visual scientific evidence as first-class.
14. Reuse VLM figure-review patterns on source figures, not just generated papers.
15. Keep final prose review separate from evidence verification.
16. Extend producer≠validator via deterministic execution wherever possible.
17. Keep specialist functions ephemeral.
18. Add atomic dynamic claiming for real corpus Scientist pools.
19. Treat central synthesis/fan-in as a likely scaling bottleneck.
20. Preserve minority/negative branches even when they lose ranking.
21. Keep abstract search strictly as discovery/novelty support.
22. Never equate citation existence with claim support.
23. Prove resume semantics by kill/restart tests, not checkpoint existence.
24. Keep durable run state portable/replayable.
25. Continue broad census now; final LEGEND Reader remains minimum-harness, ablation-driven and surgical.


# 113. Review 15 — OpenScientist

Analysed repository: `openscientist-io/openscientist`

## New Scientist patterns

### 1. One strong interchangeable General Scientist
Canonical OpenScientist runs one scientific producer per job, with tools, skills, persistent state and iterative hypothesis-driven work.

**State:** VERY STRONG / ADOPT CANDIDATE.

### 2. Skills-before-actors
Genomics, metabolomics, data science, structural biology, hypothesis generation, prioritization, result interpretation and stopping criteria are skills/tools around the same generalist rather than permanent scientific identities.

**State:** VERY STRONG.

### 3. Provider ≠ harness
`AbstractAgent`/factory separate scientific role from model/provider/runtime harness (Claude Code, Codex, OMP).

**State:** VERY STRONG / ADOPT CANDIDATE.

### 4. Persistent KnowledgeState
Hypotheses, findings, literature, analysis logs, iteration summaries, feedback and consensus survive outside conversation.

**State:** VERY STRONG.

### 5. Structured hypotheses and negative outcomes
Hypotheses have durable status such as pending/testing/supported/rejected.

**State:** VERY STRONG.

### 6. Evidence ≠ biological interpretation
Findings distinguish at least `evidence` from `biological_interpretation`.

**State:** STRONGER / ADOPT CANDIDATE.

### 7. Corpus transport ≠ corpus execution
OpenScientist can accept/copy all 50 files and persist metadata, but this does not create paper tasks, read receipts, or a completion denominator.

**State:** VERY STRONG distinction.

### 8. Document access ≠ deep-reading proof
PyMuPDF reading exists, but invocation is optional and there is no per-page/per-surface completion record.

**State:** VERY STRONG distinction.

### 9. 100k-character truncation is incompatible with exhaustive corpus mode
Truncation is disclosed but not automatically repaired/chunked.

**State:** REJECT for corpus completeness.

### 10. Parser quality must be explicit
No native OCR fallback means scanned/image PDFs can degrade while the job continues.

**State:** VERY STRONG requirement.

### 11. Figure/table/supplement access ≠ completeness
Selected surfaces can be inspected through tools/code, but there is no deterministic all-surface inventory/gate.

**State:** CRITICAL BUILD requirement.

### 12. Warning-only citation mismatch is unsafe
Abstract citation matching can return mismatch/unchecked while the finding remains admitted.

**State:** REJECT.

### 13. Literal citation matching remains useful as a cheap pre-gate
Exact/normalized abstract substring validation is a low-cost deterministic check, but not semantic evidence verification.

**State:** KEEP as mechanical pre-gate.

### 14. Same-agent synthesis is efficient but correlated
The same Discovery Agent reads, hypothesizes, interprets, records and synthesizes.

**State:** KEEP for low-risk/exploratory mode; not universal high-rigor validation.

### 15. Real computational loop
`hypothesis → code → isolated executor → raw output → interpretation → hypothesis update`.

**State:** VERY STRONG.

### 16. Raw computation ≠ interpretation
Code/output/plots/logs are separable from biological interpretation.

**State:** VERY STRONG / ADOPT CANDIDATE.

### 17. Dynamic skill lifecycle
`SkillSyncScheduler` supports startup/periodic sync, SHA cache, rate limits, persisted error state and forced sync.

**State:** VERY STRONG / ADOPT CANDIDATE.

### 18. Context reset with durable-state reconstruction
Scientific continuity can survive runtime/session reset because persisted state is re-injected.

**State:** VERY STRONG.

### 19. On-demand evidence access
Documents and PubMed are queried as needed rather than loading the whole corpus into context.

**State:** VERY STRONG, but Discovery-mode strength only unless paired with deterministic corpus tasks.

### 20. Whole-job concurrency ≠ ScientistPool
`max_concurrent` runs independent jobs, not multiple Scientists over one shared scientific task graph.

**State:** VERY STRONG distinction.

### 21. Honest restart cancellation
Stale running jobs are cancelled after service restart instead of being falsely called resumable.

**State:** VERY STRONG.

### 22. Persistence ≠ resumability
DB/files can survive while the active scientific process cannot resume.

**State:** VERY STRONG distinction.

### 23. Artifact freshness check
Report generation verifies a fresh artifact was actually written and retries boundedly.

**State:** STRONGER / ADOPT CANDIDATE.

### 24. Transcript normalization
Cross-harness runtime traces are normalized, useful for audit, Metacognition and benchmarking.

**State:** STRONGER / ADOPT CANDIDATE.

### 25. Report regeneration ≠ incremental scientific update
A completed job can regenerate a report from prior state, but there is no native `+5 papers → affected claims → selective reopen` loop.

**State:** VERY STRONG distinction.

## Patterns strengthened

- Generalist-first topology.
- Skills/tools before specialist actors.
- Persistent scientific state outside chat context.
- Provider/runtime neutrality.
- Real executable computation.
- On-demand context retrieval.
- Small active context over durable state.
- Explicit operational lifecycle and failure states.
- Permanent specialist identities are increasingly unjustified by evidence.

## Patterns weakened

- One-agent topology as a universal scaling solution.
- Warning-only grounding failures.
- Treating PDF access as proof of corpus coverage.
- Treating whole-job concurrency as intra-corpus parallelism.
- Treating persistence as resume semantics.
- Treating search-driven adaptive reading as exhaustive corpus processing.

## Scaling implications

### ~50 papers
A high-rigor minimal configuration could plausibly be:

```text
1–3 General Scientists
+ deterministic corpus completeness
+ exact evidence packets
+ selective fresh review
```

A Scientist pool helps latency but is not required to establish correctness.

### ~500 papers
Need:
- real ScientistPool;
- dynamic claiming;
- dedup/entity normalization;
- structured fan-in.

### ~5,000 papers
Need:
- hierarchical synthesis;
- delta-aware updates;
- sharded reducers/state;
- review routing;
- provider backpressure.

## Review implications

Canonical OpenScientist has no independent scientific reviewer. The best future pattern remains:

```text
cheap deterministic grounding
→ semantic evidence verifier for selected claims
→ hostile reviewer only for major/high-risk conclusions
```

## Evidence/provenance implications

OpenScientist's PMID + abstract-snippet linkage is useful but insufficient. The target remains:

```text
source ID/hash
+ exact evidence
+ precise locator
+ claim link
+ epistemic type
+ review status
```

## Context/token implications

OpenScientist strongly supports:
- on-demand source access;
- persistent state outside context;
- summary budgets;
- runtime reset.

But compression can hide minority/contradictory evidence unless it has already been promoted into durable structured scientific state.

## Changes to provisional design

```text
DETERMINISTIC CORPUS/TASK LAYER
        ↓
INTERCHANGEABLE GENERAL SCIENTIST
        ↓
SELECTIVELY LOADED SKILLS/TOOLS
        ↓
PERSISTENT SCIENTIFIC STATE
        ↓
RISK ROUTER
    low-risk → synthesize
    high-risk → fresh verifier/reviewer
        ↓
HIERARCHICAL SYNTHESIS
```

Key identity separation:

```text
ROLE ≠ SKILL ≠ TOOL ≠ MODEL ≠ HARNESS
```

Completeness states should not collapse:

```text
FILE PRESENT
≠ FILE PARSED
≠ FILE INSPECTED
≠ SCIENTIFICALLY CONSUMED
```

## New unresolved questions

1. At 50 papers, does 1 strong Scientist + deterministic completeness beat 3 parallel Scientists after cost normalization?
2. Which `KnowledgeState` fields improve scientific accuracy versus only auditability?
3. How much skill lifecycle machinery is actually necessary in LEGEND?
4. Should citation mismatch hard-block all findings or only load-bearing findings?
5. What is the minimum parser-completeness state needed to catch truncation/OCR/figure/supplement failure?
6. Does periodic context reset improve scientific freshness?
7. At what corpus size does single-agent synthesis materially lose minority evidence?
8. Which exact state must be exported for true cross-machine scientific portability?
9. Can OpenScientist-style whole-job state machinery be simplified into paper-task machinery?
10. Is report regeneration from durable state useful once canonical scientific state exists?

# 114. Cumulative Pattern Ledger — delta after OpenScientist

| Pattern | Cumulative state |
|---|---|
| One strong interchangeable General Scientist | **VERY STRONG / ADOPT CANDIDATE** |
| Skills-before-actors | **VERY STRONG** |
| Provider ≠ harness | **VERY STRONG / ADOPT CANDIDATE** |
| Runtime-neutral tool surface | **VERY STRONG** |
| Persistent scientific state outside conversation | **VERY STRONG** |
| Structured hypotheses | **VERY STRONG** |
| Evidence ≠ interpretation | **VERY STRONG** |
| Curator as permanent actor | **WEAKER / likely reject** |
| Corpus transport ≠ corpus execution | **VERY STRONG distinction** |
| Document access ≠ deep-reading proof | **VERY STRONG distinction** |
| Character truncation in corpus mode | **REJECT** |
| Parser quality/completeness state | **VERY STRONG requirement** |
| Figure/table/supplement completeness | **CRITICAL BUILD requirement** |
| Warning-only citation mismatch | **REJECT** |
| Literal citation match as early gate | **KEEP** |
| Literal match ≠ semantic support | **VERY STRONG distinction** |
| Same-agent synthesis | **KEEP low-risk mode only** |
| Independent scientific review on canonical main | **ABSENT** |
| Real computation loop | **VERY STRONG** |
| Raw computation ≠ interpretation | **VERY STRONG** |
| Isolated execution | **VERY STRONG** |
| Dynamic skill lifecycle | **VERY STRONG / ADOPT CANDIDATE** |
| Context reset from durable state | **VERY STRONG** |
| On-demand source access | **VERY STRONG but mode-dependent** |
| Context compression over durable objects | **VERY STRONG requirement** |
| Whole-job concurrency ≠ ScientistPool | **VERY STRONG distinction** |
| Honest restart cancellation | **VERY STRONG** |
| Persistence ≠ resumability | **VERY STRONG distinction** |
| Artifact freshness check | **STRONGER / ADOPT CANDIDATE** |
| Transcript normalization | **STRONGER / ADOPT CANDIDATE** |
| Report regeneration ≠ incremental science | **VERY STRONG distinction** |
| Small-scale topology ≠ large-scale topology | **VERY STRONG** |

# 115. Current top Scientist takeaways after fifteen Tier-1 reviews

1. Keep one broad interchangeable General Scientist contract.
2. Default specialization to skills/tools before new actors.
3. Keep role identity independent from provider/model/harness.
4. Keep scientific capabilities behind stable runtime-neutral interfaces.
5. Persist scientific state outside conversational memory.
6. Keep hypotheses and rejected outcomes as durable objects.
7. Separate evidence from biological interpretation.
8. Avoid permanent Curator identity unless benchmark proves value.
9. Distinguish corpus transport from corpus execution.
10. Distinguish document access from proof of deep reading.
11. Never allow untracked truncation in exhaustive corpus mode.
12. Make parser/OCR/surface completeness explicit.
13. Treat figures/tables/supplements as first-class expected source surfaces.
14. Use literal citation matching only as a cheap pre-gate.
15. Never admit load-bearing findings after failed grounding without an explicit unresolved state.
16. Keep same-agent synthesis for low-risk/exploratory work, not as universal validation.
17. Preserve real executable computation and raw-output logging.
18. Keep computation isolated from scientific interpretation.
19. Treat skill lifecycle/version/health as infrastructure, not Scientist cognition.
20. Allow context reset if durable scientific state can reconstruct continuity.
21. Keep source access on-demand, but pair it with deterministic corpus tasks in exhaustive mode.
22. Keep whole-job concurrency conceptually separate from ScientistPool scaling.
23. Be honest when restart means cancellation rather than resume.
24. Distinguish persistence, resumability and portability as separate guarantees.
25. Scale topology only when corpus size demands it; final LEGEND Reader remains minimum-harness and benchmark-driven.


# 121. Review 16 — BioDSA / DeepEvidence

Analysed repository: `RyanWangZf/BioDSA` — `DeepEvidence` component

## 121.1 New useful ideas for the LEGEND Scientists

### A. Breadth-vs-depth specialization
DeepEvidence implements two distinct scientific modes:

```text
BFRS/BFS = broad search
DFRS/DFS = deep search
```

This is a useful specialisation because it really changes the search strategy, not only the name of the role.

For LEGEND:
> **breadth/depth can be explicit task modes of an otherwise common Scientist contract.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### B. Focused delegation contract
The Orchestrator delegates through:

```text
search_target
+ selected knowledge bases
+ search/action budget
```

This produces a narrow, task-local child context.

For LEGEND:
> **subanalysis delegation should pass a narrow scientific objective and capability allowlist, not the whole global context.**

**State:** VERY STRONG.

---

### C. Bounded delegation
BFRS/DFRS are limited by round/action budgets.

This reinforces:
> **scientific delegation can remain useful without becoming recursive or unbounded.**

**State:** VERY STRONG.

---

### D. Ephemeral specialist modes, not permanent identities
BFRS/DFRS are temporary invocations and not persistent scientific actors.

**State:** VERY STRONG.

---

### E. Retrieval/tool substrate contributes much of the scientific power
PubMed/PMC/PubTator and the gene/disease/drug/target/pathway/compound/variant/trials databases represent a huge part of the scientific value.

For LEGEND:
> **benchmark retrieval/tool substrate separately from orchestration/persona quality.**

**State:** VERY STRONG.

---

### F. Tool-level parallelism ≠ Scientist-level parallelism
Some tools use batching/threading, but DeepEvidence itself remains substantially sequential.

This distinction is fundamental:

```text
parallel API retrieval
≠
parallel scientific reasoning workers
```

**State:** VERY STRONG distinction.

---

### G. Single sequential Orchestrator is a scientific throughput bottleneck
The native path is:

```text
Orchestrator
→ one BFRS or DFRS
→ return
→ Orchestrator
```

and `parallel_tool_calls=False`.

For 500/5000 papers:
> **the reasoning control path saturates before the retrieval substrate.**

**State:** VERY STRONG scaling concern.

---

### H. Search-driven deep research ≠ bounded corpus execution
DeepEvidence starts from a scientific question and searches for what it considers relevant.

It does not create:
- one task per supplied paper;
- 50/50 denominator;
- paper ownership/completion.

**State:** VERY STRONG distinction.

---

### I. Generic framework capability must not be credited to native workflow
BioDSA has `ReadPdfTool`/`ReadImageTool`, but DeepEvidence does not expose them in the inspected tool mapping.

This is an important methodological rule:
> **framework-level capability ≠ component-native capability unless wired into the actual execution trace.**

**State:** VERY STRONG benchmark discipline.

---

### J. Filtered passage retrieval is not full-paper reading
`FetchPaperContentTool` filters content on the basis of keywords/regex and returns local context.

It is efficient for search mode, but:
> **selected passages are not equivalent to exhaustive inspection.**

**State:** REJECT equivalence in corpus mode.

---

### K. Evidence graph is useful as derived research memory
The JSONL/BM25 graph allows:
- entity/relation memory;
- retrieval;
- within-run association.

This is useful as derived memory.

**State:** STRONGER / KEEP as derived layer.

---

### L. Evidence graph is too weak to be canonical scientific truth
Schema:

```text
Entity(name, entity_type, observations)
Relation(from_entity, to_entity, relation_type)
```

missing:
- mandatory provenance;
- exact locators;
- epistemic type;
- evidence strength;
- claim object;
- contradiction object.

For LEGEND:
> **a convenient research graph should not become canonical evidence state unless these guarantees are structural.**

**State:** REJECT as canonical truth.

---

### M. Prompt-only provenance is insufficient
The prompt asks for provenance, but the schema does not make it mandatory.

**State:** REJECT as guarantee.

---

### N. Default graph reset is good for isolated benchmarks, bad for continuous science
`go()` clears the graph cache by default.

This is useful for clean-run evaluation, but destructive for continuous knowledge accumulation.

For LEGEND:
> **fresh benchmark mode and persistent scientific-memory mode should be separate explicit policies.**

**State:** STRONGER distinction.

---

### O. Graph reuse ≠ incremental scientific update
Setting `clear_evidence_graph_cache=False` preserves memory, but does not produce:
- new-paper delta;
- impacted-claim analysis;
- structured reopen logic.

**State:** VERY STRONG distinction.

---

### P. Cross-study reasoning is strong, but provenance-bearing inference is weak
The Orchestrator can create sophisticated scientific links between sources.

But the inference does not become an object with mandatory support edges.

For LEGEND:
> **model-level cross-paper reasoning is valuable only if the resulting inference remains addressable to its evidence.**

**State:** VERY STRONG requirement.

---

### Q. SUPPORTS/REFUTES/INCONCLUSIVE relations are useful but not enough
The prompt encourages evidence-polarity relations.

This is useful and converges with DisMech/ResearchOS.

But polarity alone does not replace:
- evidence packet;
- epistemic type;
- source locator.

**State:** STRONGER.

---

### R. Static KB→tool mapping is simple and robust
DeepEvidence uses an explicit map between knowledge-base types and tool wrappers.

This is less flexible than ATHENA Tool_RAG but also more deterministically inspectable.

For LEGEND:
> **static registry + dynamic selection may be preferable to unconstrained semantic tool discovery for core biomedical capabilities.**

**State:** BENCHMARK / design option.

---

### S. Capability allowlist per task is useful
The Orchestrator/subagent receives selected knowledge bases.

This is a good compromise between:
- flexibility;
- reproducibility;
- capability sprawl.

**State:** STRONGER / ADOPT CANDIDATE.

---

### T. Code execution belongs to capability layer
The Python/R sandbox is tool substrate, not a Computational Scientist identity.

**State:** VERY STRONG.

---

### U. Token telemetry is first-class
DeepEvidence accumulates provider-reported input/output token usage also across subgraphs.

This is essential for our future ablation benchmark.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### V. Real token cost can be very high even for bounded deep research
The tutorial reported in the dossier shows ~150k tokens for a single example run.

Lesson:
> **scientific depth must be benchmarked against token-normalized yield, not only qualitative output quality.**

**State:** VERY STRONG.

---

### W. Concise child returns reduce context, but can lose provenance
BFRS/DFRS return compact branch summaries.

This is good for the parent context, but:
> **fan-in should ideally be structured evidence/results + concise synthesis, not only prose compression.**

**State:** VERY STRONG requirement.

---

### X. No independent evidence verifier
No actor reopens the source to validate claim→support.

**State:** ABSENT / selective layer still required.

---

### Y. No hostile reviewer
No fresh critic looks for overclaim, alternatives, missing controls, contradictions.

**State:** ABSENT / selective layer still required.

---

### Z. Sandbox degradation must not silently change guarantees
If the sandbox is missing/dies, code execution can fall back to local Python.

This improves resilience but changes the isolation guarantee.

For LEGEND:
> **capability degradation that changes safety/reproducibility must be explicit policy state.**

**State:** VERY STRONG / HARDEN.

---

### AA. Corrupted graph-line skip is a dangerous silent degradation
Invalid JSONL lines can be ignored by the loader.

For scientific state:
> **corrupt durable state must not silently disappear.**

**State:** REJECT.

---

### AB. Auto-created placeholder entity can mask data inconsistency
Relation targeting missing entity may create placeholder entity.

This is convenient, but canonical science should prefer explicit unresolved/inconsistent state.

**State:** HARDEN / BENCHMARK.

---

## 121.2 Patterns strengthened

- Generalist ownership of scientific question.
- Ephemeral specialist modes.
- Bounded local delegation.
- Narrow child context.
- Tools/services rather than permanent specialists.
- Retrieval substrate as independent architectural layer.
- Token telemetry as a first-class benchmark variable.
- Cross-study reasoning should remain agentic.
- Deterministic corpus/task/provenance mechanics remain external to agent cognition.

## 121.3 Patterns weakened

- Single sequential Orchestrator as exhaustive scaling architecture.
- Mutable weakly-typed graph as canonical scientific truth.
- Prompt-only provenance.
- Search-filtered passages as full reading.
- Framework-level capability inferred as component-native.
- Graph persistence mistaken for delta-aware science.
- Silent fallback that changes runtime guarantees.
- Silent corruption skipping.

## 121.4 Scaling implications

### 50 papers
DeepEvidence-style breadth/depth modes could be useful **inside** a bounded corpus architecture, but only after each supplied paper becomes a deterministic accountable unit.

### 500 papers
Need:
- dynamic paper queue;
- equivalent General Scientist pool;
- dedup;
- structured evidence fan-in;
- reviewer routing.

### 5,000 papers
Need:
- sharded/hierarchical synthesis;
- incremental delta engine;
- persistent versioned evidence state;
- provider/rate-limit backpressure;
- reviewer capacity planning.

The current single Orchestrator should not remain the only scientific labor path.

## 121.5 Review implications

Recommended staged pattern remains:

```text
deterministic source/completeness checks
→ ordinary General Scientist
→ risk classifier
→ fresh Evidence Verifier if needed
→ Hostile Reviewer for major conclusions
```

BFRS/DFRS are discovery/depth modes, not reviewers.

## 121.6 Evidence/provenance implications

The evidence graph is useful only as a projection/derived memory.

Canonical science still needs:

```text
source identity/hash
+ exact evidence
+ locator
+ claim
+ epistemic type
+ polarity
+ review status
```

## 121.7 Context/token implications

DeepEvidence strongly supports:
- narrow delegated context;
- targeted retrieval;
- concise branch return;
- direct token telemetry.

But token efficiency must account for:
- overlapping searches;
- repeated history;
- repeated source discovery;
- lack of read-once source cache;
- lossy branch compression.

## 121.8 Changes to provisional design

```text
CORPUS TASK
   ↓
GENERAL SCIENTIST
   │
   ├─ direct reasoning
   ├─ BREADTH MODE
   └─ DEPTH MODE
          │
          ↓
capability allowlist
          ↓
biomedical tool substrate
          ↓
structured evidence/result packet
          ↓
parent reintegration
```

Important:
- breadth/depth are modes;
- not permanent actors;
- not corpus-scaling workers.

## 121.9 New unresolved questions

1. Does explicit breadth/depth mode improve Reader scientific recall over one unrestricted generalist?
2. Should breadth/depth selection be Scientist-decided or deterministic/risk-routed?
3. Static core capability registry vs ATHENA-style semantic capability discovery: which is more robust for biomedical production?
4. What minimum child return schema preserves provenance without overloading parent context?
5. Does a derived evidence graph add enough synthesis value beyond claim/entity indexes?
6. Should benchmark runs default to clean memory while production runs default to persistent versioned memory?
7. At what task size does one sequential Orchestrator become slower than a pool after fan-in overhead?
8. What token-normalized scientific yield does breadth/depth delegation add versus direct frontier-model tool use?
9. How should capability fallback be surfaced when isolation/reproducibility guarantees change?
10. Should graph corruption/placeholders fail closed or enter explicit repair states?

# 122. Cumulative Pattern Ledger — delta after BioDSA/DeepEvidence

| Pattern | Cumulative state |
|---|---|
| Breadth/depth Scientist modes | **VERY STRONG / ADOPT CANDIDATE** |
| Focused delegation contract | **VERY STRONG** |
| Bounded delegation | **VERY STRONG** |
| Ephemeral specialist modes | **VERY STRONG** |
| Retrieval substrate as separate value layer | **VERY STRONG** |
| Tool-level parallelism ≠ Scientist parallelism | **VERY STRONG distinction** |
| Sequential Orchestrator bottleneck | **VERY STRONG scaling concern** |
| Search-driven research ≠ corpus execution | **VERY STRONG distinction** |
| Framework capability ≠ native component capability | **VERY STRONG benchmark rule** |
| Filtered passage retrieval ≠ full reading | **REJECT equivalence** |
| Evidence graph as derived memory | **KEEP / STRONGER** |
| Evidence graph as canonical truth | **REJECT** |
| Prompt-only provenance | **REJECT** |
| Clean benchmark memory vs persistent production memory | **STRONGER distinction** |
| Graph reuse ≠ delta-aware science | **VERY STRONG distinction** |
| Cross-study reasoning | **VERY STRONG agentic capability** |
| Provenance-bearing inference | **VERY STRONG requirement** |
| Evidence polarity relations | **STRONGER** |
| Static registry + dynamic selection | **BENCHMARK** |
| Capability allowlist per task | **STRONGER / ADOPT CANDIDATE** |
| Code execution as tool | **VERY STRONG** |
| Token telemetry | **VERY STRONG / ADOPT CANDIDATE** |
| Token-normalized scientific yield | **VERY STRONG benchmark requirement** |
| Concise child return | **KEEP with structured provenance** |
| Independent Evidence Verifier | **ABSENT / SELECTIVE REQUIRED** |
| Hostile Reviewer | **ABSENT / SELECTIVE REQUIRED** |
| Isolation-changing fallback | **HARDEN / explicit state** |
| Silent corrupt-state skipping | **REJECT** |
| Placeholder entity auto-healing | **HARDEN / BENCHMARK** |

# 123. Current top Scientist takeaways after sixteen Tier-1 reviews

1. Keep one broad interchangeable General Scientist contract.
2. Represent breadth and depth as task modes, not permanent identities.
3. Delegate narrowly with explicit search target, capability allowlist and budget.
4. Keep delegation shallow and bounded.
5. Separate biomedical retrieval substrate from agent orchestration quality.
6. Never confuse parallel retrieval with parallel scientific labor.
7. Do not rely on one sequential Orchestrator for exhaustive large-corpus throughput.
8. Keep search-driven deep research distinct from bounded corpus processing.
9. Credit only capabilities actually wired into the native execution path.
10. Never equate filtered passages with complete paper inspection.
11. Use evidence graphs as derived research memory, not canonical truth unless provenance/epistemics are structural.
12. Reject prompt-only provenance as a scientific guarantee.
13. Separate clean-run benchmark memory policy from persistent production memory policy.
14. Do not confuse retained graph state with incremental science.
15. Preserve cross-study reasoning but make its evidence dependencies addressable.
16. Keep evidence polarity separate from exact provenance and epistemic type.
17. Benchmark static capability registries against dynamic semantic discovery.
18. Use task-level capability allowlists when they improve reproducibility.
19. Keep code execution as capability, not Scientist identity.
20. Make token telemetry mandatory for architecture comparisons.
21. Optimize for scientific yield per token, not raw autonomy.
22. Return structured branch evidence/results plus concise synthesis.
23. Add independent Evidence Verifier selectively.
24. Add Hostile Reviewer selectively for high-impact claims.
25. Final LEGEND Reader remains generalist-first, deterministic underneath, horizontally scalable only where workload justifies it.


# 124. Review 17 — Autoresearch

Analysed repository: `hugoferreira/autoresearch`

## 124.1 New useful ideas for the LEGEND Scientists

### A. Evidence-producing kernel instead of narrative evidence

Autoresearch imposes an extremely strong distinction:

```text
Hypothesis
→ Experiment
→ machine-produced Observation
→ deterministic analysis
→ Conclusion
```

The `Observation` is not prose invented by the agent: it is produced by an instrument.

For the LEGEND Reader the most important transfer is:

> **EvidencePacket should be to literature what Observation is to computational experiments: a constrained, source-bound evidence object that cannot be hand-waved into existence by prose.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### B. Content-addressed raw artifacts

Autoresearch keeps evidence artifacts with SHA/path/bytes/MIME.

For LEGEND:
- source PDF/full text;
- rendered figure/panel;
- extracted table;
- computational outputs;

should be content-addressed when load-bearing.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### C. Candidate/baseline provenance is exact

The repo ties the observation to:
- candidate ref/SHA;
- baseline SHA;
- worktree;
- instrument.

This is a strong provenance model.

For literature the analogue is:
```text
claim
→ exact source artifact/hash
→ exact locator/surface
→ exact extracted evidence
```

**State:** VERY STRONG.

---

### D. Strict supported→inconclusive firewall

If quantitative evidence does not meet the criteria, the system forces `inconclusive`.

This is one of the strongest epistemic patterns in the corpus.

For LEGEND:
> **when minimum proof conditions are not met, the system should downgrade to UNVERIFIED / INCONCLUSIVE rather than let prose upgrade the claim.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### E. First-class INCONCLUSIVE

Autoresearch does not force binary support/refute.

For literature this suggests:
```text
SUPPORTED
REFUTED
INCONCLUSIVE
UNVERIFIED
```

as distinct states.

**State:** VERY STRONG.

---

### F. Fresh independent gate reviewer

The reviewer:
- starts fresh;
- does not receive producer reasoning;
- reopens raw evidence;
- can downgrade/reject.

This is probably one of the best reviewer patterns in the corpus.

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### G. Reviewer cannot upgrade without new evidence

Important asymmetry:
> **review may reject/downgrade, but must not create a stronger scientific claim from the same evidence.**

This reduces false-positive escalation.

**State:** VERY STRONG.

---

### H. Anti-Goodharting scientific review

The reviewer looks for:
- gaming;
- mechanism mismatch;
- side effects;
- scope creep;
- baseline drift;
- environment divergence.

For biomedical LEGEND the analogue is:
- surrogate evidence mistaken for mechanism;
- model-system artifacts;
- assay confounds;
- causal overreach;
- translational overclaim.

**State:** VERY STRONG / ADAPT.

---

### I. Frozen task-specific child context

`.autoresearch-brief.json` contains only:
- Goal;
- Hypothesis;
- Experiment;
- relevant Lessons;
- instrument contracts;
- forbidden changes.

This is an excellent handoff primitive.

For LEGEND:
> **child Scientist / specialist should receive a frozen authoritative task packet, not mutable global conversation history.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### J. Fresh non-recursive one-cycle producer

The orchestrator runs exactly one cycle and yields.

This limits:
- context drift;
- runaway autonomy;
- recursion;
- hidden accumulated state.

For LEGEND:
> **fresh bounded Scientist instances are a strong default for atomic scientific work.**

**State:** VERY STRONG.

---

### K. Coder isolated from scientific authority

The coder modifies candidate code in a worktree but does not control research-store truth.

Pattern:
> **execution helper should not own scientific acceptance.**

For LEGEND computation:
- tool/coder can produce candidate computation;
- Scientist interprets;
- reviewer/gates admit.

**State:** VERY STRONG.

---

### L. Authoritative read packets instead of transcript replay

`cycle-context` and `review-packet` reconstruct only what is needed.

This converges strongly with task-scoped context architecture.

**State:** VERY STRONG.

---

### M. Derived Frontier is not a second truth store

Frontier is a read model derived from authoritative state.

For LEGEND:
> **mechanism dashboards/summaries should be projections over canonical evidence/claims, not mutable competing truth stores.**

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### N. Lessons linked to reviewed evidence

Lessons derive from conclusions and can be invalidated/superseded.

This is a good pattern for scientific memory.

**State:** VERY STRONG.

---

### O. Observation idempotence

Repeated measurement can top up without semantically duplicating the same observation unless explicitly appended.

For LEGEND:
> **reprocessing the same immutable source/task should be content-idempotent unless a deliberate new version/review is requested.**

**State:** STRONGER / ADOPT CANDIDATE.

---

### P. Deterministic statistics should stay software

Sample sufficiency, CI, effect calculation and ranking aggregation do not require a Statistical Scientist.

**State:** VERY STRONG / REJECT permanent Statistical Scientist.

---

### Q. Experimental feedback loop is genuine

Native:
```text
Hypothesis
→ Experiment
→ Observation
→ Evaluation
→ Conclusion
→ Lesson
→ next Hypothesis
```

This is highly transferable downstream of the Readers.

**State:** VERY STRONG.

---

### R. Evidence admission must be constrained before reuse

The central pattern:
> **a result should not enter reusable scientific memory merely because an agent wrote a convincing interpretation.**

For LEGEND:
```text
candidate finding
→ deterministic source/provenance checks
→ selective semantic review
→ admitted claim
```

**State:** VERY STRONG / ADOPT CANDIDATE.

---

### S. Strong computational epistemics do not imply literature capability

Autoresearch does not have:
- PDF;
- PubMed;
- corpus;
- figure pipeline;
- biomedical schema.

This is a different category.

**State:** VERY STRONG benchmark discipline.

---

### T. Single-writer state is explicitly not a pool foundation

`state.go` declares the single-writer assumption.

For LEGEND:
> **do not copy local single-writer storage as the basis of ScientistPool(N).**

**State:** REJECT as scaling foundation.

---

### U. Worktree isolation ≠ multi-writer scientific state safety

Multiple candidate worktrees are not equivalent to safe concurrent research-state mutation.

**State:** VERY STRONG distinction.

---

### V. No task claiming

Missing:
- READY queue;
- atomic claim;
- lease;
- reassignment.

So horizontal Scientist scaling is not implemented.

**State:** CRITICAL BUILD remains.

---

### W. Durable local state ≠ portable scientific state

`.research/` is durable locally but gitignored by default.

For LEGEND:
> **scientific state must have explicit export/version/transport semantics.**

**State:** VERY STRONG requirement.

---

### X. JSONL events ≠ cryptographic provenance

Append-oriented `events.jsonl` is useful but:
- no hash chain;
- malformed lines can be skipped.

For authoritative scientific audit:
> **event convenience must not be overstated as tamper-proof provenance.**

**State:** STRONGER distinction.

---

### Y. Malformed event skip is acceptable operationally but not as evidence integrity

If events become load-bearing scientific provenance, silent skip is insufficient.

**State:** HARDEN / BENCHMARK.

---

### Z. Scalar-first scientific ontology is domain-specific

Autoresearch is excellent when the goal is measurable.

It must not be generalised to all of biology.

For LEGEND:
> **use scalar/instrument kernel for executable hypotheses, not as universal literature ontology.**

**State:** VERY STRONG distinction.

---

## 124.2 Patterns strengthened

- Producer ≠ validator.
- Fresh-context review.
- Raw-artifact-first verification.
- Machine-produced evidence.
- Fail-closed epistemic states.
- Durable scientific objects over conversation memory.
- Frozen task packets.
- Ephemeral workers.
- Tools/software for deterministic truth.
- Review only where consequence is high.
- Derived views should not become competing truth stores.

## 124.3 Patterns weakened

- Agent-authored evidence as authoritative.
- Universal binary support/refute.
- Reviewer allowed to upgrade same evidence.
- Permanent Statistical Scientist.
- Single-writer files as ScientistPool substrate.
- Worktree count as proof of parallelism.
- JSONL event log as sufficient integrity layer.
- Scalar optimization model as universal scientific ontology.

## 124.4 Scaling implications

Autoresearch gives almost no native literature throughput pattern, but gives a strong guarantee architecture.

For corpus scaling:

```text
READY PAPER TASK
→ ephemeral Scientist
→ candidate EvidencePackets/Claims
→ deterministic source gate
→ selective fresh reviewer
→ canonical apply
```

The store must support:
- atomic claims;
- concurrent-safe candidate ingestion;
- serialized or transactional canonical apply.

## 124.5 Review implications

Autoresearch materially strengthens a specific reviewer contract:

```text
fresh reviewer
+ no producer reasoning
+ raw evidence
+ deterministic recomputation/checks
+ authority to downgrade/reject
- no authority to invent stronger conclusion
```

For LEGEND this should be benchmarked against simpler fresh-review prompts.

## 124.6 Evidence/provenance implications

Literature equivalent of native Observation:

```text
EVIDENCE_PACKET
  source_id
  source_hash
  locator
  exact content/surface
  extraction method
  parser/reader version
  evidence type
  producer
  deterministic validation state
```

Only after this should semantic interpretation become a reusable Claim.

## 124.7 Context/token implications

Strong patterns:
- fresh atomic worker;
- authoritative compact context;
- frozen child packet;
- reviewer receives only necessary evidence;
- no full transcript replay.

These are directly relevant to keeping Scientist scientifically fresh.

## 124.8 Changes to provisional design

```text
SOURCE / COMPUTATION
        ↓
DETERMINISTIC EVIDENCE-PRODUCING PATH
        ↓
CANDIDATE EVIDENCE OBJECT
        ↓
SCIENTIST INTERPRETATION
        ↓
CANDIDATE CLAIM
        ↓
STRICT ADMISSION GATE
        │
        ├─ insufficient → INCONCLUSIVE / UNVERIFIED
        └─ sufficient → selective fresh review if high-impact
                               ↓
                         CANONICAL CLAIM
```

## 124.9 New unresolved questions

1. Can an Autoresearch-style `Observation` invariant be adapted to literature without over-structuring the Reader?
2. Which literature claims deserve fail-closed admission versus soft unresolved states?
3. Should reviewer be downgrade-only in all scientific domains?
4. Does frozen task context improve Reader independence/freshness enough to justify serialization overhead?
5. Can `Frontier`-style derived views replace some current LEGEND narrative summaries?
6. What minimum hash/content-addressing policy gives meaningful provenance without bloating storage?
7. How should candidate scientific writes be concurrency-safe while canonical apply remains serialized?
8. Are Lessons useful for Reader improvement, or should Metacognition own them separately?
9. Which event transitions require cryptographic chaining, if any?
10. Can computational `inconclusive` semantics be mapped cleanly to literature evidence strength?

# 125. Cumulative Pattern Ledger — delta after Autoresearch

| Pattern | Cumulative state |
|---|---|
| Machine-produced/constrained evidence path | **VERY STRONG / ADOPT CANDIDATE** |
| EvidencePacket as literature Observation analogue | **VERY STRONG direction** |
| Content-addressed raw artifacts | **VERY STRONG / ADOPT CANDIDATE** |
| Exact candidate/source provenance | **VERY STRONG** |
| Fail-to-INCONCLUSIVE | **VERY STRONG / ADOPT CANDIDATE** |
| First-class INCONCLUSIVE/UNVERIFIED | **VERY STRONG** |
| Fresh independent gate reviewer | **VERY STRONG / ADOPT CANDIDATE** |
| Reviewer downgrade-only without new evidence | **VERY STRONG** |
| Anti-Goodharting hostile review | **VERY STRONG / ADAPT** |
| Frozen task-specific brief | **VERY STRONG / ADOPT CANDIDATE** |
| Fresh one-cycle producer | **VERY STRONG** |
| Execution helper separated from scientific authority | **VERY STRONG** |
| Authoritative read packets | **VERY STRONG** |
| Derived Frontier/read model ≠ truth store | **VERY STRONG / ADOPT CANDIDATE** |
| Provenance-linked Lessons | **VERY STRONG** |
| Observation/result idempotence | **STRONGER / ADOPT CANDIDATE** |
| Statistics as software | **VERY STRONG** |
| Permanent Statistical Scientist | **REJECT** |
| Experimental feedback loop | **VERY STRONG** |
| Evidence admission before reusable knowledge | **VERY STRONG / ADOPT CANDIDATE** |
| Worktree isolation ≠ multi-writer safety | **VERY STRONG distinction** |
| Single-writer local files as pool substrate | **REJECT** |
| Atomic task claiming | **CRITICAL BUILD** |
| Local durability ≠ portability | **VERY STRONG requirement** |
| JSONL events ≠ cryptographic provenance | **STRONGER distinction** |
| Silent malformed-event skip | **HARDEN if authoritative** |
| Scalar-first ontology | **KEEP computationally / REJECT universally** |

# 126. Current top Scientist takeaways after seventeen Tier-1 reviews

1. Keep evidence creation separate from interpretation.
2. Require load-bearing evidence to enter through a constrained evidence-producing path.
3. Treat literature EvidencePacket as the analogue of an instrument-produced Observation.
4. Content-address important raw source/evidence artifacts.
5. Preserve exact provenance between evidence and the object that produced it.
6. Make INCONCLUSIVE/UNVERIFIED first-class outcomes.
7. Never let prose talk weak evidence into strong support.
8. Use fresh independent reviewers for consequential claims.
9. Prefer reviewers that can downgrade/reject but not upgrade without new evidence.
10. Give reviewers raw evidence and exclude producer reasoning when independence matters.
11. Use anti-Goodharting/adversarial review for high-impact scientific claims.
12. Give child workers frozen task-specific context packets.
13. Keep scientific workers fresh, bounded and non-recursive by default.
14. Separate execution helpers from scientific acceptance authority.
15. Build compact authoritative read packets instead of replaying conversation history.
16. Keep summaries/frontiers as derived views, not competing canonical truth.
17. Link reusable lessons back to reviewed evidence.
18. Make repeated processing idempotent where the scientific object has not changed.
19. Keep statistics and machine-checkable proof rules in software.
20. Preserve computational hypothesis→experiment→observation→conclusion loops downstream of literature.
21. Never confuse worktree isolation with concurrency-safe scientific state.
22. Build atomic claims/leases before horizontal Scientist scaling.
23. Make durable scientific state explicitly portable.
24. Do not overstate JSONL logs as integrity guarantees.
25. Final LEGEND Reader should copy Autoresearch's epistemic boundaries, not its domain ontology or single-writer scaling model.


# 127. Review 18 — ToolUniverse

Analysed repository: `mims-harvard/ToolUniverse`
Benchmark snapshot: `main @ 7fe234c093856b5603d337147bfdecebdba82205`

## 127.1 New Scientist patterns

### A. Capability plane as first-class architecture
ToolUniverse's strongest reusable primitive is not an agent topology but a capability substrate:

```text
discover
→ select
→ lazy-load
→ validate
→ execute
→ return
```

For LEGEND:
> **keep the Scientist contract thin and let capabilities scale independently underneath it.**

**State:** VERY STRONG / ADOPT CANDIDATE.

### B. Progressive capability disclosure
The model need not receive every tool schema up front. It can discover a relevant capability, inspect only the necessary contract, then execute it.

**State:** VERY STRONG / ADOPT CANDIDATE.

### C. Lazy capability loading
Capabilities can remain unloaded/unexpanded until actually needed.

**State:** VERY STRONG.

### D. Capability identity ≠ Scientist identity
Tools, external APIs, AgenticTools and runtime profiles can vary without creating new permanent scientific roles.

**State:** VERY STRONG.

### E. ROLE ≠ TOOL ≠ SKILL ≠ MODEL ≠ PROVIDER ≠ TRANSPORT
ToolUniverse reinforces a clean separation among scientific role, executable capability, scientific procedure, model, provider and local/remote transport.

**State:** VERY STRONG / architecture invariant candidate.

### F. AgenticTool as bounded ephemeral reasoning capability
`AgenticTool` demonstrates a lightweight specialist pattern:

```text
parent Scientist
→ narrow task
→ LLM-backed capability
→ result
→ parent reintegration
```

**State:** STRONGER / ADOPT CANDIDATE.

### G. Capability delegation, not agent-society delegation
Delegate capabilities first; spawn another Scientist only when independent scientific judgment is required.

**State:** VERY STRONG.

### H. Tool-level parallelism ≠ Scientist-level parallelism
Concurrent tool execution is real; an elastic scientific-worker pool is not native.

**State:** VERY STRONG distinction.

### I. ScientistPool is a natural extension, not a native feature
ToolUniverse fits cleanly underneath `GeneralScientist × N`, but queue/claim/recovery/fan-in must be supplied deterministically elsewhere.

**State:** VERY STRONG direction.

### J. Worker identity should not become scientific ontology
Durable identity belongs to task/evidence/output/execution/model-runtime provenance, not permanent `Scientist_A/B/C`.

**State:** VERY STRONG.

### K. Scientific task claiming remains deterministic infrastructure
`TaskManager` handles runtime tool jobs, not scientific paper ownership.

**State:** CRITICAL BUILD.

### L. Capability-context efficiency ≠ evidence-context efficiency
ToolUniverse solves which capability to expose; it does not solve which scientific evidence from thousands of papers belongs in the current reasoning context.

**State:** VERY STRONG distinction.

### M. Explicit scientific memory must replace repeated evidence ingestion
Result caches do not replace canonical evidence packets and claims.

**State:** VERY STRONG.

### N. Review duplication can be scientifically justified
A fresh verifier reopening source evidence is justified duplication when independence is the guarantee.

**State:** STRONGER.

### O. Runtime failure visibility ≠ scientific omission visibility
Tool failures can be explicit while skipped papers, missing supplements or uninspected figures remain invisible.

**State:** VERY STRONG distinction.

### P. Source-rich retrieval ≠ source-faithful claim provenance
ToolUniverse does not universally bind claim → exact evidence → precise locator → source fingerprint.

**State:** VERY STRONG requirement.

### Q. Execution provenance ≠ scientific evidence provenance
Operational metadata about model/provider/tool invocation does not identify the exact experiment or passage supporting a biological claim.

**State:** VERY STRONG distinction.

### R. Tool schema validation ≠ scientific-state validation
The runtime validates calls; it does not enforce epistemic correctness of scientific knowledge.

**State:** VERY STRONG distinction.

### S. Optional validation bypass must not cross governed boundaries
`validate=False` may be acceptable for low-level development but not for canonical scientific mutation.

**State:** HARDEN / DO NOT COPY as default.

### T. Ranking ≠ evidence verification ≠ hostile review
These are three distinct scientific functions and must remain separate.

**State:** VERY STRONG.

### U. Independent review should be selective and ephemeral
Evidence Verifier, Hostile Reviewer and high-level Mechanism/Synthesis reviewer are strongest as fresh task-scoped instances.

**State:** VERY STRONG / ADOPT CANDIDATE.

### V. Statistical Analyst should usually be software, not actor
Numerical computation belongs in deterministic software; biological meaning belongs to the Scientist.

**State:** VERY STRONG / REJECT permanent Statistical Scientist.

### W. PDF/Citation/Ontology/Scheduler specialists should mostly be tools/software
Do not anthropomorphize deterministic capabilities.

**State:** VERY STRONG.

### X. Scientific inference needs typed durable state
Model reasoning should be materialized as observation / author interpretation / agent inference / hypothesis / contradiction / uncertainty objects when load-bearing.

**State:** VERY STRONG requirement.

### Y. Epistemic expressivity ≠ epistemic kernel
A model can express distinctions in prose without the system enforcing them.

**State:** VERY STRONG distinction.

### Z. Tool fan-out / model fan-in is useful but insufficient at corpus scale
At large scale, provenance-preserving hierarchical fan-in is required.

**State:** VERY STRONG.

### AA. Amdahl-like scientific limit
Evidence acquisition can parallelize aggressively, but integrative reasoning, contradiction adjudication, shared state and review become the serial bottleneck.

**State:** VERY STRONG scaling principle.

### AB. Scientific state + synthesis saturate before capability execution
For exhaustive large-corpus research, adding more agents is not the primary fix.

**State:** VERY STRONG.

### AC. External API/model quotas are architectural constraints
Requests/minute, tokens/minute, cost, service quotas and reliability must feed scheduling.

**State:** STRONGER / benchmark requirement.

### AD. Dynamic claiming should beat static partitioning for heterogeneous papers
`READY papers → next free Scientist` is the preferred counterfactual pattern.

**State:** STRONGER / BUILD candidate.

### AE. Result cache ≠ scientific memory
Reuse cache for deterministic/retrieval performance, never as canonical truth.

**State:** VERY STRONG / REJECT equivalence.

### AF. TaskManager ≠ campaign state
In-memory runtime task tracking is not durable scientific orchestration.

**State:** REJECT as durable scheduler.

### AG. Repository reproducibility ≠ research-state reproducibility
A clean clone restores software, not scientific progress.

**State:** VERY STRONG distinction.

### AH. Incremental retrieval ≠ incremental scientific updating
Finding new papers is easy; determining impacted old claims/mechanisms requires dependency-aware state.

**State:** VERY STRONG distinction.

### AI. Scientific dependency graph is the missing primitive for continuous update
At scale:

```text
source
→ evidence
→ claim
→ mechanism
→ hypothesis
```

should support targeted impact analysis.

**State:** VERY STRONG / ADOPT CANDIDATE.

### AJ. Preserve ToolUniverse thinness under scale
Add deterministic corpus/work/provenance state around the capability plane, not more permanent roles or handoffs.

**State:** VERY STRONG.

## 127.2 Patterns strengthened

- Thin General Scientist contract.
- Skills/tools before permanent actors.
- Dynamic capability discovery.
- Lazy loading.
- Progressive disclosure.
- Runtime/provider neutrality.
- Narrow delegated context.
- Fresh verifier/reviewer only where independence matters.
- Deterministic task ownership/completeness/persistence.
- Scientific state outside model conversation.
- Horizontal throughput via interchangeable workers, not permanent worker identities.
- Hierarchical synthesis at large corpus scale.
- Risk-based review.
- EvidencePacket + claim store + dependency graph.

## 127.3 Patterns weakened

- Tool-level concurrency presented as Scientist scaling.
- TaskManager reused as durable scientific scheduler.
- Cache treated as scientific memory.
- Search-driven research treated as exhaustive corpus curation.
- Prompt-only epistemic typing.
- Permanent PDF/Citation/Ontology/Statistical agents.
- Large permanent specialist hierarchy.
- Optional validation bypass on canonical boundaries.
- One giant host context as large-corpus synthesis architecture.

## 127.4 Scaling implications

### ~50 papers
```text
1–3 General Scientists
+ ToolUniverse-style capability plane
+ deterministic completeness
+ EvidencePackets
+ selective review
```

### ~500 papers
Need persistent queue, atomic claiming, equivalent Generalist pool, normalized claims, dedup, contradiction index and structured fan-in.

### ~5,000 papers
Need hierarchical reducers, dependency-aware incremental updates, persistent/versioned evidence state, review routing, provider/API backpressure, semantic work dedup and sharded scientific state.

## 127.5 Review implications

Keep distinct:

```text
RANKING
Is A better than B?

EVIDENCE VERIFICATION
Does source S support claim C?

HOSTILE REVIEW
Is claim/mechanism scientifically defensible?
```

Recommended policy:

```text
deterministic source/locator checks
→ ordinary General Scientist
→ risk classifier
→ fresh Evidence Verifier if needed
→ fresh Hostile Reviewer for major conclusions
```

## 127.6 Evidence/provenance implications

Target minimal evidence chain:

```text
source_id / hash
→ exact evidence
→ precise locator
→ normalized observation
→ typed claim
→ review state
→ mechanism/hypothesis links
```

Operational execution metadata remains separate from scientific evidence provenance.

## 127.7 Context/token implications

ToolUniverse contributes one of the strongest context patterns in the census:

```text
large capability universe
→ discover small relevant subset
→ load detailed schema only then
```

LEGEND must separately solve:

```text
large scientific state
→ retrieve only relevant evidence/claims
```

## 127.8 Changes to provisional design

```text
DETERMINISTIC CORPUS / TASK STATE
        ↓
GENERAL SCIENTIST × N
        │
        ├── thin stable role contract
        ├── dynamic capability discovery
        ├── lazy tool loading
        ├── bounded AgenticTool specialists
        └── exact evidence access
        ↓
TOOLUNIVERSE-LIKE CAPABILITY PLANE
        ↓
EVIDENCE PACKETS / CLAIMS
        ↓
PERSISTENT SCIENTIFIC STATE
        ↓
RISK-BASED INDEPENDENT REVIEW
        ↓
HIERARCHICAL SYNTHESIS
        ↓
VERSIONED MECHANISM STATE
```

## 127.9 New unresolved questions

1. Does ToolUniverse-style capability discovery materially improve Reader quality, or mainly context/cost?
2. What is the minimum capability discovery API LEGEND needs?
3. Static capability registry vs semantic tool finder: which is safer/more efficient?
4. How many tool schemas can a frontier model tolerate before progressive disclosure materially helps?
5. Can capability discovery itself introduce tool-selection misses that reduce scientific recall?
6. Should critical capabilities be statically guaranteed while optional capabilities remain dynamically discovered?
7. What is the minimum durable scientific queue needed before `GeneralistPool(N)` becomes worthwhile?
8. At which corpus size does hierarchical synthesis outperform one strong synthesis model?
9. How should API/provider quotas feed back into queue scheduling?
10. What semantic dedup layer is required before N=10/N=50 stops wasting tokens?
11. Can AgenticTool-like bounded specialists outperform same-model task-mode switching?
12. Which validation boundaries must be impossible to bypass?

# 128. Cumulative Pattern Ledger — delta after ToolUniverse

| Pattern | Cumulative state |
|---|---|
| Thin interchangeable General Scientist | **VERY STRONG / ADOPT CANDIDATE** |
| Dynamic capability plane | **VERY STRONG / ADOPT CANDIDATE** |
| Progressive capability disclosure | **VERY STRONG / ADOPT CANDIDATE** |
| Lazy capability loading | **VERY STRONG** |
| Capability identity ≠ worker identity | **VERY STRONG** |
| ROLE ≠ TOOL ≠ SKILL ≠ MODEL ≠ PROVIDER ≠ TRANSPORT | **VERY STRONG** |
| AgenticTool-style bounded specialist | **STRONGER / ADOPT CANDIDATE** |
| Capability delegation before Scientist delegation | **VERY STRONG** |
| Tool parallelism ≠ Scientist parallelism | **VERY STRONG distinction** |
| ScientistPool as external deterministic extension | **VERY STRONG direction** |
| Durable task/evidence/output identity | **VERY STRONG** |
| Scientific task claiming | **CRITICAL BUILD** |
| Capability-context efficiency | **VERY STRONG** |
| Evidence-context efficiency | **CRITICAL separate problem** |
| Result cache ≠ scientific memory | **VERY STRONG / REJECT equivalence** |
| Runtime failure visibility ≠ scientific omission visibility | **VERY STRONG distinction** |
| Source-rich retrieval ≠ source-faithful curation | **VERY STRONG distinction** |
| Execution provenance ≠ evidence provenance | **VERY STRONG distinction** |
| Tool schema validation ≠ scientific-state validation | **VERY STRONG distinction** |
| Optional validation bypass | **HARDEN / REJECT at governed boundary** |
| Ranking ≠ evidence verification ≠ hostile review | **VERY STRONG** |
| Fresh selective independent review | **VERY STRONG / ADOPT CANDIDATE** |
| Permanent Statistical Scientist | **REJECT** |
| PDF/Citation/Ontology/Scheduler agents | **REJECT as permanent actors** |
| Epistemic expressivity ≠ epistemic kernel | **VERY STRONG distinction** |
| Tool fan-out / model fan-in | **KEEP small scale / insufficient large scale** |
| Hierarchical synthesis | **VERY STRONG scale requirement** |
| Amdahl-like scientific limit | **VERY STRONG scaling principle** |
| Scientific state+synthesis as bottleneck | **VERY STRONG** |
| Provider/API quota backpressure | **STRONGER requirement** |
| Dynamic claiming for heterogeneous corpus | **STRONGER / BUILD candidate** |
| TaskManager as campaign truth | **REJECT** |
| Repository reproducibility ≠ research-state reproducibility | **VERY STRONG distinction** |
| Incremental retrieval ≠ incremental scientific update | **VERY STRONG distinction** |
| Source→evidence→claim→mechanism dependency graph | **VERY STRONG / ADOPT CANDIDATE** |
| Preserve architecture thinness under scale | **VERY STRONG** |

# 129. Current top Scientist takeaways after eighteen Tier-1 reviews

1. Keep one thin, broad, interchangeable General Scientist contract.
2. Scale capabilities independently from role semantics.
3. Discover relevant capabilities progressively.
4. Lazy-load detailed tool schemas only when needed.
5. Separate role, skill, tool, model, provider and transport.
6. Prefer capability delegation before Scientist delegation.
7. Use bounded ephemeral LLM specialists when a genuinely different reasoning context helps.
8. Never confuse tool-call parallelism with horizontal scientific labor.
9. Build the ScientistPool above the capability plane, not inside it.
10. Keep worker identity ephemeral; persist task/evidence/output/execution identity.
11. Put READY/CLAIMED/STALE/retry semantics in software.
12. Solve capability-context and evidence-context scaling as separate problems.
13. Use caches for computation/retrieval reuse, never as canonical scientific memory.
14. Track scientific omissions separately from runtime failures.
15. Distinguish operational execution provenance from scientific evidence provenance.
16. Keep tool schemas validated, but separately validate scientific state.
17. Make canonical scientific validation boundaries non-bypassable.
18. Keep ranking, evidence verification and hostile review separate.
19. Use fresh Evidence Verifier/Hostile Reviewer selectively where independence matters.
20. Keep statistics, parsing, citation resolution, ontology lookup and scheduling as tools/software.
21. Give models the jobs that actually require scientific judgment.
22. Convert model inference into typed durable scientific objects.
23. Use tool fan-out/model fan-in only while corpus scale remains small.
24. Introduce hierarchical provenance-preserving synthesis before final context becomes the bottleneck.
25. Preserve ToolUniverse's thin capability architecture while adding deterministic corpus/work/provenance infrastructure around it.

