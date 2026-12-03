# ADV-384 result: open-literature map of perampanel in paediatric DEE (SCI window, 2026-12-03)

Hypothesis level. Nothing here is medical advice. Reference genotype class only; no individual-level fact. No dose, titration, schedule, concentration, exposure figure or recommendation appears in this folder (percentages are patient counts of outcomes, not exposures).
Cost (model census): session_model_census.py on the orchestrator transcript (own project folder, taken before this line was written): 50 turns, one model (claude-sonnet-5-5), effort high, birth context 32,294, peak context 195,284, cache read 5,233,648, output 43,438 tokens. Delegates (not in that transcript): producer about 121k subagent tokens, 42 tool uses; label reader about 54k plus a follow-up. Both sonnet.
Predictions: `PREDICTIONS_BEFORE_SEARCH.md`, committed before any search. Delegates: one producer (sonnet, effort medium; `delegate_out/`, partial, completed and checked by SCI) and one web reader (sonnet) for the public US label page. Outcome of the external-report intake rule: no external report involved.

Depth labels per statement: ABSTRACT / FULLTEXT_COMPLETE / FULLTEXT_PARTIAL / HELD_DOSSIER (read only) / LABEL_VERBATIM / LABEL_SUMMARY / NOT_READ. An abstract is not a read.

## Headline

1. **No perampanel-specific WWOX cohort exists in the open literature found.** `perampanel AND WWOX`: 0 hits (PubMed via tool, 2026-12-03). That is not the same as no WWOX perampanel exposure: held full texts list perampanel in two paediatric patients (PMID 36779245, per the held `aed_compare_it31` card) and one adult report (PMID 39507621). Those are exposure lists under polytherapy, not response data.
2. **The paediatric DEE evidence is retrospective, open-label, mixed-aetiology.** Genetic strata are single patients or case reports. The only genetic-aetiology cohort with a stratified result (Miao 2023, PMID 37329172) finds developmental delay as the only negative predictor of response in that cohort; it has no WWOX stratum, and the association cannot be read as a risk for any genotype class.
3. **Glutamate-receptor-gene perampanel evidence is case-level only**, and it is the closest thing to E1b: GRIA2 gain-of-function with recombinant block (PMID 36161652, ABSTRACT), GRIA1 (PMID 41018689, FULLTEXT_COMPLETE, citing a second gain-of-function report), GRIN1 letter (PMID 33403508, NOT_READ). All are gain-of-function or receptor-function rationales. None is a loss-of-function or an NMDAR-hyperexcitability rationale comparable to the WWOX cortical data.
4. **The load-bearing caution for the dossier is behavioural and psychiatric adverse effects in children with intellectual disability, not exposure.** The US label carries a boxed warning on serious psychiatric and behavioural reactions (LABEL_VERBATIM). In the only DEE cohort re-read by SCI (PMID 39627316), behavioural events were second to somnolence and nothing predicted them, but 18 of 24 had moderate-to-severe intellectual disability, so the cohort cannot test whether developmental status modifies risk.
5. **Interaction predictions without numbers (Q3):** strong enzyme inducers lower perampanel exposure (label, population PK); clobazam is expected to have no or minor effect on perampanel exposure and perampanel a small one on clobazam; cannabidiol has no perampanel interaction data found. A stiripentol-linked exposure rise exists (10-patient series). Details below.
6. **Juvenile target engagement (Q4) is absent**: no occupancy measurement in children or immature animals found; adult human AMPAR PET tracer work exists but no perampanel occupancy was confirmed from the abstracts.
7. **Q5: nothing new since 2026-11-09 changes the held AMPA comparison.** The held pocket-sharing, kainate and surmountability statements were not re-tested. No preparation-level block of an NMDAR-regenerative burst in juvenile cortex was found.

Decision this changes: the perampanel dossier should carry a short clinical-context section, and the load-bearing caution is the behavioural/psychiatric class in developmental brain disease (boxed warning plus ID-enriched DEE cohorts), with exposure interactions second.

## Predictions against outcome

| Prediction | Outcome | Label |
|---|---|---|
| E1a (mixed-aetiology retrospective cohorts; genetic strata small) over E1b (gene-specific cohorts) | E1a holds; E1b only at case level for GRIA1/GRIA2/GRIN1; no GRIN/GRIA/GRIK cohort with its own stratum found | search-bound, see negatives |
| Counterexample: a glutamate-receptor-gene cohort | Not found; single case reports only | negative, corpus below |
| E2a (behavioural events commoner with developmental delay) over E2b | Not resolved. Reviews and an adult review state ID or behavioural history as a risk factor (ABSTRACT); the one DEE cohort re-read found no background predictor but is 75% moderate-severe ID, so it neither supports nor refutes | UNRESOLVED |
| Falls and dizziness commoner in older, somnolence/irritability in younger | Partly: the label states that elderly patients had more falls than younger adults and children (LABEL_VERBATIM); a paediatric cohort found dizziness leading (PMID 36177517) | partly confirmed |
| Inducers lower exposure | Confirmed in label and population PK (direction); in the paediatric TDM cohort the same direction was not significant (PMID 36177517) | confirmed; partial counterexample in children |
| Clobazam: no or small effect | Label summaries conflict between two passes (LABEL_SUMMARY); the later reading says no effect on perampanel clearance and a small effect of perampanel on clobazam. Not verbatim | direction only, UNRESOLVED at verbatim level |
| Cannabidiol: modest rise, thin evidence | Evidence absent: 0 hits in the label text read; the PubMed hits are not perampanel-exposure studies | confirmed as thin; direction not testable |
| E4a (no juvenile occupancy) | No occupancy paper found; adult tracer work found | consistent, search-bound |
| Q5: nothing preparation-level new | Consistent, with one query not run in its own string (see negatives) | consistent, partly unsearched |

## Q1. What is published, by syndrome and aetiology

The table (25 records) is at the end. Pattern, with depth labels:
- DEE/LGS cohorts: a 24-patient DEE cohort followed to 60 months (PMID 39627316, FULLTEXT_COMPLETE) with retention falling over time; an 87-patient LGS multicentre add-on cohort in which treatment failure was common, half from lack of efficacy, with slower titration associated with less failure (PMID 37000415, ABSTRACT). HELD_DOSSIER rows cover spasms and IESS cohorts (Zeng, Matsuura) and a registry series (Nissenkorn).
- Genetic aetiology: the 124-child mixed genetic cohort (PMID 37329172, ABSTRACT + HELD_DOSSIER) with a gene-specific signal for SCN1A and developmental delay as a negative predictor. Single case reports: GRIA1, GRIA2, GRIN1, Dravet, ROGDI-related syndrome, Alexander disease; a GABRB3 series of 26 (PMID 34698933, ABSTRACT) lists perampanel among tried drugs.
- WWOX: nothing perampanel-specific beyond the held exposure lists. The held clinical-update dossier already retires pooled estimates; nothing found here supports restoring one.
- Regulatory (LABEL_VERBATIM, public US prescribing information page, DailyMed, two SPL versions; the later one revised 2023): partial-onset seizures from age 4 years, adjunctive or monotherapy; primary generalized tonic-clonic seizures adjunctive from age 12 years; use below these ages not established. Whether the current label differs after 2023 was not checked.

## Q2. Adverse-effect signal by age and developmental status

- Class: behavioural and psychiatric events lead the safety concern (boxed warning, LABEL_VERBATIM; DEE review PMID 36194365, ABSTRACT; held Kim cohort HELD_DOSSIER). Sedation is the other recurrent class, pronounced at up-titration per the DEE review.
- By age: label section 6.1 says reactions in children aged 4 to under 12 were similar to those at 12 and older (LABEL_VERBATIM, numbers removed). Falls, dizziness and somnolence were higher in elderly patients than in younger adults and children (LABEL_VERBATIM). In a paediatric TDM cohort of 80 children, dizziness led (PMID 36177517, FULLTEXT_COMPLETE by delegate, abstract checked by SCI).
- By development: Yamagishi (PMID 39627316; SCI re-read of the Safety paragraph and Table S4): 17/24 any adverse event, 9/24 somnolence, 7/24 irritability or agitation, 3 discontinuations for adverse events; no background characteristic, including degree of intellectual disability, showed a significant association (small strata; borderline-to-mild ID n=4, severely retarded n=5 in the Table S4 rows). Not a test of E2a.
- Juvenile-animal label statement (LABEL_SUMMARY): a no-effect level for postnatal developmental toxicity was not identified in the juvenile rat study; CNS signs and neurobehavioural effects were summarised. Unverbatim.
- UNRESOLVED: no paediatric analysis stratified by developmental status for behavioural events was found (PubMed query `perampanel intellectual disability behavioral adverse events children` returned one non-relevant review, 2026-12-03). Falls in young children: no data found.

## Q3. Pharmacokinetic and interaction facts, what each predicts for exposure (direction only)

| Co-exposure | What it predicts for perampanel exposure | Evidence and depth |
|---|---|---|
| Strong or moderate CYP3A inducers (carbamazepine, oxcarbazepine, phenytoin) | Lower exposure; label advises monitoring when started or stopped | Label text (LABEL_VERBATIM for the section topics and named drugs); population PK (PMID 39902756, ABSTRACT: carbamazepine, oxcarbazepine and an inflammatory marker influenced clearance); in 80 children the inducer effect on dose-normalised exposure had the same direction but was not significant (PMID 36177517) |
| Stiripentol | Higher exposure | 10-patient retrospective series (PMID 32446162, ABSTRACT); relevant to Dravet-type regimens, not a stated co-medication of the reference genotype class |
| Clobazam | No or minor effect on perampanel exposure expected; perampanel small effect on clobazam clearance | Label statements are LABEL_SUMMARY and the two readings disagreed; population PK abstract reports no clobazam covariate (PMID 39902756); a rat paper (PMID 30092489, ABSTRACT, adult) addresses efficacy and tolerance, not exposure |
| Cannabidiol | No datum found; a CYP3A/2C19-pathway inhibitor would predict a modest rise if any, UNTESTED here | Not mentioned in the label text read (hit count 0 in the portions read verbatim; middle section LABEL_SUMMARY); an in vitro metabolism paper (PMID 42728549, ABSTRACT) concerns cannabidiol clearance, not perampanel |
| Valproate, levetiracetam | No effect on perampanel clearance | LABEL_SUMMARY |
| Topiramate | Modestly lower exposure | LABEL_SUMMARY |
| Inflammation or infection | Higher exposure | Population PK covariate (PMID 39902756, ABSTRACT); one case report (PMID 35529828, ABSTRACT) |
| Youngest children (1 to under 4 y) | Lower dose-normalised exposure than 4 to 12 y | PMID 36177517, FULLTEXT_COMPLETE by delegate |

Relevance to the reference genotype class (held, read only): the held clobazam dossier records that clobazam is a recorded current drug in several paediatric WWOX histories, and cannabidiol in some. Perampanel interacting with either is not supported by any record here, so the held exposure work does not need to be rerun for perampanel on this evidence; it does not exclude an effect.

## Q4. Target engagement in juvenile brain

- Occupancy in children or immature animals: not found. Adult human AMPAR PET tracer papers exist (PMIDs 28815446, 41036177, ABSTRACT only); neither abstract shows perampanel occupancy.
- Juvenile or developing animals: no perampanel record returned for immature animals in the retrieval; the nearest are adult-treated rats after a neonatal insult (PMID 38696064) and slice work with unstated age (PMID 22433907). The held developmental-activity and juvenile electrophysiology dossiers remain the only juvenile-class perampanel-adjacent material, and they do not involve a perampanel-treated juvenile preparation.
- Consequence: any statement about perampanel exposure at the juvenile receptor is an extrapolation from adult or recombinant work.

## Q5. Against the held AMPA comparison and the 2026-11-26 update

Held statements checked by PMID and string, not re-tested: pocket sharing with the 2,3-benzodiazepine, kainate behaviour, surmountability, the IT41 pairing logic. Since 2026-11-09, four records entered PubMed under the perampanel searches; none bears on Q1 to Q4 (negatives file). One new-by-date adult aggression imaging report merely names perampanel (PMID 43122032, ABSTRACT). A 2026 mouse paper (PMID 41672997, ABSTRACT, published February 2026, so not new since 11-09) reports a perampanel-linked change in GluN2B and GluA1 expression in a depression model; it is adult, behavioural and not a juvenile cortical-burst experiment.
- Internal, same day: `adv382_perampanel_ampa_arm_sci_20261203/` (landed on main while this window ran; header and section 0 to 2 read, result not re-checked) adds an AMPAR arm to the slice-panel brief with the same block-verification logic; it is a design, so it does not change the literature finding, and its reading that a null needs a verified block agrees with the held IT41 rule.
- The decisive Wwox-slice measures proposed in the held design (fast-EPSC block fraction, NMDAR EPSC at working conditions, occlusion test) remain unmeasured; no paper substitutes for them.
- Nothing found contradicts a row of the held 2026-11-26 update. The delegate did not compare rows in detail; SCI checked the Miao row against its abstract (match) and the abstracts of the delegate rows used here.

## Counterexamples and limits
- E2a is neither supported nor refuted; the one cohort with background-characteristic analysis is too uniform.
- Case reports for GRIA1/GRIA2 have a receptor gain-of-function rationale; transfer to a WWOX loss-of-function context is not established.
- Label items marked LABEL_SUMMARY were model-extracted from the unread middle of the page; the clobazam statement changed between two reads.
- PubMed only; Europe PMC was not queried. EMA and non-US labels were not read. A second reader was not used for any negative. The 25-record cap excluded 4 further relevant-looking records mentioned in text.

## Records (25; PMID, depth, held)
Full structured version of the delegate rows: `delegate_out/records.tsv` (24 rows; some are not in the table below).

| # | PMID | First author, year | Design and population | Q | Depth | Held already |
|---|---|---|---|---|---|---|
| 1 | 39627316 | Yamagishi 2024 | retrospective cohort, 24 DEE, 18 with moderate-severe ID | 1,2 | FULLTEXT_COMPLETE (delegate; SCI re-read of safety and Table S4) | no |
| 2 | 36177517 | Li 2022 | cohort with TDM, 80 children | 2,3 | FULLTEXT_COMPLETE (delegate); abstract checked | no |
| 3 | 39902756 | Yang 2025 | population PK, 125 paediatric and adult | 3 | ABSTRACT | no |
| 4 | 42486344 | Guo 2026 | PK review | 3 | ABSTRACT (delegate) | no |
| 5 | 32446162 | stiripentol series 2020 | 10 patients | 3 | ABSTRACT | no |
| 6 | 30092489 | rat 2018 | adult genetically epilepsy-prone rats | 3,4 | ABSTRACT | no |
| 7 | 41018689 | Cesaroni 2025 | GRIA1 case + 31-proband review | 1,2 | FULLTEXT_COMPLETE (delegate) | no |
| 8 | 36161652 | Coombs 2022 | GRIA2 gain-of-function case + HEK293 | 1,4 | ABSTRACT | no |
| 9 | 33403508 | Dicanio 2021 | GRIN1 case letter (erratum 33507418) | 1 | NOT_READ | no |
| 10 | 37329172 | Miao 2023 | 124 children, genetic epilepsy | 1,2 | ABSTRACT + HELD_DOSSIER | yes (2026-11-26 update) |
| 11 | 36734057 | Nissenkorn 2023 | registry series, 137 | 1 | HELD_DOSSIER | yes |
| 12 | 36564346 | Matsuura 2022 | 14 with spasms | 1 | HELD_DOSSIER | yes |
| 13 | 38547767 | Kim 2024 | 94 aged 4 to 18 | 2 | HELD_DOSSIER | yes |
| 14 | 37000415 | Matricardi 2023 | 87 LGS | 1,2 | ABSTRACT | no |
| 15 | 34692895 | Turon-Vinas 2021 | Dravet case | 1 | ABSTRACT (delegate) | no |
| 16 | 37974187 | Meng 2023 | ROGDI case + review | 1 | ABSTRACT | no |
| 17 | 34698933 | Yang 2022 | 26 GABRB3 | 1 | ABSTRACT (delegate) | yes (MDT dossier, PMID) |
| 18 | 35529828 | Kinoshita 2022 | case, inflammation and exposure | 3 | ABSTRACT (delegate) | yes (MDT dossier) |
| 19 | 39503736 | Boronat 2024 | Alexander disease case | 1 | ABSTRACT (delegate) | yes (MDT dossier) |
| 20 | 36194365 | DEE ASM psychobehavioural review 2022 | review | 2 | ABSTRACT | no |
| 21 | 39854829 | Samanta 2025 | LGS cognition and behaviour review | 2 | ABSTRACT (delegate) | no |
| 22 | 41432787 | Lyndon 2025 | adult behavioural-risk review | 2 | ABSTRACT (delegate; adult) | PMID only in a rating sheet |
| 23 | 22433907 | slice selectivity 2012 | hippocampal slices, age unstated | 4,5 | ABSTRACT | no |
| 24 | 38696064 | da Silva 2024 | adult-treated rats after neonatal insult | 4 | ABSTRACT (delegate) | no |
| 25 | 42728549 | Jaisupa 2026 | in vitro cannabidiol metabolism | 3 | ABSTRACT | no |

Held-check strings, all 2026-12-03 over `drug_repurposing/` markdown, tsv and json: PMID, DOI and first author with year for each row marked "no". A "yes" is stated only where a held file was found by those strings. The delegate ran these checks; SCI re-ran the PMID grep for 33403508, 39627316 and 37000415 (no hit outside this folder), but not `files/`.

## Negatives (date 2026-12-03; PubMed via tool; query; corpus returned)
- `perampanel WWOX`: 0 hits. Resolved before writing: held texts list perampanel for WWOX patients (PMIDs 36779245, 39507621), so the claim is limited to no perampanel-specific WWOX cohort in PubMed titles and abstracts.
- `perampanel GRIN OR GRIA OR GRIK variant epilepsy` (unparenthesised OR; noisy, 47 hits): no cohort with a perampanel stratum among the 20 returned and screened by title; case-level reports found by other queries.
- `AMPA receptor PET tracer occupancy perampanel`: 0 hits; `perampanel brain AMPA receptor occupancy positron emission tomography`: 0 hits.
- `perampanel intellectual disability behavioral adverse events children`: 1 hit, a review not bearing on the question.
- `perampanel children adverse events falls aggression retrospective`: 0 hits (over-restrictive; recorded).
- `perampanel AND (cannabidiol OR Epidiolex) AND children`: 24 hits, 12 returned; none is a perampanel-exposure study with cannabidiol (titles screened).
- `perampanel clobazam`: 69 hits, 15 returned; no paediatric perampanel-clobazam exposure study among those screened by title.
- `perampanel AND (neonatal OR immature OR developing brain OR pups)`: 111 hits, 15 returned; no juvenile occupancy paper by title screen; most hits are not about immature animals (the query is broad).
- Not run in its own string: perampanel block of an NMDAR-regenerative burst in juvenile cortex. Treat as not searched.
- Not queried: Europe PMC, EMA labelling, FDA labels after 2023, ClinicalTrials registries, unpublished data.
- Delegate negatives and the full query list: `delegate_out/negatives.tsv`, `delegate_out/queries.tsv`.

## Next
Whether the dossier carries a clinical-context section is a drafting decision for ADV. If yes, the section would hold: the boxed-warning class and its enrichment in ID-heavy DEE cohorts as the load-bearing caution; the inducer, stiripentol and inflammation exposure directions; the absence of clobazam/cannabidiol perampanel data; and the absence of juvenile occupancy. Two items worth a second reader before any decision rests on them: the label clobazam statement (verbatim section 12.3) and the single DEE cohort re-read.

> **Correction lines, 2026-12-03 (ADV-396, SCI; ADV-385 already superseded items 1 to 3 in its own result; the text above is kept as written).**
> 1. Q3 table, clobazam row, and the Prediction table row on clobazam: now LABEL_VERBATIM in the US and EU texts (clobazam does not change perampanel clearance; perampanel lowers clobazam exposure slightly); the "UNRESOLVED at verbatim level" is closed (ADV-385).
> 2. Q3 table, cannabidiol row: "0 hits in the portions read" is a whole-document count of 0 in both texts (ADV-385).
> 3. Q4 sentence "no perampanel record returned for immature animals", and the limit "EMA and non-US labels were not read": corrected by ADV-385 (developing-rodent records exist; the EU text was read).
> 4. Records row 10 (Miao 2023, PMID 37329172): DOI 10.1002/acn3.51828; the held receipt FTR-20261126-37329172-01 is a partial full-text read (Results and Table 1, figure image not read), not "ABSTRACT + HELD_DOSSIER"; the cohort is 124 enrolled and 119 analysed.
