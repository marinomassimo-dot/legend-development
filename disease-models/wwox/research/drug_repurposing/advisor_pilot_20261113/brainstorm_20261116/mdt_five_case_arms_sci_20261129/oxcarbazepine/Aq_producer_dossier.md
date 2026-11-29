# Comparative decision dossier: oxcarbazepine and its metabolite mixture, in WWOX developmental and epileptic encephalopathy

Hypothesis level. Reference genotype class only (WWOX loss-of-function developmental and epileptic encephalopathy, "WWOX-DEE": a severe early-onset epilepsy with developmental impairment). No dose, schedule or recommendation for any agent in any person. Research support for specialist evaluation. Not medical advice. Produced 2026-11-29 by a sonnet delegate (effort high) from the frozen snapshot `sci_bm_frozen_c10e7dc9e`; paths below are relative to `disease-models/wwox/research/drug_repurposing/` unless absolute. Short forms: OXC = oxcarbazepine (a prodrug, converted in the body); MHD = its monohydroxy derivative, also called licarbazepine, which exists as S- and R-enantiomers (mirror-image forms; S-licarbazepine is also the active form of eslicarbazepine); Nav = voltage-gated sodium channel; Cav3.2 = a T-type (low-threshold) calcium channel; CSF = cerebrospinal fluid; KO = knockout; S-KO = the neuron-specific Wwox deletion mouse (Synapsin-Cre).

## 0. Header
- candidate_id: oxcarbazepine (parent), S-licarbazepine, R-licarbazepine (the circulating mixture). Row 57 of `continuous_compounds/README.md`.
- portfolio: not carried. `research_portfolio.tsv` has 0 lines matching "oxcarb|licarbaz" (grep, 2026-11-29, frozen snapshot).
- cluster: antiseizure, state-dependent sodium-channel block; possible low-threshold calcium branch.
- cost_ranges_item: not supplied. check_reader: the operator.
- package_sources: `continuous_compounds/oxcarbazepine/{README.md,exposure.md,pediatric.md,exposure.tsv,channel_screen.tsv,clinical_count.tsv}`; `analysis/mechanism_intervention_map.md` N-03; `membrane_hypotheses_20261108/output/observations.tsv`; `inhibitory_defect_sci47_20261112/README.md`; `research_portfolio.tsv` RP-026; Oliver 2023 held XML (PMID 36779245).

## 1. The chain (weakest links marked)
| Link | Statement | Class | Source and locator | Weakest? |
|---|---|---|---|---|
| L1 Target engaged | Adult CSF holds S-licarbazepine, R-licarbazepine and parent; whether this reaches a Nav or Cav3.2 effect in a WWOX preparation, or any pediatric brain, is not measured. | secondary (adult CSF); unknown (pediatric, WWOX tissue) | exposure.md: "Cellular free exposure, current-component amplitudes and the state dependence of native channels are unresolved." README: "Adult exposure is an initial bracket, not pediatric free brain interstitial exposure." | partly |
| L2 Direction | No Nav-blocker, and no Cav3 blocker other than ethosuximide, has been applied to a Wwox-null preparation; direction in WWOX is unknown. | unknown | `mechanism_intervention_map.md` N-03 REVIVAL_TRIGGER: "documented Na-blocker response in WWOX-BS cases, or a Nav dependence measured in a WWOX model." Not met in the snapshot (see section 4). | **yes** |
| L3 Phenotype relevance | Spontaneous bursts exist in S-KO slices and depend on NMDA receptors; whether Nav block lowers them, and whether fewer bursts bear on seizures or development, is untested. | held-original text (bursts); unknown (drug link) | observations.tsv O08: "neocortical slices burst spontaneously in S-KO (36 of 42 slices, 24 mice), in 4 of 23 S-HT slices (14 mice) and 0 of 11 S-WT slices (7 mice)". Inhibitory README: "d-APV abolished bursts in 5 slices from 3 animals". | **yes** |
| L4 Transfer | A pooled pediatric focal-seizure result exists; no WWOX-specific response data exist. | secondary | pediatric.md: "The pooled result supplies limited support for extrapolation to WWOX infantile spasms or developmental outcomes." | no |

Ties on the lowest class (unknown): L2 and L3 are both marked. The T-type branch is weaker still: RP-026 states "no WWOX-Cav3 link by two routes" and the T-type axis "parked as a design requirement".

## 2. What we know (three lines, each with its limit)
1. Human WWOX exposure is a name in a list. Oliver Table 2 (13 patients, PMID 36779245): OXC is listed for 2 and underlined as current for none (README: "2/13 have OXC in their trialled-medication list; neither has the drug underlined as current"). Footnote: "Different ASMs were used, single or in combination, with variable efficacy." Limit (README): "Exposure duration, seizure-type-specific response and reasons for stopping are unknown." The two OXC columns (6 and 9, row "Epilepsy syndrome") are both EIMFS (epilepsy of infancy with migrating focal seizures) and both "Drug-resistant: Yes" (my read of the held XML, `files/fulltext/PMID36779245_Oliver2023_PMC_r2.xml`).
2. The only held Wwox slice phenotype that bears on the question is hyperexcitability with depolarised rest. observations.tsv O01: "Resting membrane potential is depolarised in both mutants: WT -79.25 +/- 1.99, HT -75.51 +/- 1.81 (starred), KO -73.62 +/- 1.36 (starred) mV" (mouse, layer II/III pyramidal neurons, P13-P17, partial full-text read). Limit, O06: junction potential not corrected in the source. Rebound depolarisation is larger in S-KO (O10), but "no spikes are visible at step offset in any of the three pyramidal examples", and the authors infer Ih (the hyperpolarisation-activated current) while O11 notes "no voltage-clamp Ih record, no HCN blocker ... exists in the paper".
3. The repository's own class verdict is against a causal Nav route. N-03: "the target is not causally downstream of WWOX". Held RNA contrasts in untreated WWOX tissue (channel_screen.tsv, log2 KO minus WT, by dataset): SCN1A -0.05 (mouse cortex), -0.24 (human organoid), -0.40 (mouse hippocampus); SCN2A -0.21, -0.17, -0.38; SCN8A -0.41, +0.04, -0.79; CACNA1H -0.17, -0.18, -0.60. Limit (exposure.md): "Bulk abundance gives no evidence for a conserved excess of this transcript, and cannot determine channel current or circuit localization." Replicates are 2 to 4 libraries per genotype.

## 2a. Preferred intervention against its strongest rival
No preference is justified. The programme already parks OXC ("Oxcarbazepine is parked for an unselected trial", README) and retains it as "a seizure-phenotype-specific mechanistic probe" (pediatric.md). The intended benefit, as the README frames it, is that the circulating mixture suppresses recurrent firing during clustered bursts while "preserving recruitment of inhibition".

Rivals, and the unit on which each can be compared (species, preparation, matrix): (a) the same class in the same slice preparation: phenytoin, lacosamide, cenobamate and carisbamate are each parked in their own pages ("Park for WWOX-specific trial prioritization", lacosamide README; "Parked for an unselected pediatric WWOX trial", cenobamate README; "Park pediatric WWOX trial priority", carisbamate page), so no order among them rests on WWOX data; (b) ethosuximide and lithium, the only agents with in vivo Wwox-null data (RP-026: "one laboratory, one provoked-seizure assay"), which are not comparable to OXC on any shared unit because OXC has no Wwox-null datum at all; (c) S-licarbazepine alone against the mixture, the README's own internal comparison.

Analyses executed (outputs in the oxcarbazepine folder): `exposure.py` (adult CSF and plasma shares), `channel_screen.py` (seven channel genes across three datasets), `clinical_count.py` (Oliver Table 2), and a reading of the FDA statistical review for the pediatric trial. Before/after: none of these moves a preference; they bound L1 and L4.

What could reverse parking: a Nav-dependence measurement in the S-KO slice (section 3). What could harden it: Nav-independent bursts. Assumption carried: that bursts in a slice stand in for the clinical seizures; the inhibitory README states "No recording in the paper separates input number, GABA per event, postsynaptic response, chloride gradient or network state."

## 2b. Safety cell (one line per agent and age; not merged into the chain)
Label statements below are fragments returned by the fetch tool from the openFDA Trileptal label JSON (summariser-mediated, not independently re-verified); the label was read to character 200,000 of 203,493.
| Agent, age | Label limit | Harm signal | Class |
|---|---|---|---|
| OXC/MHD, under 2 years | adjunctive use: "below the age of 2 have not been established" (§8.4 fragment) | hyponatremia: "Clinically significant hyponatremia (sodium < 125 mmol/L) can develop during TRILEPTAL use." (§5.1). In children aged 1 to 18 years on OXC monotherapy, control arm: "4/60 vs 14/60" hyponatremia with and without added salt (Neha 2024, PMID 39002272, abstract; open-label, 120 children, threshold not given in the abstract) | regulatory label; small randomized trial abstract |
| OXC/MHD, 2 to under 4 years | monotherapy: "below the age of 4 have not been established" (§8.4 fragment) | label §12.3 fragment: "The mean weight-adjusted clearance in children 2 years to < 4 years of age is approximately 80% higher" (than adults; sentence truncated by the tool) | regulatory label |
| OXC/MHD, infants in rat | not applicable | Kubova 1993 (PMID 8422858, abstract only, via ADV-054 table): "in rats aged 7 or 12 days in which mMs are rare under control conditions, the incidence of mMs was increased by lower doses of CBZ and HCBZ" (mMs = minimal metrazol seizures; HCBZ is not expanded in the anchor, INFERENCE that it is the OXC-related compound as the table assigns it) | animal, abstract |
| S-licarbazepine or eslicarbazepine alone | unknown (label not opened) | unknown | unknown |
| class, WWOX age 0 to 4 years | unknown | analogies only, none WWOX: Samanta 2026 (PMID 42650333, D/EE-SWAS, a sleep-activated syndrome, onset mostly 2-12 years): "Sodium channel blockers (carbamazepine, oxcarbazepine, phenobarbital, phenytoin) should be avoided in idiopathic D/EE-SWAS due to risk of precipitating or worsening ESES" (§5.6); Schatz 2026 (PMID 42720877): "sodium channel blockers are contraindicated in those with a LoF variant" of SCN2A | secondary reviews |

## 3. The decisive uncertainty and the decision it changes
Uncertainty: whether the spontaneous bursts of the S-KO cortical slice depend on sodium-channel availability at all, and if so whether S-licarbazepine at the adult-CSF bracket lowers them while parvalbumin-cell (fast-spiking interneuron) spike fidelity and evoked inhibition stay. Decisions that change: (D-a) whether the sodium-channel-blocker class stays parked as a block or is split by compound; (D-b) whether S-licarbazepine is placed ahead of OXC in a shared first arm.

| Result | Conclusion (link moved) | Decision that changes | Next step | Cost range |
|---|---|---|---|---|
| Positive: positive-control Nav blocker lowers burst rate; S-licarbazepine does so at or below the adult-CSF bracket (S 28 µM, R 7.9 µM) with interneuron fidelity and evoked inhibition preserved | L2 and L3 move from unknown to held-original measurement for the slice | D-a: class reopened for age-matched work; D-b: S-enantiomer arm first | exposure bridge for pediatric brain; R-enantiomer and mixture arms | not supplied |
| Negative, control passed: positive control suppresses bursts and Nav engagement of S-licarbazepine is shown, yet no burst effect at or below the bracket, or burst fall only with loss of interneuron fidelity | L3 weakened for this drug; N-03 strengthened | D-a: park confirmed with a named reason | stop OXC probe; keep class comparators | not supplied |
| Ambiguous or null, control failed: the positive control does not suppress bursts | bursts are Nav-independent in this preparation; the drug question is UNRESOLVED by construction but N-03's "no Nav dependence" gains a measurement | none for OXC; D-a for the class moves toward park | test the NMDA-receptor-dependent arm instead | not supplied |

Interpretable-null control: (i) tetrodotoxin or phenytoin must lower burst rate in the same slices; (ii) a voltage-clamp check that the tested S-licarbazepine concentration changes Nav availability in those neurons; (iii) bath concentration measured, not nominal. Without (i) a null is UNRESOLVED.

"Would we do anything different": yes, D-a and D-b change.

## 4. Analyses that could change the comparison (perimeter of "tried")
Searches, all on 2026-11-29: (1) grep for "oxcarbazepine|licarbazepine" over tracked `.md/.tsv/.json` in `disease-models` and `framework` of the frozen snapshot found about 60 files, mostly rankings and census tables; the substantive pages are the three in the oxcarbazepine folder, `mechanism_intervention_map.md` N-03, sibling compound pages (lacosamide, carisbamate, relutrigine, cenobamate) and the ADV-052/054 tables. (2) The held full texts naming OXC (about 31 files) were screened by context: only Oliver 2023 lists OXC for WWOX patients; others are non-WWOX cohorts (CHD2, SMARCA2, KCNQ2, PRRT2) or reviews. (3) PubMed, as returned by the tool: "WWOX seizures sodium channel blocker" returned 2 records (Riccardi 2026, PMID 42190144; Mori 2019, PMID 31353122), neither reporting a WWOX sodium-blocker response in its abstract; "licarbazepine Cav3.2 T-type calcium channel" returned 0; "eslicarbazepine T-type calcium" returned 2 non-primary reviews. A peer-reviewed primary Cav3.2 report was not located by these strings; the primary sources remain the FDA review and a meeting abstract. (4) The FDA pharmacology review fetch failed ("maxContentLength size of 10485760 exceeded"); it was not retried. The Cav3.2 constants below are therefore as the repository reads them, not re-checked.

Remaining useful analyses: a count of Na-channel-blocker exposure across the class in Oliver Table 2 (section Answers, D3); a held-text search for TTX in the S-KO bursts (not done: PMID 34634460 receipts read "queried_not_full_read" in three ledger entries, while the membrane matrix records "partial_fulltext_read" of the membrane parts).

Exposure table (research data; adult human, healthy volunteers; FDA study 2093-127 as read in `exposure.tsv`; interval mean = 12-h AUC / 12; µM computed here from mg/L with 254.28 g/mol for MHD and 252.27 g/mol for the parent):
| Matrix | n | Analyte | mg/L (exposure.tsv) | µM (computed) | Total or free |
|---|---|---|---|---|---|
| CSF | 6 | S-licarbazepine | 7.182 | 28.2 | total (CSF binding assumed negligible: assumption) |
| CSF | 6 | R-licarbazepine | 2.000 | 7.9 | same |
| CSF | 6 | parent | 0.207 | 0.82 | same |
| plasma | 7 | S-licarbazepine | 13.727 | 54.0 | total; free about 32 if 40% bound (assumption) |
| plasma | 7 | R-licarbazepine | 3.253 | 12.8 | total; free about 7.7 |
Computed CSF/plasma total ratio: S 0.52, R 0.61; with the label's "Approximately 40% of MHD is bound to serum proteins, predominantly to albumin" (§12.3 fragment) applied equally to both enantiomers, free-to-free about 0.87 (S) and 1.0 (R). INFERENCE; no pediatric or brain tissue measurement is held. Wu 2024 (PMID 38506371, abstract): "297 MHD trough concentrations were obtained from 287 epileptic children" against a "target trough concentration range ... between 3 and 35 mg/L", i.e. about 12 to 138 µM total plasma MHD, the authors' reference band, not an effective concentration; its own stated limit: "limited pharmacokinetic information available regarding paediatric patients with epilepsy treated with OXC, especially in infants and toddlers."

Effective-concentration comparison (nominal, in vitro, different preparations; not comparable on one unit): Holtkamp 2018 (PMID 29953587, abstract; rat and human dentate granule cells): "significant effects at 100 μmol/L S-Lic" on the voltage dependence of slow inactivation, and "S-Lic effects on entry into and recovery from slow inactivation were negligible, even at high concentrations of S-Lic (300 μmol/L)". Adult CSF S-licarbazepine, 28 µM, is about 3.5 times below that lowest reported significant concentration (ratio computed here). Hebeisen 2015 (PMID 25242737, abstract; mouse neuroblastoma N1E-115 cells): "at a concentration of 250 μM ... LCM, CBZ and OXC shifted the V0.5 value (mV) by -4.8, -12.0 and -16.6", for the parent drug, which reaches adult CSF at 0.82 µM. Cav3.2, as the repository reads the FDA and meeting reports (exposure.md): "approximately 0.43 and 62.61 μM for S, 6.54 and 883.1 μM for R" and "The fits include residual current, so the lower constants cannot specify inhibition of half the whole current"; CSF S sits between the two S constants. The repository says "The two accounts should not be counted as independent replication."

## 5. What a study of this class can and cannot resolve
Model: S-KO and Cre-positive control cortical slices, P13-P17, animals as replicate unit (observations.tsv O12: S-KO mice "die between postnatal weeks 3 and 4", recordings "may mimic a late-stage disorder"). It can test: Nav dependence of bursts, concentration-response of the mixture against S alone, interneuron fidelity, evoked inhibition. It cannot test: pediatric exposure, human efficacy, developmental benefit (exposure.md: "No developmental benefit or pediatric exposure inferred"), or the infantile age before P13. After the best outcome, L4 (transfer to the 0 to 4 year human brain) and the exposure bridge stay open.

## 6. Shared assay
The same S-KO burst preparation serves the parked sodium-channel siblings (phenytoin, lacosamide, cenobamate, carisbamate; lamotrigine has its own HCN question) and the NMDA-receptor arm (d-APV). A TTX/phenytoin positive control is shared; measured-bath-concentration chemistry is shared. Sharing adds one arm (the control) and one measurement (Nav availability at the KO rest potential).

## 7. Blind-check status
not checked. No sentence was audited by another reader. Label fragments are summariser-mediated; abstract-level sources are marked as such.

---

# Answers to the question table

**Q1.** Beyond the conventional focal-seizure indication, the WWOX evidence adds a testable circuit question (depolarised rest, spontaneous bursts: O01, O08) but no evidence of benefit: "Exposure duration, seizure-type-specific response and reasons for stopping are unknown" (README). Both listed OXC patients are drug-resistant (Oliver Table 2, columns 6 and 9). Practically it adds nothing beyond the indication.

**Q2.** L2 (direction in a WWOX preparation) and L3 (burst reduction bearing on seizures), class unknown; N-03's revival trigger ("a Nav dependence measured in a WWOX model") is unmet. The Cav3 branch is weaker still ("no WWOX-Cav3 link by two routes", RP-026).

**Q3.** Partly. The programme separates abundance (RNA screens), channel constants and exposure, but target relevance in WWOX (Nav or Cav3 dependence of the circuit) is itself unmeasured, so "relevance" and "ability to act" are separated in structure and both open in content. exposure.md: "Bulk abundance ... cannot determine channel current or circuit localization."

**Q4.** Strongest contrary: N-03 ("the target is not causally downstream of WWOX") plus lower Scn1a/2a/8a transcripts in KO tissue (channel_screen.tsv; INFERENCE: less Nav reserve, possibly more vulnerability) and the sodium-blocker-aggravation reports in other syndromes (Samanta 2026 §5.6; Schatz 2026). Rival explanation for bursts: NMDA-receptor-dependent network activity ("d-APV abolished bursts") and passive/Ih changes (O02, O04, O11). KCNQ2 comparison data (parent-reported 7 of 13, 13 of 17, 10 of 13 responders to CBZ, OXC, PHT; no control) show what a Nav-responsive DEE looks like and are NOT WWOX evidence (Bidwell, repurposing_10h file).

**Q5.** Yes, partly: adult CSF and plasma, total, human, with the 40% binding and CSF-protein assumptions in section 4; S-licarbazepine 28 µM against 100 µM (Holtkamp, rat/human dentate cells, nominal) and between the two Cav3.2 constants. No pediatric, brain or WWOX-tissue comparison exists.

**Q6.** The S-KO slice burst experiment of section 3, with TTX/phenytoin as the control. Ends or parks it: bursts unaffected by a verified Nav engagement at or below the bracket, or burst reduction accompanied by loss of interneuron fidelity.

**Q7.** Possible harms are mostly inference: hyponatremia (label §5.1; Neha 2024 4/60 vs 14/60 children), possible proconvulsant action at P7-P12 in rat (Kubova), reduced Nav reserve in KO tissue, and a worry shared with the lacosamide page about "propagation in already hypomyelinated axons" (lacosamide README). No held source tests myelination or neurite growth under OXC: not found after: "oxcarbazepine" plus myelin/neurite strings, held corpus and tracked files, 2026-11-29 (search was by the oxcarbazepine grep above, not a separate myelin query).

**Q8.** Missing: (a) Nav dependence of Wwox bursts; (b) pediatric free MHD in brain or CSF; (c) the second primary Cav3.2 report beyond FDA and meeting abstract; (d) per-patient WWOX OXC response with timing and co-medication (Oliver gives names only); (e) the label for single-enantiomer arms; (f) verification of the label fragments.

**D1.** Tentatively yes. Holtkamp 2018: "S-Lic effects on slow inactivation voltage dependence are only observed in Na_v_ 1.2 and Na_v_ 1.6 subunits, but not in Na_v_ 1.1 and Na_v_ 1.3 subunits" (expression systems, abstract). INFERENCE: relative sparing of Nav1.1, the channel of fast-spiking interneurons, would give a mechanistic reason for "preserved inhibition" not stated in the repository. Would break it: parvalbumin-cell high-frequency firing falling as much as pyramidal firing at matched S-licarbazepine. Not tied to the indication. Its limit: expression systems, abstract-level reading, and KO Scn1a is already lower (channel_screen.tsv).

**D2.** No. Not found after: "oxcarbazepine" in tracked disease-models files and held full-text contexts, 2026-11-29; every held mention points to seizure control.

**D3.** Yes, two. (i) S-KO slices burst spontaneously (O08: 36 of 42) and the Methods list TTX only for mEPSC recordings (O07), so a ready Nav-dependence readout exists; the README proposes stimulus-train bursts instead. (ii) Oliver Table 2 also lists CBZ in columns 2, 4 and 11 and PHT in columns 1 and 7 (my parse of the held XML; underline for current use not checked), so the sodium-blocker class is listed in 7 of 13 columns, with no response data. The repository counts OXC only (clinical_count.tsv).

**D4.** Yes, one inference no document states for OXC: KO neurons rest about 5.6 mV more depolarised (O01), which should place more Nav channels in inactivated states, where MHD binds more tightly; Hebeisen reports affinity to the slow-inactivated state "5.9" times resting for eslicarbazepine against "1.8" for OXC. Prediction: greater block per concentration in KO than control neurons. Would break it: no genotype difference in Nav availability-voltage curves, or a corrected rest (O06 junction potential) that removes the difference.

**D5.** Yes. Order: phenytoin or TTX as the positive control first; S-licarbazepine (about 76% of CSF mass share, exposure.md) before OXC, since the parent reaches CSF at about 0.8 µM; then the mixture. Next experiment: Nav dependence of S-KO bursts.

**D6.** No change justified. The parking and N-03 stand; the only wording point is that README's "previously used in WWOX-DEE" rests on 2 name-only entries, and the Yang 2022 statement "Oxcarbazepine was effective for patients with ... ATP7A+WWOX" is "contradicted for this patient by Table 3's own seizure-control columns" (PMID35715422.md).

**D7.** Yes. A named shared missing measurement is better than "unselected trial": Nav availability and Nav dependence of bursts in the S-KO circuit at measured bath concentration, the same measurement that blocks lacosamide, cenobamate, carisbamate, phenytoin and OXC alike.

---

## Sources newly opened (this task)
Basis for "new": PMIDs and DOIs searched in tracked disease-models `.md/.tsv/.json`, held full-text file names, and the receipt ledger (`fulltext_receipts.py status`), 2026-11-29. PMC ids: none returned by the converter for these PMIDs.
| Id | Depth | Used for |
|---|---|---|
| PMID 25242737, DOI 10.1016/j.neuropharm.2014.09.008 (Hebeisen 2015) | abstract | Nav fast/slow-inactivation, OXC parent, mouse cells; D4, section 4 |
| PMID 29953587, DOI 10.1111/epi.14504 (Holtkamp 2018) | abstract | S-licarbazepine 100 µM effect, Nav1.2/1.6 selectivity; D1, Q5 |
| PMID 42190144, DOI 10.1212/WNL.0000000000218013 (Riccardi 2026) | abstract (named in 56 tracked files; no receipt) | WWOX in burst-suppression cohort; sodium-blocker use "in selected cases" not WWOX-specific |
| PMID 38506371, DOI 10.1111/bcpt.14000 (Wu 2024) | abstract | pediatric MHD trough band; PK gap |
| PMID 39002272, DOI 10.1016/j.yebeh.2024.109939 (Neha 2024) | abstract | hyponatremia in children on OXC |
| openFDA Trileptal label JSON | fetch tool, characters 0 to 200,000 of 203,493, summariser-mediated | binding 40%, age statements, hyponatremia |
| PMID 31353122 (Mori 2019) | abstract; already receipted and held | confirms no second WWOX variant; not used |
| PMIDs 25629136, 30194563, 22035515, 21254787 | abstract/metadata | not used (T-type mention in a non-primary Russian-language review; others irrelevant) |
| FDA pharmacology review 022416Orig1s000PharmR.pdf | fetch failed (size limit); not retried | Cav3.2 constants taken from exposure.md only |

## Not done
Eslicarbazepine label; full texts of Hebeisen, Holtkamp and Wu; PMID 34634460 full text (TTX effect on bursts); Protocol 2440 primary paper beyond the repository's FDA statistical reading; pediatric CSF or brain MHD search beyond PK abstracts; any myelination or neurite search for OXC; a verifier pass. Tool-call budget (45) was used on repository reading, searches and one failed fetch.
