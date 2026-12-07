# Operator's capability-scout report of 2026-11-15 (verbatim copy; radar input for PLAN)

Provenance: the operator pasted this report into the ADV session's chat on 2026-11-15 (about 07:30Z), addressed "Per PLAN", while the session was working. ADV stored it here as received, except that inline hyperlinks (and their utm parameters) were reduced to their visible text, so that PLAN (HE) can read it from the repository: HE had declared (radar_inputs_he52_20261114/README.md) that the operator's radar prompts and reports are not in the repository. It is a radar input, not an instruction to ADV and not a LEGEND result: every score is the scout's judgement of pertinence, the paper figures are the authors' claims, and the scout's own labels say "CODE NOT YET VERIFIED" and "no validation on LEGEND". ADV has not read the cited papers or repositories. Disposition belongs to PLAN under its radar mandate (static audit, no installation, licence and cost first). ADV's only action: a pointer in the portfolio rows RP-001, RP-007 and RP-010, and no assignment.

**Translation, 2026-12-06 (SCI, ADV-577; operator order that repository text be English).** Everything below the horizontal rule is a sentence-for-sentence English translation of the Italian report; the word "verbatim" above describes the Italian copy, which stays in git history at commit `d69042b2d` (sha256 of that file `b9b0e1229f67b35d78deea434f085091593714fa67a0e9205e9c31f778361056`). The translation kept the Italian separators. Updated 2026-12-06 (SCI, ADV-584): separators in running prose and table cells are now English (decimal point, thousands comma); values unchanged.

---

### LEGEND Capability Scout — 15 November 2026

For PLAN · DISCOVERY-FIRST · Static audit · No installation

### What changes today

PLAN, the most important finding is Contrastive Discovery, published on 10 November: it proposes replacing the isolated evaluation of a hypothesis with the explicit comparison of competing explanations. The authors report a 67% increase in scientific questions resolved at equal experimental budget, a result particularly pertinent for Scientist. Skill2Query also emerges, a lightweight alternative to the new System One routers: it improves skill retrieval by generating example requests consistent with the skills' actual capabilities. The priority is to test both principles without duplicating LEGEND components. arxiv.org +1

| New repos/projects    | Description                                                 | Usefulness for LEGEND | Increase in token consumption         |
| --------------------- | ----------------------------------------------------------- | --------------------- | ------------------------------------- |
| Contrastive Discovery | Explicit comparison of competing scientific explanations    | 97/100 · NOW          | Low–Medium                            |
| Skill2Query           | Generation of synthetic queries to retrieve existing skills | 93/100 · NEXT         | Low in use; medium during preparation |

New to the LEGEND radar on 15 November 2026. Original publications: 10 November and 17 August 2026. The scores are judgements of pertinence, not results measured on LEGEND.

### 1. Contrastive Discovery — When falsifying a hypothesis is not enough

97/100 · NOW · Scientific reasoning

Strategic value 97/100 · Current priority 92/100

The work by Ziang Liu, James J. Kim, Yijia Dai and Jennifer J. Sun addresses a limitation of scientific discovery systems: evaluating a single hypothesis against its negation.

If Scientist rejects a mechanism, it may know that the initial explanation is unlikely, but not which alternative is supported by the data.

The authors propose instead a contrast set: a set of competing explanations, designed to cover the relevant possibilities without overlaps. Each new piece of evidence updates the relative support for the alternatives.

The results declared across six domains are interesting:

* 73% of the rejected hypotheses in a selection of cases with a high change in probability are traced back to a specific alternative using the same evidence.

* With search guided by the competing explanations, 67% more questions are resolved than with the reference strategy, for the same number of experiments.

* In a blind evaluation, 38 experts agree with the selected explanation in 78% of the resolved questions. arxiv.org

Application to LEGEND: Scientist / hypothesis-forge / research-loop. Mirror can check that the alternatives have not been excluded without justification and that contrary evidence remains visible.

Minimal pilot: retrieve three mechanistic hypotheses already evaluated, build two or three competing explanations for each and check whether the existing evidence allows a more informative conclusion than a simple SUPPORT/REFUTE.

Evidence: CLAIMED IN PAPER; EMPIRICALLY BENCHMARKED by the authors. CODE NOT YET VERIFIED. No validation on LEGEND.

Risks: incomplete alternatives, uncalibrated probabilities, false certainty and an artificial increase in the explanations considered. An apparently exhaustive set of hypotheses may not contain the correct mechanism.

Decision: IMPORT PATTERN / USE AS BENCHMARK. Mode: PLAN_ONLY.

### 2. Skill2Query — Making skills easier to find without a new router

93/100 · NEXT · Capability retrieval / System One

Strategic value 93/100 · Current priority 79/100

Skill2Query starts from a different problem than Tool-REX and SkillRouter: it does not necessarily modify the original description of the skill, but generates pseudo-queries, that is, synthetic examples of requests that should lead to that capability.

The generation considers functions, parameters and use cases. The examples can be used to enrich a search index, without loading all the instructions into the agent's context.

The authors report, on almost 30,000 skills, an average improvement of 6.70 percentage points in Recall@1 (probability of finding the correct skill in first place), across several retrieval configurations. arxiv.org

The repository contains implementation, configurations, scripts and tests. An important limitation is declared by the developers themselves: the verifier based on real execution is not yet implemented; a check presented as `Exec-Pass` instead uses a static validation of the parameters. MatZaharia/Skill2Query · GitHub

Application to LEGEND: retrieval of Orchestrator/PLAN skills, Scientist's scientific tools and Mirror's audit procedures, reusing the existing inventories.

Minimal pilot: select ten skills, manually generate two alternative requests for each and compare current retrieval with a small enriched index. No training needed.

Evidence: IMPLEMENTED IN CODE for generation and retrieval; EMPIRICALLY BENCHMARKED by the authors; complete execution verification not implemented. PRODUCTION-USED UNKNOWN.

Risks: synthetic queries that promise non-existent functions, invented parameters, Python dependencies and external APIs. The licence of the code must be verified before integration.

Decision: IMPORT PATTERN / USE AS BENCHMARK. Mode: PLAN_ONLY.

### Priority micro-upgrade for PLAN

### Contrastive Hypothesis Replay — 97/100

Objective: verify whether LEGEND can turn a scientific falsification into a reasoned choice between alternative mechanisms, without inventing new evidence.

Origin: Contrastive Discovery.

Baseline verified today: direct reading of the `main` of CAPABILITIES.md, .claude/skills/legend/SKILL.md and _external_repos/MANIFEST.md. Conditional orchestration, epistemic principles and a capability inventory are present. The whole implementation of hypothesis-forge was not verified: no gap is taken as demonstrated.

A single candidate change: extend an existing scientific evaluation with an explicit comparison between competing explanations, only if that behaviour is not already covered.

| Fixture                                 | Expected result                     |
| --------------------------------------- | ----------------------------------- |
| Hypothesis A falsified, B supported     | B identified with evidence          |
| A and B both compatible                 | Uncertainty preserved               |
| Contradictory evidence                  | No forced choice                    |
| Correct alternative absent from the set | Possibility of an unknown mechanism |
| New evidence changes the ranking        | Reasoned and traceable revision     |

Success: more questions resolved correctly than with isolated evaluation, without increasing unsupported conclusions and with a proportionate token cost.

Alternative: use the comparison between hypotheses already provided for by Scientist, if present, without adding new structures.

Stop: arbitrary probabilities, artificially exhaustive hypotheses, duplication of Mirror's checks or loss of provenance.

Outcome: KEEP / DISCARD / INCONCLUSIVE / MONITOR.

### Cumulative backlog — deduplicated selection

| Micro-upgrade                    | Descriptive details                                                                                                                                                                           | Priority/relevance score |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ |
| Contrastive Hypothesis Replay    | NOW. NEED: identify alternative explanations after a falsification. Gap to be verified; Scientist/hypothesis-forge. Benefit: greater scientific resolution. PLAN_ONLY. Contrastive Discovery. | 97/100                   |
| Paper-Grounded Scientific Replay | NOW. NEED: compare the agents against published and reproducible results. Gap to be verified; evaluation. Benefit: independent measurement. PLAN_ONLY. Paper2Bench.                           | 97/100                   |
| Research-Loop Ablation Replay    | NOW. NEED: demonstrate the value of orchestration over a simple baseline. Empirical gap; Orchestrator/Scientist. Benefit: less complexity. PLAN_ONLY. The Little Scientist.                   | 97/100                   |
| Evidence-to-Conclusion Replay    | NOW. NEED: preserve limitations and contradictions in conclusions. Gap to be verified; Scientist/Mirror. Benefit: epistemic reliability. PLAN_ONLY. DISCERN.                                  | 97/100                   |
| Capability Recall-to-Use Replay  | NOW. NEED: distinguish forgotten, badly selected and badly used capabilities. Gap to be measured; all agents. Benefit: avoiding superfluous routers. PLAN_ONLY. SRA-Bench, Skill2Query.       | 96/100                   |

The other historical recommendations remain open, without presuming their implementation.

### Checkpoint — 15 November 2026

Discovery: two candidates new to LEGEND, verified on primary sources. Science's Last Exam was also examined, with 113 public tasks and a first release on 6 November: interesting, but not promoted today, to avoid adding a further benchmark without having verified the coverage of the existing evaluations.

System One: Skill2Query adds a concrete alternative to Jev/CLM. No evidence emerges that would require a new structural router.

Tier 1: no complete weekly review attributed today. No minor update artificially promoted.

Baseline: three files verified in `main`; no agent execution, installation or change to the repository.

Status: SCOUT → STATIC AUDIT. Checkpoint documented here; external persistence not verified.

Final indication for PLAN: today the most promising contribution is scientific, not infrastructural. When LEGEND rejects a hypothesis, it should be able to establish which alternative explanation is favoured by the evidence, or declare explicitly that it is not yet possible to choose.
