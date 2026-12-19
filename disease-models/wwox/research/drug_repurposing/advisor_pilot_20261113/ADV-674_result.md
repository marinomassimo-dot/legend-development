# ADV-674 — Does the proteostasis row assume a compartment, and is it the one P252A names? Already asked and answered in held records; one residue in a current file is stale; the other-five expectation holds inside a stated perimeter

**Window:** IT Orchestrator, 2026-12-19. Premise check and comparison only: **no compound, inhibitor or intervention is proposed, and a degradation route is not read as a therapeutic direction** (one allele, one transgene system, one paper). No dose or concentration figure of any reagent appears here. Nothing here is medical advice. No new data, no spend. `therapeutic_strategies_current.md` (a `BATCH_COMMIT` file) was not edited. I did not open the P252A figure; ADV-669's read is taken as ADV's.

## 0 · Step 0 (duplicate check by content): the question is asked and answered, in five held places
| Place | What it holds on compartment |
|---|---|
| `analysis/wwox_missense_stability_census_20260922.md` §6.1(d) | the P252A route row by row: proteasome inhibitor no accumulation; lysosome inhibitors restore protein; the macroautophagy inhibitor has no effect; HSC70 co-precipitates the mutant and not the wild type; localisation with LAMP1 and **not** LAMP2A, class "route under-determined"; four bounds that "must never be stripped" (no half-life number reported; CMV-driven Flag transgene; thyroid-carcinoma and HEK293T lines; ClinVar Benign) |
| `analysis/wwox_missense_cma_degradation_audit_20260921.md` | the same paper audited at body-text level: "lysosome-dependent, proteasome-independent, macroautophagy-independent"; **CMA named, not established** (LAMP2A zero occurrences, motif never mutated, HSC70 never knocked down, Results say "we speculated", the legend for co-localisation says "has a trend"); **"no figure image was inspected"** |
| `analysis/q230p_true_frontier_20260922.md` DEC-2 and DEC-3 | "no WWOX allele has a route established except P252A, a different allele"; CMA "named, NOT established"; the protocol for Q230P is proposed and unrun |
| `analysis/proteostasis_rationale.md` §4 and §5 | the proteasome default is declared **false as stated** ("the clearance route must be measured, not assumed"); the experimental path separates synthesis, insolubility and turnover and calls for proteasome **and** lysosome perturbations |
| `analysis/mechanism_intervention_map.md` N-11 and N-12 | the ER-chaperone rationale withdrawn as "wrong compartment" (WWOX cytosolic; route lysosomal for P252A); HSP70 amplification kept as **a hypothesis of harm, untested**, "HSC70-associated lysosomal turnover", with the limits stated |
So **the question is already asked and answered**; this result is a pointer plus the three things the records leave open.

## 1 · Does TX-003 assume a compartment? No on the stated mechanism; yes in one place, and that place is stale
- **The TX-003 mechanism and next-action lines are compartment-agnostic by design**: Q230P has normal transcript and undetected protein; "synthesis, insolubility and degradation are not discriminated"; CMA is "not assigned to Q230P"; the next action is "brief proteasome/lysosome perturbations". The repository never wrote the proteasome default into the row, and `proteostasis_rationale.md` §4 names it as the textbook default that failed.
- **Where a compartment IS implied: the family list in the same row.** Family 3 reads "indirect proteostasis regulator (HSP70/HSP90, heat-shock response; e.g. 4-PBA, TUDCA, already in pediatric use)". N-11 withdrew the ER/secretory rationale for those two as the wrong compartment, and N-12 records HSP70 amplification as an untested hypothesis of possible harm for a lysosomal, HSC70-associated route. **The current-file row does not carry either withdrawal**, and the hypotheses ledger entry for the same row still says the chemical chaperones "have much better profiles". That is a **record inconsistency, not a new finding about the biology**: the map and the current file disagree. It is routed here, not edited (`BATCH_COMMIT`); it needs a commit candidate through the curator.
- **Mismatch the other way is also on record**: DEC-2 states "the class transfers; the conclusion does not": P252A is ClinVar Benign in a person with no WWOX-related nervous-system disease, on an overexpressed transgene. So the P252A route cannot be the route of Q230P (the row's example allele) and the records already say so. **N-11 and the map's constraint line state "the route is lysosomal" without the Q230P qualifier in the line itself**; N-12 carries the qualifier. A reader of the constraint line alone gets a wider statement than DEC-2 allows.

## 2 · Is the compartment the one the measurement names?
The measurement names **lysosome-dependent, proteasome-independent, 3-MA-insensitive loss of an overexpressed P252A protein that binds HSC70 and is K63-ubiquitinated**; it does **not** name chaperone-mediated autophagy. ADV's brief says "lysosomal and chaperone-mediated"; the repository's own audit holds a narrower sentence: **lysosome-dependent with HSC70 association; CMA is a proposal the paper's own Results voice as speculation.** I record that difference, because "chaperone-mediated" would otherwise propagate into later rows as a route. The figure read (ADV-669) is consistent with the text records on every route arm and adds the printed significance pattern and the chase kinetics; whether it changes any route statement I cannot say, since I did not read the figure and the audit did not either.

## 3 · The expectation tested: do the other five of the six have any route evidence?
**Held full text searched for route and inhibitor terms** (MG-132, bortezomib, lactacystin, epoxomicin, proteasom*, lysosom*, chloroquine, bafilomycin, NH4Cl, leupeptin, autophag*, cycloheximide, CHX, half-life, pulse-chase, ubiquitin, HSC70, HSPA8, LAMP). **Population: the longest held text of each paper under `files/fulltext`, tags stripped; supplements and figure images not searched.**
| Variant (source) | Text searched | Hits |
|---|---:|---|
| P252A, P282A (Zhang 2025, PMID 41124647) | 92,397 characters | **positive control fires**: 21 lysosom*, 22 autophag*, 14 HSC70, 7 CHX, 4 chloroquine, 7 proteasom*, MG-132; P282A carries no degradation phenotype, so there is no route to name for it |
| P47T (Mallaret 2014, PMID 24369382) | 47,274 characters | **0 hits** |
| P47T (Hussain 2023, PMID 36828035, two text files) | about 100,000 characters each | **0 hits** |
| Q230P (Johannsen 2018, PMID 29808465) | 36,514 characters | **0 hits** |
| G372R (Steinberg 2021, PMID 34268881) | 127,765 characters | **0 route hits**: the single "autophag" is a differentially expressed gene-list item, and the "lamp" hits are patch-clamp software |
| A141T (Ongen 2026) | not held | **cannot be tested**; the source is not held |
**Expectation confirmed inside this perimeter**: of the five variants other than P252A, **none of the four whose source I could search has any route evidence in the held text, and the fifth cannot be searched.** Limits: held text only; supplements and figure images (for example Mallaret's figure files) not searched; PubMed query Q12 recorded in the census found only the P252A paper, which agrees but does not extend the perimeter.

## 4 · Answer
- **Does the row assume a compartment?** Not in its mechanism or next action, which are agnostic and say so. Its family list (family 3) carries two examples the map withdrew on compartment grounds and a heat-shock class the map records as an untested hypothesis of harm.
- **Is it the one the measurement names?** The row does not name one; the measurement names lysosome-dependent loss with HSC70 association for **a different, benign-class, overexpressed allele**, and the records already refuse the transfer to Q230P.
- **The one actionable item:** the current file and the hypotheses ledger still carry the ER-chaperone examples and lack the N-11 and N-12 qualifications; this is a candidate for the curator's commit queue. I propose no compound and no change of rank.
- **ADV's own framing, one word:** "chaperone-mediated" is, in the held record, HSC70-associated; CMA is not established.
- **Not conflated with SOL-3**: the pellet question (is Q230P protein insoluble) is a different compartment question with a different answer, and none of the above bears on it.

## 5 · What I checked, beside what I infer
**[checked]** the five records in section 0 (read at the cited passages); TX-003 and TX-004 rows in the current file; the hypotheses-ledger line; the term counts in section 3 (script run over the held texts, positive control fired). **[taken from others, not re-read by me]** the figure facts from ADV-669. **[inferred]** that the TX-003 family-3 examples are stale against N-11 and N-12 (the current file is read as of today; the commit history of those lines was not traced); that P282A has no route to name (from the paper's own finding of no degradation, not from a separate search).

## 6 · Addendum (2026-12-19, after ADV's adjudication): the supplement text, searched
ADV named the limit that supplements and figures were not searched. The supplement half of it, searched with the same term list (adding no new term). **Population: every file held under `files/supplement` and in the paper's `_assets` or supplement folder for the four searchable sources; text-readable means PDF, text, Word or Excel.**
| Source | Files held | Text-readable | Route terms |
|---|---:|---:|---|
| Mallaret 2014 (PMID 24369382) | 0 | 0 | nothing to search |
| Johannsen 2018 (PMID 29808465) | 0 | 0 | nothing to search |
| Hussain 2023 (PMID 36828035) | 9 | 0 (all images) | cannot be searched without reading images |
| Steinberg 2021 (PMID 34268881) | 43 | 19 (2 Word, 10 Excel, 4 PDF, 3 text) | hits in 3 files, **all gene names or gene-set labels in differential-expression tables** (a proteasome-assembly gene, an autophagy-associated gene, a lysosomal membrane protein family member); **no route experiment** |
So the supplement half of the limit shrinks but does not close: for two sources there is no supplement held at all, for one it is images only (a reader's job, not a search's), and for one the readable supplements carry no route experiment. The figure half of the limit is unchanged.
