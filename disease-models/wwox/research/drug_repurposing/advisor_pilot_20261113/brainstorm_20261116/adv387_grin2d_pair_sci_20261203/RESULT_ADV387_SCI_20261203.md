# RESULT ADV-387 (SCI, 2026-12-03): the GRIN2D mouse paper and its correction, read for the cell-class question

Non-canonical, not medical advice, nothing here is a WWOX result. No dose, regimen, concentration or exposure figure appears anywhere in this folder (the paper's own amounts are omitted). Reference genotype class only.

**Header (cost and outcome).** Delegate: one `legend-delegate`, requested sonnet, effort medium (read-back in section 8). Outcome: **PARTIAL.** The correction (PMID 43077319) was **not read**. The paper (PMID 40200555) was read **once, through a summarising fetch tool**, never as raw text and never as figures. Every paper number below is a single-reader, summariser-level reading, labelled by figure, panel and row; none is decisive until the version of record is opened directly. Cost: section 8.

## 0. Identity (check 1) and what was reachable

| Item | Value |
|---|---|
| Paper | Teoh et al., Brain 2025;148(11):3973-3988, PMID 40200555, DOI 10.1093/brain/awaf125, PMC12588716 (open access) |
| Correction | "Correction to: Synaptic dysregulation in a mouse model of GRIN2D developmental and epileptic encephalopathy", PMID 43077319, DOI 10.1093/brain/awag398, Published Erratum, 2026-11-24; PubMed abstract "not available"; Europe PMC: no PMC id, `inEPMC N`, `isOpenAccess N`, no text |
| Companion (not part of this order) | Yam et al., Brain 2026;149(1):90-104, PMID 40277233, DOI 10.1093/brain/awaf149, PMC12782175; held only at abstract level in the ketamine-lanes package (`it_ketamine_lanes_20261117/p2_ketamine_series/REPORT.md` line 88; `kds_lane_a2_he_20261117/LANE_A2_REPORT_HE_20261117.md` line 34). Not read here; its drug amounts are not transcribed |
| Tracked-file search, 2026-12-03 | strings 40200555, 43077319, awaf125, awag398, PMC12588716, PMC12782175, Teoh, V664I over `disease-models/ framework/ governance/ roles/ files/`: only ADV-379/ADV-387 files. 40277233 and awaf149: the ketamine packages above. GRIN2D elsewhere: expression-table rows only. So the pair is **not held beyond the ADV-379 abstract-level scan** |

**Access results (recorded, not worked around).**
1. Correction at the publisher (DOI resolver and publisher page, one command): refused by the session's auto-mode classifier (reason given: "Unauthorized Access"). Recorded; not retried; no other route to that page tried. The correction text is **NOT ACQUIRED**.
2. PubMed full-text tool for PMC12588716: empty body (PMC does not release this publisher's XML); NCBI `efetch db=pmc`: header comment "The publisher of this article does not allow downloading of the full text in XML form"; Europe PMC full-text XML: HTTP 500.
3. PMC HTML page via a plain `curl` (my own check of the delegate's reading): **reCAPTCHA challenge page**, 21,334 bytes. That is a result; no second attempt, no verifier sent to the same page. The delegate's own fetch of the PMC page had returned content (137,045 characters over four calls) through a summarising model that refused to give Methods verbatim.

**Consequence.** Order step "read the correction FIRST" failed. The page header (as returned) says the article "has been corrected" with the notice of 2026-11-24, so every number below may be pre- or post-correction.

## 1. Predictions against the read (fixed before; `PREDICTIONS_ADV387_FIXED_BEFORE_READING.md`)

| # | Prediction | Outcome |
|---|---|---|
| 1 | Correction concerns a figure, legend, n or statistics label | **NOT TESTABLE** (correction unread). Consistent hint only: the page shows in-text inconsistencies (section 2.7), which are UNVALIDATED candidates for what the notice fixes |
| 2 | One pan-GABAergic line plus one excitatory line; no PV or SST separation | **WRONG on the last clause.** Pvalb-Cre and Sst-Cre arms exist, as well as Gad2-Cre, Emx1-Cre and a Gad2/Emx1 double |
| 3 | Seizure/EEG at animal level, cell data at cell level | **MET.** Fig. 5 legend gives N animals and n cells (section 2.4) |
| 4 | Interneuron arm milder or later than global | **REFUTED for survival.** Gad2-Cre lethality is more severe than Sox2-Cre (section 2.2); the EEG comparison is not possible because Gad2-Cre had no EEG |
| 5 | Global onset about P17 | **MET** (Table 1: SWD 5/5 mice at P17-20; terminal seizure captured at P17-20) |
| 6 | No pyramidal-versus-interneuron recording | **WRONG as stated.** Fig. 5A has NMDAR weighted-tau recordings from CA1 "excitatory and inhibitory" neurons; age and Cre line not stated in the legend. The recording is in the heterozygote, not shown to be in a cell-class-restricted arm |
| 7 | Does not speak to Wwox | **MET** |

Two of seven predictions were wrong, one refuted: the paper is richer than the abstract-level scan suggested, and this is the reason the order's step 1 matters.

## 2. Answer 1: what was expressed where, when, with which Cre, unit n, readouts

All rows: mouse, C57BL/6J background, heterozygous, "single-reader summariser" level; figure/panel as printed in legends; unit as stated.

### 2.1 Design
The variant (V664I, the mouse orthologue of the human V667I) is a Cre-ON allele: a loxP-Stop-loxP knock-in cassette (Methods), activated by crossing to Cre drivers. Drivers (JAX, as returned): Sox2-Cre (global-type arm), Emx1-Cre (forebrain glutamatergic neurons; the Discussion says "highly restricted to excitatory neurons and astrocytes"), Gad2-Cre (all GABAergic neurons), Pvalb-Cre, Sst-Cre, and a Gad2/Emx1 double-Cre. A constitutive V664I/+ line also exists. **"Interneuron" in the abstract is operationally "Gad2-Cre", which the paper describes as all GABAergic neurons**, and PV and SST subsets.
**Recombination check: NOT FOUND (by the summariser) for reporter cross, sequencing of the recombined allele or staining with cells counted.** The only expression-level datum: GluN2D elevated in forebrain of Sox2-Cre mice (Western, Fig. 1G-H, n=4 per group, no p printed). To be re-checked by a direct string search ("reporter", "tdTomato", "Ai9", "Ai14", "recombination", "Cre-dependent") on the version of record.

### 2.2 Conditional arms as the paper reports them (Fig. 1I, 1J, Table 1, Fig. 2D, Fig. 3, Suppl. Fig. 3)
| Arm | Survival | EEG / SWD | Source row |
|---|---|---|---|
| Constitutive V664I/+ | log-rank vs controls P=5.2x10^-8; n 25 vs 24 | SWD-like activity in 5/5 (P17-20), 6/7 (P20-30), 21/21 (P30-40), 10/10 (P41-80); controls 0/8; terminal tonic-clonic seizures captured at P17-20 (1), P30-40 (3) | Fig. 1I; Table 1 |
| Sox2-Cre | about 50% by P60; P=0.006 vs controls; n 22 | SWD 6/6, 8/8, 6/6, 8/8 across P20-P70; controls 0/10 | Fig. 1I; Table 1 |
| **Gad2-Cre (all GABAergic)** | **"only Gad2-Cre mutants resulted in lethality"**, 100% by P31 (summariser's paraphrase), log-rank P=6.66x10^-16, n=19 vs 9 Cre-only controls | **vEEG "could not be recorded ... due to complications related to early lethality"**; clasping present; cleaved-Caspase-3 raised in rostral migratory stream and hippocampus (Fig. 1K, P16; animals 4/3/8/4) | Fig. 1J, 1K-L |
| Emx1-Cre (excitatory forebrain) | all survived to P31 (text) or P60 (legend: inconsistent, section 2.7) | "no evident abnormal EEG activity" (Suppl. Fig. 3B) | Results; legend |
| Gad2/Emx1 double-Cre | 67% at P31 vs 64% for Sox2-Cre, P=0.54; vs controls P=0.00001; n not stated | not stated | Fig. 1J |
| **Pvalb-Cre** | survived to P60 | SWD-like events in **all** mice examined, interrupting locomotion (Fig. 2D, Fig. 3A-B; four mice per genotype in 3B) | Results |
| Sst-Cre | survived to P60 | "only a few animals displayed SWD", shorter and less frequent (Suppl. Fig. 3A) | Results |

**The sufficiency claim is assembled from two arms.** Lethality is in Gad2-Cre; the electroclinical (SWD) phenotype is shown in Pvalb-Cre, which does not die; Gad2-Cre has no EEG at all. The abstract's "sufficient to recapitulate the severe electroclinical phenotype" therefore rests on lethality from the pan-GABAergic arm plus SWD from the PV subset (the summariser flagged this itself). The Discussion sentence is "Inhibitory neuron-specific expression of Grin2d-V664I was sufficient to induce spontaneous seizures"; no seizure recording from Gad2-Cre was found.

### 2.3 Age
Global vEEG P17-P80 (Table 1); lethal convulsive seizure from P17 (abstract); clasping onset about P13-P15 (Fig. 1B, P31 assay); cell death P16; histology P7 and P14; **pup ECoG P6-P7 and P13-P14, wild type versus V664I/+, N=4 each (Fig. 3D-E; result not seen)**; viral intervention at P4. The age of the SWD recordings in Pvalb-Cre, Sst-Cre and Emx1-Cre arms is **not stated** in the legends returned. Fig. 5 and Fig. 6 ages: not stated. Whether any patch or LFP assay was adult-only: NOT FOUND (Methods not seen continuously).

### 2.4 Cell-level readouts (hippocampal slices; Cre line not named in the legends returned)
- Fig. 5A: evoked NMDAR weighted decay time constant in CA1 "excitatory" (N=3 animals, 5 cells per animal, both genotypes) and "inhibitory" neurons (controls N=4, n=10; V664I/+ N=3, n=14): "No significant difference ... compared to controls" (Mann-Whitney, no p printed). Identification method: NOT FOUND.
- Fig. 5B-C: spontaneous and miniature IPSC interval and amplitude, Kolmogorov-Smirnov "***P<0.001", N=4 animals, n=14 cells per animal per genotype; direction as the abstract states: increased inhibitory synaptic activity.
- Fig. 6B-C: hippocampal-entorhinal LFP/current-source density, current volumes 6.50 +/- 0.66 vs 3.12 +/- 0.37 s.A/mm2 (V664I/+ versus +/+), Mann-Whitney P=4.8x10^-5; n not stated. A benzodiazepine did not normalise it (amount omitted).
- Fig. 4: cultured neurons and STORM: N=4 animals/n=14 neurons vs N=5/n=18 (confocal); N=7/n=61 vs N=6/n=86 synapses (STORM).

### 2.5 The therapeutic arm
An AAV9-delivered artificial microRNA against Grin2d, given into the cerebral ventricle at P4 (Methods, summariser); readout: total recording time in SWDs, "26.5% reduction" at the middle of three levels and about a 30-second drop in mean SWD length (Results). Amounts omitted; n for treated arms NOT FOUND. In vitro, the best candidate knocked down 61% (Fig. 7A, nine assays over three repeats). The Discussion's "seizure burden" is the Results' "time in SWDs" (wording looseness).

### 2.6 What the Discussion offers (quotes as returned)
Two rival readings stay open: (a) interneuron NMDAR gain directly drives the seizures; (b) GABA polarity shifts in the second postnatal week, so Gad2-Cre mortality "may significantly contribute to triggering lethal seizures"; and "complex combinatorial involvement" of excitatory and inhibitory neurons, citing the partial rescue by Emx1 in the double-Cre. Limitation named: Emx1 is largely absent from midbrain and thalamic excitatory neurons where Grin2d is expressed, so a negative Emx1 arm does not exclude excitatory neurons outside its domain. Clonazepam did not normalise hyperexcitability; no change in E:I ratio reported.

### 2.7 What the correction may change (UNVALIDATED HYPOTHESIS, not a finding)
In-text oddities returned by the summariser, any of which a correction notice could address: survival "to P31" (text) versus "to P60" (legend) for Emx1-Cre; cassette named differently in Methods and in the Fig. 1F legend; Fig. 3D-E controls "Grin2d+/- littermates" in text versus "+/+" in the legend; double-Cre n missing in the Fig. 1J legend; a truncated "P < 0.0" in the Fig. 6 legend; "EEG starting at 3-4 weeks" in Methods against recordings from P17 in Table 1. None is a reason to think the sufficiency claim changed; none can be confirmed without the notice.

## 3. Answer 2: implications

**Premise labels first (check against the held text).** In ADV-365 (`adv365_cumulative_synthesis_sci_20261202/SYNTHESIS_ADV365_SCI_20261202.md` rows P3 and P7), **P3 is the age mapping** of the P13-P17 slice (GluN2A- or GluN2B-rich) and **P7 is NMDAR dependence of the bursts with subunit unmeasured**. The order's parenthesis (interneuron versus pyramidal contribution) is not what P3 and P7 state; the cell-class layer sits in ADV-373 (native fractions by cell type) and in RP-019.

| Object | What the pair does | Label |
|---|---|---|
| P3 (age mapping) | Nothing. The paper measures no subunit-resolved pharmacology and no GluN2A or GluN2B; GluN2D is a different subunit; the only NMDAR kinetic datum (Fig. 5A) is a weighted tau with no difference | **unchanged, CONSTRUCTED** |
| P7 (dependence measured, subunit unmeasured) | Nothing on dependence or subunit. A gain-of-function in one NMDAR subunit in one cell class producing a DEE phenotype shows only that a class-restricted NMDAR change can be sufficient in that model | **unchanged** |
| Cell-class question (ADV-373 native-fraction-by-cell-type column) | A published existence proof that the class which carries a developmental NMDAR phenotype need not be the pyramidal class, and that excitatory expression may modify it (double-Cre survival 67% against Gad2-Cre 100% lethality by P31). It is **not evidence about Wwox** | class-level analogy only |
| ADV-373 requirement "Cre-independent reporter" (brief section 4 pitfall 6) | **Unchanged and reinforced:** in the pair, no recombination check was found, and the patch legends name no Cre line; a cell-class claim in the Wwox panel must carry its identification method per cell. The brief's data sheet already requires "cell type and how it was identified" | requirement stands, no edit |
| RP-019 | Its resume condition (per-animal counts with PV fraction, or PV-identified physiology) is untouched; the pair adds a PV-restricted SWD phenotype in another gene and no PV count | no change |
| RP-059 | No datum on the subunit class of the Wwox bursts; the mandate text stays | no change |
| RP-024 | No change to the matched partial-block arms | no change |

**One consequence for design that is new.** The panel's native-fraction measurement by cell type characterises receptors per class; it does **not** discriminate which class *drives* the bursts (a shared preparation is not a shared test, Standing method clause 5). The experiment that does is the analogue of the GRIN2D design applied to the Wwox allele: a class-selective deletion (an excitatory-forebrain Cre and a pan-GABAergic Cre crossed to the floxed Wwox allele that the published platform used with a pan-neuronal Cre), burst incidence per slice at P13-P17 as the readout. **No such Wwox arm is held** (not found after: strings Emx1, Gad2, Dlx5, Pvalb-Cre, PV-Cre, Nex-Cre, Sst-Cre over `disease-models/wwox/` md and tsv, 2026-12-03; hits are expression tables, organoid GAD data and the Scn2a paper below). Feasibility: UNCONFIRMED (needs floxed-allele availability and breeding time; assumptions: the floxed line of Breton 2021 is transferable; Cre lines behave as in other work). It is offered as an optional arm of the slice brief, never a gate on computation or on the existing panel.

## 4. Answer 3: counterexample and age gap

**Counterexample, held and read at primary level.** Ogiwara 2018 (PMID 30175250, Scn2a haploinsufficiency; full text and supplement read, `research/repurposing_10h_scientist-b_20261022b.md` line 40 and `..._d.md` line 25): in that mouse, **deletion in dorsal-telencephalic excitatory neurons (Emx1-Cre) reproduces the spike-wave discharges (about tenfold the rate of the knock-in heterozygote) and the inhibitory-neuron deletion does not**: the opposite cell class from the GRIN2D pair, with the same Cre-driver logic. Different gene, loss of function against gain of function, adult SWD. So a cell-class sufficiency result is gene- and variant-specific, and a transfer to Wwox by class has no support from either paper. Second counterexample inside the GRIN2D paper: the double-Cre (excitatory added to GABAergic) is less lethal than Gad2-Cre alone, so excitatory expression modifies the outcome (single-reader reading; n for the double-Cre not stated).

**Age gap to the Wwox lines (Wwox rows from the ADV-373 brief and ADV-365).**

| Line | Age of the readout | Cell-class resolution |
|---|---|---|
| Wwox neuron-targeted (pan-neuronal Cre), slice (Breton 2021, PMID 34634460) | P13-P17; bursts in 36 of 42 knockout slices (24 mice), 0 of 11 wild type, 4 of 23 heterozygous | none (all neurons) |
| Wwox germline null, in vivo | spike-wave discharges documented P14-P21 | none |
| GRIN2D global | seizure and SWD from P17; pup ECoG at P13-P14 exists, N=4 per group, result not seen | none in that assay |
| GRIN2D conditional arms | Gad2-Cre lethality 100% by P31 (P16 cell death assay); Pvalb, Sst, Emx1 SWD ages not stated, survival to P60 | **the only cell-class resolution, at ages not stated** |

The GRIN2D cell-class evidence is at best juvenile-to-adult and unstated in age; no pyramidal-versus-interneuron comparison exists in this paper at P13-P17 for the conditional arms. The gap to the Wwox P13-P17 slice window is therefore not closed by this paper in either direction.

## 5. Answer 4: signed prediction for the slice panel under each cell-type outcome

Fixed here, before any Wwox cell-class datum exists (all UNCONFIRMED estimates; the only inputs are class-level analogies, labelled).

**(a) Native-fraction column of the existing panel (PYR, PV, SST: GluN2B-NAM-sensitive and d-APV-sensitive fractions).** **Investigated only** for the question "which class drives the bursts": it does not discriminate; **no cell-class driver prediction is written for it.** What it discriminates is receptor composition per class, already carried by ADV-373 (columns A, B, C); the pair moves none of them.

**(b) Optional class-selective deletion arm (new; the discriminating one). Readout: burst incidence per slice at P13-P17 (unit: slice, nested in animal; syn-Cre reference 36/42 = 86%, wild type 0/11, heterozygote 4/23 = 17%).**

| Outcome | Observable (per slice, animal as the unit of analysis) | Prior before the pair | Prior after the pair (estimate) | What it favours |
|---|---|---|---|---|
| O-PYR | excitatory-Cre deletion: bursts in at least half of the syn-Cre incidence (>= 43%); pan-GABAergic deletion: at most the heterozygote level (<= 17%) | 0.45 | **0.35** | pyramidal-cell Wwox loss is necessary and sufficient for the network event; the panel's native fractions of pyramidal cells become the primary readout |
| O-INT | reverse: pan-GABAergic >= 43%, excitatory <= 17% | 0.15 | **0.20** | an inhibitory-class contribution; PV-versus-SST subdivision is then the next arm (a Pvalb-Cre and an Sst-Cre cross) |
| O-MIX | neither alone reaches 43%, or both partly (between 17% and 43%), the pan-neuronal value restored only by both | 0.40 | **0.45** | combinatorial; the analogue of the double-Cre in the pair |

Reasons for the small moves (each at most 0.05-0.10): the pair is an existence proof for an interneuron-restricted NMDAR phenotype (raises O-INT slightly), and its double-Cre and the Discussion's "combinatorial" reading raise O-MIX; the Scn2a precedent (excitatory-class deletion reproduces SWD) and the prior that a layer II/III recurrent burst needs excitatory recruitment (a general expectation, not a held Wwox datum) keep O-PYR the largest single outcome. Counterexample that would force a revision: a class-selective deletion in which the incidence in the excitatory arm is below 17%, which would make O-PYR the least likely outcome. Prediction that the pair itself can falsify within a week: **after the correction is read, if the sufficiency claim has moved from Gad2-Cre to PV-only, O-INT's after-prior falls back to 0.15.**

## 6. Receipts: what was really read

| Source | Route | Depth | Receipt class |
|---|---|---|---|
| 40200555 (PMC12588716) | WebFetch inside one delegate, four calls over 137,045 characters; summariser returned tables, short quotes and paraphrase | Legends and Results fragments, Table 1, Discussion fragments; **no Methods as continuous text; no figures; no supplement** | **PARTIAL, single-reader through a summariser. Not a complete read; no `FULLTEXT_READ_RECEIPT`, no PAPER record, no growth count.** The delegate file `delegate_read/RESULT_READ.md` is the working record |
| 43077319 | publisher page refused by classifier; Europe PMC and PubMed carry no text | none | **NOT ACQUIRED** (access-route failure, not "held" status) |
| 40277233 | PubMed abstract only, via the metadata tool | abstract | abstract only; amounts not transcribed |
| Primary-source checks by SCI | PubMed metadata; Europe PMC search record; NCBI efetch header comment; one plain curl (reCAPTCHA) | identity and access | as listed in section 0 |

No ledger row, card, registry line or ranking input was added, so the derived-view check was not needed.

## 7. Owed, and what would settle it

1. **Read the correction.** Not requested from the operator (standing rule: no PDF or full-text requests; this result stays at abstract depth for the correction and says so). Any later route that a session may lawfully use would settle it; then check the five rows of section 2.2 and 2.7 against it. One sentence returns the status: until then every paper number is provisional.
2. **A direct read of the version of record** (Methods: cell identification and Cre line of the Fig. 5-6 slices, age of the Pvalb/Sst/Emx1 SWD recordings, recombination checks; Supplementary Table 1 p values): then a second independent reader on the cell-class rows, per the standing rule that a decision resting on a negative takes a second reader. I did not send a verifier to the same page after the reCAPTCHA result.
3. **Not owed:** a PAPER record or a ledger receipt for this pair, because the read is partial.
4. **Proposed dated lines (not landed here; the owners of those rows decide):** RP-019, RP-024, RP-059: "ADV-387 2026-12-03: GRIN2D pair (PMID 40200555, correction 43077319 unread) partial read; no change to P3, P7 or the resume conditions; one optional class-selective deletion arm proposed for the slice brief; see `adv387_grin2d_pair_sci_20261203/RESULT_ADV387_SCI_20261203.md`." The ADV-373/377 brief is not edited by this window.

## 8. Cost and read-back

Filled at close: see `CENSUS_ADV387.json` in this folder and the line below.

Main window (`session_model_census.py --json --dir <own project folder>`, at this point of the window): 39 turns, claude-sonnet-5-5 x39, effort read back high x39; cache read 2,725,393; cache written 117,053; output 35,851; peak context 127,758. Delegate (`legend-delegate`): asked sonnet / medium, read back claude-sonnet-5-5 / medium x7 turns; cache read 205,159; cache written 40,734; output 12,270; peak context 49,666. Requested and read-back settings match. The main-window row grows by the closing turns after this line.

## 9. Files

`PREDICTIONS_ADV387_FIXED_BEFORE_READING.md`, `DELEGATE_BRIEF_PRODUCER_READ.md`, `delegate_read/RESULT_READ.md` (working record, summariser-level), this file.
