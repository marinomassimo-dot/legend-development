# Cited lines for the ADV-401 map (verbatim, with locators)

Each block gives the file name, the line numbers and the source text exactly as held on 2026-12-03. Keys match the tags in the map. Unused keys are omitted.


## A380: ADV-380 decision 2, RNA table, slice row 1, proposals

File `RESULT_ADV380_SCI_20261203.md` (sha256 85b2d9c3c59a0730...)

L8: 2. **One premise in ADV-365 over-reaches by one age.** ADV-365 says the pup cohort "can end ... the one-versus-two-block question". A cross-section before the first seizure can show whether a primary oligodendrocyte-stage deficit exists at all (present: a primary block; absent: the block is seizure-dependent). It cannot show a second, seizure-amplified block without a post-onset age with the same read, or a seizure-suppressed group (D 3.3, accepted with this narrowing; I had not predicted it). The synthesis section 3 wording needs a dated correction line (proposal, section 5).

L28: | Normal band in a non-neuronal host or minigene read as normal splicing (cell-type-specific splicing) | S 1b, L M1-1, D 1.1 (D top 1) | PARTLY: second host "chosen by the laboratory"; nothing stops a one-host "normal" releasing the missense follow-on | state a criterion (neural-lineage host) for one of the two hosts, and that a one-host normal does not release the protein follow-on |

L29: | Partial or leaky outcome has no action threshold | S 1c, L M1-3, D 1.4 (D top 2) | NOT GUARDED | write before the run the fraction difference from the wild-type construct, over independent preparations, that counts as aberrant |

L30: | Controls: donor-side positive control only; the acceptor-loss control has no expected outcome; the negative is in another exon; no 2-nt standard | L M1-2, D 1.5 | PARTLY (the brief states the weaknesses) | add a first-exonic-base variant of measured outcome from the ADV-368 calibration set (one aberrant, one normal), and a synthetic 226/228 mixture to prove single-nucleotide resolution |

L31: | A 2-nt or minor product below the assay's reach | D 1.7 (D top 3) | PARTLY (no limit of detection stated) | dilution series of the two known products, heteroduplex and no-template checks (same plate as above) |

L32: | Minigene truncation of introns; wild-type construct skipping | L M1-5, D 1.2, 1.10 | GUARDED for the wild-type construct; PARTLY for the 250-nt window (no trigger for a longer construct) | optional longer-intron construct for wild type and variant only |

L33: | NMD hides the product | S 1a, L M1-4, D 1.3 | GUARDED as a limit (minigene cannot test it; endogenous arm unconfirmed) | none; keep the sentence in the report header |

L34: | RNA read as protein fate | L M1-6, D 1.8 | GUARDED | none |

L35: | Minigene primers and sizes missing (gap G1); host WWOX co-amplified | L M1-7, D 1.6 | PARTLY (known) | read the vector map and compute (computation); add empty-vector and mock lanes |

L36: | No-RT lane; single clone per construct | D 1.9 | NOT GUARDED | no-RT lane; two independent clones for wild type and variant, full insert sequenced |

L44: | Slices per animal binds; arms exceed what a pup yields; "1.75 per animal" is slices analysed per mouse in the published experiment, not shown to be a yield | S 2b, L M2-6, D 2.3 (D top 1) | PARTLY: the brief says the yield must be reported first and that its numbers are a lower bound; no reduced, ranked arm list | pilot of a few animals first; pre-write an arm priority order so a low-yield session answers one question |

L107: ## 5. Proposals (ADV decides; fallback: leave as is)

L109: The two collaborator briefs belong to closed assignments (ADV-369, ADV-373) and the pup text to earlier work; I edited none of them. Proposed dated lines, to be applied by whoever ADV names:

L110: 1. RNA brief, section 8 and section 3: criterion for the second host; a pre-stated threshold for the partial outcome; two controls (first-exonic-base variant of known outcome, a 226/228 standard) and a no-RT lane.

L111: 2. Slice brief, sections 1, 2.3 and 4: definitions of the late-charge stimulus and burst detection from the cited paper's methods; a ranked arm list for low yield; wild-type positive controls for each compound; blinding, randomisation and a baseline-incidence gate; native fractions in both genotypes; a per-animal deletion check; donor-animal state recorded; one pre-stated primary contrast with a margin.

L112: 3. ADV-365 section 3, measurement 3: dated correction that a pre-seizure cross-section settles "primary block present or absent", not "one versus two blocks", and that "pre-seizure" needs an age with a margin before the earliest documented onset.

L113: 4. A new assignment (text, no laboratory): a brief for the pre-seizure panel (tissue map, ages, primary readout, harvest protocol, litters needed, decision rule), before measurement 3 is named to any laboratory. It should precede the laboratory decision for rank 3; ranks 1 and 2 do not wait for it.

L114: 5. A computation (no laboratory): first-exonic-base variant behaviour in public massively parallel splicing data, as a prior for the RNA result; and cell-type-by-age subunit expression for the slice panel if a tool route exists.


## A382: ADV-382 decision first

File `RESULT_ADV382_SCI_20261203.md` (sha256 4329c4927fbeb424...)

L6: 1. **Perampanel now has a falsifiable slice-level arm and a stated sign**: `ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md` (stand-alone, no internal identifiers, no amounts), an addition to the ADV-373 brief. Predicted sign (labelled prior, not a finding): at a verified near-complete fast-EPSC block the bursts fall or are abolished (about 0.6), persist partly (about 0.3), rise at some level (about 0.1). The decisive reading is **persistence under a verified block**, because abolition is also expected when AMPAR block merely removes the depolarisation that unblocks the NMDAR (the held matrix rule, kept).

L7: 2. **No published datum from this preparation supports or refutes AMPAR dependence of the bursts.** Breton 2021 applied no AMPA or kainate antagonist (re-checked in the held text, 2026-12-03). What exists is indirect: the knockout mEPSC at -70 mV is larger with a decay of about 5 ms (AMPAR-type quantum, held inference BH1), burst onset reverses near +6 mV, the knockout resting potential is 5.6 mV more depolarised (-73.62 against -79.25 mV, Breton Table 1 via ADV-360), and under 1.3 mM Mg that genotype shift is a 1.41-fold change in NMDAR open fraction, against 3.96-fold for a depolarisation to -50 mV and 6.7-fold to -40 mV (model arithmetic, not a measurement). So the AMPAR quantum is the first suspect for unblocking, not a shown source.

L8: 3. **The nearest slice data from other preparations point both ways, with limits** (all labelled): against an AMPAR-led reading, evoked Up states of mouse barrel cortex layer V persisted under a block verified near 0.9 and were abolished by the NMDAR antagonist afterwards (Digby 2017, PMID 27838344, PMC5154331; evoked, block verified in other cells and medium, stimulus supplied depolarisation); for AMPAR-dependent recurrent drive, ictal events were abolished in human dysplasia slices at 0.25 mM Mg (PMID 34653311, PMC9436284; N = 6 samples, block unverified) and discharge latency lengthened reversibly in mouse cingulate slices (PMID 35103859, PMC9098610; no block measure). Neither is a Wwox slice.

L9: 4. **The panel outcomes A, B, C do not discriminate the AMPAR question** (clause 5): they condition the form of the response (late charge and duration of surviving bursts), so incidence is "investigated only" with respect to them. The AMPAR question is discriminated by persistence under verified block, by the curve ordering at two matched axes (f, late NMDAR charge; g, fast evoked charge) and by the GABA-block replicate with the E_GABA outcome (tables in the addendum, sections 3 and 4).

L10: 5. **Budget: stage it.** Stage 1 (vehicle, complete NMDAR block, AMPAR arm at g of at least 0.9; 3 slices per animal): 9 bursting slices per arm (11 knockout slices to cut), 11 animals if each supplies one slice per arm, 19 at the printed yield of 1.75 slices per animal (16 and 28 clustered). Adding the AMPAR arm to the four-arm minimum of ADV-373 moves its animal count from 26 to 32 at the printed yield. The full matched-curve design is 44 to 83 animals at the printed yield; Stages 2 and 3 run only if Stage 1 shows a reduction or a rise.

L11: 6. **What ends the hypothesis for this phenotype**: at verified g of at least 0.9, with NMDAR-neutrality and passive-property controls passed and the NMDAR antagonist abolishing survivors, at most 10 percent silent slices and a median rate ratio of 0.65 or higher; or a rise at every level. A reduction coinciding with a release-reducing control ends only the receptor-specific rationale. An unverified block is UNRESOLVED.

L12: 7. **Held-premise correction (check 1 and 2).** The held MDT dossier (L3, section 1a line 2, Q1) reads Breton's "no overt change in the proportion of the NMDAR:AMPA response" as meaning the mEPSC enlargement "cannot be assigned to AMPAR". The held IT package (`ampa_nmda_discrim_20261108`, BH1 step 3) reads the same panel as the kinetic signature of an AMPA-type quantum (decay about 5 ms at -70 mV in a Mg bath), with the pooled-event KS p values as inflated. The two do not conflict on the data: a decay constant that does not change shows no change in the NMDAR share; it does not show that the quantum is not AMPAR. The enlarged quantum is therefore plausibly AMPAR-carried; no AMPAR antagonist test exists. No file was edited; this is a dated line for ADV to place.

L13: 8. **RP-024, RP-059, RP-016, RP-045.** RP-024 gains an AMPAR arm design (addendum, held in this folder); RP-059 is unchanged (the panel patterns answer its question, not this one); RP-016 and RP-045 are untouched (RP-045 stays frozen; resume condition (i) is met by the panel's E_GABA arm exactly as in ADV-373). No portfolio row was edited: the assignment names none.

L15: ## Prediction scoring (failures first)

L16: | # | Prediction | Outcome |

L17: |---|---|---|

L18: | PR-4 | 6 to 9 bursting slices per arm to separate silent share 0.7 from 0.1 | **Partly missed.** 9 at true silent share 0.7 and 6 at 0.8 (met at the edge); 21 at 0.6 (outside; I had not stated the E1 share range). The count depends only on the E1 share, not on the noise rate in 0 to 0.20 |

L19: | PR-5 | Stage 1: 9 to 13 animals at three slices per animal, 15 to 24 at the printed yield | Met for the unclustered case (11 and 19); the clustered case (16 and 28), not predicted, lies outside |

L20: | PR-3 | 12 to 16 cells to state g to +/- 5 points | Met: 15 (t), 12 (normal). **My script had a bug** for more than 30 degrees of freedom (it fell back to 1.96): the blind delegate found 35 instead of my 33 at +/- 3 points; fixed and regenerated; no number in the addendum depended on it |


## A395: ADV-395 decision first, gaps G1 to G4

File `RESULT_ADV395_SCI_20261203.md` (sha256 c10b849f0926bd50...)

L7: 1. **The brief is not handover-ready yet, but it is close: it can start breeding and video housing now, and it cannot start the first harvest (A1, B1, A4) until four design questions are closed.** The cold reader answered "could we start without a call: no" for the first harvest arms. After the repairs (33 text repairs applied to the brief, now version 1.1, dated foot section 14) the remaining blockers are design questions, not wording.

L8: 2. **Four real design gaps** (the ADV-374 pattern: gaps found on the first cold read, fixed once the gap is named):

L9:    - **G1, reach of ABSENT** (found by me, not by the delegate). At 8 animals per arm, with a true difference of exactly zero, the chance that the equivalence rule at question level succeeds is 0.23 at a margin of 1.0 SD (two one-sided t tests, 100,000 simulated draws; `own_checks/tost_reach_output.txt`); 0.54 at 12, 0.74 at 16, 0.86 at 20 per arm. For log DI with the margin 0.64: 0.76 at an SD of 0.43, 0.23 at 0.64, 0.04 at 0.85. So the "ABSENT (equivalence)" cells of the block table (rows 3 to 5) will mostly read "not settled" at this size. Needs a funder decision: accept and say so (done in the text), 16 to 20 per arm for A1 and A2 (10 litters per 16 knockouts), or a wider margin.

L10:    - **G2, arm A4**. If the compound goes through the dam the litter is the unit (about 5 litters per 8 knockouts, against the 7 units the paired test needs); and the suppression criterion is passable only if the untreated knockouts show enough events in the P9 to P12 window: at least 5 untreated events with no treated event, 7 with one, 9 with two, 10 with three (`own_checks/a4_events_needed_output.txt`; equal pup-days, Poisson, exact interval, overdispersion ignored so these are floors). The untreated rate is unknown. Needs the laboratory's route choice and the untreated rate from the satellite arm and the first A2 litters.

L11:    - **G3, Methods and counts the programme has not read**: mouse-line identity (alleles, Cre driver, background), the camera set-up and event definitions behind the "beginning at P9" sentence, and the neuron-targeted P17 to P18 counts. Not found after: strings (Synapsin, Syn-Cre, floxed, stock, background, generated, crossed, camera, video, P9, P17, P18, CC1, PDGFR) in `disease-models/wwox/**/*.md` on 2026-12-03; the held ingestion of PMID 33914858 (`analysis/repudi2021_complete_bundle_ingestion_20260923.md`) has the supplement figures, the "beginning at P9" sentence and the camera Methods sentence on spontaneous seizures, but no mouse-line generation Methods and no P17 to P18 counts of the neuron-targeted line; the publisher page returned 403 on 2026-09-11 (held note). Needs the Methods read at primary level (a text task) or a question to the authors; no PDF is requested from the operator.

L12:    - **G4, numerical reading of the block table**: "no change", "equals", "smaller", the interval and scale of the age-by-genotype interaction and its power. Needs pilot SDs and one power calculation; until then the table has a default, **not settled**.


## A399: ADV-399 decision first: design gaps G1 to G4

File `RESULT_ADV399_SCI_20261203.md` (sha256 24ab7c700bdcfb0d...)

L9:    - **G1, the verified-block criterion (g of at least 0.9) cannot be checked as written and may not be reachable.** Three definitions of g (current, slope, charge), no preparation for the burst slice, no stability criterion, no per-slice rule, and the held datum is below the criterion: the same-pocket tool gave 80.5 percent (entorhinal, 5 cells) and 89 percent (barrel cortex layer V, 5 cells) at the exposure used and about 94 percent at the top of one curve (3 cells; Digby 2017, PMID 27838344; held audit in `ampa_comparison_it41_20261109/`); no datum exists for the clinical-class compound in P13 to P17 slices at 35 degrees. Text now fixes one definition (fEPSP slope in the burst slice, whole-cell EPSC as corroboration), a per-slice rule (default, UNCONFIRMED) and the laboratory's duty to pre-state stability and a rule for responses that coincide with a burst. **Needs:** a pilot of the block curve on the fEPSP slope in the burst bath (time to stable block, share of slices reaching 0.9, whether the evoked stimulus disturbs bursts); a funder or laboratory decision on whether g of at least 0.9 is the right floor if the pilot tops out near 0.85 to 0.9.

L10:    - **G2, B for arms that cannot be washed out.** B needs A_complete block in the same slice; a slice that carried a non-washable compound (GluN2B-class modulator, AMPAR arm) cannot give it, and in the time control B is undefined. Default now written: the competitive antagonist is the last step of the slice (one more window per slice, not in the budget, UNCONFIRMED); time-control amplitudes are reported as a fraction of own baseline. **Needs:** a laboratory decision (last step, or the group plateau of the complete-block arm, which loses the same-slice definition) and the extra window added to the budget table.

L11:    - **G3, sizing of the second condition of the decision rules.** Every bursting-slice table counts the silent share only; the rate-ratio condition (0.65 either direction, brief section 2.3 and addendum section 5) is not sized. **Needs:** a computation (joint rule, simulation or exact enumeration); I did not run it here (one bounded increment).

L12:    - **G4, numerical cut-offs of the native-fraction patterns** (low, high, similar, larger, brief section 3). **Needs:** the cut-offs stated in percentage points with intervals before unblinding, from the laboratory's pilot SDs (the section 5 table says what is resolvable). Until then no pattern label is used (now written in the text).


## B369: RNA brief section 3 decision tree

File `COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md` (sha256 62793029a6fd3669...)

L62: | Outcome (variant minigene or endogenous allele, compared with the wild-type construct in the same experiment) | Reading | What it does not show |

L63: |---|---|---|

L64: | **Only the normal product**, Sanger shows c.409-c.410-c.411 intact, variant and wild type indistinguishable | the allele is spliced as annotated in this system; a missense protein, Gly137Glu, is the product to study | splicing in neurons or another cell type; protein folding, stability, activity; a minor product below detection |

L65: | **Exon 5 skipped, complete** (121 / 360 / 1028 only) | the allele behaves as a loss of exon 5; the transcript has a stop at codon 138 and is predicted to be degraded by NMD, so the protein product is expected to be absent or a 137-residue N-terminal fragment | whether the endogenous transcript is degraded (a minigene has no NMD test) |

L66: | **Partial: normal plus exon 5 skipped** | leaky splicing; report the ratio from peak areas, never from a single lane | which cell types are leakier; the protein output of the normal fraction |

L67: | **Cryptic acceptor product** (226 in pair A for the acceptor at c.412, 211, 170, or longer intron-derived products) | the missense is not the only lesion; the product depends on the AG used; sequence it | whether the same AG is used in vivo |

L68: | **Both a cryptic and a skipped product** | a mixture of lesions | their relative abundance in other cells |

L69: | **No product from the variant construct, wild type works** | exon 5 is not recognised at all (failure of inclusion); read as skipping if exon 5 is absent from the cDNA | |

L70: | **Wild-type construct also shows skipping or aberrant products** | the construct, not the variant, drives the result; the experiment cannot be read | |


## B373: Slice brief section 3 decision tree

File `COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md` (sha256 77160410de8d9294...)

L65: ## 3. Decision tree: what each outcome pattern means

L67: Read only in sessions where the complete-block control reproduced the platform and the time control was stable.

L68: | Pattern | Reading | What it would show | What it would not show |

L69: |---|---|---|---|

L70: | A. Low native GluN2B-NAM-sensitive fraction in pyramidal cells (the same order as Mierau's 14 percent, interval including zero), GluN2A-sensitive fraction larger | The bursts are carried mainly by GluN2A-containing receptors at this age | a GluN2B NAM at partial block is expected to do little to the burst here, so a null NAM result is uninformative at this age and the GluN2A arm is the informative one | that a GluN2B NAM could not act earlier in development, in vivo, or at other synapses; nothing about safety or any treatment |

L71: | B. High native NAM-sensitive fraction, similar in pyramidal, PV and SST cells | GluN2B-containing receptors are present and are not cell-type selective | no pyramidal-over-interneuron window exists on this readout: any NAM effect on bursts would be matched by a comparable effect on interneuron drive | that the NAM lowers or raises bursts; read the burst arms |

L72: | C. Cell-type-selective NAM-sensitive fraction (larger in pyramidal than in PV and SST cells) with a larger reduction of the delayed-response amplitude under the NAM than under the competitive antagonist at matched B | a GluN2B-sensitive slow component of the burst | support for a subunit-specific time component | seizure benefit, any treatment effect, effects on myelination; the NAM's ceiling is partial and reported |

L73: The words "low", "high", "similar" and "larger" in the patterns have no numerical cut-off yet (a design gap, closed by the laboratory's pilot: before the native-fraction data are unblinded, state the cut-offs in percentage points with their interval; the section 5 table says which differences are resolvable at which number of cells; until then report the fractions per cell type with intervals and use no pattern label). The three patterns are not exhaustive: a result that fits none (for example a high fraction in interneurons only, or a low fraction in every cell type) is reported as measured, per cell type, with no pattern label.

L74: Cross-cutting readings from the other arms:

L75: - Bursts lowered by partial block and the effect persists under GABA block: pyramidal-mediated; lowered only without GABA block, or raised by partial block and the change vanishing under GABA block: interneuron-mediated NMDAR dependence (the Maheshwari pattern); GABA block saturating bursts: not readable.

L76: - Equal reduction of the delayed-response amplitude under the NAM and under the competitive antagonist at matched B: generic NMDAR reduction is sufficient and no case for subunit selectivity; a NAM that also reduces early inhibitory recruitment (early IPSC amplitude or latency in the same slices): the circuit-benefit reading fails.

L77: - E_GABA more negative than the resting potential in pyramidal cells: hyperpolarising or shunting GABA at this age; at or above the resting potential or heterogeneous across cells: GABA is not clearly inhibitory and every burst reading in section 2.2 is conditional on it.

L78: - A negative result in the NAM arm alone cannot be interpreted: it is expected under a GluN2A-carried burst and under a non-NMDAR route; it separates only against the GluN2A arm and the complete-block control.


## B382: AMPAR addendum sections 2 to 5

File `ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md` (sha256 3e0f805d2d894ade...)

L23: ## 2. Two explanations and the observable that separates them

L24: | | E1: AMPAR-gated bursts | E2: AMPAR-independent NMDAR bursts |

L25: |---|---|---|

L26: | Statement | the AMPAR quantum supplies the depolarisation that unblocks the NMDAR; a verified AMPAR block lowers burst incidence with silent slices (the event is all or none) | the NMDAR is unblocked by another source (depolarising GABA, electrical coupling, persistent intrinsic current, 3.5 mM K), or the synapses carry no AMPAR |

L27: | At g of at least 0.9 | at least 60 percent of baseline-bursting slices fall silent; survivors slow | at most 10 percent fall silent; median rate ratio 0.65 or higher; the NMDAR antagonist abolishes the survivors |

L28: | What would hurt it | bursts persist under the verified block; or GABA block restores bursts under the AMPAR arm | the reduction vanishes when the NMDAR, resting potential or input resistance controls are applied, or coincides with the release-reducing control at matched effect |

L29: A third reading, E3: a nonselective AMPAR block also removes recruitment of inhibitory cells; with a hyperpolarising GABA reversal, incidence could rise at partial block and the rise would vanish under GABA block (the Maheshwari pattern of the brief, section 2.2).

L30: Abolition does not separate E1 from NMDAR-regenerative drive that needs the unblocking depolarisation: only persistence under a verified block is informative.

L32: ## 3. What each panel outcome predicts for the AMPAR arm

L33: Written before any new datum. The native-fraction patterns A, B and C of brief section 3 answer the subunit question; for the AMPAR question they condition the form of the response, not its existence ("investigated only" for incidence).

L34: | Panel outcome | Burst incidence | Delayed-response amplitude (brief section 2.0) | Duration of surviving bursts | Curve against partial NMDAR block at matched B | Early disynaptic inhibition |

L35: |---|---|---|---|---|---|

L36: | A: GluN2A larger, fast decay | investigated only | falls with incidence and per surviving burst | shortened | AMPAR curve to the left (bursts fall at smaller B) | falls (not discriminating) |

L37: | B: high, similar across cell types | investigated only | incidence falls, amplitude per surviving burst kept | kept | coincide, or the NMDAR curve to the left | falls (not discriminating) |

L38: | C: cell-type-selective slow component | investigated only | as B; the GluN2B NAM lowers the amplitude more than the AMPAR arm at matched effect on the two axes of section 4 (the earlier text said "matched total charge", a quantity not defined) | kept | NMDAR curve to the left; the NAM left of both | falls (not discriminating) |

L39: | none fits | none written | none written | none written | none written | none written |

L40: | GABA reversal hyperpolarising or shunting | GABA block alone raises bursts; the AMPAR arm lowers them with or without GABA block | | | | net recruitment opposes the burst |

L41: | GABA reversal depolarising or heterogeneous | the AMPAR arm lowers bursts less; with GABA block added it lowers them more | | | | net recruitment supports the burst |

L42: The evoked disynaptic inhibition is expected to fall under an AMPAR block in every pattern, because it is driven by AMPAR on the inhibitory cells; its fall is a check on block penetration, not a test.

L44: ## 4. Matched-effect comparison against partial NMDAR block and the GluN2B arm

L45: Match on two axes in the same slices, never on one: (i) B (the block share of the delayed-response amplitude, as in the brief) and (ii) g (the fEPSP slope fraction removed, reading note). Read burst incidence, burst duration and surviving-burst delayed-response amplitude against each axis, for the partial competitive NMDAR block (three levels), the AMPAR arm (three levels) and the GluN2B arm (its ceiling is partial and reported). The fEPSP slope and the delayed-response amplitude are both recorded in every slice of these arms (two stimulus protocols in one slice; the laboratory states their order and spacing). Add one receptor-agnostic release-reducing manipulation titrated on the same axes (the laboratory's own validated method). Readings: AMPAR curve left of the NMDAR curve at equal B: AMPAR-led; curves coincide with the release-reducing curve: general loss of drive, no receptor-specific rationale; NMDAR curve left: the AMPAR arm lowers bursts only as far as it lowers NMDAR recruitment. A matched percentage depends on the metric, which is why two axes are required. The release-reducing manipulation is a laboratory choice (a presynaptic route that lowers evoked release by a measured fraction, validated by the laboratory; an example class is a presynaptic receptor agonist), and the AMPAR-arm slices in which it is used count as one more arm in section 6.

L47: ## 5. What ends the AMPAR hypothesis for this phenotype

L48: In baseline-bursting knockout slices at a verified g of at least 0.9 in the burst medium, with the NMDAR-neutrality and passive-property controls passed and the NMDAR antagonist abolishing the survivors: at most 10 percent of slices silent and a median rate ratio of 0.65 or higher (little slowing; the brief's section 2.3 uses "0.65 or lower" for a different hypothesis, the threshold mapping) ends it (E2). Reading zones by the silent share at a verified g of at least 0.9 (added 2026-12-03, ADV-399, from the numbers already in this addendum, no new number; ADV may veto): 60 percent or more silent supports E1; 40 percent or fewer silent rejects E1 (the rule that section 6 sizes); 10 percent or fewer silent with the rate ratio condition ends the AMPAR hypothesis for this phenotype; between 10 and 40 percent silent E1 is rejected but E2 is not confirmed (a mixture); between 40 and 60 percent nothing is concluded; a rise of incidence or late charge at every level ends the direction. A reduction that coincides with the release-reducing control ends only the receptor-specific rationale. A null with the block not verified, or a session whose complete-block control did not reproduce the platform, is unresolved and ends nothing. This is a statement about the slice burst phenotype in a mouse line at P13 to P17, never about seizures in a person.


## B390: Pup brief sections 8 to 10

File `COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md` (sha256 7a49d8a6efb23b50...)

L62: **Stage 1** is A1 to A4 plus S1 (40 knockouts, 36 controls, 76 animals; about 23 litters of the conditional cross, at the planning value of 1.75 knockouts per litter of 7 pups; about 5 litters per 8 knockouts). **Stage 2** is B1, B2 and S2 (24 knockouts, 20 controls, 44 animals) and costs far more breeding because null pups are scarce: at the 5.1 to 6.5 percent knockout frequency printed for pups genotyped at P5 to P12 (Cheng 2020 supplementary methods) 24 knockouts need **53 to 68 litters** (6.5 and 5.1 percent); at the 19.5 percent printed at day 3 for another null line (Ludes-Meyers 2009) 18 litters. **Gate for Stage 2**: Stage 2 is run only if (a) Stage 1 shows at least one primary question PRESENT, or (b) the funder or the laboratory prefers the null for its own reasons. The genotype count at the harvest age in the first ten null-cross litters is **not** a pass or fail test: it fixes the number of litters that Stage 2 needs (between 18 and 68 above) and so what it costs; whoever funds Stage 2 decides on that cost. If the null pre-seizure arm is not run, the brief's conclusions apply to the neuron-targeted line only.

L119: ## 8. Primary readouts and decision rules (fixed before data)

L121: **Per question** (R1, R2, R3, R4): the primary readout of Section 5, one-sided exact permutation test, in the stated direction, **animal level** (an unpaired exact permutation over all animals of the arm; this is the test whose p enters Holm over the four), with the litter-stratified (paired sign-flip, pairs as in Section 4) test as a confirmation. A question is:

L122: - **PRESENT** if its Holm-adjusted p is at most 0.05, the litter-stratified analysis has the same direction with one-sided raw p at most 0.05, and the animal exclusion rules of Section 5 and the assay validity rules were met;

L123: - **ABSENT** if equivalence is shown: both one-sided tests against the margins -delta and +delta have p at most 0.05, with delta = 0.64 log units for log DI (half of the P17 effect) and a standardised 1.0 for R1, R2 and R4 (a convention, UNCONFIRMED as to relevance), and the assay was valid and not pre-declared underpowered. The standardised margin is taken in units of the blinded pooled SD of the pilot animals of that readout and age, fixed and recorded before unblinding. **Reach limit**: at 8 animals per arm, with a true difference of zero, the chance of showing equivalence at a margin of 1.0 SD is about 0.23 (about 0.54 at 12, 0.74 at 16 and 0.86 at 20 per arm; two one-sided t tests, simulated); for log DI with the margin 0.64 it is 0.76 at an SD of 0.43, 0.23 at 0.64 and 0.04 at 0.85. A question-level ABSENT is therefore expected to be rare at this size, and a question that is not PRESENT will usually be NOT SHOWN; Section 14 lists this as an open design question;

L124: - **NOT SHOWN** otherwise (no pass and no equivalence; read as UNINFORMATIVE for that question).

L126: **Whole cohort** (three categories fixed in advance by the programme behind this brief, against which its outcome will be scored; the programme's own sheet is not needed to run the study): **PRESENT** if at least one question is PRESENT in a valid pre-seizure arm (A1, or B1); **ABSENT** (valid cohort, positive controls pass, no question PRESENT) if no question is PRESENT; this is "not detected at the power stated", **not** equivalence, and the finer grade (all four questions ABSENT at question level, or some NOT SHOWN) is reported alongside; **UNINFORMATIVE** if deletion completeness cannot be shown, if A3 shows no deficit (R3 only; "no deficit" means that the PRESENT test of log DI, one-sided exact permutation in the direction of Section 3 step 4, has raw p above 0.05), if the positive controls fail, or if fewer than 5 knockout-control pairs survive in the pre-seizure arm. **Events on video** apply to the pre-seizure arms only (A1, B1): an animal with any event before harvest is moved to the post-onset class and reported (Section 6), and the arm's outcome then follows the 5-pair rule above; events in A2, A3, A4 and B2 are expected and do not affect the label. How many early events would show that the assumed onset age is wrong (so that the whole arm is relabelled post-onset) is not fixed here: the laboratory states a number before the first harvest, and the satellite arm informs it. The test used is the one of this section (animal-level permutation, Holm over four, at least 5 per arm); the cohort-level forecast reads pSTAT3 as primary with pSTAT1 reported, and the sterol synthesis marker (lathosterol, normalised for neuron number) as R2.

L128: **One block or two** (read on log DI, the primary of R3; when log DI is undefined at A1 because of the floor of Section 5, the table is read on the PDGFR-alpha-positive fraction of Olig2-positive cells at both ages). The pre-seizure age alone gives only "a primary block exists or not". The cells of the decision table need A1, A2 and A4. "Deficit PRESENT" at an age means the question-level PRESENT of that age; "ABSENT" means question-level equivalence, which is hard to reach at 8 per arm (Section 8, reach limit), so rows that need it will often read "not settled". The words "no change", "equals" and "smaller" are read from the estimated difference and its interval; their numerical definitions are an open design question (Section 14), and where the interval does not clearly fall in one reading the row is **not settled**:

L130: | A1 (P6, before) | A2 (P12, after) | A4 (P12, suppression criterion met) | Reading |

L131: |---|---|---|---|

L132: | deficit PRESENT | not larger than A1 (genotype x age interaction not different from zero, and its interval excludes an extra deficit of half the A1 deficit or more) | no change from A2 | **one block, seizure-independent** |

L133: | deficit PRESENT | larger than A1 | smaller than A2 by at least half of the extra deficit | **two blocks: a primary one plus a seizure-amplified one** |

L134: | ABSENT (equivalence) | deficit PRESENT | A4 deficit smaller than A2 | **one block, seizure-dependent** |

L135: | ABSENT | deficit PRESENT | A4 equals A2 | an **age-dependent, not seizure-dependent** block that begins after P6 |

L136: | ABSENT | ABSENT | n/a | **no differentiation-index block** at these ages and sites |

L137: | deficit PRESENT | larger than A1 | no change from A2 | an **age-dependent amplification that suppression does not remove**: a primary deficit plus an extra deficit that is not seizure-dependent |

L138: | any | any | suppression criterion **not** met | the one-versus-two-block question is **not settled**; only A1 versus A2 is read |

L139: | any combination not listed above (including any age at which the question is NOT SHOWN, and a deficit at A1 that is larger than at A2) | | | **not settled**; the estimates of A1, A2 and A4 with their intervals are reported |

L141: The interpretation of a block as "primary" holds for the neuron-targeted line **as seizure-independent and neuron-mediated** (Section 3, step 3).

L143: ## 9. Blinding, randomisation, controls

L145: Codes assigned by a person who neither harvests nor scores; harvest order within a litter drawn from a pre-written random list; assay plate and gel layout interleaves genotypes with each litter together; counts by a scorer blind to genotype with a **fixed detection algorithm and thresholds frozen on animals of another litter before the study animals are analysed**; the analysis file (all codes, exclusions, covariates) is locked and time-stamped before the codes are broken; any change after unblinding is reported as exploratory. The laboratory states how many animals it could not genotype blind (the neuron-targeted line has a visible phenotype late; at P6 none is expected, UNCONFIRMED). Sex is balanced within litter where possible and analysed as a covariate; the study is **not powered for sex differences**, which are reported descriptively.

L147: ## 10. What each outcome would and would not show

L149: | Outcome | Would show | Would not show |

L150: |---|---|---|

L151: | PRESENT in any question, pre-seizure arm (A1 or B1) | a difference in that readout exists in the knockout before the first documented seizure of that line, at that age, in mouse | that GSK-3 is more active (phosphorylation is not activity), that a sterol fall limits myelination (neuron number and maturity move 24S-HC), that the effect is cell-autonomous in oligodendrocyte-lineage cells (the neuron-targeted line keeps Wwox in them), or any effect in a treated animal |

L152: | PRESENT only post-onset (A2, A3, B2), not in A1/B1 | the readout follows seizures or later development | that seizures cause it (needs A4 with the suppression criterion met) |

L153: | ABSENT (valid cohort) | no pathway difference detected before the first seizure at this age and line, at the power stated; JAK- and GSK-3-directed compounds would fall to symptom-level probes as a premise for this stage | absence at other ages, other regions, or in the null if only the neuron-targeted line was run; an age with no event is not a proof of a state with no event |

L154: | UNINFORMATIVE | the design failed on a named criterion | anything about the biology |

L155: | Block table (Section 8) | the stated reading of log DI only | a human-age window, therapeutic benefit, or the status of other oligodendrocyte-stage markers |


## B391: RNA brief section 14: calls, releases, controls, 2-nt series

File `COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md` (sha256 62793029a6fd3669...)

L262: 4. **Calls over three preparations.** NORMAL: no preparation positive, and Sanger sequencing of the dominant band shows c.409-c.410-c.411 intact (section 3). ABERRANT: two or three positive. UNDECIDED: exactly one positive; run three more (six in all) and then call ABERRANT if three or more are positive, NORMAL if one or none (with the Sanger condition), else UNDECIDED, reported as such. An ABERRANT call is PARTIAL when the median f of the positive preparations is below 1 minus L, COMPLETE when it is 1 minus L or more. Every preparation's f, Δ and the range are reported; a consistent Δ between 0.03 and L is reported as a small excess below the calling floor and is not called aberrant.

L263: 5. **What a call releases.** Only NORMAL for every construct run, in both hosts of 14.2, with every control below passed, releases the missense follow-on of section 9. NORMAL in one host and anything else in the other releases nothing and is reported as host-dependent. PARTIAL, COMPLETE and UNDECIDED release nothing by themselves; the ratio and its spread are reported (section 8) and the next step is not decided by this brief. Wild type at 0.05 to below 0.10 is reported as it is and the variant is called against L.

L264: 6. **Controls that must pass for a release.** The wild-type construct shows the normal product as the dominant one (f below 0.10); the three positive controls and the negative control of section 5 are called as expected by this section (positives ABERRANT, negative NORMAL); the two first-exonic-base controls of 14.3 item 1 are called as stated there; the 2-nt series resolves the 0.25 level as two peaks and L is at most 0.10 (item 2); the no-reverse-transcriptase, mock-transfected and no-template lanes carry no counted product.

L266: ### 14.2 A second host of neural lineage before "normal" releases anything

L268: A "normal" result needs two hosts: the first is HEK293T (section 6) unless another is written down; the second must be of neural lineage, human if possible, written down before the run together with the culture state (undifferentiated or differentiated), passage and date. Candidates verified in a public catalogue on 2026-12-03:

L279: 1. **First-exonic-base control pair with published outcomes.** Two variants of the human gene COL4A5 (reference transcript NM_000495.5), each the first base of its exon, from a published minigene study (Zhang et al. 2024, PMID 38400605): c.2918G>A, aberrant (partial exon skipping in the paper; SpliceAI maximum delta score 0.07; NNSplice acceptor score 0.65 wild type, 0.34 mutant) and c.3017G>T, no change (SpliceAI 0.05; NNSplice 0.89 and 0.49). Build each, with its wild-type counterpart, as the exon with 250 nt of flanking intron each side in the same vector, as the exon 8 control of section 5; the exon boundaries come from the reference transcript record read by the laboratory (not computed here), so the product sizes are V plus the exon length (section 13.4). Their outcomes were measured in the paper's own minigene and cells, not in this vector and host: the expectation is the same direction, not the same fraction. **Pass criterion: c.2918G>A is called ABERRANT (PARTIAL expected) and c.3017G>T is called NORMAL under 14.1; if the aberrant control is not called ABERRANT in a host, that host cannot release a "normal" for c.410G>A and the result is reported as such.** This pair is also the check of the calling rule on a published partial outcome.

L280: 2. **A 2-nt size standard and its series.** Two spliced products made as cloned spliced-form inserts (plasmid or synthetic fragment, concentration measured by the laboratory's fluorometric or equivalent DNA assay): the normal one and the same with the first two bases of exon 5 removed (the product of an acceptor at c.412, section 13.5: 216 and 214 in M1 and 484 and 482 in M2', pair V2; 329 and 327, 597 and 595 for pair V1). Mixed by amplicon mass so that the shorter product is 0.05, 0.10, 0.25 and 0.50 of the total; three technical repeats of each mixture, amplified with the same labelled primer. The series is run on a capillary run before the variant preparations are read (it fixes L, item 1 of 14.1) and the 0.10 mixture is run again in the sample run as a check. It shows whether two peaks 2 nt apart are resolved.


## B400: RNA brief section 15: items 1-2, 5, 7, 9, 10 of 15.1 and the plate count of 15.2

File `COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md` (sha256 62793029a6fd3669...)

L293: 1. **Rounding.** Compute every f in decimal arithmetic (not binary floating point) and round it half-up to two decimals. The mean wild-type f is formed from those rounded values and is not rounded again; delta is the rounded f of the variant preparation minus that mean; a preparation is positive if delta is at least L, compared without further rounding. L is the largest of 0.05, the series level of item 3 of this list and twice the range of the rounded wild-type f; 1 minus L is exact. Example: wild type 0.02, 0.04, 0.04 (mean 0.0333) and variant 0.08 give delta 0.0467, below a floor of 0.05, so the preparation is not positive.

L294: 2. **Counted product, failed preparation.** A product is counted if its peak is at least three times the highest peak of the no-template lane in the same size window. This one test serves for "seen" in item 1, for "counted" in the definition of f and for "failed" in item 3 (a preparation with no counted product has failed and is replaced).

L297: 5. **Extension.** It is made only after exactly one positive of three. Two or three positives of three are ABERRANT without extension; after an extension three or more positives of six are ABERRANT, one or none are NORMAL (with the Sanger condition), two are UNDECIDED and are reported with every f. This asymmetry is a stated choice and has not been tested.

L299: 7. **Unresolved 2-nt peaks.** If the 0.25 level of the series is not resolved as two peaks (14.1 item 6), the run cannot release NORMAL; ABERRANT calls from other products remain; the 2-nt area is then added to the normal peak and the Sanger trace of the band is reported.

L301: 9. **Controls.** "Called ABERRANT" means PARTIAL or COMPLETE. The three positive controls of section 5 must be called ABERRANT; the outcome of c.410-2A>G has never been measured, and if it is not called ABERRANT the minigene cannot see acceptor loss, that control fails and nothing is released (this is a finding about the construct, not about c.410G>A). The aberrant COL4A5 control (c.2918G>A) passes if called ABERRANT (PARTIAL or COMPLETE) and fails if called NORMAL or UNDECIDED; c.3017G>T passes if called NORMAL. Pass or fail is judged in each host separately.

L302: 10. **Constructs of the variant.** M1 and M2' are called separately. Release needs NORMAL in both, in both hosts. A difference between M1 and M2' in one host is reported as construct-dependent (section 4); it releases nothing.

L315: | **Core total** | | **13** |

L317: Per host, 13 constructs x 3 independent preparations = 39; two hosts = **78 independent preparations**, from at least two sequenced clones per construct (26 clones). PCR reactions: 78 with RT, 78 without RT, at least 4 mock (2 hosts x with and without RT), plus one no-template per run: at least 160 capillary samples. Standards: 7 spliced-form templates (normal 216, 484 and 208; the 2-nt forms 214 and 482; the skipped forms 377 and 109); series 2 size sets x 4 levels x 3 repeats x 3 runs = 72 injections; curves 3 constructs x 5 levels x 3 repeats = 45 injections; the 0.10 mixture is repeated in each sample run. The number of capillary runs follows from the instrument's plate format (the samples fill at least two 96-well runs); the series and curves run first. Optional, not needed for a release: the series c.410G>T, c.410G>C, c.411G>T and the sibling c.406A>G in M2' (+4 constructs, +24 preparations at two hosts); the three plasmid masses of section 8 for the M2' wild type in the first host (+6 preparations); an extension to six (+3 variant and +3 wild-type preparations per construct and host called UNDECIDED). With two hosts the plan is large; the order below lets a laboratory stop after any step with an interpretable result.


## F1c: ADV-381 rank 1 category definitions

File `FORECASTS_ADV381_SCI_20261203.md` (sha256 cb624ed02842e406...)

L25: - V (void): the assay's own positive control (c.516+1G>A, expected exon 5 skipping) does not give the skipped band, or the wild-type construct does not give the normal band. Not scored as an outcome of the allele.

L26: - N: no non-reference product above 5 percent of the spliced product in at least two independent transfections or two independent cell preparations.

L27: - S: exon 5 skipping (frameshift, stop at codon 138 by ADV-369) is the largest non-reference product, at or above 5 percent.

L28: - C: the cryptic-acceptor product created by the variant itself (AG at c.410-411, product 2 nt shorter) is the largest non-reference product, at or above 5 percent.

L29: - O: any other product is the largest non-reference product (intron retention, other cryptic site, multiple events with none largest by more than a factor of 1.5).

L30: - Recorded beside the category, not scored: whether the normal product still dominates (yes or no).


## F1f: ADV-381 rank 1 partition, forecast, what would make me wrong

File `FORECASTS_ADV381_SCI_20261203.md` (sha256 cb624ed02842e406...)

L59: **Partition of the aberrant mass (judgement, with its evidence level).** Skipping 0.70, cryptic acceptor 0.15, other 0.15. Evidence: at abstract level the stated aberrant modes are exon skipping for the two acceptor-first-base controls (PMID 38400605) and for the fibroblast control (PMID 24568872: skipping of exon 6); the mode of the 17 donor controls (PMID 35005319) and of the OCA2 control (PMID 24361966: "aberrant transcript variants") is **not stated in the abstracts retrieved on 2026-12-03 (PubMed metadata, four PMIDs) and the full texts were not opened here**, so the partition has a reference class of 3 stated skipping events and is mainly a prior. Reason the cryptic share is held low: the new AG sits 2 nt downstream of the canonical AG that stays in place, so a scanning argument favours the canonical site when it is still used (an argument from mechanism, not a measurement, and the predictor score for the new AG is 0.02).

L61: **Forecast.** Void 0.10 (assays with a multi-primer layout and a heterologous host fail more often than a plain experiment; no held base rate). Given readable (0.90): any aberrant 0.40, split 0.28 skipping, 0.06 cryptic, 0.06 other; normal 0.60. Unconditional, rounded: **V 0.10; N 0.54; S 0.25; C 0.05; O 0.06** (sums to 1.00; rounding moves 0.002 to 0.01 between cells).

L63: **What would make me wrong.** (a) Skipping or cryptic product at 50 percent or more of the spliced product (my probability for that: about 0.15; it would say the low predictor score carries no information in the acceptor-first-base class, and that the base rate of 0.545 and the shift below it were both too low). (b) Normal only in two preparations with a working positive control, with a probability I gave of 0.54: this does not make me wrong, it is the modal outcome, but a run of normal outcomes on further predictor-silent first-base variants would say the 0.545 base rate is too high. (c) A cryptic-acceptor product above skipping: I gave 0.05, and the scanning argument would be wrong. (d) A void outcome from a laboratory that did not include the control, which is outside this forecast.


## F2c: ADV-381 rank 2 category definitions

File `FORECASTS_ADV381_SCI_20261203.md` (sha256 cb624ed02842e406...)

L71: **Categories, defined before data (precedence C, then B, then A, then X).**

L72: - V (no readable session): in every session the complete-block control does not eliminate the bursts, or the time control is unstable, or GABA block saturates the readout (the brief's own gates). Scored when the laboratory reports at least three sessions and none is readable.

L73: - C: pyramidal-cell NAM-sensitive fraction exceeds that of both PV and SST cells by at least 15 percentage points, and the late-recurrence reduction under the NAM exceeds that under the competitive antagonist at matched total charge (the brief's own wording of pattern C).

L74: - B: NAM-sensitive fraction at or above 40 percent in pyramidal, PV and SST cells, with pairwise differences below 15 points.

L75: - A: pyramidal-cell NAM-sensitive fraction at or below 25 percent (point estimate) and the GluN2A-inhibitor-sensitive fraction in the same cells larger than it.

L76: - X: none of the above (including a low fraction in all cell types with no larger GluN2A fraction, or high fraction in interneurons only).


## F2f: ADV-381 rank 2 shifts, forecast, sub-forecasts, what would make me wrong, what would update

File `FORECASTS_ADV381_SCI_20261203.md` (sha256 cb624ed02842e406...)

L83: **Shifts.** Held facts push towards A: the age lies 1 to 3 days after the datum's window; the datum's interval includes zero. Pushing away from a 0.70 value: the Wwox allele effect on the subunit switch is unmeasured (a delayed switch is a mechanism that could raise the fraction and is not a held fact for any Wwox preparation: ADV-365 P3, P9); the datum is another region and a different recording temperature and Mg; and the pattern A also needs the GluN2A-sensitive fraction to be larger, which is not measured at this age. Applying a haircut of about 0.15 to 0.20 to the computed 0.66 to 0.79 for these unmeasured effects and the definition's second clause gives A at about 0.50 given a readable result.

L85: **Forecast, given a readable result:** A 0.50; B 0.08; C 0.07; X 0.35 (reasons for X being large: the definitions are strict; PV and SST fractions are unmeasured at this age in any preparation held; patterns outside the three exist by the brief's own admission). **Unconditional, with V = 0.25** (a multi-arm slice experiment in a slice class whose published yield is 1.75 knockout slices per animal and whose drug arms cannot be washed out; no held base rate, judgement): **V 0.25; A 0.37; B 0.06; C 0.05; X 0.27.**

L87: **Two sub-forecasts, scored separately and only when their arm is readable.**

L88: - E_GABA in layer II/III pyramidal cells of Wwox-deleted slices, P13 to P17 (gramicidin-perforated recording): more negative than the resting potential in all recorded cells (hyperpolarising or shunting) 0.75; at or above resting, or heterogeneous across cells, 0.25. Reference class: none held in any Wwox preparation and none in L2/3 mouse neocortical pyramidal cells of this age found by the PubMed search of 2026-11-29 (ADV-349 log, carried by ADV-365 P9); the number rests on a general expectation that the chloride switch is largely complete in neocortical pyramidal cells by the second postnatal week, and on the absence of any held sign of a late switch in the model. It is the weakest-grounded number in this sheet.

L89: - Burst mapping at a measured block near half (the pre-stated rules of brief section 2.3: graded rejected if at least 30 percent of baseline-bursting slices fall silent while the rest keep a rate within 15 percent of baseline; threshold rejected if at most 10 percent fall silent and the median rate ratio in bursting slices is 0.65 or lower; otherwise neither rejected): graded rejected 0.35; threshold rejected 0.25; neither rejected 0.40. Reason: the printed numbers cannot choose (ADV-368 step 3; the needed block fractions differ several-fold between the mappings), network bursts are event-like, and slices vary (36 of 42 burst); the third cell is large because the rules reject only at extreme patterns.

L91: **What would make me wrong.** (a) Pyramidal NAM fraction at or above 40 percent in the Wwox slice (my 0.05 to 0.12, depending on tau): it says the subunit switch is delayed or absent in this model, and moves weight from A to B. (b) A cell-type structure with the late-recurrence reduction larger under the NAM (pattern C): I gave 0.05. (c) Depolarising or heterogeneous E_GABA: I gave 0.25; if it occurs the reading rules of the brief make every burst reading conditional.

L93: **What would update it before the measurement.** The executing laboratory's own slice yield per pup (the brief names it as the first number to report); any published native fraction by cell type at P13 to P17 in neocortex; a measured Wwox-slice E_GABA from any other source (this would replace the E_GABA sub-forecast by a datum).


## F3c: ADV-381 rank 3 category definitions

File `FORECASTS_ADV381_SCI_20261203.md` (sha256 cb624ed02842e406...)

L99: **Categories, defined before data.** Unit: animal; species mouse.

L100: - UNINFORMATIVE: a seizure is recorded in any sampled animal before the sampling age; or deletion completeness is not shown; or the positive control of a readout fails; or fewer than three animals per arm survive. Not scored as an outcome of the biology.

L101: - PRESENT: at least one of four pre-registered readouts differs between genotypes in the pre-stated direction, at one-sided exact permutation p at or below 0.05 at the animal level after a Holm correction over the four readouts. Directions: pSer9 lower and pTyr216 or an S9-independent substrate pattern as pre-stated for the GSK-3 readout; sterol synthesis markers lower after normalisation to a neuron-count marker; OPC stage ratio lower (fewer differentiating relative to progenitor cells); pSTAT1/3 higher.

L102: - ABSENT: valid cohort, positive controls pass, no readout passes.

L103: **Power fact that fixes the rule.** With three animals per arm the smallest attainable one-sided exact permutation p is 0.050 and the smallest two-sided is 0.100; with four per arm 0.014 and 0.029 (`receipts/scoring_and_priors.output.txt`, part 4). Holm correction over four readouts at three animals per arm therefore cannot produce PRESENT; the forecast below assumes at least five animals per arm (smallest one-sided p 0.004). A cohort of three per arm is scored UNINFORMATIVE for this rule.


## F3f: ADV-381 rank 3 forecast, what would make me wrong, what would update

File `FORECASTS_ADV381_SCI_20261203.md` (sha256 cb624ed02842e406...)

L110: **Probabilities per readout, given an informative cohort of five or more animals per arm** (own judgement: probability that a true effect exists at that age, times a power of about 0.5 for effects of the size typical of bulk tissue, plus a type I contribution of about 0.01 to 0.02 after Holm): GSK-3 phospho-pattern 0.30 (evidence is one blot, activity unmeasured; a Ser9 difference is blind to the docking mechanism); sterol synthesis markers 0.35 (the most concordant held signal, but composition-confounded and sign-dependent on allele line); OPC stage ratio 0.25 (myelination begins late in the cortex and callosum; a difference at P7 to P8 would imply an early primary block; no held datum); pSTAT1/3 0.25 (no held pre-onset datum). These are not independent (a common developmental delay moves several together): independence would give an any-of-four probability of 0.74; positive correlation and Holm lower it; I take **0.50** for "any readout passes, given informative".

L112: **Forecast.** UNINFORMATIVE 0.20 (onset unbounded below in the null; incomplete deletion; positive-control failure; animal numbers; no base rate); then PRESENT 0.80 x 0.50 = 0.40; ABSENT 0.40. **PRESENT 0.40; ABSENT 0.40; UNINFORMATIVE 0.20.**

L114: **What would make me wrong.** (a) PRESENT in the pSer9 or the pSTAT readout with a large effect and no change in sterols: I gave it 0.30 or less for each; it would say that a GSK-3 or JAK-class signal exists before seizure and that the sterol story is secondary. (b) ABSENT for all four with working positive controls: then "a pathway difference exists before the first seizure" is not supported at this age and line, and the readouts fall to consequences of seizures (RP-054's cause-versus-consequence variable). (c) A seizure recorded before P7 to P8 in the germline null: UNINFORMATIVE by definition, and shows the pre-seizure window is not P7 to P8 in that line (premise C2 of ADV-365).

L116: **What would update it before the measurement.** Reading the ages of the five bulk contrasts and the Ser9 blots (if all are at or after the first seizure, every held readout is a post-onset datum and the PRESENT probabilities should drop by about a fifth); the line's own EEG onset if recorded earlier than P9; the dated result of ADV-378 (Olig1-Cre precedent chain) if it changes the OPC prior (not read here: assigned to another window).


## F5: ADV-381 section 5 what would update the sheet as a whole

File `FORECASTS_ADV381_SCI_20261203.md` (sha256 cb624ed02842e406...)

L125: ## 5. What would update the sheet as a whole

L127: - A forecast is not revised after any of the three measurements starts; the revised value is a new dated line in a new file, and the first value stays scored.

L128: - Each executed measurement is added as a new reference-class entry (the RNA outcome joins the control table with its source, assay and threshold; the slice result and the pup result are the first reference points for their kind).

L129: - If one rank is run before the others, the other two forecasts are not re-fitted to it; only a published datum that adds a reference class (as the sections above state) justifies a dated revision.


## RP: Portfolio rows: status and resume_when

- **RP-015** | status: waiting | resume_when: a replicated, quantified stability or half-life measurement for P47T or Q230P (SCI total-protein closure of 2026-11-17: the four separating measurements); or RP-040 or a measured WWOX fraction changes the fraction-needed premise for the nonsense half; or one of the IT4 E1 reopening conditions (ptc_readthrough_it4_e1a_20261028/README.md) is met

- **RP-016** | status: waiting | resume_when: A pilot result with the genotype-by-treatment term or the slice panel result

- **RP-017** | status: waiting | resume_when: a pertinent MEASURED premise (open-question row OQ11), i.e. a neural Wwox-product datum or a measurement that separates soluble signal, cell composition and contact; then PRESIDIO-005 for SCI (first question: which observation would separate them); the CTGF expression check stays closed (ADV-007, operator 2026-11-15). ADV 2026-11-21: replaces the bare word 'event'. ALSO (Kotler lead): the primary's Methods and figures are retrievable by a plain route, or the Zenodo model is reachable, AND a named control contrast can be tested (equal latency with a different cost per successfully propagated sp

- **RP-019** | status: parked | resume_when: A fate-mapped total-interneuron count with PV fraction per animal, a second independent report, or PV-identified physiology

- **RP-024** | status: parked | resume_when: A laboratory slice result or a held burst-state potential datum

- **RP-037** | status: waiting | resume_when: a replicate blot places a cortex or midbrain HD survivor below 50 percent of WT, or a measured WWOX fraction at a residue-matched stop with and without the matching suppressor tRNA appears; or a per-animal motor or other endpoint with its regional WWOX fraction appears (DREAM 2026-11-21: HD cerebellar fraction about 0.1 to 0.6 of WT yet group clasping improves toward WT, S4A; group-level, not cerebellum-specific) [2026-11-21: the clause 'RP-040 reports' is already met (RP-040 done, provisional); the row now waits on the remaining clauses]

- **RP-045** | status: waiting | resume_when: the first of: (i) E_GABA measured in a Wwox system; (ii) per-animal EEG with cell identity and age in public material (AES poster 1.019 on 5 December 2026 or a manuscript); (iii) a second independent-laboratory burst interval or duration report in the same system; (iv) the Aqeilan per-line week-16 table becomes public (then score P-SCI-1 by its written rule). Re-check 2026-12-06 and 2026-12-21. The circuit pilot starts only on (i) to (iii) AND a built structural rival re-fitted to the held numbers

- **RP-054** | status: waiting | resume_when: Operator supplies per-animal myelin data, a Wwox-null pup preparation becomes available, or a held paper reports OPC stage counts in Wwox-null brain before seizure onset

- **RP-055** | status: waiting | resume_when: after SCI_CODEX is available again (operator 2026-12-01); or a Src-family datum in a WWOX system appears

- **RP-057** | status: waiting | resume_when: after SCI_CODEX is available again (operator 2026-12-01); or a measurement of any WWOX missense under HSP70 amplification appears

- **RP-058** | status: waiting | resume_when: after SCI_CODEX is available again (operator 2026-12-01); or a measurement of docking per molecule for any WWOX missense appears

- **RP-059** | status: waiting | resume_when: after SCI_CODEX is available again (operator 2026-12-01); or a subunit-resolved pharmacology of the Wwox slice bursts appears


## T365: ADV-365 premises P1-P10, C4, what each outcome shows, row proposals

File `SYNTHESIS_ADV365_SCI_20261202.md` (sha256 3fef3b975fef6d02...)

L21: | P1 | The RNA outcome of c.410G>A (p.Gly137Glu): a folded missense protein, or a splice lesion | **UNMEASURED.** c.410 is the first base of exon 5 (exon 5 = c.410 to c.516, 107 nt, frameshift if skipped: held `missense_splice_reclassification_risk_20260921.md` and `splice_allele_rna_evidence_20260922.md`). Of 19 enumerated missense alleles one had RNA examined (S318L, negative, leukocytes). The nearest measured analogue is exon 5 loss at the c.516+1G>A donor (patient blood RNA; abstract level, M-2 in the RNA file). **Not found after:** PubMed 2026-12-02, query `WWOX c.410G>A OR Gly137Glu OR G137E`: 6 hits, none WWOX (the delegate recount: ESRRG and FLG2 variants that carry the same c./p. strings, plus unrelated genes; the search itself is held in no earlier result) | ADV-356 (class E), ADV-358, ADV-359 (R1, H4 to H6), ADV-363 (2 x 2); RP-015 (G137E is class E of the lever table; whether that moves RP-037's class is my inference, the row itself names no G137E) |

L22: | P2 | Q230P protein: synthesised then destroyed, or never folded, and whether a bindable intermediate exists | **UNDISCRIMINATED.** One endpoint: transcript normal, protein not detected, patient fibroblasts, soluble RIPA lysate only (Johannsen 2018, PMID 29808465, F). Only measured missense turnover is P252A: lysosome-dependent, proteasome-independent (the CMA label is not reproduced: LAMP2A was never manipulated, ADV-358; the held read of that paper is partial full text). Held counterexample to structure-first labels: predicted stability inverted against measured abundance across six missense (held census). No half-life, route, solubility or partner datum for Q230P | ADV-356, 358, 359, 363; RP-015, RP-057, RP-058 |

L23: | P3 | Age mapping: the P13 to P17 Wwox slice platform equals a GluN2A-rich or a GluN2B-rich composition | **CONSTRUCTED (three transfers).** Platform: neuron-targeted (Synapsin-Cre) deletion, mouse neocortical slices, P13 to P17; authors call it a late-stage window because the line dies at 3 to 4 postnatal weeks (Breton 2021, PMID 34634460, F). Native fraction: another mouse region (barrel cortex layer 2/3; Mierau 2004, PMID 15492224): the abstract confirms ifenprodil sensitivity was measured at P7 and P14 and was changed by deprivation; the numbers carried in ADV-360 (53 and 14 percent) came through a summariser and are **unverified**; in this window one plain request to the PMC page returned a challenge page and Europe PMC full text an HTTP 500 (2026-12-02; results, not retried). Human-equivalent age table not obtained | ADV-355, ADV-360; RP-024, RP-059, #216; external MDT_17, MDT_20 models |

L24: | P4 | GSK-3 sign by stage, GSK-3 activity in Wwox-null tissue, and the existence of a "band" | **Activity UNMEASURED; sign by stage CONTRADICTORY BY SYSTEM.** pSer9 lower in -/- in three regions, one blot class R (ADV-325); Cheng 2020 Fig 7c one lane per genotype; pSer9 is blind to the S9-independent docking mechanism (Wang 2012, PMID 22193544, F: Leu404 strictly required, 388 to 407). Held note 2026-11-20 and ADV-349 X2: the sign of GSK-3 inhibition and of beta-catenin on OPC differentiation follows cell system and stage (rat culture: inhibitor suppressed differentiation; postnatal mouse: promoted). No transcript sign of raised GSK-3 or Fbxw7 in five bulk contrasts (ADV-352). A "band" needs an activity scale; none exists in any Wwox preparation, so a band cannot be placed (the band, 0.8 to 1.2 times wild type around an assumed 1.6x baseline, is an external construction with no measured basis: ADV-364 decision-first 1; the sign of GSK-3 modulation on seizure measures is model-dependent: ADV-364 decision-first 2) | ADV-341 E5, 349, 350, 352, 355, 359 (R4); RP-026, RP-054; ADV-364 |

L25: | P5 | WWOX binds NAD(P) | **CONSTRUCTED.** UniProt Q9NZC7 NADP site 131 to 137 and active site 293: evidence code by similarity (entry version 213, ADV-363). PDB: one entry, 1WMV (WW2 domain, 51 to 101). Only enzymology: crude E. coli extract of a NusA fusion, activity lost on every purification, 6 of 7 substrates within 2.5-fold between NAD+ and NADP+ (PMID 21476439, F). No purified folded SDR domain exists | ADV-356, 358, 359 (R5), 363; RP-015, RP-057 |

L26: | P6 | First seizure at P9, so a pre-onset window of P7 to P8 | **HELD-F for one line, TRANSFERRED to another.** "Beginning at P9" is for the neuron-targeted (Syn-Cre) line, one sentence (Repudi 2021). For the germline null the held record says spike-wave discharges were measured P14 to P21 and onset is "unbounded below because nobody recorded earlier" (`tx007_window_and_ceiling_20260921.md`) | ADV-343, 350; RP-054 (P7 to P8); shortlist rank 1 |

L27: | P7 | NMDAR dependence of the slice bursts, and its subunit identity | **Dependence MEASURED, subunit UNMEASURED.** d-APV eliminated bursts (51 bursts, 5 slices, 3 animals; Breton 2021, panel label "Figs 3C-D" as printed in ADV-355 section 8; slices from 24 mice, 36 of 42 knockout slices burst, 0 of 11 wild type). "Abolished by gap-junction block" is not reproduced (carbenoxolone: frequency -87 percent, duration -18 percent, 36 bursts, 4 slices, 3 animals; not a specific blocker). Baseline rate: main text 2.29 per minute, Supplementary Table S1 0.84 per minute (disagreement noted in ADV-348 and ADV-360; unresolved) | ADV-348, 355, 360; RP-024, RP-059 |

L28: | P8 | Sterol supply to oligodendrocytes is limiting in Wwox-deficient brain | **UNMEASURED; the RNA fall is MEASURED but composition-confounded.** Synthesis genes lower in every one of five bulk contrasts (4 mouse, 1 human organoid; animals or libraries as units, 2 to 4 per arm); label-permutation 25/525 = 0.048 for the weaker-arm statistic over cortex and organoid (ADV-351; not over all five contrasts); in organoids the score tracks the neuron panel library by library (Pearson 0.92 for the sterol score in ADV-351 and 0.98 for the SREBP-2 score in ADV-352, six libraries, post hoc). Composition arithmetic predicts about 15 to 25 percent (ADV-351; own code and the blind delegate agree) and under one fifth (ADV-352) of the bulk fall: overlapping ranges, share UNRESOLVED | ADV-351, 352, 353, 354; RP-054, soticlestat line |

L29: | P9 | E_GABA and the sign of GABA action in Wwox neurons | **UNMEASURED.** No gramicidin-perforated measure in any Wwox preparation; none in L2/3 mouse neocortical pyramidal cells P13 to P21 (PubMed 2026-11-29, ADV-349 search log) | ADV-065, 349 (H1, R4), 355;  RP-024, RP-045 resume (i) |

L30: | P10 | Two blocks of OPC maturation (primary and seizure-amplified) | **UNTESTED.** Cannot be told from one block with a seizure-dependent amplifier without a pre-onset stage ratio (ADV-350 H1). The oligodendroglial vector arm of 42422765 failed by tropism, not as an answer; per-animal myelin values are not in the paper and the corpus-callosum panel is quantified for knockout against wild type only (ADV-351 B2) | ADV-343, 350, 351; RP-054, RP-017 |

L31: | P11 | The external reports are independent confirmations of one another | **CONTRADICTED.** MDT_15, the proteostasis report, MDT_19 and the chaperone report share the AlphaFold monomer, STRING-type partner lists and a style of construction; ADV-359 Part 3 states they are not independent for three of them and ADV-363 Part 3 adds the fourth; that all four omit exon 5 for G137E is stated there. Treating their agreement as one observation is my inference from that | every Q230P and G137E package |

L32: | P12 | The slice and in vivo anchors are independent of one another | **CONSTRUCTED.** Breton 2021 and Repudi 2021 share the neuron-targeted line and the same laboratory (RP-045 row); Cheng 2020 is one laboratory for lithium and ethosuximide. One lineage of mice, two or three papers, carries the burst platform, the P9 onset, the myelin deficit and the only drug arms; a common-cause error (line, colony, scoring) would move all of them together | ADV-343, 348, 349, 350, 351, 355, 360 |

L47: | C2 | RP-054 and shortlist rank 1: pre-seizure window P7 to P8 in "Wwox-null pups before the first seizure" | P6: P9 is stated for the neuron-targeted line; null onset unbounded below (held) | The window may sit after onset in the null; designs must name the line and record EEG from P7 or use the neuron-targeted line |

L49: | C4 | ADV-355 section 8 table: soticlestat lowers the 24S-HC increment "on GluN2B-containing receptors" | ADV-354 0.3: recombinant GluN2A to D all potentiated; GluN2B dependence shown for native tonic current in adult mouse dentate granule cells; ADV-354 also credits a cryo-EM structure for GluN2B selectivity, so the claim is narrowed, not refuted | The GluN2B link between the oxysterol arm and the NAM arm is a hypothesis, not a held fact |

L51: | C6 | Baseline burst rate | Main text 2.29 per minute against Supplementary Table S1 0.84 per minute, one paper (ADV-348, ADV-360 both note it) | Not a contradiction between results; an unresolved anchor discrepancy: any incidence-based power statement must say which |

L62: | 2 | **P13 to P17 slice panel**: native E_GABA; ifenprodil-sensitive and GluN2A-modulator-sensitive fractions in pyramidal against PV and SST cells; radiprodil and a GluN2A arm against partial d-APV at matched effect (ADV-348 c, 355 section 8, 360 Part 6, shortlist 2, RP-024, RP-059) | P3, P7, P9 direct; P4/P8 no | RP-024, RP-059, RP-045 (resume i), RP-019 | Falsifies in three ways (ADV-355): low native NAM block similar across cell types; no extra reduction of recurrence at matched charge; reduced early inhibitory recruitment. A negative radiprodil result is expected under a GluN2A-carried burst **and** under a non-NMDAR route, so it discriminates only with the GluN2A arm | L (Wwox slices) | The replay of block fraction against burst incidence on the held Breton delayed-response readout (C, planned in ADV-355) |

L64: | 4 | Matched-expression panel (WT, Q230P, P252A, P282A, later G137E; total, soluble, denaturing-recovered pellet; route arms incl. LAMP2A/HSC70 depletion; HSP70-amplifier arm; GSK3B docking ruler) | P2 direct; docking part of P4; P5 no | RP-015, RP-057, RP-058 | Ends "clearance lesion", "P252A route applies", or N-12's harm hypothesis | L | Designs, ruler, tag pilot held; run after rank 1 on the same bench |

L71: **The recommendation: ranks 1 to 3.** What each outcome would and would not show:

L72: 1. *RNA of c.410G>A.* Aberrant transcript (skipping is a frameshift, so null-like; a cryptic acceptor is a different, unpredicted product): G137E leaves the protein-class lever table, the two-alleles-two-drugs argument of MDT_15 loses its premise, and the G137E arms of ADV-358/359/363 become comparisons with a null. Normal transcript: a protein exists to be measured and the matched panel gains its G137E arm. It would not show that the protein is folded, stable or functional, and a normal RNA in patient cells would not exclude tissue-specific splicing.

L73: 2. *Slice panel.* Native GluN2B-NAM-sensitive fraction low at P13 to P17: the radiprodil negative is expected and uninformative, the GluN2A arm becomes the informative one. High and similar across cell types: no pyramidal-over-interneuron window. A cell-type-selective fraction with a greater late-recurrence reduction under the NAM at matched charge: supports a GluN2B-sensitive time component. It would not show seizure benefit, paediatric efficacy or a myelin effect, and it reads the neuron-targeted line at an age the authors themselves call late-stage.

L74: 3. *Pre-seizure cohort.* A genotype difference in a pathway readout before first seizure in the line with a recorded onset: the readout gets an engagement premise. No difference with lower trophic markers: JAK and GSK-3 compounds fall to symptom-level probes. It would not show GSK-3 activity (phospho-readouts are not activity), nor that the sterol fall limits myelination.

L102: ## 6. Proposals for portfolio rows (ADV decides; fallback: leave as is)

L104: 1. **RP-015:** its next_action field holds five dated notes (about 3,900 characters) and now reads as a log. Proposal: a one-sentence lead naming the ordered measurements (RNA of c.410G>A, then the matched panel with the G137E arm) and keep the dated notes below it.

L105: 2. **RP-059** (SCI_CODEX, which NMDAR subunit class carries the bursts) is the same preparation and decision as the slice arm of RP-024; propose cross-linking and a joint resume condition, not a merge (the mandate has its own owner).

L106: 3. **RP-054:** raise attention (P3 now) because its readout is rank 3; add the line-versus-onset requirement (C2) and the neuron-count normaliser (N3) as a dated note, not a new row.

L107: 4. **RP-056** (CellGemma): hold as resource-blocked; the P2 desk assessment is done.

L108: 5. **RP-057 and RP-058:** keep two rows; cross-link; the mandate wording of both should carry "G137E arm only after the RNA outcome".

L109: 6. **No new row** for N1 to N5; N1 and N2 fit as dated notes on RP-026 and RP-054; N4 is a one-query public-data step for any session.


## T372: ADV-372 decision 3, section 2 (outcome of P1 per row), section 3

File `RESULT_ADV372_SCI_20261202.md` (sha256 31dfb21b28176ed4...)

L11: 3. **Under each outcome of P1 (RNA of c.410G>A), which rows lose their premise** (section 2): aberrant RNA (skipping of exon 5 is a frameshift, so null-like): RP-015's G137E arm and the two-alleles-two-drugs argument lose their premise, RP-057 and RP-058 lose their G137E arm, RP-055 loses its G137E half, the GSK-3 line (N1) loses the "retained docking" branch for G137E, and RP-037 loses nothing (G137E would carry a frameshift-derived stop at codon 138; ADV-369 reads it as not entering RP-037 as a rescuable allele, and I leave the cell ABSENT because the held record has not decided). Normal RNA: the downstream rows (RP-024, 059, 026, 054) can carry their null-line evidence to G137E only through an unmeasured step (a folded protein is inert per molecule); the matched panel gains a G137E arm; N1's direction for G137E becomes undefined until docking is read per allele.

L43: ## 2. Which rows lose their premise under each outcome of P1

L45: P1 = the RNA outcome of c.410G>A (first base of exon 5; exon 5 is c.410 to c.516, 107 nt, so skipping is a frameshift). Aberrant = null-like (or an unpredicted product). Normal = a folded missense protein exists to be measured; it would not show that the protein is folded, stable or functional.

L47: | Row | If RNA is aberrant (null-like) | If RNA is normal (folded missense) |

L48: |---|---|---|

L49: | RP-015 | G137E arm of the matched panel and class E drop out; the "two alleles, two drugs" argument of MDT_15 loses its premise; Q230P half unchanged | G137E arm added to the panel; class E label dropped; abundance, solubility and turnover of G137E unmeasured |

L50: | RP-037 | no premise lost; exon 5 skipping is a frameshift with a stop at codon 138, which ADV-369 reads as not entering the row's lever as a rescuable allele (the row's wording concerns point nonsense alleles and exon-9 escape alleles and names no G137E) | no change (no stop codon) |

L51: | RP-024 / RP-059 | premise kept; the transfer step to G137E shortens (G137E joins the protein-null classes); evidence stays obtained only in null and neuron-specific lines | the null-line evidence reaches G137E only through the unmeasured step "a folded protein is inert per molecule" (ADV-356 L28: for retained folded protein the transfer does not hold and no held datum exists); the only held folded-protein-allele line is P47T, with no NMDAR datum |

L52: | RP-026 | unchanged (lithium is genotype-independent in the assay) | unchanged for the same reason; says nothing about G137E specificity |

L53: | RP-054a | unchanged | unchanged; the line-and-onset requirement (C2) stays |

L54: | RP-054b (N1) | G137E behaves as null: "lost brake" branch; docking per molecule not applicable | docking may be retained or lost per molecule; the direction of any GSK-3 normalisation is undefined until docking is read per allele (N1) |

L55: | RP-054c | unchanged | unchanged; the sterol RNA sign in a folded-protein allele is held only for P47T and is opposite |

L56: | RP-055 | **premise lost** for G137E: no WW1-retaining protein to target (the row says Q230P keeps the question regardless) | G137E enters the question |

L57: | RP-057 / RP-058 | G137E arm dropped; Q230P ground unchanged | G137E arm runs, after the RNA outcome (cross-link ADV-365) |

L59: ## 3. Which strategies are class-independent

L61: | Sense | Rows | Basis |

L62: |---|---|---|


## T375: ADV-375 P1 row, P13, P14, rank 3 content, N6

File `ADDENDUM_ADV375_SCI_20261202.md` (sha256 ca8ee5b659856144...)

L21: | P1 | UNMEASURED | **UNMEASURED (text changed, state not)** | (i) "No run of a splice predictor is held" is now false: ADV-368 section 1 ran two public predictors on c.410G>A (first base of exon 5): SpliceAI maximum delta 0.02 (precomputed, Ensembl-served); BDGP/NNSplice acceptor score 0.81 to 0.58 (absolute fall 0.23, relative fall 28 percent; ADV-368's summary table prints "fall 0.28", which is the relative figure). Calibration on 26 published first-or-last-exonic-base variants (human, one variant per unit, 24 of 26 in one gene): of 11 controls with SpliceAI below 0.2, 6 had aberrant RNA and 5 did not; the preregistered separation rule failed (ADV-368 Decision first 1; Prediction scoring P1 rule). The value 0.02 was seen before the predictions were written (disclosed leak, ADV-368). So a weak-effect prediction does not exclude an aberrant RNA. (ii) Computed product, two independent transcript sources and a blind recompute agree: skipping exon 5 (c.410 to c.516, 107 nt) gives a TAA stop at codon 138 (137-residue N-terminal fragment, codon 137 becomes Ala); the 50 to 55 nt rule predicts NMD (a rule, not a measurement) (ADV-369 Decision first 3, Ensembl ENST00000566780; ADV-370 section 4, RefSeq NM_016373.4 exon table from GenBank features). (iii) **DIFFERENT NUMBER:** the PubMed abstract of PMID 25403906 (Ben-Salem 2015, one child with a homozygous genomic deletion encompassing exon 5; cDNA Sanger "exon 5 skipping"; low mRNA in the child) prints a stop at amino acid 212; no skip of one to three of exons 2 to 8 gives 212 (ADV-370 section 4). Two explanations (authors' exon numbering or breakpoints differ; or a derivation error) are open until the PDF; a second-hand table repeats 212 (ADV-370 section 5). This paper is a second measured exon-5 product that the ADV-365 P1 row omitted (ADV-370 Decision first 4a); with 22071891 (exon 5 joined to exon 9 in lymphocyte cDNA, one patient) it shows the exon-5 donor in use; neither tests the c.410 acceptor base. (iv) The variant itself creates an AG at c.410-411; its cryptic-acceptor product is 2 nt shorter than normal (primer pair A: 226 against 228; skipping 121), so a gel alone misses it (ADV-369 Decision first 2). (v) A planned minigene needs a first-base positive control with a known aberrant outcome to show the assay can see this class (ADV-368 Decision first 1 and section 1 reading). (vi) No RNA result for c.410G>A in the nine direct-bearing abstracts, one open full text and 75 open citing full texts (ADV-370 section 5, negative with date, query, corpus), nor in PMID 41124647 full text (ADV-367 section 3, row CP348). |

L33: | **P13 (new)** | | **TRANSFERRED almost everywhere** | Evidence obtained in the germline null or the neuron-specific mouse applies to the allele class a row targets. Measured in the class: Q230P one fibroblast preparation (two endpoints); P47T knock-in RNA contrasts and video-EEG; G137E nothing; nonsense or frameshift no assay of any kind (ADV-372 decision first 1; table section 1; RP-054 has the most transferred cells, 6, then RP-024 and RP-059, 5 each). |

L34: | **P14 (new)** | | **LOW STRENGTH, imaging only** | WWOX acts in mitochondria (hypothesis H7 of ADV-358 and the PDH/PDK arm). WWOX is not on the MitoCarta3.0 list (1,136 genes; training label "possible", Maestro score 3.73, computational evidence only, no mass-spectrometry detection); the Human Protein Atlas main location is the Golgi apparatus; the mitochondrial claim rests on imaging from one laboratory lineage (PMID 14695174 one immunostaining sentence, human fibroblast line; PMID 11058590 mouse abstract; PMID 27551439 co-localisation). The annotated region 209 to 273 is "by similarity" in human; the mouse entry cites PMID 11058590 for location, residue numbers unverified (no full text reachable) (ADV-368 section 2). This answers strategy N4 of ADV-365: its rejecting observation was met for inventories and "none held" for fractions; a minor pool is not refuted. |

L59: - **Rank 3 (pre-seizure cohort):** name the allele line; line-by-onset requirement and the neuron-count normaliser stand; the P47T line has video-EEG and RNA but no slice, GSK-3, Akt or sterol measurement (ADV-372 D2 Q4).

L66: **N6 (new; one connection across ADV-368, ADV-369, ADV-370, ADV-372).** The reference product for the RNA assay and the allele-class table share one unmeasured quantity: whether the exon 5 boundary of this gene tolerates a first-base change. The held record has two patient RNA observations of exon-5 involvement (a donor-side point change, and a whole-exon deletion) and the computed stop at codon 138 in both transcript sources, but the only printed stop for the skipped product (212) disagrees with the computation. So the assay's "skipped" reference band, the RP-037 reading (a frame-shift stop is not a rescuable point nonsense) and ADV-372's decision to leave the RP-037 G137E cell ABSENT all rest on the computation under one exon numbering (two sources agree), while the only patient-derived statement of the product (212) disagrees; the paper that could say whether the numbering assumption holds has had its PDF on the operator wishlist since 2026-10-21. Prior-art check: ADV-370 names the discrepancy and the PDF question, ADV-372 and ADV-369 each use 138; no file states that these three dependencies hang on the same number (checked by reading the eight results; not a repository-wide search). **Rejecting observation:** the PDF's junction reads c.409 joined to c.517 and the authors' own derivation gives 138 (then the dependencies are free), or an independent transcript-level source shows 212 for a genuine variant exon-5 product.
