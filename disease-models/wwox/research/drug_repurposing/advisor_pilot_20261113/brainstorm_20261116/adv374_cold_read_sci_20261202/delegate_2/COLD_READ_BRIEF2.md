# Cold read of BRIEF.md (slice electrophysiology laboratory view)

## Answer first

Counts: QUESTIONS 17, TERMS 14, CONFLICTS 13, NEEDS 17, CLINICAL 0 (none found).

Five items that would most delay a start: N1 (Wwox-floxed, synapsin-Cre line plus Cre-independent PV/SST reporter crosses, with breeding time), N2 (the compounds are named only by class: no GluN2A inhibitor, no GluN2B NAM, no competitive antagonist, so each needs choosing and validating), Q1 (the yield of bursting slices per P13-P17 pup decides the whole design, 30-44 animals versus 13-19, and is unknown), Q5 (the mapping from "block fraction f" to the three required remaining-charge levels is ambiguous and the 0.3 level lies below the 0.41 that the complete-block drug itself left), C2 (the slice-count table cannot be reproduced from the stated rule, so I cannot size arms).

Could you start without a call: **only with named gaps closed** (line access, compound choice, definition of f and the delayed response, pre-stated drift limit and detection method, a yield pilot).

Method note: I recomputed from the printed inputs with python3 -I (standard library only). Sections 4.x are read as pitfall item numbers in section 4.

## 1. QUESTIONS (cannot be answered from the document alone)

| id | location | quoted fragment | the item |
|---|---|---|---|
| Q1 | 5 | "the laboratory's own yield is the first number to report" | How many bursting knockout slices does a P13-P17 pup yield in practice? The design (4 vs 1.75 slices per animal) depends on it. |
| Q2 | 1 / 2.1 | "evoked delayed response" | What stimulus (site, intensity, interval), what window defines the "delayed response" and "late NMDAR charge", and is it recorded in field or whole cell? |
| Q3 | 1 / 2.3 | "burst" , "full analysis window" | What defines a burst (threshold, minimum duration, minimum cell or field amplitude)? How long is the analysis window? Field or whole-cell readout of bursts? |
| Q4 | 1 | "Graded partial block ... titrated" | How is partial block titrated within one slice while also keeping a baseline and a time-matched drug window? Order of concentrations (one slice per level, or cumulative)? |
| Q5 | 1, 2.1, 2.3 | "reduced to about 0.3, 0.5 and 0.7 of its baseline" / "block fraction f" / "measured block near half (0.4 to 0.6)" | Is f the fraction removed or remaining? Section 2.1 says a 50 percent reduction needs f = 0.50 (symmetrical), but 0.3 and 0.7 are not. |
| Q6 | 1 / 2.1 | "the competitive antagonist left about 0.41 of the delayed response at the highest stimulus" | If a drug that eliminates bursts leaves 0.41 of the delayed response, how is a 0.3 remainder reached with the same antagonist, and what does 0.41 imply for the complete-block arm's own readout? |
| Q7 | 1 | "where the compound's ceiling allows" | What ceiling is expected for the GluN2B NAM and the GluN2A inhibitor, and what is the fallback if 0.7 cannot be reached or 0.3 is not reached? |
| Q8 | 1 | "added to each of the above in separate slices" | How many slices per animal does the GABA-block arm add (it is added to each of 5 arms)? Order of drugs? Is NMDAR block applied before or after GABA block? |
| Q9 | 1 | "Native fraction, whole-cell" | Holding potential, Mg, temperature, stimulation and how synaptic NMDAR currents are isolated (AMPA/GABA blockers not specified). Is the fraction measured within cell (before and after) or between cells? The slow GluN2B-NAM washout would suggest within-cell but this is not said. |
| Q10 | 4.5 | "the laboratory's pre-stated limit" | What drift limit for baseline burst rate? What is the time-control duration and the baseline window length? |
| Q11 | 2.5 | "the median is taken over bursts or over slices" | Which baseline rate (2.29 or 0.84 per min) to plan against? Is the rate per slice, per burst-bearing slice, or per minute of recording? |
| Q12 | 2.4, 5 | "analyse with animal as a random effect" | Which model, which primary endpoint and which family of comparisons (multiplicity across arms and patterns) are pre-specified? |
| Q13 | 1 | "Time control ... duration" | Duration of each arm and drug exposure time before measurement; how long to wait for steady state, particularly for a slowly equilibrating NAM? |
| Q14 | 3 | patterns A, B, C | What if the data fit none (for example high NAM fraction in interneurons only, or low in all cell types)? What does "larger" mean quantitatively (a threshold or test)? |
| Q15 | 2.6 | "ifenprodil-site class" / "GluN2A-selective modulator" | In Dong 2026 the compound is a "modulator" (inhibitor or potentiator?), and is the compound meant to be the same as the GluN2A inhibitor in the panel? |
| Q16 | 2.2 / 1 | "GABA-mediated spontaneous and evoked inhibition abolished" | Which cell for the verification patch, how many, and how is verification made for each slice used for burst recording (the patched cell presumably is not the burst-recording preparation)? |
| Q17 | 8 / 5 | "(receipts file)" / "section 3 of the result file" / "receipts/slice_panel_counts_and_samples.py" | Reference not available to the laboratory: the sample-size scripts and the blind recomputation. |

## 2. TERMS (need a plainer form or a definition)

| id | location | quoted fragment | the item |
|---|---|---|---|
| T1 | 0 | "NAM, ifenprodil-site class" | Name the compound class plainly (allosteric inhibitor binding the GluN1/GluN2B N-terminal domain). |
| T2 | 0 | "Hypothesis level" , "allele-class" | Not defined; plain wording needed. |
| T3 | 1 | "late NMDAR charge of the evoked delayed response" / "late recurrence charge" | Not defined (integration window, holding potential, subtraction of AMPA). Two names ("late charge", "late-recurrence charge", "late NMDAR recurrence charge") may or may not be the same quantity. |
| T4 | 1 | "Complete-block control" / "positive control" | "Positive control" is used for several different things (section 2.6 versus section 1). |
| T5 | 2.1 | "graded mapping" / "threshold mapping" | Defined only by a parenthesis; "threshold mapping with spread" and "spread up to about 0.4" not defined. |
| T6 | 2.1 | "block fraction f" | See Q5. |
| T7 | 2.3 | "silent", "mixture" | "Mixture rejects neither" is not explained. |
| T8 | 2.6 | "S-WT", "S-HT", "S-CTL" | Labels from Breton 2021 only partly spelled out. |
| T9 | 2.5 | "exact conditional binomial test" | Plainer: compare baseline-window count with drug-window count assuming equal expected counts. |
| T10 | 5 | "design effect", "within-animal correlation", "q0" | Defined or inferable; q0 defined only as share silent "for reasons other than the drug". |
| T11 | 4.6 | "Cre-independent fluorescent reporter line" | Plainer: a line where PV/SST cells are labelled without Cre. |
| T12 | 2.6 | "gap-junction blocker", "selective pannexin blocker" | Compounds not named. |
| T13 | 1 | "GABA-A plus GABA-B receptor antagonists" | Fine as class; "interneuron-mediated vs pyramidal response" not defined operationally. |
| T14 | 8 / 6 | "held", "held note", "not found after", "receipts", "blind", "the record", "platform" | Internal programme vocabulary ("held numbers", "held literature", "design requirements already established in the record"): replace with "taken from the cited papers". |

## 3. CONFLICTS (internal conflicts and numbers that do not follow)

Checks done are shown.

| id | location | quoted fragment | the item |
|---|---|---|---|
| C1 | 2.5 table | counts 405/231, 77/51, 23/18, 12/11 | Recomputed: baseline share 1/(2-r): 0.571, 0.667, 0.800, 0.909; printed 231/405=0.570, 51/77=0.662, 18/23=0.783, 11/12=0.917, consistent. Minutes: 231/2.29=100.9, /0.84=275.0 (printed 276); 51/2.29=22.3, /0.84=60.7 (61); 18/2.29=7.9, /0.84=21.4 (22); 11/2.29=4.8, /0.84=13.1 (13): reproduces (rounding up). Exact two-sided binomial power at printed totals: 0.815, 0.823, 0.840, 0.911 (all above 0.80). But the first total reaching power 0.80 is 388, 72, 20, 9, i.e. the printed totals are not minimal (they appear to be the smallest N above which power stays at or above 0.80, not stated). Reproduces as sufficient, not as minimal. |
| C2 | 5 slice table | "22 / 8 / 4" and "22 / 11 / 11" | Cannot reproduce. Rule 1 (reject graded if at least 30 percent silent) with power 0.80 gave 10 (true silent 0.40, null q0 ignored) and 3 for 0.5 and 0.6 under my reading; the printed 22 for 0.40 does not follow. The table is non-monotone in q0 in a way that is odd (q0 0.05 gives 4 at 0.60, q0 0.10 gives 11; 22 identical for both q0 at 0.40). The test, null and power definition are not stated, so the table cannot be checked. |
| C3 | 5 | "At 36/42 bursting, 13 to 19 knockout slices per arm must be cut" | Bursting slices needed per arm: 11 (reference), 13, 16 (clustered), 14 to 20 (threshold rejection), and 22 in the table. 11/0.857=12.8 and 16/0.857=18.7 give 13 to 19, but 20/0.857=23 and 22/0.857=25.7 are ignored. |
| C4 | 5 | "30 to 44 animals per genotype group" | 4 arms x 13/1.75 = 29.7 and 4 x 19/1.75 = 43.4: reproduces. But 1.75 is slices per animal in the whole experiment (all knockout slices, 42/24), not bursting slices per animal; the bursting yield is 1.5 (=36/24), giving 35 to 51. Also the sentence then adds "A GABA-block replicate doubles the arms" without a figure. |
| C5 | 2.5 text vs table | "a 25 percent change is not detectable in one slice at either rate" | The table lists 101 or 276 min for a 25 percent change; "not detectable" means impractical, not undetectable. Also "equal drug window" doubles the time (22 to 61 min baseline plus the same drug window) and an arm of 122 min per slice conflicts with slice lifetime stated nowhere. |
| C6 | 2.6 | "(section 4.6)" | Heterozygous controls are pitfall item 7 in section 4, not 4.6 (item 6 is cell identification). Similarly "section 4.4" is item 4, and "4.x" numbering does not exist (items are a numbered list). |
| C7 | 4.2 | "drops from 53 percent (P6 to P8) to 14 percent (P13 to P15) within the window being studied" | The studied window is P13-P17; P6-P8 is outside it. Also 53 percent (P6-8) vs 49 percent after whisker deprivation at P13-15 is used elsewhere as a "juvenile datum"; the 14 percent vs 53 percent difference uses different groups (between-cell). |
| C8 | 1 vs 2.1 | "reduced to about 0.3, 0.5 and 0.7" vs "left about 0.41" | The competitive antagonist that eliminated bursts left 0.41 of delayed response (highest stimulus); a 0.3 remainder is lower than a burst-eliminating dose achieved in published data, and 0.5 or 0.7 lie above it. Then the burst-eliminating condition lies at about 0.41, between the levels, which suggests the 0.3 level overshoots the "complete block" and 0.5 and 0.7 hardly test the threshold mapping. |
| C9 | 2.1 | "50 percent reduction needs f = 0.50 under the graded mapping and 0.20 to 0.67 under the threshold mapping" | "Several-fold" differs: 0.67/0.20 = 3.3, though the central ratio is about 1; also the bound 0.20 to 0.67 is described "with spread up to about 0.4" with no stated distribution. Cannot check. |
| C10 | 2.3 vs 5 | "threshold mapping is rejected if at most 10 percent fall silent" vs "observed silent at most 10 percent when the threshold mapping predicts 30 percent" | Section 2.3 says the threshold mapping is rejected with at most 10 percent silent AND median ratio 0.65 or lower; section 5 treats only the silent share and says the threshold mapping predicts 30 percent silent, a prediction stated nowhere in section 2.3 (and rule 1 uses 30 percent as the graded mapping's rejection criterion). Also 14-20 slices stated versus the table's 22. |
| C11 | 2.6 | "28.1 ± 3.0 percent ... SEM, n = 7" and 5 "SD 7.9 and 15.4" | Check: 3.0 x sqrt7 = 7.94; 6.3 x sqrt6 = 15.43: reproduces. Mierau SD: interval 0 to 34 gives half-width 17, /1.96 = 8.7 for SE of difference, /sqrt(1/10+1/15)=0.408 gives 21.3: reproduces (stated as crude). Cells table: n = 15.68 x SD^2/d^2 gives 9.8, 37.2, 69.1 (d=10); 4.4, 16.5, 30.7 (d=15); 2.4, 9.3, 17.3 (d=20); printed 11, 39, 72, 6, 18, 33, 4, 11, 19: reproduces with the stated small-sample correction. Animal ranges 2-5, 6-14, 11-25 reproduce (6, 18, 33 cells x design effect / cells per animal). However the SDs come from Dong adult layer V (one genotype) and are applied to a genotype difference. |
| C12 | 5 | "difference of 0.15 ... needs 22 to 43 slices per arm; ... 5 to 8" | SD = SEM x sqrt6 = 0.17 and 0.245; n = 15.68 SD^2/0.0225 = 20.1 and 41.8 (printed 22 and 43, correction), and 3.4 and 7.0 for SD 0.07 and 0.10 (printed 5 and 8). Reproduces; but "factor about 5" in the text, 43/5 = 8.6 and 22/8 = 2.8, depending on pairing; the SD ratio is 2.45 and the n ratio about 6. |
| C13 | 1 vs 2.2 / 3 vs 4 | "separate slices" vs "plan each slice for one drug arm and a baseline" | Section 1 says "All arms in slices from the same animals" and "Graded partial block ... three levels; measured in the same slice" while section 2.5 and pitfall 4 say each slice receives one drug arm. Three graded levels in the same slice with a slow-washing NAM conflict with one drug arm per slice. Also with 1.75 slices per animal, "4 arms" is cited as NAM, GluN2A inhibitor, partial competitive and vehicle, which omits the complete-block control, the GABA-block arms and the three levels; so the real need exceeds the quoted 4 slices per animal. |

## 4. NEEDS (animal line, compound, vendor, reagent, protocol, instrument, resource)

| id | location | quoted fragment | the item |
|---|---|---|---|
| N1 | 0 / 2.6 | "synapsin-Cre Wwox deletion", "Cre-positive wild-type littermates" | Wwox-floxed and synapsin-Cre mouse lines (source, licence, genotyping protocol, material transfer); not named. Breeding to P13-P17 is needed with knockout animals dying at 3-4 weeks. |
| N2 | 1 | "competitive NMDAR antagonist" | Compound not named (the paper cited calls it d-APV in section 6, not in section 1); vendor not given. |
| N3 | 1 | "GluN2B-selective NAM" | Compound not named; vendor not given. |
| N4 | 1 | "GluN2A-selective inhibitor" | Compound not named; selectivity data and vendor not given. |
| N5 | 1 | "GluN2-subunit-independent NMDAR blocker" | Compound not named. |
| N6 | 1 | "GABA-A plus GABA-B receptor antagonists" | Compounds not named. |
| N7 | 2.6 | "a gap-junction blocker", "the selective pannexin blocker" | Compounds not named (optional arm). |
| N8 | 4.6 | "Cre-independent fluorescent reporter line for PV and SST" | Lines not named; crosses need breeding time; post hoc staining protocol and antibodies not given. |
| N9 | 1 | "gramicidin-perforated patch" | Gramicidin source, pipette solution, perforation protocol and acceptance criteria (series resistance limit, perforation integrity) not given; "known developmental or pharmacological shift" is required but not named. |
| N10 | 4.5 | "400 to 500 micrometre slices", "3 mM Mg sucrose solution" | Cutting solution composition (other than Mg), ACSF full recipe (other than Mg, Ca, K), recording chamber and temperature control to 35 degrees are not fully given; physiological bath alone is specified. |
| N11 | 4.8 | "high-chloride pipette (140 mM KCl)", "K-gluconate pipette" | Full internal solutions (K-gluconate concentration, ATP/GTP, Cs or K for NMDAR-EPSC) not given; EPSC isolation blockers not named. |
| N12 | 1, 2.3 | "burst detection windows" | Burst detection software or method, and a field or whole-cell recording rig; not specified (the paper's method is not reproduced). |
| N13 | 1 | "identified PV and SST interneurons" | Fluorescence illumination and camera on the rig; a post hoc histology workflow; access to appropriate antibodies. |
| N14 | 2.4 | "litter, sex, age to the day" | Colony records with litter and sex, plus capacity to genotype animals before recording (same-day genotyping is not stated) so the blind to genotype can be kept; blinding and randomisation procedure not described. |
| N15 | whole | none | Animal-ethics approval for the line, genotype-specific welfare endpoints (animals die at 3-4 weeks; mutant pups at P13-P17) and humane-endpoint rules not given. |
| N16 | 5 | "pilot" | A pilot to estimate own variance, own slice yield and E_GABA spread (at least 6 pyramidal cells from at least 3 animals per genotype) before the main design. |
| N17 | 8 / 5 | "receipts/slice_panel_counts_and_samples.py" | Script and "result file" not available to the laboratory; numbers must be recomputed independently. |

## 5. CLINICAL

None found. Checked: the opening disclaimer ("Not medical advice ... no drug amount, concentration, regimen or exposure figure appears in this document"), section 3 ("nothing about safety or any treatment"; "seizure benefit, any treatment effect"), section 8 ("does not show seizure benefit, a treatment effect, a myelin effect or anything about a person"). Concentrations that do appear are bath and pipette compositions in the pitfalls (1.3 mM Mg, 1.5 mM Ca, 3.5 mM K, 3 mM Mg sucrose, 2 mM Mg, 140 mM KCl), which are recording solutions and not drug doses; no drug amount or dose appears and no sentence recommends treating a person. Note: the opening claim "no ... concentration ... appears" is slightly broader than true (solution concentrations appear), harmless but literally inaccurate.
