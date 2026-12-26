# WOREE | Can antioxidant recovery hide a debt in NAD metabolism?

26 December 2026 · Research review 20 · [Combination decisions](../resilience_combinations/README.md) · [Ribose](ribose.md) · [GCL](gclreserve.md) · [Glial response](carbon.md) · [Matrix pool](pooltransfer.md)

**Decision.** Test the interval between two comparable bouts of neuronal activity. The first question is whether glutathione redox balance returns while the absolute NAD pool, new glutathione synthesis or effective inhibition still lags. The strongest biochemical example is in stressed rat astrocytes. We found no evidence that both deficits are established in the same WWOX neuron. A shared energetic constraint, a cost paid by different cells and a change in relative RNA abundance make different predictions. All comparisons below concern research in WOREE models. None establishes a benefit in children.

## 1 · Test the double deficit before joining the pathways

**Neuronal comparison.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/), P17 hippocampus after neuronal Wwox deletion, one deposited matrix per arm. In excitatory nuclei matched on marker pattern, depth and state, loss/control RNA was 0.685 for Rpia, 0.744 for Prps1 and 0.702 for Nampt. Gclm was 0.930, Gclc 0.868. The relative modifier signal Gclm/Gclc was **1.072**. Across three selections Rpia was 0.579–0.686 and Gclm/Gclc was 1.072–1.164. Only 33/1,181 control and 14/1,083 loss nuclei on state-matched support had both Rpia and Gclm detected, before weighting. Sparse detections cannot identify double-deficient cells. Inhibitory estimates have little support, with only 10 versus 5 Rpia-positive nuclei under marker matching and a strict overlap weight of eight.

**Mixture counterexample.** In marker-matched astrocytes Rpia was 1.053, Gclm 1.033 and Gclc 2.701. The low Gclm/Gclc of 0.382 therefore largely reflects a higher denominator. State matching gave 0.356 for Rpia on three molecules per arm, versus 6.222 with stricter markers. The glial Rpia direction is unresolved. We mixed the normalized profiles at the same weights in control and loss before computing ratios.

| Selection | Astrocyte weight in both arms | Rpia loss/control | Gclm/Gclc loss/control |
|---|---:|---:|---:|
| Marker | 0% | 0.686 | 1.164 |
| Marker | 20% | 0.747 | 0.887 |
| Marker | 100% | 1.053 | 0.382 |
| State | 20% | 0.629 | 0.914 |
| Strict | 20% | 1.009 | 1.074 |

The two decreases can appear together even when neither pure marker profile shows both. No change in cell proportions is required. This arithmetic example estimates neither tissue composition nor metabolite transfer. Strict selection removes the joint signal. [All 303 mixtures](converge_mixture.tsv) · [Means](converge_means.tsv) · [Detection](converge_overlap.tsv) · [Contrasts](converge_shifts.tsv)

**Independent challenge.** In a separate [postnatal mosaic screen](https://cells.ucsc.edu/?ds=whole-brain-perturb), [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/), hippocampal glutamatergic nuclei with a Wwox guide versus non-target and safe-target references gave Rpia 0.704 and 0.705, but Gclm/Gclc 1.263 and 0.994. The two controls share the same 101 guide nuclei on support, matched weight 100 each. Only 18 of 101 showed both transcripts. A guide label does not guarantee complete loss. The earlier [human organoid](ribose.md) and [modifier](gclreserve.md) analyses of [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/), give the opposite combination, RPIA 1.359 and GCLM/GCLC 0.774. Four KO and two WT bulk libraries share one background. The mouse RNA result warrants a ribose measurement. A universal human neuronal deficit is unsupported.

## 2 · Two ways the pathways could meet under demand

**Redistribution.** [PMID 41137997](https://pmc.ncbi.nlm.nih.gov/articles/PMC12553597/), Fig. 3c,f,i,l and accompanying Results. With peroxide and G6PD inhibition in primary rat astrocytes, almost all reduced glutathione was oxidized within five minutes. By 30 minutes the GSH/GSSG ratio recovered and NADPH rose from 0.24 to 0.76 nmol/mg protein, yet total NAD(H) remained near 1.5 versus 3.40 initially. We read the black total curve in panel i for 1.5, as the text calls it NADH despite the much smaller reduced component plotted there. This is acute pharmacological stress, neither PGD inhibition nor a WWOX experiment. The redox ratio cannot establish full glutathione replenishment.

**Pool accounting.** At 15 minutes, published rounded summaries and the figure legend give NAD(H) at about 45% of 3.40 and NADP(H) at 1.60 versus 0.66 initially, all in nmol/mg. The net increase of 0.94 offsets 50% of the 1.87 decline. The sum falls by about 0.93, or 23% of baseline. Allowing 40–50% remaining and 1.55–1.65 NADP(H) gives an offset of 44–58%. This sensitivity range is illustrative. It is neither a confidence interval nor the fraction of molecules converted. The comparison uses baseline rather than simultaneous vehicle. It does not isolate a treatment effect. Turnover, loss and measurement recovery remain open. No isotope tracing identifies the fate of the difference. [Recalculation](converge_budget.tsv)

**Kinase check.** In the same study, Fig. 6, thionicotinamide prevented expansion of the phosphorylated pool and altered basal pools. Nicotinamide did not prevent the expansion. Fig. 4 shows that the two pools recover on different schedules. Late cell injury complicates prolonged observation. Whole-cell measurements do not identify a mitochondrial NADK2 effect. A cytosolic demand for NAD⁺ could delay recovery even if PRPP is sufficient.

**ATP sensitivity.** The apparent ATP half-saturation in the astrocyte lysate was 2.71 mM (Fig. 5c–d). For illustration use ATP/(2.71 + ATP) relative to baseline. Compare the earlier recombinant mouse glutamate-cysteine ligase calculation from [PMID 16081425](https://www.sciencedirect.com/science/article/pii/S0021925820789593), Tables 1–2 and Eq. 1. Values below are fractions of each enzyme's own starting rate. They cannot be added or used to assign an ATP budget across species.

| Assumed ATP, mM | Assumed GSH, mM | NAD kinase | GCLC alone | GCLC with GCLM |
|---|---|---:|---:|---:|
| 3 → 2.7 | 3 → 3 | 0.950 | 0.958 | 0.979 |
| 3 → 1 | 3 → 3 | 0.513 | 0.560 | 0.721 |
| 3 → 1 | 3 → 1 | 0.513 | 1.135 | 0.970 |

The last row challenges simple co-failure. Relief of GSH feedback can offset ATP sensitivity in this model. GCLC alone still has much lower absolute activity. Neither the ATP trajectory nor GCL assembly was measured in WWOX. ATP is also required downstream at glutathione synthetase. [Sensitivity](converge_atp.tsv) · [Absolute GCL model](gclreserve_mouse.tsv)

**Ribose alternative.** RPIA can supply ribose 5-phosphate. PRPS consumes ATP to make PRPP used by NAMPT for nicotinamide salvage. A fall in RNA does not give the direction of reversible carbon flow. ATP-coupled purified human NAMPT has apparent PRPP Km 0.63 µM ([PMID 18823127](https://pmc.ncbi.nlm.nih.gov/articles/PMC2657875/), Table 1). In the [substrate calculation](ribose_sensitivity.tsv), halving PRPP from 10 or 0.63 µM retains about 94% or 67% of rate. NR can bypass PRPP only if it reaches NR kinase intact. Both routes require downstream ATP. A rise in NAD⁺/NADH with pyruvate can occur without a larger pool.

**Cost of restoring salvage.** [PMID 29074724](https://pmc.ncbi.nlm.nih.gov/articles/PMC5760453/), Figs. 4I and 5A–G. Preventing AMPK-dependent inhibition of PRPS restored labelled NAD during AMPK activation, yet under glucose restriction the intervention cost ATP and NADPH in a proliferating tumour cell model. Separate conditions. This supplies a rival explanation for low PRPP, conservation during energy stress. It cannot establish that mechanism in developing brain.

**Neuronal reserve.** [PMID 31553812](https://pmc.ncbi.nlm.nih.gov/articles/PMC6917901/), Fig. 5b–j. Reducing NAMPT in primary neurons reduced glycolytic reserve and maximal respiration without a detected basal oxygen-consumption difference. Spare respiratory capacity was not significantly different. This supports a demand-dependent comparison, with no evidence here of a WWOX-specific salvage defect or restored inhibition.

## 3 · Does pyruvate complement the glial sulforaphane response?

**Glial challenge.** [PMID 37549281](https://pmc.ncbi.nlm.nih.gov/articles/PMC10438385/), Figs. 3–4, [GSE237422](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237422) and [GSE237423](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237423). We extended the [original extraction](sfn.md) to 26 loci. High-glucose primary neonatal mouse cortical astrocytes, sulforaphane (SFN) or vehicle before a cytokine challenge or no challenge. Two tracks per condition per assay. Ratios of geometric means of nascent RNA coverage masking annotated overlaps. No pyruvate arm or WWOX loss.

| Gene | SFN/vehicle without cytokines | SFN/vehicle with cytokines |
|---|---:|---:|
| Pgd | 3.65 | 2.87 |
| Gclm | 5.23 | 4.56 |
| Slc7a11 | 4.22 | 7.86 |
| Nadk | 0.90 | 0.93 |
| Nadk2 | 1.845 | 1.847 |
| Nnt | 0.95 | 1.04 |
| Nampt | 2.00 | 0.92 |
| Prps1 | 1.00 | 1.20 |
| Prps2 | 1.10 | 1.21 |
| Slc16a1 | 0.91 | 1.57 |
| Mpc1 | 0.90 | 1.02 |

**Different baselines.** None of the kinase, Nnt, Nampt or Prps targets exceeded twofold in both replicates in both states. The binary screen misses two important distinctions. Without masking the Gdap10 overlap, Nampt gives 1.934 and 0.921. In those tracks cytokines alone accompany a 2.95-fold higher vehicle signal. With SFN the challenged signal remains 1.41 times the unchallenged SFN value. Reading the 0.92 ratio as NAMPT depletion would get the comparison wrong. Conversely Nadk2 shows almost identical induction but only 0.57 times as much signal with cytokines in both vehicle and SFN arms. Relative to unchallenged vehicle, challenged SFN is 1.06 for Nadk2. The apparent induction largely closes the starting gap. These between-state comparisons assume the deposited track scales are comparable. No formal interaction test or matched donor design.

**Binding check.** Across all unmasked Nadk2 gene-body treatment/control track pairs the minimum was 1.72 without and 1.80 with cytokines. Normalizing to reference genes gives 1.80 and 1.69. NRF2 ChIP coverage within 2 kb of the selected start rises 2.06 and 2.22, shrinking to 1.30 and 1.26 after reference adjustment. Nampt ChIP rises in both states even when the challenged RNA does not. These are related coverage measurements, without input-corrected assignment of causal NRF2 binding. [Masked RNA](converge_glia_mask.tsv) · [Raw context](converge_context_rna.tsv) · [ChIP](converge_glia_chip_folds.tsv)

**Redundant action.** [PMID 20182801](https://pubmed.ncbi.nlm.nih.gov/20182801/), abstract. In rat cortical cultures, pyruvate protection from glutamate toxicity depended on the presence of glia. Both components could act through astrocyte glutathione support. A neuronal fuel benefit cannot be presumed. Higher Slc16a1 RNA cannot identify net import or which substrate uses the transporter.

**Functional warning.** [PMID 40175519](https://pmc.ncbi.nlm.nih.gov/articles/PMC12339368/), Fig. 6H–I and Results. No group difference was detected in weighted mean firing rate in the human cortical spheroids. In mouse cortical neurons the valproate plus SFN group still showed a 24.67% decline from its own baseline at three hours, with a reported difference from control. We could not verify a marked direct combination versus valproate advantage at six hours in the graph. Different drug and context. A return toward control does not by itself establish an incremental rescue.

## 4 · Is the mitochondrial limitation pool size or re-reduction?

**Matrix divergence.** In the same mosaic screen (PMID 42039528), Nnt was 1.331 and 1.344 relative to the two references, Nadk2 0.712 and 0.599. Their ratio therefore rose 1.869 and 2.242. Matching additionally on guide UMI burden gave 1.43 and 1.90. Only 23/101 supported guide nuclei had both transcripts detected. The P17 Nnt assay was [uninformative](nnt.md) with one molecule across both pools and duplicated identifiers. The [bulk organoid ratio](pooltransfer.md) of 1.675 cannot resolve cell identity. These patterns allow increased reducing capacity relative to a smaller pool but establish neither.

**Independent perturbation.** [GSE188592](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE188592), [PMID 35796562](https://academic.oup.com/hmg/article/31/23/4055/6633192), Fig. 1B and RNA sequencing methods. In sagittal brain of hypomorphic Nadk2 S330P mice, arithmetic mutant/WT mean Nnt TPM was 1.014 at five weeks (5/4 libraries, single omissions 0.961–1.051) and 0.919 at eleven weeks (6/5, 0.891–0.954). Both eleven-week sex strata were below 0.93. Idh2 gave 1.037 and 1.015. Rpia 1.102 then 0.890 and Pgd 0.897 then 1.072 changed direction. Different cohorts, no time interaction inferred. Reduced NADK2 function does not predict an automatic increase in bulk Nnt RNA. The C57BL/6J origin makes the [Nnt deletion](https://pubmed.ncbi.nlm.nih.gov/16804088/) (PMID 16804088, abstract) important. Verify the locus in actual animals before inferring functional NNT. [Recalculation](converge_brain.tsv)

**Biochemical rival.** [PMID 30281804](https://pubmed.ncbi.nlm.nih.gov/30281804/), abstract. In isolated brain mitochondria, dependence on NNT for peroxide defence varied with substrate availability and complex I function. Other sources can compensate. In a separate non-neural system [PMID 40258949](https://pmc.ncbi.nlm.nih.gov/articles/PMC12331256/), Fig. 3f–k, lowering NNT reduced mitochondrial NADPH without reproducing the lipoylation defect of NADK2 depletion. Thus pyruvate could fail despite normal delivery if lipoylation limits pyruvate dehydrogenase. Other causes of impaired lipoylation remain open.

## Decision for the next comparison

**New precursor comparison.** Nicotinamide (NAM) plus N-acetylcysteine (NAC, medicine and supplement) enters at joint 13 as a conditional comparison. [PMID 9013204](https://pubmed.ncbi.nlm.nih.gov/9013204/), abstract, reports lower liver injury markers with the combination after acetaminophen exposure in mice. NAM was examined as a PARP inhibitor. This does not show NAD salvage or a neural effect. Require low NAD availability and limited cysteine with retained PRPP use, then separate reduced consumption from improved synthesis. If PRPP use fails, do not assume extra NAM helps.

**Delivery control.** NADPH (experimental probe) plus NAC (medicine and supplement) enters on hold. [PMID 38735082](https://pubmed.ncbi.nlm.nih.gov/38735082/), abstract, reports favourable retinal ganglion electrophysiology with the pair in rat ocular hypertension. We could not establish a quantitative interaction from the abstract. Require intracellular access, compartment-specific effects and an increment over each single before transferring a retinal observation to brain. A high extracellular signal cannot establish delivery.

**Next test.** Keep NAM plus pyruvate and NAC plus SFN tied first for different questions. Prioritize a common readout before combining more agents. At comparable early recruitment and cumulative work, resolve neurons and astrocytes before activity, at peak demand, through recovery and during a second bout. Separate the amount recovered from the rate, check viability and pH, and compare late inhibitory charge per command and per successful spike alongside excitation and extracellular glutamate. A lower work requirement can spare metabolites while weakening function.

| Rival explanation | Observation that would favour it | What changes the decision |
|---|---|---|
| PRPP constrains salvage | Low PRPP and low labelled NAM → NMN despite recovered ATP, with preserved incorporation of intact dual-labelled NR | Compare NR and NAM with the same pyruvate background. If both feed NAM or PRPP use is intact, drop the bypass claim. |
| Shared energetic cost | ATP/ADP falls first, followed by parallel delays in NAD synthesis and labelled cysteine → γ-glutamylcysteine → GSH in the same cells | If ATP recovers while either flux still fails, examine GCL assembly, GSS, PRPP and NAD consumption separately. |
| Antioxidant recovery hides NAD loss | Early label transfer from NAD to NADP, GSH/GSSG recovers before absolute pools and second response | Measure incorporation, GSSG reduction and NAD breakdown products separately. Preserved total NAD(H) with normal turnover weakens this account. |
| Astrocytes support or burden neurons | Glial redox gain precedes neuronal recovery or greater glutamate exposure | At fixed glucose compare vehicle, pyruvate, SFN and both. Require an increment over each single without greater glutamate burden. |
| Matrix pool versus reduction | Low total matrix NADP(H) with defective lipoylation versus preserved pool with slow NADPH recovery | Measure matrix NAD(H), membrane potential, NADP(H), pyruvate oxidation and alternative reducing sources. Reject a simple NNT claim if recovery is preserved. |

## Audit and replay

Targeted primary figures, results, datasets and abstracts as specified. No complete-paper or supplementary review claimed. Repeated panels and analyses of the same accessions count once. All new calculations use public aggregate or non-identifying experimental data. No intervention result here combines the proposed mechanisms with a repeated functional endpoint in WWOX.

Use the [P17 and mosaic](idh1.md), [astrocyte](carbon.md) and [matrix](pooltransfer.md) public input layouts. D is this source directory, B the local P17 input directory, MOSAIC the cached UCSC screen, CACHE the track cache and OUT an existing empty output directory. The four scripts reuse the existing readers. The final script reads the glial outputs and the earlier GCL calculation.

~~~sh
(cd "$B" && python3 -B "$D/converge.py" "$MOSAIC" "$OUT" && python3 -B "$D/converge_brain.py" external "$OUT")
python3 -B "$D/converge_glia.py" "$CACHE" "$OUT"
python3 -B "$D/converge_balance.py" "$OUT"
~~~

The P17 marker comparison requires at least two class markers, excludes mixed calls and uses a depth floor of 500 UMIs. Strict selection requires three markers. Common strata use depth deciles and marker pattern. State matching adds maturation and regional indicators in excitatory nuclei or the earlier [glial states](astrostate.md). Mosaic matching uses mouse, region, batch, group, subclass and depth bands. Each stratum contributes its smallest arm size to each arm. Means use normalized UMIs per million per nucleus. Overlap counts are unweighted on common support. Arm 1 denotes loss or guide, 0 control or non-target, 2 safe-target. No nuclei are treated as independent animal replicates.
