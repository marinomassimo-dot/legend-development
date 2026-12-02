# Decision dossier: perampanel in WWOX developmental and epileptic encephalopathy (arm B producer)

Hypothesis level. Reference genotype class only (WWOX developmental and epileptic encephalopathy, "WWOX-DEE"). No dose, schedule or recommendation for any agent in any person. Not medical advice. Research support for specialist evaluation.

Terms at first use. **AMPAR / KAR / NMDAR**: the three families of fast glutamate-gated channels (AMPA, kainate, NMDA receptors). **Perampanel**: an antiseizure drug that is a non-competitive negative allosteric modulator of AMPAR (it binds a site outside the glutamate pocket and lowers channel opening). **OPC**: oligodendrocyte precursor cell (the cell that becomes a myelin-making cell). **IESS**: infantile epileptic spasms syndrome. **DRE**: drug-resistant epilepsy. **mEPSC**: miniature excitatory postsynaptic current (the response to one vesicle of glutamate). **P17**: postnatal day 17 of the mouse. **IC50**: the concentration that halves a current. **Free** concentration: the unbound fraction of drug; **total**: bound plus unbound. **TPM / CPM**: normalised RNA-sequencing abundance units. **Frozen snapshot**: the repository copy of 2026-11-29 11:06 UTC; all "held" statements refer to it.

Reading note. Anchors from repository dossiers (a LEGEND analysis stating what a paper shows) are *secondary* to the paper. Where I opened a primary text or abstract myself, the table "Sources newly opened" says how deep. Quotes from the fetch tool (Taniguchi) were returned by a summarising model and are not checked against the PDF.

## 0. Header
`candidate_id` perampanel · `portfolio` not assigned in held files (unknown); the cycle page of 2026-11-23 rates it "Highest priority for testing two potentially opposing hippocampal effects" (`cycle_20261123/README.md`, table row Perampanel) · `cluster` "Seizure circuits", INV-05 (`continuous_compounds/README.md` row 720) · `dossier_date` 2026-11-29 · `author` delegate (sonnet), arm B · `package_sources` `drug_repurposing/perampanel_20261122/` (README, `clinical_mechanistic_update_20261126.md`), `perampanel_ampa_splicing_20261123/`, `perampanel_developmental_activity_20261123/`, `perampanel_gria2_editing_20261123/`, `perampanel_kainate_20261123/`, `nmdar_pharmacology_it6_p9_20261029/README.md`, `therapeutic_hypotheses_ledger_current.md` · `cost_ranges_item` not supplied · `check_reader` the operator.

## 1. The question as a chain

| Link | Statement | Evidence class | Source and locator | Weakest? |
|---|---|---|---|---|
| L1 Target engaged | Perampanel acts on AMPAR (and, at higher concentration, GluK5-containing KAR) in recombinant cells and mouse native tissue; whether it reaches and acts on them in juvenile WWOX-deficient brain at clinical free exposure is not measured. | Drug-target potency: held-original text (non-WWOX). In WWOX tissue: unknown. | Taniguchi 2022, PMID 35654603, abstract: "PMP inhibited heteromeric GluK1/GluK5 and GluK2/GluK5 KARs at IC_50 values comparable to that for AMPA receptors but was much less potent on homomeric GluK1 or GluK2 KARs." Tissue: unknown. | Yes (WWOX-tissue part) |
| L2 Direction | Blocking AMPAR lowers the WWOX burst or the glial readout in the intended direction. | inference (no perampanel arm in any WWOX system) | `perampanel_20261122/README.md`, "Dati, verifica e provenienza": "L'analisi non osserva la risposta di un sistema WWOX trattato con perampanel." Ledger line 547: "Hypothetical: no memantine or perampanel arm has ever been run on a Wwox system." | Yes |
| L3 Phenotype relevance | Enlarged excitatory quanta and NMDAR-dependent bursts exist in juvenile neuron-specific Wwox deletion; their AMPA share is untested. Reduced myelination exists in a Wwox-null rat. | held-original text (association only) | Breton 2021 (PMID 34634460, held XML), Results: "There was an increased amplitude of the mEPSCs in the S-KOs as compared to the S-WTs and S-HTs ( Fig. 4 C)."; Tochigi 2019 (PMID 31340538, held), abstract: "severe reduction in myelination with a reduced number of mature oligodendrocytes". | |
| L4 Transfer | To the reference genotype class and the age that matters. | secondary; WWOX-specific: unknown | `clinical_mechanistic_update_20261126.md`, Retired estimates: "No WWOX-specific efficacy probability is assigned here." | Yes (WWOX-specific part) |

Ties are marked: L1 in WWOX tissue, L2 and the WWOX-specific part of L4 have no measurement at all.

## 1a. Beyond the conventional indication (MDT block)

1. **Conventional use.** Antiseizure medicine; AMPAR negative allosteric modulator. Held label summary (openFDA label JSON effective 2025-12-19, as carried in `nmdar_pharmacology_it6_p9_20261029/README.md`, section 3): "Perampanel is the only class with a paediatric label (from 4 years, partial-onset seizures, boxed psychiatric warning)". Secondary; I did not re-open the label.
2. **What WWOX adds.** `generic`. The seizure rationale (block of fast excitatory drive) would apply to many epilepsies. The one WWOX-linked observation, a larger mEPSC amplitude (Breton, above), cannot be assigned to AMPAR: "indicating no overt change in the proportion of the NMDAR:AMPA response" (Breton, Results, decay 5.18 ± 0.78 ms WT, 4.84 ± 1.11 ms KO). `mechanism-driven` is not reached because no AMPAR-share, edit or isoform change is shown (see section 4). `disease-selective`: nothing measured.
3. **Target verdict and drug verdict.** *Target (AMPAR) causally relevant in WWOX seizures:* unresolved; the only antagonist arm is NMDAR-directed ("n = 51 bursts, 5 slices, 3 animals", d-APV 50 µM, Breton Fig. 4C legend). *KAR branch:* a hypothesis; "No potency or sign for the native GluK1c-dependent presynaptic signaling function follows from these channel-current fits" (`perampanel_kainate_20261123/README.md`, Pharmacology). *Drug reaches and moves it:* concentrations in the table below; brain free concentration unknown; verdict unknown.
4. **The target's normal role and other WWOX domains.** Help: seizure-network suppression (generic). Harm candidates: OPC AMPAR signalling is needed for oligodendrocyte survival: "~25% fewer oligodendrocytes survived in the subcortical white matter during development" after OPC-lineage loss of AMPAR subunits (Kougioumtzidou 2017, PMID 28608780, abstract; mouse; the authors say loss was by genetic deletion, not drug). The immature CA3-to-CA1 presynaptic brake via GluK1c (secondary: kainate README, Pharmacology). Behaviour and vigilance (section 2b). Search record: PubMed, 2026-11-29, `perampanel WWOX` returned 0; `perampanel AND (myelin OR demyelination OR oligodendrocyte)` returned 7 records (one on the rabbit hemorrhage model, the rest not about developmental myelination); `perampanel AND (neonatal OR juvenile OR "immature brain" OR neurodevelopment)` returned 51 records, of which I saw four titles (guideline, network meta-analysis, review, case series, none relevant).
5. **Endpoint matched to the mechanism.** Not seizure count alone: (a) evoked fast AMPA current block and NMDA current in the same juvenile preparation, (b) burst entry and duration, (c) OPC to newly formed oligodendrocyte survival and sheaths per surviving cell, (d) presynaptic release at the CA3 output (`clinical_mechanistic_update_20261126.md`, "Hippocampal hypothesis and experiment"; `perampanel_20261122/README.md`, last paragraph of "Ipotesi").
6. **Still missing.** Section 3, "Missing before a specialist could assess".
7. **Four lines.** *Scientific interest:* moderate (an AMPAR-block benefit and an AMPAR-dependent developmental cost can both be argued from held data, and no experiment separates them). *Evidence maturity:* low (no WWOX-treated measurement; the in-silico work is mostly negative or inconclusive). *Safety:* label-limited and age-limited (section 2b). *Clinical Actionability:* none beyond the existing label (no WWOX-specific cohort; adult polytherapy case "Neither efficacy nor lack of efficacy of one component is identifiable", update, Clinical table row 1).
8. **Causal role.** Seizure: `unresolved`. Criteria: temporal precedence not tested; necessity of NMDAR shown only ("The reversible disappearance of spontaneous bursts with d-APV is direct evidence for NMDAR dependence in that preparation", update, Cortical data), necessity of AMPAR not tested; sufficiency not tested; anatomical dissociation not tested; intervention with perampanel not tested; counterfactual not tested; developmental stage P13 to P17 only ("the chosen age group may mimic a late-stage disorder of WWOX", Breton, Results 3.4, the authors' own limit); attribution to seizure not tested. Motor: not assessable (no held perampanel motor measure). Myelination: `unresolved`.

## 2. What we know (each with its limit)

1. **Drug potency (non-WWOX).** Taniguchi Table 1 (fetch tool; recombinant HEK293 cells unless stated): GluK2 26 µM; GluK2/GluK5 0.85 µM; GluK2/GluK5/Neto1 0.69 µM; GluA4(i) 0.56 µM (rat); mouse neonatal DRG neurons 11 µM; mossy-fibre kainate EPSC in acute slices (mouse, 2 to 4 weeks) 2.9 µM (95% CI 1.9 to 4.9). Limits: "EPSCKAR commonly exhibits a slow run down in amplitude of ∼20% over 10 min of recording" and "The relevance of KAR inhibition to PMP antiseizure actions remains to be elucidated."
2. **WWOX tissue (no drug).** Transcripts do not show a coordinated AMPAR excess: the conclusion line is "La conclusione più stretta è l'assenza di un aumento coordinato nei campioni esaminati" (`perampanel_20261122/README.md`, "Effetto della maturazione"), from 3 KO and 4 control cortices, 3 KO and 2 control hippocampi (animal = unit). Q/R editing and flip/flop tests are underpowered: "The human material therefore gives no interpretable genotype difference" (`perampanel_ampa_splicing_20261123/README.md`); "do not resolve whether WWOX knockout changes the fraction of unedited mature GluA2 RNA" (`perampanel_gria2_editing_20261123/README.md`).
3. **Clinical.** Zeng single-arm DRE cohort aged 7 to 46 months: "At 12 months, 8/23 met the ≥50% responder threshold among children classified with IESS" (update, Clinical table). Limit, same row: "Cross-cutting categories and likely overlap." This is a non-WWOX cohort; it is a denominator for the drug, not WWOX evidence.

## 2a. Preferred intervention against its strongest rival

No preference is justified. The held rival for a seizure benefit is any other discharge-reducing agent at matched effect (levetiracetam, SV2A, is the named comparator, `perampanel_20261122/README.md`, "Esposizione e comparatori": "Non è disponibile qui un confronto fra farmaci a pari riduzione delle scariche e con esito gliale in Wwox"). The only agents with in vivo Wwox-null data are lithium and ethosuximide (`research_portfolio.tsv`, RP-026: "the only agents with in vivo data in a Wwox-null mouse"). Analyses executed: five in-silico modules (RNA panels with animal-level sensitivity; GRIA2 Q/R editing; GRIA2 flip/flop; Grik1 insert and Grik5/Grik2; marker staging against an activity-block dataset). Effect on the preference: the earlier myelin-recovery priority was withdrawn ("Per ora il dossier non sostiene una priorità per il recupero della mielina", README, Decisione). Reversal condition: a WWOX preparation showing perampanel at measured free exposure improves surviving new oligodendrocytes beyond levetiracetam at equal discharge reduction.

## 2b. Safety cell

| Agent, age | Label limit | Harm signal in held sources | Source class |
|---|---|---|---|
| Perampanel, infants (7 to 46 months, Zeng cohort) | Below the held label minimum of 4 years (partial-onset) | Somnolence 11.5%, irritability or aggressive behaviour 9.2% (n = 87 safety set) | secondary (update, Clinical table) |
| Perampanel, 4 to under 12 years | From 4 years, partial-onset; boxed psychiatric warning (held label summary) | Somnolence 26% of 180 (Fogarasi, open-label, no placebo) | secondary |
| Perampanel, 4 to 18 years | as above | "47 psychiatric or behavioral adverse events were recorded in 34/94 participants" (Kim, retrospective) | secondary |
| Perampanel, adolescents 12 to 17 | as above | Sustained-attention subdomain lower (nominal p = 0.013), somnolence 15.3% (Meador, randomised) | secondary |
| Perampanel, under 7 months | unknown | unknown | unknown |

Not safe by presumption. Exposure interaction: free perampanel changes with co-medication in children (see exposure section). A WWOX-specific safety signal: unknown.

## 3. The decisive uncertainty, and the decision it changes

**Uncertainty:** whether AMPAR (and KAR) antagonism at a measured free exposure in juvenile WWOX-deficient tissue lowers discharges without reducing survival of newly formed oligodendrocytes or sheath number, compared with levetiracetam at equal discharge reduction.

**Exposure against effective concentration (arithmetic by me from cited values; INFERENCE where marked).**

| Quantity | Value | Matrix, species, age | Source |
|---|---|---|---|
| Mean free plasma concentration | 16.3 ± 7.7 nmol/L (5.7 ± 2.7 ng/mL) | plasma, free, children aged 2 to 14 years with refractory epilepsy, n = 87, steady state, polytherapy | Qu 2023, PMID 37185798, abstract: "The mean free-perampanel concentration ... in plasma were 5.7 ± 2.7 ng/mL (16.3 ± 7.7 nmol/L)" |
| Plasma protein binding | 97.98% | plasma, same cohort | same abstract: "The protein binding of perampanel in plasma was 97.98%." |
| Implied total plasma | about 0.8 µmol/L | plasma, total | INFERENCE: 16.3 / (1 − 0.9798) from two reported means; not a reported value |
| Slice bath, human paediatric epilepsy tissue | 10 µM nominal (10,000 nM); epileptiform events median 1.48 to 0.35 per minute, n = 7 recordings | bath, nominal | `perampanel_20261122/README.md`, table "Quale evidenza": "Eventi epilettiformi mediani da 1,48 a 0,35 al minuto con 10 µM nominali nel bagno, n=7 registrazioni" (secondary) |
| Recombinant GluA4 IC50 | 0.56 µM | cell, rat subunit | Taniguchi Table 1 |
| Native mossy-fibre KAR IC50 | 2.9 µM | slice, mouse | Taniguchi Table 1 |

Ratios, INFERENCE (free plasma used as a stand-in for free brain, unmeasured): GluA4 IC50 / 16.3 nM = about 34; native KAR IC50 / 16.3 nM = about 178; 10 µM / 16.3 nM = about 613. Assumptions: plasma free equals brain free (not shown), in-vitro buffers carry no albumin, the cited IC50s come from different species, cells and temperatures. The repository already says the ratio is not a margin ("impedisce di usare il rapporto come margine terapeutico o come soglia cerebrale"). I add only that, on the naive reading, the clinical free level sits one to two orders below the in-vitro potencies, so either brain free exposure or assay potency departs from the plasma values; which one is unmeasured. Consequence: a bath concentration chosen for a WWOX experiment has no stated link to any exposure in a person.

**Outcome-to-decision table.**

| Result | What we conclude (link moved) | Named decision that changes | Next step | Cost range |
|---|---|---|---|---|
| Positive: discharges down and newly formed oligodendrocyte survival or sheaths per surviving cell preserved or higher, beyond levetiracetam at equal discharge reduction, at measured free exposure | Moves L2 and L3 toward the intended direction (WWOX tissue) | Whether to open a glial-recovery branch beside the symptomatic one | Isogenic or littermate repeat; sheaths and conduction | not supplied |
| Negative, control passed: discharges down but survival or sheaths lower | Cost link confirmed (L3, harm direction) | Park any broad-recovery claim; keep only the symptomatic hypothesis in that window | Test an agent with another target at equal discharge reduction | not supplied |
| Ambiguous or null, control failed (no fast AMPA block shown, or intervals too wide) | `UNRESOLVED`; L1 not shown | None | Repeat with the engagement control | not supplied |

**Interpretable-null control.** In the same preparation, show evoked fast excitatory-current block at the tested free concentration, and show the glial assay detects a known loss (a known antagonist arm such as NBQX, or a genetic AMPAR-subunit-deleted line; INFERENCE as to the best positive control). Without it a null is `UNRESOLVED` by construction.

**Missing before a specialist could assess it.** (1) Any perampanel arm in a WWOX preparation. (2) Brain free concentration in juvenile mice or in a human-relevant surrogate, and the matched bath concentration. (3) AMPA and NMDA current split in the juvenile WWOX preparation. (4) An unaffected-tissue perampanel arm for the glial endpoint (the rabbit hemorrhage comparison has no treated healthy group, per `perampanel_20261122/README.md`). (5) A direct functional test of the juvenile presynaptic release brake. (6) Animal-level replication of the Grik1 insert estimate. (7) A WWOX-specific cohort with single-agent exposure.

**"Would we do anything different" check.** Yes: the first two rows lead to different decisions. Caveat: the animals die between 3 and 4 postnatal weeks (Breton, Results 3.4), so the preparation tests an acute late-stage state.

## 4. Analyses capable of changing the comparison (perimeter of "tried")

Held and executed: RNA panels in P17 neuron-specific deletion (3 KO, 4 control cortex; 3 KO, 2 control hippocampus), with maturation correction and one-animal omission; Q/R editing in six human organoid libraries (30 qualifying reads in 252,931,601); flip/flop splicing (5 informative reads, six libraries); Grik1 insert (hippocampus +17.0 points, 2 control vs 3 mutant animals, leave-one-out +12.6 to +22.1, adversarial and omission-combined −1.3, one of ten relabelings equal or larger), with adult P47T junction counts "failed both coverage criteria. It cannot establish replication" (`perampanel_kainate_20261123/README.md`); marker staging in an activity-block dataset ("An early increase in the fraction of cells expressing a myelin marker can result from reducing neuronal activity in healthy cortex", `perampanel_developmental_activity_20261123/README.md`, Decision; "Neither perampanel nor WWOX deficiency was included here"); a perturbation-signature search ("non ha trovato una perturbazione di perampanel", local LINCS GSE92742, `perampanel_20261122/README.md`); a structure-modelling proposal (RP-046, P3). Further available analysis is unlikely to change the choice because every open link needs tissue pharmacology. One small check without new data is listed in D4 below.

## 5. What a study of this class can and cannot resolve

An acute juvenile slice or organotypic WWOX preparation with isogenic or littermate control can test L1 to L3 in that preparation (current block, discharges, OPC survival, sheaths). It cannot give clinical efficacy or transfer (L4). After the best outcome L4, and the identity of the cell type driving any glial effect, stay open. The least documented link is the exposure bridge.

## 6. Shared assay

The same juvenile Wwox neuron-deletion preparation (evoked AMPA and NMDA currents, bursts, OPC survival) serves the AMPAR-pocket comparators ES-481 (`continuous_compounds/es_481/`), memantine (`memantine_permeable_ampa_20261123/`), the tool compounds GYKI 53655 and NBQX, ganaxolone chloride recovery (`ganaxolone_chloride_recovery_20261123/`) and the d-APV comparator. Sharing adds one design requirement: an age-matched wild-type perampanel arm.

## 7. Blind-check status

`not checked`. Quotes of Italian text are verbatim from held files; Taniguchi quotes come from a fetch-tool summary; secondary claims about Zeng, Kim, Fogarasi, Meador, the human-slice paper and the label were not re-opened.

---

## Answers to the question table

| Id | Answer |
|---|---|
| Q1 | Little. The class is `generic`; the only WWOX-linked datum (larger mEPSC amplitude, Breton Results) does not assign the change to AMPAR ("no overt change in the proportion of the NMDAR:AMPA response"), and RNA tests show no coordinated AMPAR excess (`perampanel_20261122/README.md`, Effetto della maturazione). WWOX adds an unresolved developmental trade-off, not a selective rationale. |
| Q2 | L1 (WWOX tissue), L2 and L4 (WWOX-specific) tie at the lowest class (unknown or inference): "L'analisi non osserva la risposta di un sistema WWOX trattato con perampanel." |
| Q3 | In the repository, yes for AMPA/NMDA ("A binding preference is insufficient to declare a functional AMPA-selective window", update, Cortical inference) and for KAR (potency on GluK1b only). The missing piece is a stated link from plasma exposure to brain free concentration; section 1a line 3 now keeps the two verdicts separate. |
| Q4 | Strongest contrary: an AMPAR-dependent oligodendrocyte survival signal ("~25% fewer oligodendrocytes survived", Kougioumtzidou abstract; genetic loss, not drug) and early marker rise from activity block alone (developmental-activity README, Decision). Strongest rival explanation of any burst benefit: loss of depolarisation that relieves the Mg2+ block of NMDAR ("AMPAR block is expected to stop an NMDAR-dependent burst whichever reading is true (inference)", `nmdar_pharmacology_it6_p9_20261029/README.md`, section 3). |
| Q5 | Partly; see the exposure table in section 3: free plasma 16.3 nmol/L (children 2 to 14 years, Qu abstract) against IC50 0.56 µM (GluA4, cells) and 2.9 µM (native KAR); ratios 34 and 178 are INFERENCE with brain free concentration unmeasured. |
| Q6 | The matched comparison in section 3, with the engagement control. Ending or parking: lower new-cell survival or sheaths at equal discharge reduction (park broad recovery); no block of evoked fast current at tested free concentration (park as exposure-limited, null `UNRESOLVED`). |
| Q7 | Yes, plausibly: OPC survival (Kougioumtzidou abstract), the presynaptic GluK1c brake (kainate README), and behaviour and vigilance (section 2b). Opposite direction in injured tissue: "intramuscular perampanel restored myelination and neurologic recovery in rabbits with IVH" (preterm rabbit IVH paper, PMID 26985043, abstract; first author not checked); OPC apoptosis was reported for NBQX only ("NBQX administration also reduced the population of apoptotic OPCs"). |
| Q8 | The seven items in section 3, "Missing before a specialist could assess it". |
| D1 | No WWOX-linked one. One off-indication function found: AMPAR signalling in T cells, where "the AMPAR antagonist perampanel inhibited G_i_ protein-coupled signaling" and reduced blood S1P in mice and patients with epilepsy (Wasser 2025, PMID 40498853, abstract only). WWOX link: none found after: strings `perampanel WWOX` (PubMed, 0 records), `Wasser|40498853` in tracked md/tsv/txt of the frozen snapshot, 2026-11-29. It would break on a WWOX-deficient immune phenotype test being null. |
| D2 | Weak yes, INFERENCE: survival. Breton states the mice "die between 3 and 4 postnatal weeks"; in a different prenatal-deletion model perampanel "partially rescues survival" (Yoon 2023, PMID 37428632, abstract only; Ank2 mouse, not WWOX). No perampanel_* folder mentions survival or lethality (grep `surviv|lethal|die between|postnatal weeks`, 2026-11-29, none found). It breaks if cause of death in Wwox-null mice is shown not to be seizure-driven. |
| D3 | Yes, minor. Breton's carbenoxolone and BB-FCF arms ("carbenoxolone (CBX, 100 µM) and brilliant blue FCF (BB-FCF, 10 µM)", Fig. 4C legend) are carried in `ampa_nmda_discrim_20261108/` but not in any `perampanel_*` folder (grep `carbenoxolone|pannexin|Panx|BB-FCF`, 2026-11-29: none found in perampanel_*). They bear on a non-glutamatergic contribution to bursts. |
| D4 | Possibly, INFERENCE, speculative. Three held readouts are stronger in the juvenile neuron-deletion hippocampus than in cortex: structural myelin panel −2.42 vs −1.10 (raw; `perampanel_20261122/README.md` panel table, row "Mielina strutturale"), AMPAR panel −0.88 vs −0.08 (raw; row "Recettori AMPA"), Grik1 insert +17.0 vs −5.4 points (kainate README table). No document states a shared cause. Not tested here: it would break if per-animal values in the five hippocampal libraries do not co-vary, or if a larger cohort removes the regional difference (n is 3 vs 2 animals; two speculations that fit each other confirm neither). |
| D5 | Yes. Put a wild-type (unaffected) perampanel arm and the exposure measurement first: they need no WWOX tissue, are shared with all AMPAR comparators, and decide whether any WWOX bath experiment is exposure-interpretable. The repository orders the hippocampal presynaptic test first (`cycle_20261123/README.md`). |
| D6 | Yes, soften one line: the cycle page's "Highest priority" for the hippocampal two-effect test. Reasons: the insert estimate rests on 2 vs 3 animals with an adversarial lower bound of −1.3 points and "It cannot establish replication"; the potency was measured on GluK1b, not GluK1c; the native KAR IC50 2.9 µM is about 178 times the free plasma value (INFERENCE). Make it conditional on the exposure bridge. |
| D7 | Yes. Park the kainate presynaptic branch and the glial branch together on one named shared missing measurement: free perampanel concentration at the site in juvenile WWOX-deficient tissue plus evoked AMPA and NMDA currents at that concentration, not on the general reason "no WWOX arm". Resume when either is measured. |

## Sources newly opened

| Id | Depth | Used for |
|---|---|---|
| Taniguchi 2022, PMID 35654603, PMC9295835, DOI 10.1523/JNEUROSCI.2397-21.2022 | PubMed abstract (verbatim); full text through fetch tool, first 100,000 of 108,442 characters, summarised by the tool; PubMed full-text route returned empty text. Receipt status `[]`; the earlier repository audit was abstract-only | IC50 table, run-down and limit sentences |
| Preterm rabbit IVH paper (first author not checked), PMID 26985043, PMC4792944, DOI 10.1523/JNEUROSCI.4329-15.2016 | abstract only. Full-text route empty; the PMC page returned a browser verification screen (recorded, not retried) | perampanel versus NBQX attribution of OPC apoptosis |
| Qu 2023, PMID 37185798, DOI 10.1097/FTD.0000000000001101 | abstract (no PMC text) | free and total concentration, protein binding |
| Kougioumtzidou 2017, PMID 28608780, PMC5484614, DOI 10.7554/eLife.28080 | abstract | developmental AMPAR role in oligodendrocyte survival |
| Yoon 2023, PMID 37428632, PMC10566302, DOI 10.1016/j.celrep.2023.112784 | abstract | perampanel in a prenatal-deletion mouse model (D2) |
| Wasser 2025, PMID 40498853, DOI 10.1126/scitranslmed.ads6434 | abstract | off-indication AMPAR function (D1) |
| Screened, not used: PMIDs 39503736, 34698933, 35529828, 42973984, 41766232, 43033961, 38748979, 37378757, 24382900, 39927179 | titles or abstracts only | excluded as not about WWOX, exposure or development. Note: 16 records were displayed against the cap of 12 openings; 6 were used |

Held primary texts re-read only for verbatim anchors (not new; coverage already recorded): Breton 2021 XML (receipt FTR-20260810-34634460-02, full), Tochigi 2019 XML.

## Not done

Zeng, Matsuura, Nissenkorn, Miao, Kim, Fogarasi, Meador papers and the human-slice paper (DOI 10.1002/acn3.51030) were not re-opened. The perampanel label was not retrieved afresh. Brain-concentration literature: two PubMed searches (`perampanel brain plasma concentration ratio protein binding rat`, `perampanel brain distribution pharmacokinetics preclinical`) returned 0 records on 2026-11-29; a CSF search returned two unrelated case reports; no brain free-concentration value was found, which is a result, not proof of absence. The perampanel structure files, the ES-481 and memantine dossiers and the other 400 `drug_repurposing` folders were not read beyond the lines cited. No receipts, tests or gates were run.
