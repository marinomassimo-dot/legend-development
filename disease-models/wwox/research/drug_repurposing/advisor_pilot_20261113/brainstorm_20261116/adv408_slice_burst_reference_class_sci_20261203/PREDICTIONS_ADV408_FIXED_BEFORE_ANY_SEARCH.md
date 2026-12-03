# ADV-408 predictions, inclusion rule and coding rules, fixed before any search (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Rodent slice pharmacology at receptor-class level; no individual-level detail; **no dose, concentration, regimen or exposure figure of any compound anywhere in this folder** (receptors are named by class and the word "blocker"; compound abbreviations appear only inside search strings in section 5). No outside contact, no spend, no mandate bound. RP-045 and the sealed ADV-174/ADV-175 material untouched; no SCI_CODEX file opened. No external report is involved, so no report hash applies.

**Disclosed before the predictions (not blind):** I read ADV-408, ADV-382 (result, including its prior 0.6 / 0.3 / 0.1 and its nearest precedent, Digby 2017, PMID 27838344), ADV-394 (style of a reference class: S1 n, k, exact interval, comparator defined before comparing) and the S-KO slice-burst note (West 2018 is adult epileptic rat tissue; Qiu 2007 is immature hippocampus with M-current, not a receptor-block study). I have run no search for this assignment. Duplicate check (2026-12-03): `grep -rIl` over `disease-models/wwox` for four AMPA-antagonist abbreviations gave no file that tabulates burst outcomes under receptor block (the hits are dossiers, audits and briefs of other questions); the ADV-384 paediatric map holds one abstract-level slice row of unstated age (PMID 22433907) and no burst-outcome table; ADV-399 is a cold read of the slice brief. The table is therefore new as a reference class.

## 1. Inclusion rule (fixed before the search; never edited after a row is seen)

A row (a *study cell*) enters if **all** of I1 to I5 hold:

- **I1 Preparation.** Acute slice or organotypic slice culture of mouse or rat neocortex (incl. cingulate, barrel, entorhinal and other cortex, flagged by region) or hippocampus. Thalamus-only, brainstem, spinal cord, retina, dissociated culture and in-vivo recordings are out.
- **I2 Age.** Tier T1: stated age wholly within P7 to P21. Tier T2: range partly overlapping that window, or only "immature", "juvenile", "developing" with no number. Outside the window (adult, or only P0 to P6) = not counted; such papers are listed in the exclusion log, and an outside-window paper may be *named* as an opposite-direction illustration but never counted.
- **I3 Activity.** Epileptiform or network bursting in the slice: interictal-like, ictal-like (seizure-like events) or recurrent network bursts (spontaneous, or evoked and recurrent), incl. giant depolarising potentials when the paper treats them as network bursts. A single synaptic response, an Up state not described as epileptiform or as a burst, and **non-synaptic bursting (zero-calcium or equivalent)** are out (non-synaptic bursts test no receptor-dependence question; exclusions are counted).
- **I4 Block.** A block of AMPA/kainate receptors (class label **AMPAR**; a kainate-only selective agent is out), of NMDA receptors (**NMDAR**; competitive, channel, glycine-site; a GluN2B-selective agent alone is a subtype-selective row, counted only in sensitivity) or of both together (**BOTH**), applied to slices that were already bursting (timing **E**, established). A design in which the block was present before induction (timing **P**, prevention) is recorded and counted only in sensitivity.
- **I5 Outcome stated** for that block, at abstract or body depth, in the paper's own words or data. If the abstract does not state the outcome of that block, the row is "not codable at abstract" and is listed with its reason; it is counted only if the open full text is then read to the Results sentences for that experiment (depth `body`).

**Counting unit.** One count per (paper, stratum, block class). Several regions, ages or sub-experiments of one paper under the same stratum and block class are merged by the modal outcome; a tie is coded `reduced`. Study cells of one paper are not independent, so this is the primary unit; rows are kept in the table at finer grain only when they differ in stratum or block class. Species counts are reported beside the numbers.

**Strata (not exchangeable; reported separately and never pooled in the primary result).**
- **G** genetic model (knockout, knock-in, transgenic, mutant; spontaneous bursting in the slice).
- **A** acute pharmacological or ionic model (low or zero magnesium, 4-aminopyridine, raised potassium, GABA-A blocker, kainate or other bath convulsant, high-frequency evoked) in a wild-type or naive slice.
- **O** other (slices from animals made epileptic or injured in vivo, developmental physiological bursting, spontaneous activity of cultures). Listed, counted in its own cell, not compared with the prior.

Sub-label for A: **A-LowMg** (low or zero magnesium) versus **A-other** (the rest), because the Wwox slice bursts at near-physiological magnesium with NMDAR dependence and the low-Mg models are themselves NMDAR-weighted.

**Outcome categories (per receptor-block class).** `abolished` (the authors state bursts eliminated or fully suppressed in the preparation or in all or nearly all slices); `reduced` (a stated decrease in incidence, frequency, amplitude or duration with bursts persisting; a block that abolishes one component, e.g. the ictal-like phase, and spares another is `reduced`, with `component` in the note); `unchanged` (no effect, resistant, persisted without stated change); `increased` (a stated rise in burst frequency, duration or incidence, or a new burst form emerging). Each row also carries: **depth** (`body`, `abstract`, `citation`), a **block-verification flag** (`V` the paper measured the residual receptor response; `U` unmeasured, class-standard use only), age tier, region, species, model, a locator (section, figure, sentence or abstract sentence).

**Depth rule for counts.** Primary counts use `body` and `abstract` rows. `citation` rows (an outcome known only through a sentence of another paper) are listed and counted only in a sensitivity.

**Mapping to the ADV-382 prior (fixed now, two ways, because the prior's wording is ambiguous).** M1 (primary, nearest to "bursts fall or are abolished"): reduction-or-abolition = `abolished` + `reduced`; partial persistence = `unchanged`; rise = `increased`. M2 (stringent): reduction-or-abolition = `abolished` only; partial persistence = `reduced` + `unchanged`; rise = `increased`. For the NMDAR block the same mapping is reported (no prior exists; the comparison is descriptive).

**Statistics (fixed now).** Exact Clopper-Pearson 95 percent intervals per category; Dirichlet-multinomial shrinkage of the prior toward the class counts with prior strength n0 = 5 and n0 = 10 (labelled assumption; reported as "what the prior would be if the class proportions were allowed to inform it", ADV-381 style) computed only for cells with n of at least 5; cells with n below 5 are "not informative, prior not updated". A paper-level count (one per paper per block class, ignoring stratum) is reported as a dependence check.

**Search stopping rule (fixed now).** Routes and query strings of section 5, each run once; a record is screened in only if its title or abstract contains at least one burst term, one receptor-block term and one slice term (regex fixed in section 5). Candidates are read at abstract depth first; an open-access PMC full text is read to the Results sentences of the relevant experiment for at most 20 papers whose abstract does not state the outcome or is the only evidence for a high-weight row. Stop after the planned queries; no query is added after counts are seen, except the opposite-direction query Q7 which is planned now. A challenge page, refusal or non-200 answer ends that route; it is recorded and not retried.

## 2. Two explanations, observables, counterexamples (fixed before any table)

- **E1 (report bias).** Abstracts and published block experiments over-report effective blocks, so the abstract-depth reduction-or-abolition share is above the true class share. Observable: the abstract-only share exceeds the body-depth share in the same cell. Counterexample: body share at or above abstract share.
- **E2 (the model's own driver).** The outcome of an AMPAR block depends on what drives the burst: models relying on fast recurrent excitation (GABA-A block, 4-aminopyridine, raised potassium) show a higher abolition share than NMDAR-weighted low-magnesium models, where AMPAR-block persistence and NMDAR-block abolition are expected. Observable: within A, the abolished-plus-reduced share under AMPAR block is lower for A-LowMg than for A-other. Counterexample: A-LowMg share equal to or above A-other. (If E2 holds, the prior should be model-specific, and the Wwox slice, near-physiological Mg with NMDAR-dependent spontaneous bursting, is closer to A-LowMg or to G than to A-other.)

## 3. Predictions (probabilities before any search)

1. Primary reference class (T1 and T2, body and abstract, M1, unit as above) **reaches n of at least 10 for AMPAR in stratum A: 0.85; in stratum G: 0.07**; for NMDAR in A: 0.80; in G: 0.30. T1 alone reaches n of at least 10 for AMPAR in A: 0.55.
2. AMPAR block, stratum A, M1: **reduction-or-abolition share 0.70 to 0.90: 0.60**; point estimate at or above the prior 0.6: 0.80; exact 95 percent interval contains 0.6: 0.65. Abolished alone (M2) 0.35 to 0.65: 0.60.
3. AMPAR block, stratum A: `increased` count of at least 1: 0.30; `unchanged` count of at least 2 (the opposite-direction cases are findable): 0.80.
4. NMDAR block, stratum A, M1 reduction-or-abolition share 0.55 to 0.85: 0.60; its `unchanged` share above that of AMPAR: 0.50 (no direction expected, stated to be scored).
5. Stratum G: at most 4 codable cells for AMPAR (0.85); of those, at least half `unchanged` or `reduced` rather than `abolished`: 0.60 (genetic spontaneous bursting often rests on NMDAR-weighted drive in the immature slice; low confidence).
6. E2 observable present (A-LowMg AMPAR reduction-or-abolition share below A-other) if both sub-cells have n of at least 4: 0.60.
7. E1 observable present (abstract share above body share) if both depths have n of at least 4: 0.65.
8. Rows with block verification `V`: at most 3 of all codable rows: 0.80 (the ADV-382 prior is conditional on a verified near-complete block; most of the class is unverified use, which biases toward `unchanged` if the block is incomplete).
9. Shrunk prior at n0 = 10 for AMPAR in A moves reduction-or-abolition by at least 0.05 from 0.6: 0.55; moves `increased` below 0.05: 0.50.
10. Route log: a challenge page or refusal occurs on at least one request: 0.15 (all routes are public APIs).
11. Blind recompute by one delegate reproduces every n, k and interval of the primary tables exactly: 0.85.
12. At least one opposite-direction case (AMPAR block did not stop the bursts) is found in T1: 0.70; one in which a block **increased** bursts (any receptor block, any tier counted): 0.35.

## 4. What would move the AMPAR-arm prior (fixed now, so that it is a rule and not a reading)

Compared with 0.6 / 0.3 / 0.1: a shrunk reduction-or-abolition value (n0 = 10, stratum G if n of at least 5, otherwise stratum A-LowMg if n of at least 5, otherwise stratum A) at 0.72 or above would move the arm's reduction share up by 0.1, **and says that the "persistence under verified block" reading rule in ADV-382 section 1 becomes the stronger discriminator (more persistence is surprising)**; at 0.48 or below, the opposite; between, no edit. A stratum with n below 5 never moves the prior. The weight of the nearest precedent (Digby 2017, an evoked Up state, not epileptiform; not counted in I3) is stated as "one of N" against the class after the count.

## 5. Routes and query strings (fixed now; each once; times and result sizes logged in `receipts/`)

Burst terms: epileptiform, interictal, ictal, seizure-like, "network burst*", "giant depolarizing", bursting, "paroxysmal". Block terms: AMPA, NBQX, CNQX, DNQX, GYKI, "non-NMDA", "kainate/AMPA", NMDA, APV, AP5, "MK-801", "D-AP5", "glutamate receptor antagonist". Slice terms: slice, slices, "slice culture", organotypic.

| Id | Route | Query |
|---|---|---|
| R1 | Europe PMC REST (search, lite then core for hits) | Q1 immature AND slice AND epileptiform AND AMPA-class block terms |
| R1 | same | Q2 immature AND slice AND epileptiform AND NMDA-class block terms |
| R1 | same | Q3 genetic AND slice AND spontaneous epileptiform or network bursts AND (APV OR NBQX OR CNQX OR "glutamate receptor antagonist") |
| R1 | same | Q4 low or zero magnesium AND immature AND slice AND receptor-block terms |
| R1 | same | Q5 4-aminopyridine OR bicuculline OR picrotoxin OR gabazine OR high potassium AND immature slice AND receptor-block terms |
| R1 | same | Q6 organotypic or slice culture AND epileptiform or bursts AND receptor-block terms |
| R1 | same | Q7 (opposite direction) resistant OR persisted OR unaffected OR increased AND epileptiform AND (NBQX OR CNQX OR GYKI OR "non-NMDA") AND immature OR neonatal OR developing |
| R1 | same | Q8 neonatal OR immature AND (network bursts OR giant depolarizing) AND receptor-block terms |
| R2 | PubMed through the PubMed connector (`search_articles`) | the same Q1 to Q8 in PubMed syntax, ten records per query at most, **only to catch records Europe PMC missed** (record the number of new eligible rows from R2) |
| R3 | Europe PMC citation lists (`/citations` endpoint) | one run for Digby 2017 (PMID 27838344) and one for Breton 2021 (PMID 34187982, if the identifier resolves; else by title), screened by the same I1 to I5 regex |
| R4 | PMC OA full text of papers that need body depth (PMC id resolved first) | keyword-in-context windows around receptor-block terms, then the Results paragraph |

Screening regex (applied to title plus abstract, case-insensitive): burst term AND block term AND slice term (as the lists above); fixed before any record is seen.

## 6. Delegate (planned)

One delegate, `legend-delegate`, dispatched as sonnet with effort medium, blind: it receives the coded table (TSV with identifiers, stratum, block class, tier, depth, outcome, flags) and the counting, mapping and interval rules of sections 1, and no result, no prediction and no repository file. It recomputes every n, k, proportion, exact interval, the M1 and M2 mappings, the A-LowMg versus A-other split, the abstract versus body split and the shrunk prior at n0 = 5 and 10. One run; scoring of prediction 11 after it returns.

## 7. Limits stated in advance

Publication and abstract-reporting bias (E1) cannot be removed from a literature class; most rows will be unverified blocks; the age window is narrow and most classical burst pharmacology is adult tissue (excluded); a count of study cells is a count of reports, not of preparations; the prior being calibrated is for a genetic model under near-physiological magnesium, a stratum this class may barely fill.
