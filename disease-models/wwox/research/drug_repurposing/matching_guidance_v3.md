# LEGEND Drug Repurposing — Candidate selection and matching
## Final version 3 · 30 October 2026

### 1. Candidate selection principle

A compound warrants investigation when there is at least one testable reason to expect a defined benefit in the WWOX context. This can be an observed functional effect or a concrete biological hypothesis.

A candidate is a working hypothesis. Candidate status carries no therapeutic recommendation or claim of efficacy, safety or clinical suitability.

Priority increases with the quality of the evidence, the relevance of the model and genuinely additional corroboration. It falls when relevant findings conflict or barriers impede the intended outcome. A well-controlled functional rescue experiment can be more informative than several predictors using the same sources. Agreement among algorithms is optional.

**Which function would we improve, in what context, and what observation could establish or rule out that improvement?**

### 2. Three objectives to keep open

| Objective | Practical question | Distinction to preserve |
| --- | --- | --- |
| Recover a WWOX function | Can we improve the quantity, maturation, localization or function of a residual product? | Feasibility depends on the allele and the product actually present. Protein abundance and function require separate measurements. |
| Compensate for the loss | Can another component support the impaired function while WWOX remains deficient? | Compensation requires a relevant functional result. |
| Achieve partial benefit | Can we improve an important outcome while the originating defect persists? | A benefit within one outcome leaves overall recovery unestablished. |

The objectives can overlap. A compound can serve several objectives. State which benefits have data behind them and which remain hypotheses.

Repurposing may provide a bridge or adjunct to gene therapy. Keep standalone paths to compensation and partial benefit open as well. Assess combinations separately when they arise.

### 3. Distinguish data, interpretation and methods

| Category | Examples | What it enables |
| --- | --- | --- |
| Data | RNA, proteins, metabolites, images, electrical activity, responses to perturbations | Describe what a study measured in a particular system. |
| Organization and interpretation | Pathways, network modules, phenotype ontologies such as HPO | Connect and interpret observations. |
| Methods | Causal inference, graph prediction, signature reversal, metabolic simulation | Use data and assumptions to generate comparisons and predictions. |

An RNA measurement can inform both pathway interpretation and a simulation. Each use retains the same evidentiary origin.

Research can use public data, WWOX-deficient models, relevant perturbations and the literature when patient RNA is unavailable. Predictions apply to the system represented by those inputs. Reconstructing an individual patient would require separate evidence.

Keep complete knockout, missense variants, splicing defects, mouse models and human cells distinguishable. Qualify WOREE and SCAR12 separately.

### 4. Fifteen ways to generate candidates

Choose among these approaches according to the question and the available data.

| # | Approach | How it generates a match | Decisive question or limitation for WWOX |
| --- | --- | --- | --- |
| 1 | Upstream causal node | Find a modifiable regulator that affects several consequences of loss of function. | Which causal relationships, directions and contexts are documented, and which are assumed? Target suitability requires more than network connectivity. |
| 2 | Pathways and nodes with a qualified direction | Connect biological changes to drugs that modify specific components. | Would intervention correct damage or suppress compensation? |
| 3 | Molecular signature reversal | Look for drug perturbations that oppose a disease or model signature. | Is the signature relevant and reproducible? Reversal of an RNA signature leaves functional recovery untested. |
| 4 | Knowledge graph and zero-shot prediction | Predict drug–disease associations even for diseases with few therapeutic examples. | What WWOX information does the method actually use? An explanatory path leaves causality unestablished. |
| 5 | Interactome proximity | Find drug targets close to proteins in the disease module. | Does proximity apply to the cell type, and does it establish a favorable direction? |
| 6 | Phenotype and HPO matching | Use shared terms to compare phenotypes, indications, contraindications and adverse events. | Improving and inducing a phenotype are distinct relations. Broad labels such as “epilepsy” need more context. |
| 7 | Genetic suppressors and synthetic rescue | Find a second genetic perturbation that attenuates a WWOX defect, then find interventions that could replicate it. | Does the second perturbation restore a relevant function? Fitness associations in cancer cells can generate hypotheses about neurological recovery. |
| 8 | Direct phenotypic rescue | Select compounds that improve an observed functional deficit before its mechanism is necessarily known. | Does improvement persist after accounting for sedation, toxicity and selection of surviving cells? |
| 9 | Recovery of residual protein | Examine expression, maturation, folding, stability, localization and function of the product present. | Which product exists and which defect can be recovered? Variant class is one input to that assessment. |
| 10 | Bypass and compensation | Find an alternative way to support an impaired function while the WWOX defect persists. | Which function improves, and which other consequences still need attention? |
| 11 | Metabolic fluxes and constraints | Identify bottlenecks and alternatives in a metabolic model with explicit assumptions. | Which constraints are measured and which are assumed? Attribute enzymatic reactions to WWOX only when demonstrated. |
| 12 | Cell state and morphology | Compare cellular imaging signatures to find compounds that attenuate a reproducible phenotype. | Does visual similarity or normalization correspond to functional benefit? |
| 13 | Mechanistic analogy across diseases | Transfer a hypothesis from a condition that shares a defined biological defect. | Do the conditions share mechanism, direction and context, or only symptoms? |
| 14 | Human observational evidence | Use cases, clinical series, unexpected responses and practice data to generate or strengthen hypotheses. | Keep prescribing, association and causal benefit separate. Record nonresponse and worsening as well. |
| 15 | Complementary combinations | Pair interventions that address distinct problems or different steps in the same problem. | Does the combination add benefit over each intervention alone? Evaluate complementarity, measured synergy and tolerability separately. |

For residual protein, distinguish increased transcription, modulation of splicing, stabilization of the product and functional recovery. Each has different prerequisites and evidence requirements. Treat degradation, insolubility and recoverability of Q230P as unestablished. Interventions that require the protein apply only in systems where the relevant product is present.

Designing new molecules is a separate path. A convincing target without a suitable compound can motivate drug development. Evaluate predicted affinity, experimental binding and functional recovery as distinct results.

### 5. Evaluating pathway coverage

For each change, keep these two questions separate.

| Field | Possible values |
| --- | --- |
| Observed direction | Increase, decrease, mixed, context-dependent, unknown. |
| Interpreted role | Cause, harmful consequence, protective compensation, cell-composition effect, mixed, unknown. |

Cite a source for the causal role or label it as a hypothesis. The role may vary by cell type, intensity and developmental stage.

A composition effect can reflect loss or altered maturation of a population and may be relevant. A shift toward the control signal alone leaves benefit unestablished.

Keep a process with an unknown role as an exploratory question and qualify its target status accordingly.

Assess shared genes and relationships, direction and functional consequences when evaluating coverage. Overlapping pathways share evidence, and the degree of overlap depends on the case.

Evaluate polypharmacology at relevant exposures. Determine which targets are affected and whether their effects are complementary, antagonistic or unknown. Avoid an automatic bonus or penalty for the number of targets.

### 6. The candidate record

The working unit is a **compound–action–context–benefit** relationship. A compound can have several candidacies for different goals or conditions.

Reuse existing LEGEND registers and fields. Each record should contain the following.

1. **Compound and intervention.** Identity, relevant form, target and direction when known. Describe the observed effect if the mechanism is unknown.
2. **Context and benefit.** Model, variant where relevant, cell type, developmental stage, expected function and outcome measure.
3. **Basis for candidacy.** Observed recovery or predictive hypothesis, with the sources, conditions and relationships supporting the link.
4. **Limits and contradictions.** Conflicting results, alternative explanations, dependencies among sources and missing data.
5. **Next test and decision.** The simplest comparison that could change the assessment, with criteria for retaining or rejecting that hypothesis or leaving it unresolved.

Keep unknown fields visible. Phenotypic rescue can support candidacy while the mechanism is still being worked out. If a discriminating test is still unclear, refine the question before moving to decisive experimental evaluation.

### 7. Assessing evidence and convergence

Trace evidence to its origin when judging independent support across algorithms, websites or data families.

| Situation | Interpretation |
| --- | --- |
| Two predictors use the same graph | Agreement between methods using shared evidence. |
| Two tools query the same signatures | Different analyses of, or access routes to, the same experimental material. |
| RNA and images come from the same experiment | Complementary measurements that may share confounders. |
| Two experiments of the same kind are performed independently | They can add corroboration if the controls and contexts are adequate. |
| A prediction is followed by controlled functional rescue | The evidence types differ. Weigh each by quality and relevance. |
| Many favorable signals coexist with a relevant conflicting result | The conflicting result still requires an explanation. |

Convergence must concern compatible propositions, with the same benefit, consistent direction and transferable context. Complementary interventions can act in different molecular directions. Explain how each would contribute to the shared benefit.

Weigh counterevidence by quality and relevance. Supporting and opposing results can carry different weight.

Distinguish what the source reports, what the code implements, what the authors tested, what was independently reproduced, what LEGEND verified, and what transfers to WOREE. Accessing a page or repository confirms its existence. Implementation and biological validation require separate evidence.

### 8. Two separate priorities

| Priority | Question | Main criteria |
| --- | --- | --- |
| Research | Which candidate best clarifies an important question through an interpretable test? | Quality of rationale, informativeness, controls, available model, cost and time. |
| Development | Which candidate has a credible path to benefit in its intended use? | Relevant evidence, target exposure, safety, formulation, availability, interactions and access. |

Begin pharmacological assessment early and interpret each limitation against the decision at hand. A probe without pediatric data may still be useful in the laboratory. Insufficient exposure may prevent one use while leaving the mechanism relevant.

For cerebral effects, assess exposure in the target tissue. For a peripheral mechanism, explain the chain leading to neurological benefit. Consider blood–brain barrier penetration where the mechanism requires it.

To compare in vitro concentration with human dosing, establish exposure, duration, the unbound fraction where available, and experimental context.

Record one of three outcomes and its reason.

- **Favorable.** The evidence supports the requirement within a defined scope.
- **Unfavorable.** A documented barrier applies to the intended use.
- **Unknown.** Evidence is missing or cannot be transferred. Clarify the question and defer decisions that depend on the result.

Supplement, OTC and prescription status do not determine biological candidacy. Consider identity, quality, formulation and availability where they affect the experiment or development. Easy purchase leaves pediatric suitability unestablished.

Avoid multiplicative formulas and uncalibrated numerical weights. Allow reasoned comparisons, ties and candidates with insufficient assessment. A predictive score does not estimate the probability of clinical success.

### 9. Choosing external resources

Choose a tool to address a specific gap. Compare it with the simplest alternative and resources LEGEND already uses.

| Example resources | Question they can help answer |
| --- | --- |
| MATRIX, TxGNN | Which associations warrant further investigation? |
| INDRA, DisMech, NetworkCommons/CARNIVAL | Which relations and directions can support a mechanistic hypothesis? |
| LINCS, SigCom, L2S2, drugfindR | Which perturbations produce similar or opposing signatures? |
| JUMP/Cell Painting | Which perturbations alter an observable cell state? |
| DepMap and suppressor screens | Which genetic interactions suggest compensation experiments? |
| COBRApy | Which interventions are compatible with an explicit metabolic model? |
| HPO and SIDEKICK | How can we connect phenotypes, indications and adverse events while distinguishing their relations? |
| SynergyFinderR | How can we analyze experimental responses to combinations? |

The table maps possible uses. Before applying a tool, verify its actual inputs, relevant coverage, code, data and model-weight licenses, maintenance and whether outputs can be retained. Verify WOREE applicability separately.

A project's GitHub repository, Hugging Face page and paper share an origin. LLM agents can search, extract, compare and use tools. Agreement between their outputs leaves independent biological validation outstanding.

Prefer existing components, small integrations, isolated environments and replaceable implementations. LEGEND preserves provenance, contradictions, inputs, outputs and reproducibility even when it uses an external implementation.

### 10. Using LEGEND tests to improve decisions

Keep the lessons from the supplied diagnosis distinct.

- A missing link leaves literature coverage unresolved.
- A correct identifier locates a source. Verify separately that the source supports the proposition.
- Signature reversal leaves functional recovery unestablished.
- A passing software test establishes the tested technical behavior. Biological validity requires corresponding evidence.

Connect each result to the actual data, version, method, context and endpoint. A negative result for one configuration applies to that configuration. Repeat a test when a change could affect the answer.

For negative results, distinguish absent signal, insufficient coverage, query errors, missing links and uninformative models.

### 11. Initial application to the module

Start with a small group of previously assessed candidates, including favorable, contested and incomplete cases.

Use existing evidence to complete each candidate record and compare the two priorities with the current ranking. Measure whether:

1. selection or ordering changes and what evidence accounts for the change;
2. questions and next tests become more precise;
3. previously hidden duplication, dependencies or contradictions emerge;
4. unnecessary checks can be avoided while retaining informative candidates.

The outcome may be to retain the schema, simplify it or leave the comparison unresolved. Stabilize fields that help decisions. Introduce parallel registers or mandatory procedures only once their usefulness has been demonstrated.

Apply critical review in proportion to the decision throughout the work. Focus deep audits on the links that affect the decision.

### 12. Operating rule

**For each candidate, show how the observation, prediction, intended benefit and decision-changing test connect.**

Keep recovery, compensation and partial benefit open. Keep uncertainty visible. Increase evidence requirements as decisions progress from exploring a hypothesis to committing to an experiment or proposing development.

This document is the final methodological synthesis of the comparison. It records no new installations, biological validations, repository changes or updates to the canonical roadmap.
