# ADV-532 Part A: second blind reading of the tiagabine, lacosamide and rufinamide cards (written 2026-12-05 before ADV-531_result.md, any reviewed_delta note, any register cell or any ADV-529 file was opened)

**What I read first:** only the three cards as the build's own generator renders them (`render_cards.py`, which calls `render_card`; paragraph lengths 1828, 1731 and 1561 characters equal ADV-531's measured "after" lengths, so the rendering is the same text as the build), and the primary records the cards cite: PMC full text for PMIDs 31440726, 32420627, 30328622, 40908122, 41648160, 37501613, 40347376; the open journal PDF of 33316769; PubMed records for 33745195 and 40959935 (abstract only). Identifiers resolved by `convert_article_ids` (PMC ids above; 33316769, 33745195, 40959935 have none). Predictions: `PREDICTIONS_before_reading.md`. Figures and supplements were not opened: where a statement lives only in a figure panel the verdict says so. No dose, concentration or exposure figure is copied; "levels" are counted, not stated.

Verdict key: **C** confirmed · **C+** confirmed but a cold reader will misread it · **O** overstated · **P** partial (true, material part missing) · **N** not in source · **R0** no referent (no citation or undefined term on the card, so it cannot be re-opened) · **U** unverifiable at the depth read.

## 1 · Cold reading (before re-opening sources)

A clinician-scientist outside the field reads three "Follow-up deferred" cards. The headline is the same on each: *none of this is a WWOX experiment and none changes that status.* What a visitor can take away: tiagabine, lacosamide and rufinamide stay parked; the added papers are animal or cell studies. What a visitor cannot do: (a) understand the **first one or two sentences** of every card (tiagabine: "Healthy adult short-interval inhibition weakened…"; lacosamide: "Human tissue evidence concerns prolonged firing…", "Juvenile WWOX data support…"; rufinamide: "The treated Dup15q cells…", "In the WWOX mouse…"): no drug, no species in some, no citation, undefined terms (Dup15q, "post-train suppression", "persistent spikes under drug"); (b) tell which of two numbers a comparison is "against" (lacosamide seizure-free counts); (c) see why a mouse BDNF result sits on a card about a sodium-channel drug (rufinamide). Order: the status disclaimer comes twice (sentence 2 and the last), the limits come after the claims they bind.

## 2 · Sentence table, "What the analysis found"

### Tiagabine (8 sentences; 1828 characters)

| # | Claim / number on the card | Unit, species, comparator | Source and place | Verdict |
|---|---|---|---|---|
| T1 | "Healthy adult short-interval inhibition weakened, long-interval measures strengthened under a different protocol, and post-train suppression in rat CA1 required interpreting exposure and recovery together." | none stated; no drug named; no citation | none on the card (its content is in the linked dossier, not on the card) | **R0**: cannot be re-opened from the card; a visitor cannot tell which drug, which measure (TMS?), or what "post-train" is |
| T2 | "Source-reviewed additions … (open full text; one is a preprint) do not change this card's deferred status" | 4 papers added | 40908122, 37501613, 31440726 open PMC; 41648160 bioRxiv preprint | **C** |
| T3a | "A human PET study used flumazenil, a tracer for the GABA-A benzodiazepine site, so it did not measure occupancy of GAT-1" | human; no PMID | PubMed 2026-12-05: at least four human PET studies after tiagabine used flumazenil (PMIDs 18615011, 22384252, 26133962) or Ro15-4513 (24844747), one more FDG (18536708, 17265078) | **C** as logic; **R0** as written ("a … study", no id); there are several |
| T3b | "in four rhesus macaques (PMID 40908122) occupancy by the drug was estimated consistently with one GAT-1 tracer, while with the other one animal gave an implausible estimate and another a large standard error" | rhesus macaque; PET; comparator = the other tracer; "the drug" = tiagabine (blocking scans) | Gravel, Methods "Twenty scans … from 4 rhesus monkeys"; **Table 2 has three animals (M1 to M3) for the two tracers compared**; Results: one tracer consistent across the three, the other one animal inconsistent with a negative reference volume, another with a reference-volume relative SE of 53% | **C+/P**: "four" is the study; the comparison is in **three**; the "large standard error" is of the **non-displaceable volume**, not of occupancy; two other tracers (of four) were dropped earlier and are not mentioned |
| T4 | "No human GAT-1 occupancy by tiagabine was found in PubMed on 2026-12-05 (three abstract-level queries)" | negative; date, corpus (PubMed), depth given; query strings not on the card | I repeated it: three queries (tiagabine with PET/occupancy/humans: 9 hits; GAT-1 occupancy tiagabine human PET: 0; GAT-1/GAT1 radioligand/occupancy with PET/SPECT and humans: 4 hits). Every human hit measured GABA-A (flumazenil, Ro15-4513), glucose or MEG; the only GAT-1 tracer paper is non-human primate | **C** (reproduced, same depth). Still abstract-level, one database; the retrieval rule asks bodied text for a zero-hit claim. Not a decision-bearing negative here |
| T5a | "heterozygous S295L GAT-1 mice (bioRxiv preprint, not peer reviewed, PMID 41648160; replicate counts not printed)" | mouse; 2 to 4 months for uptake | PMC12871680: no n anywhere in text or legends | **C** (the "not printed" is true) |
| T5b | "synaptosomal GABA uptake is about half of wild type" | counts per minute, het vs wild-type littermates | Results ¶1: 3641 vs 7255 CPM (50.2%) | **C** |
| T5c | "and normalized when GAT-1 is blocked" | het vs wild type, with the GAT-1 blocker CL-966 | Results ¶1: 2098 vs 2042 CPM; the authors' word "normalized" | **C+**: the **genotype difference** disappears because both fall to the same low value; a cold reader hears "uptake was restored". Say so |
| T5d | "baseline prefrontal GABA is comparable at one month and higher at seven" | mouse, in vivo microdialysis, prefrontal cortex, extracellular GABA, het vs wild type | Fig. 1C-D text: 0.010 vs 0.011 at one month; 0.018 vs 0.0094 at seven (P<.01) | **C**; "extracellular" and "microdialysis" are missing, "GABA" alone reads as tissue content |
| T5e | "evoked inhibitory currents decay more slowly, with tiagabine lengthening them much less than in wild type" | patch-clamped cortical pyramidal cells, acute slices | Results: median decay 57.5 vs 34.3 ms; tiagabine +110% wild type vs +34% het (eIPSC); cell counts not printed | **C** |
| T6a | "In mice (PMID 37501613; animals as units) the GAT-1 blocker NO-711, a tool compound and not tiagabine, provoked spike-and-wave discharges in wild-type and in partial-loss … mice" | mouse ECoG, each dot one mouse | Results: NO-711 "acutely provoked SWDs in wild-type GAT-1+/+" and "continuous SWDs in GAT-1+/- and +/+" | **C** |
| T6b | "most in S295L/+" | cross-colony: S295L and knockout colonies were different cohorts | Text: "dramatically increased … nearly continuous SWDs" in S295L/+; +/- also "continuous"; no cross-genotype statistic in text; quantification is in Fig. 1J-M and 2G-H panels (not read) | **U/O**: a ranking among partial-loss genotypes is not stated in the text; at best a visual comparison across two colonies |
| T6c | "blocking the transporter raised rather than lowered discharge load there" | mouse | Discussion, same | **C** |
| T6d | "homozygous knockouts showed no effect, though one figure-legend statistic is not reconciled with that" | n = 7 to 8 | Text: "no effect on GAT-1-/-"; Fig. 2H legend (7 pm): GAT-1-/- RM-ANOVA p = 0.026, n = 7; Fig. 2G (7 am) p = 0.37, n = 8 | **C+**: the statistic is **not named**; a reader cannot find it. It is the evening omnibus test in the knockout |
| T7 | "In lamotrigine-resistant kindled rats (PMID 31440726) tiagabine showed dose-dependent efficacy against convulsive seizures, opposite in sign to NO-711 but in another model and species" | rat amygdala kindling | Abstract and Results ¶: tiagabine dose-dependently reduced seizures; **the highest level also produced behavioural impairment in all animals tested** | **P**: sign confirmed; the impairment at the top level (efficacy and impairment close together, the paper's own caveat for this model) is missing, so "efficacy" reads clinically |
| T8 | "None of this is a WWOX experiment and none changes that status" | | | **C** |

### Lacosamide (8 sentences; 1731 characters)

| # | Claim / number | Unit, species, comparator | Source and place | Verdict |
|---|---|---|---|---|
| L1 | "Human tissue evidence concerns prolonged firing, with the waveform analysis restricted to persistent spikes under drug." | human; no citation | none on the card | **R0** ("persistent spikes under drug" undefined) |
| L2 | "Juvenile WWOX data support measuring distinct cell types at native and matched starting voltage." | no species, no citation | none | **R0** |
| L3 | additions "(open full text)" | 4 papers | 32420627, 30328622, 40347376 PMC; 33316769 open journal PDF | **C** |
| L4a | "vehicle-controlled crossover in post-kainate rats (PMID 32420627; animals as units, 9 to 10 per arm) seizure rate per day was the same at baseline, on drug and on vehicle" | rat, per day, baseline vs drug vs vehicle | Table 2 (lacosamide): frequency 0.4, 0.4, 0.4 per day; n = 10, 10, 9 | **C** |
| L4b | "seizure-free animals were 3 of 10, 1 of 10 and 3 of 9" | order not stated on the card | Table 2 columns Baseline, Drug, Vehicle: 3/10, 1/10, 3/9 | **C+**: the order (baseline, drug, vehicle) must be inferred from the clause before; **drug has fewer seizure-free animals numerically**, a reader asks why that is "the same" |
| L4c | "the authors say the design could detect only a difference in seizure burden of 80% or more" | | Discussion: "sufficiently powered to detect differences of at least 80% between drug and vehicle … <80% … interpreted carefully" | **C** |
| L4d | "the paper notes that its criteria ignore pharmacokinetics" | | Methods: "these criteria do not take pharmacokinetics into account" | **C** |
| L5a | "entorhinal slices of kainate rats (PMID 30328622; seven slices, lowest of four tested levels) discharge frequency fell to 74.0% of baseline (significant) and duration was 122.6% (not significant)" | rat slices as units, each slice its own baseline, paired t-test, no time-matched vehicle | Table 1 lacosamide: four levels, N = 7, 6, 8, 8; lowest: duration 122.6 ± 14.8, frequency 74.0 ± 6.5 (**) | **C** |
| L5b | "our product … about 91% there; at the two highest levels about 52% and 24%" | product of the two mean percentages (computed, labelled "our") | 0.740 × 1.226 = 0.907; third level 0.700 × 0.744 = 0.521; fourth 0.562 × 0.434 = 0.244 | **C** (arithmetic reproduced; a product of means, not a measured quantity; the card says "our product", good) |
| L6a | "lithium-pilocarpine rats (PMID 33316769; 8 to 13 per group) the lacosamide-alone arm averaged 2.14 seizures of stage 3 or higher per day (counted 8 hours a day), with many animals reaching stage 4 or 5" | rat, group mean, days 23 to 29, 8-hour daily window | journal PDF, Results "SRS frequency": 2.14 ± 0.26 seizures/day; "many animals exhibited stage 4 or stage 5"; n = 8 to 13 | **C** |
| L6b | "against 1.14 to 2.57 in arms with a second drug" | | same: 1.14 (+ pregabalin), 1.85 (+ piracetam), **2.57 (+ pregabalin and scopolamine, a third drug)** | **O/P**: "a second drug" is wrong for the 2.57 arm (two added drugs) and the range's top is **worse than lacosamide alone**; the card hides that one combination raised seizures |
| L6c | "the untreated-epileptic comparison is in a figure only, and the abstract calls seizure incidence low" | | Fig. 2 only (text gives no control number); abstract: "low incidences of seizures in L, L/P and L/Pi" | **C** |
| L7a | "AGTPBP1-knockout human neuroblastoma line (PMID 40347376) the knockout has longer neurites, lacosamide shortens them and lowers total CRMP2 there" | human IMR-32 cells, cells/experiments as units | Fig. 2B (n = 10, three experiments), Fig. 3A-B | **C** |
| L7b | "survival after glutamate was not improved in the knockout but was in wild-type cells" | cells | Fig. 4B legend; at baseline lacosamide did improve survival in the knockout (not on the card) | **C** (accurate; the contrast with baseline is missing) |
| L7c | "the authors call the CRMP2 effect inconclusive" | | Discussion: "However, influence of LCM on CRMP2 was inconclusive" is said **about prior work** (then Wilson et al. is cited); the same authors' abstract and title say lacosamide "improves" the knockout phenotype and "represents a promising therapeutic strategy"; their own data show lower CRMP2 and more phosphorylation | **O**: attributes doubt to the authors that the paper applies to the literature; the authors' own conclusion is the opposite in tone |
| L8 | disclaimer | | | **C** |

### Rufinamide (8 sentences; 1561 characters)

| # | Claim / number | Unit, species, comparator | Source and place | Verdict |
|---|---|---|---|---|
| R1 | "The treated Dup15q cells started with a different intrinsic phenotype." | no species, no citation, "treated" with what | none on the card | **R0** |
| R2 | "In the WWOX mouse, weaker spikes and higher pyramidal input resistance change the interpretation of a lower firing rate." | mouse; no citation | none | **R0** |
| R3 | additions "(one paper in open full text, two at abstract depth)" | 3 papers | 31440726 open; 33745195, 40959935 abstract (no PMC) | **C** |
| R4a | "lamotrigine-resistant fully kindled rats (PMID 31440726; animals as units, one tested level, eight animals, no randomisation, animals reused) rufinamide protected none (a seizure score of 0 to 2 counts as protected) and all eight showed behavioural impairment" | rat, N = 8 | Table 1: one level, 0/8 protected, 8/8 impaired; Methods: "Randomization was not used", rats "reused … maximum of 10 tests"; efficacy = Racine score < 3 | **C** |
| R4b | "the valproate comparator protected all eight at one of its levels" | rat | Table 1: valproate at four levels, 8/8 protected at the highest, 0/8 impaired | **C** |
| R4c | "the authors report much worse tolerability in kindled than in naive rats" | | Discussion: "rufinamide and eslicarbazepine showed dramatic reductions in tolerability when compared to young, naive rats" | **C** (reduction is an estimate from this model's tolerability data vs historical naive estimates, not a within-study control) |
| R5 | "a negative in one rat model at one level, not a test of Lennox-Gastaut-type seizures" | | Fig./Table: one level; reasoning, not a source claim | **C** (own inference, clearly worded) |
| R6a | "Lin et al. (PMID 33745195) report, for neurons and two spike-wave models, that rufinamide binds the inactivated sodium channel much faster than phenytoin" | abstract only; species not in the abstract ("mammalian models") | abstract Results | **C** at abstract depth |
| R6b | "'distinctively effective' for short bursts with hyperpolarized intervals (phenytoin could be better when intervals are less hyperpolarized)" | | abstract Results and Interpretation | **C** (verbatim) |
| R6c | "suppressed spike-wave-associated seizures where phenytoin did not" | | abstract: pentylenetetrazol or AY-9944 models | **C** |
| R6d | "pentylenetetrazole-kindled male mice (PMID 40959935; also abstract only) reports that rufinamide suppressed the rise of BDNF and TrkB mRNA" | male BALB/c mice | abstract: "suppressed the PTZ-induced upregulation of BDNF/TrkB signalling"; Methods: real-time mRNA | **C/P**: "mRNA" is the methods' assay, the abstract's result says "signalling"; the same abstract's main results (fewer full-bloom seizures, anxiolytic action) are left out, so a cold reader gets the least informative half |
| R7 | "The Lin figure panels were not read (closed access, no full text available)" | | | **C** as an access statement (not re-tested here) |
| R8 | disclaimer | | | **C** |

**Numbers that fail: 0.** Items that need wording: see section 4. Every number on the three cards that I could reach reproduced.

## 3 · Score of ADV-531_result.md (opened only after section 2 was written)

*(see `../ADV-532_result.md`, section 3, for the item-by-item score)*

## 4 · Exact fixes (wording only; do not edit anything here)

Tiagabine:
- **F-T1.** Sentence T1 has no drug, citation or measure. Either replace by a one-line statement naming the study and species ("In healthy adults, two published transcranial-stimulation protocols disagreed on whether tiagabine weakened or strengthened inhibition; …") with PMIDs, or **delete** and keep the dossier link. Cannot be repaired from the card alone.
- **F-T2.** T3b: "in four rhesus macaques" → "in rhesus macaques (three animals in the occupancy comparison; PMID 40908122)"; "another a large standard error" → "another a large standard error of the non-displaceable (reference) volume".
- **F-T3.** T5c: "and normalized when GAT-1 is blocked" → "and the difference from wild type disappeared when GAT-1 was blocked (both low)". T5d: "baseline prefrontal GABA" → "baseline extracellular GABA (microdialysis, prefrontal cortex)".
- **F-T4.** T6b: "most in S295L/+" → "dramatically increased in S295L/+ (figure panels not read; different colony from the knockouts)"; or delete "most in S295L/+". T6d: "one figure-legend statistic is not reconciled with that" → "the legend of the evening panel reports a significant omnibus test in the knockouts".
- **F-T5.** T7: append "; the highest level tested also impaired every animal" (the paper's own caveat; no figure).

Lacosamide:
- **F-L1.** L6b: "against 1.14 to 2.57 in arms with a second drug" → "against 1.14 and 1.85 with pregabalin or piracetam added and 2.57 with pregabalin plus scopolamine added".
- **F-L2.** L7c: "the authors call the CRMP2 effect inconclusive" → "the authors call earlier evidence on lacosamide and CRMP2 inconclusive, while reporting lower total CRMP2 and higher CRMP2 phosphorylation in their knockout cells".
- **F-L3.** L4b: add "(baseline, drug, vehicle)" after "3 of 10, 1 of 10 and 3 of 9".
- **F-L4.** L1 and L2 carry no citation: give the first author, year and PMID or delete (cannot be repaired from the card alone).

Rufinamide:
- **F-R1.** R1 and R2 carry no citation and undefined terms: add "(Dup15q: a duplication syndrome iPSC neuron line; study and PMID)" and "(WWOX knockout mouse; study and PMID)" or delete.
- **F-R2.** R6d: "BDNF and TrkB mRNA" → "BDNF/TrkB signalling (mRNA)"; add the abstract's main result ("and reduced seizure progression") so the sentence is not the least informative half.

## 5 · Verdicts

| Card | Verdict | Why |
|---|---|---|
| tiagabine | **DEPLOY AFTER THESE EXACT WORDING FIXES** (F-T1 to F-T5) | Every number reproduced; no sentence reverses a source; four wording faults (normalized, unnamed statistic, "most in", "four macaques") and one unreferenced opening sentence |
| lacosamide | **DEPLOY AFTER THESE EXACT WORDING FIXES** (F-L1 to F-L4) | Every number reproduced; one factual mislabel ("second drug" for a three-drug arm that is worse than lacosamide alone) and one misattributed doubt ("inconclusive"); two unreferenced opening sentences |
| rufinamide | **DEPLOY AFTER THESE EXACT WORDING FIXES** (F-R1, F-R2) | All checkable claims confirmed at the depth read; only the two unreferenced opening sentences and "mRNA". If the opening sentences are judged inherited and out of scope, this card is **DEPLOY AS IS** for the added text |

No card is HOLD: nothing is opposite to its source, and no number fails.

## 6 · Length: the one claim to move to the linked note (proposal only)

| Card | Claim | Characters | Why least loss |
|---|---|---|---|
| tiagabine | the macaque tracer comparison (T3b, the clause after the semicolon in sentence 3) | about 190 | tracer-development detail with no bearing on the deferred status; the card keeps the dated human negative and the flumazenil explanation |
| lacosamide | the neuroblastoma-line sentence (L7, 290) | 290 | the only non-epilepsy readout, furthest from the card's question, and the one carrying the two wording faults (L7c) |
| rufinamide | the PTZ mouse BDNF clause (R6d, about 190 of the 544-character Lin sentence) | about 190 | abstract only, no stated bearing on the card, selective (omits its own seizure result) |

Together about 670 characters (6 to 7 percent of the 5120 on the three cards) and none carries a number the others depend on.
