# MDT phase 1: assessment and proposal (HE, 2026-11-29, ADV-340)

Hypothesis level. Research support for specialist evaluation; nothing here is medical advice or a therapeutic recommendation. Assessment only: nothing was implemented, and no registry, dossier or tool was changed.

## One-page summary

**Recommendation.** Do not build MDT (Mechanism-Driven Treatment beyond conventional indications) as something new. **Add a short block of questions to the decision-dossier template LEGEND already has**, and try it on four cases. No new agent, pipeline, score, scale, table, graph engine or PK/PD module.

**LEGEND already has more than expected.** A decision-dossier template with a causal chain that marks the weakest link, a safety cell, a strongest rival and a shared-assay field; a portfolio row that already names the **one experiment that would settle many parked compounds** (RP-047); a census of interventions tried in WWOX-deficient systems; structured cards that keep disease and drug assertions apart; a roadmap pilot that already uses ethosuximide and perampanel as references; blind verification and external-report integration. These exist **in places and are not applied across compounds**.

**What is really missing** (small):
1. No field asks directly: *what does WWOX evidence add that the standard indication does not, or nothing?*
2. Target validity and drug validity are not two separate verdicts.
3. The target's normal function, and effects in other WWOX domains in both directions, are not a routine row.
4. What is still missing before a specialist could assess a hypothesis is not one list.

**Three checking habits need a written recipe, not a tool** (section B2): resolve a paper's identifiers before calling it new; list which experiments of a paper were used; verify "never tested" in primary full text.

**Three findings** (section 0):
1. The DisMech ethosuximide report says the drug was never given to a Wwox mutant. **False**, and LEGEND already holds the experiment. It raises the preclinical maturity of the hypothesis; it shows neither a causal role of Cav3 nor an effect on spontaneous seizures.
2. The DisMech perampanel report's myelin line is **partly held, partly missed**: two of its four key sources were already used, two were not.
3. 224 of 235 compound checkpoints contain "park" or "defer". Mostly an **honest stop for lack of a WWOX experiment**. LEGEND has already named a shared experiment (RP-047); nobody inside LEGEND holds the preparation, and any approach or spend is the operator's.

**Critical observation.** A reasoning layer cannot reduce uncertainty that comes from experiments nobody has run. Its realistic gain is to say plainly when there is **no** incremental WWOX rationale, to expose the one link that would break a rationale, and to catch false statements, ours or others'.

**Cost of the test:** about 0.45 to 0.6 million output and 30 to 50 million cache-read tokens (Sonnet delegates, from one measured comparable run), plus the coordinating window. The weekly limit is not exposed, so no share of it is given.

**Decision asked of the operator:** approve the four-case test (yes, no, or other cases).

## 0. The findings, with locators

### 0.1 Ethosuximide has been given to Wwox-null mice

* **Report claim** (MDT_03, summary and limitations): ethosuximide was never administered to a Wwox mutant, in vitro or in vivo; its evidence-tier axis B is 0.
* **Source:** PMID 32000863 (Cheng 2020). Methods, "Induction of seizure": ethosuximide 150 mg/kg i.p. 45 minutes before PTZ. Results and Fig. 7b legend: PTZ 30 mg/kg gave higher seizure activity in `Wwox−/−` mice; ethosuximide pretreatment suppressed it and had no effect in `+/+` and `+/−` mice given that low dose. (Doses are the experimental conditions of a mouse study.)
* **Checked by HE:** the held PMC XML (Methods, Results sentence, legend). Figure image not re-read. The two arms of six are recorded in `ethosuximide_severity_bounds_20261123/README.md`.
* **Already in LEGEND:** `ethosuximide_20261123/` (the main dossier, with `dismech_comparison_20261127.md`), `ethosuximide_severity_bounds_20261123/`, `analysis/downstream_wwox_independent_rescue_census_20260921.md` (row 6), portfolio row RP-026.
* **What it establishes:** a drug effect in a WWOX-deficient animal: acute pretreatment, one provoked-seizure assay, one laboratory, small groups.
* **What it does not establish:** a causal role of Cav3 or of any T-type current; efficacy on spontaneous seizures; selectivity for the knockout. The September census calls the effect genotype-specific in its own figure; RP-026 later qualifies this (not separable from a young-age effect plus a floor, an inference from rat data; no genotype-by-drug test). Keep these statements apart.
* **Consequence:** the report was wrong on its most important point while citing the same paper for lithium. The operator read the full text and confirms it (relayed by ADV, 2026-11-29). SCI notes that a PubMed query pairing ethosuximide and Wwox returns nothing, so an abstract search misses the arm.

### 0.2 The perampanel myelin line

Four sources carry the report's claim that AMPA and kainate signalling holds back oligodendrocyte precursors. Descriptions according to PubMed.

| PMID | What it is | In LEGEND at `c10e7dc9e` |
|---|---|---|
| 26985043, [doi](https://doi.org/10.1523/JNEUROSCI.4329-15.2016) | perampanel and NBQX in preterm rabbits with haemorrhage | **used** in `perampanel_20261122/README.md` (cited as PMC4792944); maturation and apoptosis measures attributed to NBQX only |
| 28608780, [doi](https://doi.org/10.7554/eLife.28080) | deleting AMPA subunits in precursors **reduces** oligodendrocyte survival, the opposite direction | **used** in the same file, cited by DOI |
| 9655812, [doi](https://doi.org/10.1242/dev.125.15.2901) | AMPA and kainate agonists reduce precursor markers in rat cerebellar slices; a non-NMDA antagonist raises them | **absent** (named since by SCI's cross-check, abstract level) |
| 34058792, [doi](https://doi.org/10.1002/glia.24033) | AMPA/kainate receptors mediate a maturation defect in an HIV-supernatant culture model | **absent** |

* **How searched:** all 19,007 tracked files at `c10e7dc9e`, `git grep -F -i`, each source by PMID, DOI, title fragment and PMC id, first authors for two; also the untracked `files/` tree. A blind verifier searched again and found no hit for the two absent ones. PDFs and compressed files were not searched. (28608780 also sits in the reference lists of two held, unrelated full texts.)
* **My own error:** a first search by PMID alone reported all four absent. The two used ones are cited by DOI or PMC id and have no read receipt and no paper record.
* **The miss:** the direction that favours blockade outside an injury model was not retrieved. The injury result and the opposite, trophic, direction were.
* **Unresolved:** the report models free perampanel at 35 to 143 nM from total concentrations and an assumed free fraction; the same README records a measured mean free plasma concentration of 16.3 nM in a paediatric refractory cohort. Cohorts differ, neither is a brain concentration, and the dossier declines to convert plasma into tissue block.

### 0.3 "Park or defer"

* **Count:** `continuous_compounds/README.md`, section "Current checkpoint"; entries are blank-line paragraphs starting with a bold name: **235**. Matching the whole words park, parked, parking, defer, deferred, deferring (case-insensitive): **224**.
* **Of the 224** (coarse word patterns, not a reading): 175 contain one of reopen, until, pending, unless, once, if, when, before; 199 name WWOX in a sentence that parks or states a condition.
* **Judgement:** mainly the normal record of an honest stop, waiting for direct WWOX or native measurements and exposure. It is a bottleneck for the operator's purpose only because that measurement does not exist yet.
* **Already seen by the lab:** RP-047 ("shared missing anchor of the continuous compounds programme", from ADV-213 and ADV-214) states that one genotype-by-compound factorial with measured concentration, three compounds of three classes, would turn many parked dossiers into reopening or closure. Its status is waiting.

### 0.4 Baseline for measuring gain (SCI, ADV-341)

`advisor_pilot_20261113/brainstorm_20261116/adv341_mdt_dismech_crosscheck_sci_20261129/`.

* **Contradicted, factual:** the ethosuximide arm (0.1); "perampanel has no effect on kainate responses" (PMID 35654603 reports inhibition of GluK5 and Neto-containing receptors; abstract level, no receipt).
* **Narrowed:** the 2 to 3 fold Cav3 rise (on the held arithmetic T-channel availability comes out *lower* in the knockout; the factor depends on the assumed curve and baseline); conduction impairment (latency only); lithium "abolishes"; firing gain; transfer from other epilepsies.
* **Absent from LEGEND:** the Cav3 PPxY motif scan; a zero count there carries no statistical weight.
* **The reports' own, unvalidated:** the 21/36 verdict, chain scores, tier table, graph "reach".
* **Limits:** no paper reopened; unheld papers at abstract level; no blind reader.

Score corrections and changed decisions, not the reports' numbers.

## A. What exists

| Capability asked | Existing | Where |
|---|---|---|
| Causal chain with weakest link and evidence class | yes, 4 links; filled for 10 opportunities | `advisor_pilot_20261113/brainstorm_20261116/generative_engine_funding_adv_20261119/it_adv092_20261119/` (template, `opportunities.tsv`, `framework/scripts/funding_view.py`); some step grading in `openscientist_retest_20261108/` chains |
| Strongest rival, decisive uncertainty, outcome-to-decision table, interpretable null, safety cell | yes | same template, sections 2a, 2b, 3 |
| Shared missing measurement | yes: template "shared assay", the view's shared-assay section, RP-047 | same; `research_portfolio.tsv` |
| Interventions tried in WWOX-deficient systems, with direction and locator | yes, dated 2026-09-21 | `analysis/downstream_wwox_independent_rescue_census_20260921.md`; `analysis/peptide_intervention_audit_20260920.md`; `analysis/mechanism_intervention_map.md` |
| Disease and drug assertions apart; transfer, novelty, pharmacology, paediatric and interaction fields | yes, 30 curated cards | `drug_repurposing/cards/`, `cards_early/` |
| Beyond the WWOX keyword; second pass with ethosuximide and perampanel as references | stated in the roadmap | `roadmap_current.md`, point E and "Second-pass pilot". I found no result record under that name; ADV or IT to say whether it ran |
| Per-compound importance, uncertainty, what would move it | yes, for the 70 rows of the comparison table | `continuous_compounds/README.md` (231 folders in total; 48 have no README) |
| Epistemic labels, reading depth, two orders never merged | yes | `framework/instruction/epistemic_discipline.md`; roadmap |
| Hypotheses with rivals and prediction matrix | yes, some investigations | `hypothesis_packages.tsv` |
| Causal graph | sparse: 47 nodes, 46 untyped edges; 2,029 untriaged candidate propositions | `framework/scripts/pathograph.py` |
| External AI report integration, blind audit | yes, 11 reports | `openscientist_retest_20261108/` |
| Evidence-to-experiment brief for outside readers | 29 research briefs (compounds and topics) | `view/research_reports/` |
| Counter-evidence, negatives, monitoring, revival, synthesis | yes | ledgers, "reopen when" conditions, radar, DREAM |

## B. Gaps

| Need | State | Change |
|---|---|---|
| Incremental rationale beyond the indication | adjacent card fields (indication and transfer, novelty, value added, transfer limits); none asks it | one question; **"none" is a valid answer**; class: none, generic, mechanism-driven, disease-selective |
| Weakest or critical link | exists in the template | apply it; do not write a second one |
| Target versus drug | separate inputs in cards, template L1; no two verdicts; nothing in continuous dossiers | two verdict lines |
| Physiological function; both directions across domains | roadmap says look beyond the keyword; no row requires it | one row plus a logged search per target |
| Preconditions for specialist evaluation | safety cell, card pharmacology and paediatric fields | one "still missing" list; "not assessable" allowed |
| Shared missing measurement | exists (RP-047, shared assay) | extend coverage as compounds are examined |
| Counter-evidence, adversarial review, experiments, persistence, monitoring, external reports, synthesis, developmental stage | covered | **nothing new** |
| Graph reachability | the report's own figure moved from 29 to 47 percent by adding one hypothetical edge | **do not build** |
| PK/PD module | assumptions differ per case | **do not build**; state concentration, matrix, source, assumption |
| MDT-0 to MDT-5 scale, composite score | a further ordering that can hide a safety or evidence hole | **do not build**; record separate facts with sources |

Of the eleven capabilities in MDT_02, none requires a new module now.

## B2. Three checking needs raised by the operator

### Publication entity resolution

* **Existing:** `registry_records.py get`, `consumer_count.py` (PMID or DOI; PMC id only when a registry identifier line pairs them), `fulltext_receipts.py status --pmid`, `pubmed_identity_check.py`, PubMed identifier conversion.
* **Observed failure:** `consumer_count.py` returns 0 for 28608780, 26985043 and PMC4792944 although a dossier uses both papers: no registry record pairs the identifiers. Coarse count: of 1,002 Markdown files under `drug_repurposing/` linking a DOI or PMC id, 203 contain no PMID or PubMed link.
* **Recipe, no code:** before saying "not held" or "new", resolve PMID, DOI and PMC id; search all three plus first author with year and a title fragment, in tracked files and under `files/`; record the strings. In dossiers give the PMID beside any DOI or PMC link.
* **Only if this fails again:** one committed identifier table read by `consumer_count.py`. No resolution module.

### Evidence coverage: knowing a paper is not knowing its experiments

* **Existing:** receipts with a section-level coverage map; `owed_sections.py`; deep-dive manifests with proposition locators; `evidence_presence.py` and artefact notes.
* **Reference case:** 32000863 has a complete read, nothing owed, 31 locators of which 6 mention ethosuximide, so the experiment was captured. But coverage is by section: nothing lists figure panels, tables and supplements as used, unused or not acquired.
* **Recipe:** audit **per question, not per paper**. For a pharmacological or categorical question list the bearing papers' panels, tables and supplements, controls included, and mark each in the chain's locator column.
* **Possible later:** a print-only listing of figure panels against locator anchors. No experiment database.

### Categorical claims ("never tested", "no study", "only")

* **Existing:** the intervention census above; negatives written with their search perimeter; revival triggers; `fragment_source_check.py` (flags absolute and negative wording, advisory).
* **Gap:** the census is dated and nothing keeps it current; I did not find that dossiers must consult it.
* **Recipe:** (1) read the census first; (2) search held full texts, legends and supplements with the intervention's synonyms, not an abstract or a PubMed term pair; (3) open every hit at primary level; (4) write "not found after: strings, corpus, date", never "never"; (5) a second reader when a decision rests on the negative; (6) add new arms to the census by dated line.

## C. Architecture, with options

| Option | What | Benefit | Cost and risk | Verdict |
|---|---|---|---|---|
| 0. Nothing | rely on existing method | none spent | the incremental question stays unasked | fallback if the test fails |
| 1. MDT block on the existing decision-dossier template, plus the B2 recipes | a dozen lines of method | explicit, comparable, removable | pressure to fill every line with a story | **recommended** |
| 2. Option 1 plus a compound-level table or view | cross-compound listing | easier screening | maintenance | only after the test, and first by extending the existing view |
| 3. Larger build | modules, graph engine, PK/PD, agent | little beyond 1 | tokens, false precision, slows science | reject |

**The block** (added under the existing chain; the template's other sections stay):
1. Conventional indication and mechanism, one line.
2. Incremental WWOX rationale: class and one sentence. Familiarity of a drug is not evidence.
3. Target verdict; drug verdict (including free exposure against effective concentration, with assumptions).
4. The target's normal developmental role; effects on other WWOX domains in both directions; search log.
5. Mechanism-matched endpoint (not only the indication's endpoint).
6. Still missing before specialist evaluation.
7. Four separate lines: scientific interest, evidence maturity, safety, Clinical Actionability.

**Guards.** "No incremental rationale" counts as success. Two reports built on one paper are one source. Two speculative hypotheses that fit each other are not confirmation. No regimen. **Rollback:** delete the block; nothing depends on it. The SCI_CODEX register and lane are untouched.

## G. Resources

From LEGEND's records (`research/capability_scout_log.md`, scout logs, roadmap); nothing re-probed.

| Resource | Decision |
|---|---|
| DisMech | external input and comparator, always with blind verification |
| OpenScientist | existing full-input method; measured 11 packages, 22 delegates, 1.37 M output and 106 M cache-read tokens |
| Open Targets, ChEMBL, DGIdb, GtoPdb release files | already used or kept |
| BindingDB | trial only when an affinity is missing |
| OmniPath, NetworkCommons, INDRA | some existing use or plan (shipped edge tables; an optional comparison; listed in matching guidance); no new use needed for these gaps |
| OptimusKG, TxGNN, Every Cure MATRIX | keep watching; stack, licence and reopening conditions as recorded |
| DrugMechDB | not evaluated; one small check only if chains prove hard to write |
| Omics, electrophysiology, PK resources | per question, as now |

## H. Integration plan (ADV orders; IT takes E, I, J)

1. Operator and ADV decide; ADV opens or reuses a portfolio row and says how it relates to the roadmap's second-pass pilot.
2. IT: the block and the B2 recipes; E (benchmark), I (reassessment), J (specialist page from the research-brief format).
3. SCI: the four cases, in new folders.
4. Blind comparison; keep, revise or remove.
5. Only then screen existing compounds.

HE has nothing to build now. No impact on active science beyond one window.

## Test and Translational Information Gain

**Cases:** ethosuximide, perampanel (external reports exist); lithium (higher preclinical maturity, low actionability expected to stay separate); one **negative control** chosen by IT before writing (an antiseizure drug with no stated WWOX premise). A parked compound may be a fifth.

1. **A:** existing LEGEND material per case, frozen at a commit.
2. Fix 8 to 10 questions **before** B: what is added beyond the indication; weakest link; target versus drug; strongest contrary evidence; free exposure against effect; deciding experiment and ending result; harm to another domain; what a specialist still needs.
3. One producer writes B (A plus the block and bounded new reading); one verifier checks it against sources.
4. Two blind judges answer each question from A and from B in a neutral format: yes, partly, no, with the quote.
5. **Report, no score:** questions newly answered; decisions changed or hypotheses ended; source errors introduced; tokens.
6. DisMech reports as a coverage-only third arm; 0.4 lists their known errors.

**Reject B** if it answers no more questions, changes no decision, or adds source errors. **Bias:** the existing ethosuximide and perampanel dossiers already used DisMech pointers, so these cases measure the block, not unaided discovery.

**Cost estimate** (basis: the OpenScientist run, about 125 k output and 10 M cache-read tokens per package): four cases 0.35 to 0.5 M output, 25 to 40 M cache read; two judges about 0.1 M and 5 to 10 M; **total about 0.45 to 0.6 M output and 30 to 50 M cache read**, plus the coordinator. A fifth case adds about a quarter.

## Reassessment of about 250 compounds without redoing work

1. **Screen from existing text only** (whatever Markdown each folder holds, the cards and the 70 register rows; most folders have no register row): class, premise, shared-measurement label; "unclear" allowed. Order of 1 M input and 0.25 M output tokens (estimate).
2. **Group** against RP-047 and the shared assays; rank by decisions one experiment would change. Low evidence on a link does not by itself make it the next to resolve (roadmap).
3. **Deep dossier** only where an incremental rationale and a feasible measurement exist; include a few parked ones to test recovery.
4. **Actionability** only with direct or strong evidence.

Stop if the first 25 change or end no hypothesis.

## Observations for the operator

* "Why would ethosuximide work without absence seizures?" Today: an acute provoked-seizure effect in Wwox-null mice from one laboratory; no measured T-type alteration in any WWOX system; a mean cortical rebound that LEGEND's arithmetic finds far too small by itself to reach threshold (`ethosuximide_rebound_20261123/`); a conductance rise that is inferred, not measured.
* The most decisive item is not a reasoning layer but the experiment RP-047 and RP-026 describe, which is outside LEGEND's reach without the operator.
* A fluent report is not a verified one, and my own first drafts of this proposal showed the matching fault: I called absent two sources LEGEND used, and missing several things LEGEND has. Both were caught only by checking.
* The external documents carry scoring schemes of their own (for example 21/36); these should not enter LEGEND.

## How this was checked, and limits

One window. One blind verifier (Sonnet, high effort) attacked the first draft: about 30 claims confirmed; its corrections on existing capabilities, counts, resources and arithmetic are applied here (the first draft recommended a new section and a sidecar table). Section B2 was written alongside and not re-checked by it; its census claim I corrected myself. The verifier attempted one PubMed call against its instructions; it was denied and not retried. The external reports' claims rest on SCI (ADV-341) apart from 0.1 and 0.2. Resource decisions rest on earlier records. Costs are estimates.
