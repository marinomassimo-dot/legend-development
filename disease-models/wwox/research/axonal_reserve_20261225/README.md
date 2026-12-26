# WOREE | Distal NAD loss, matrix supply and the next neuronal response

**Decision for research.** First locate the failure during ordinary repeated activity. In developing WWOX-deficient neurons, a selective loss of axonal NAD with evidence of catalytic SARM1 involvement would justify testing an allosteric probe against its stereochemical control. Poor matrix accumulation despite adequate cytosolic supply first calls for a check of membrane potential and transport. A normal initial phosphocreatine pool followed by slow recovery raises a different question from depleted starting reserve. No compound or combination below has demonstrated benefit in pediatric WOREE. No clinical advice or ranking changes.

This extends the [precursor and energy analysis](../neural_nad_20261225/README.md) and [DNA repair comparison](../neural_repair_20261225/README.md). Atlas at 0dad7caa linked NR, NMNAT2, SARM1 and mitochondrial NAD. The new comparison uses another experimental family. Links to previous studies reuse those observations once. All mechanisms applied to WOREE below are conditional. Literature checks cover specific methods, results and figures or indicated abstracts.

**Follow-up.** The [primary figure review and RNA cross-check](resilience.md) now go beyond the initial preprint abstract. In a separate NMNAT2 neuropathy model, mitochondrial NAD transport improves a peripheral response despite persistent evidence of SARM1 activity. Protection fails after axotomy. The new analysis also tests the downstream NADK2 alternative. See the [conditional compound choices and external falsification checks](decisions.md) for the next comparison. The [exposure and chloride check](translation.md) separates adult drug programs from developmental evidence.

The [same-screen specificity check](specificity.md) compares 840 other perturbations and tests the kinase denominator, age and cell weighting.

## 1. Independent postnatal perturbation screen

**Mouse comparison.** [Shi et al., preprint, PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [UCSC Cell Browser](https://cells.ucsc.edu/?ds=whole-brain-perturb), [animal metadata S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx). This is a new analysis of public guide assignments. Of 6,348,631 profiles, 2,111 have a Wwox label, 217,494 non-targeting and 90,784 safe-targeting labels. Match within mouse, batch, predicted group and RNA depth decile, requiring all three arms. The resulting glutamatergic overlap weight is 1,324 from 72 mice across eight litters. GABA overlap is 604 from 68 mice. Wwox RNA ratios against non-targeting are 0.884 and 0.844, respectively. Sorting, assignment and survival select which nuclei are observed. There is no per-cell proof of protein loss. Postnatal mosaic disruption at P16 with sampled ages P37 and P42 in the S3 join has limited transfer to congenital biallelic disease.

**New results.** Ratios of weighted mean expression per 10,000 nuclear UMIs, Wwox guide divided by non-targeting, rounded. Smaller strata are nested sensitivity checks. The Pvalb-labelled group is restricted to GABA nuclei. All eight litters contribute to each comparison.

| Readout | Glut | GABA | Hippocampal Glut | Pvalb group |
|---|---:|---:|---:|---:|
| Common weight per arm | 1324 | 604 | 105 | 108 |
| Sarm1 | 1.014 | 1.050 | 0.998 | 1.117 |
| Nmnat2 | 0.970 | 1.016 | 0.918 | 1.052 |
| Slc25a51 | 1.002 | 0.984 | 0.894 | 0.970 |
| Sirt3 | 0.969 | 1.025 | 0.890 | 0.983 |
| Nadk2 | 0.890 | 0.967 | 0.719 | 0.905 |
| Slc6a8 | 1.048 | 1.046 | 1.094 | 1.050 |
| Ckb | 1.020 | 1.007 | 1.199 | 1.021 |
| Ckmt1 | 0.970 | 0.973 | 1.037 | 0.910 |
| Slc16a7 | 1.003 | 1.008 | 1.118 | 0.927 |
| Mpc1 | 0.990 | 1.024 | 0.989 | 0.987 |
| Mpc2 | 1.009 | 0.984 | 0.856 | 0.916 |

**A prediction weakened.** P17 Syn hippocampal excitatory nuclei previously showed Slc6a8 1.408, Ckb 1.417, Slc16a7 0.575 and Mpc1 0.618. The larger changes do not persist across the broad postnatal groups. Within hippocampal Glut, Slc6a8 and Ckb point up versus either control but Slc16a7 points up too. The sign of Mpc1 changes with the comparator. This weakens a general model of reduced pyruvate entry compensated by more creatine. Different ages, disruption, selection and surrounding cells could mask a restricted effect. Sparse PV coverage in earlier data cannot resolve a developmental interaction.

**A different branch.** The hippocampal Nadk2 result was selected after examining this panel. There are 40 Wwox-arm UMIs on support. The guide ratio is 0.719 against non-targeting, 0.738 against safe-targeting and 0.751 against non-targeting without depth matching. Each of eight litter contributions points down. Omitting one litter at a time gives 0.673–0.748. However, conditional reassignment within strata gives a two-sided tail fraction of 0.082 for this gene and 0.846 for the largest standardized discrepancy across the 20 non-Wwox rows. The simultaneous check only covers one group. A litter sign reversal check gives 0.0078 under a symmetry assumption, before selection. These answer different questions. Stable signs across litters can occur with very few counts and a large search space. No molecular deficit is established.

**Cross-check against other models.** Sources are [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) for GSE158681/2/4, [PMID 36828035](https://pubmed.ncbi.nlm.nih.gov/36828035/) for GSE215425 and [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/) for GSE156243. [P17 nuclei](../neural_nad_20261225/nuclei.tsv) show Nadk2 0.791 in matched excitatory nuclei and 0.707 with stricter identity selection, with one nuclear pool per arm. [P17 coding RNA](../neural_nad_20261225/deletion.tsv) in Syn hippocampus gives 0.839 with refitted omissions 0.692–1.017, while cortex gives 1.658. In [P47T bulk](../neural_nad_20261225/contrasts.tsv), hippocampus is 0.858 and cerebellum 1.144. In week-15 human organoids NADK2 is 0.676 after centering but 0.999 against neuronal markers. No independent human neuronal effect. Keep distinct the amount of NAD in the matrix, conversion to NADP and maintenance of the reduced NADPH pool. A low NADPH signal alone cannot identify any one step.

## 2. SARM1 | When inhibition is informative

**First check dependency.** [PMID 39352636, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11790816/) shows that under chronically low NMNAT2, NR can increase somatic NAD while neuritic NAD falls. In mouse tissues [PMID 32087251, Figs. 1C–D, 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7302925/), Sarm1 deletion reduced basal brain cADPR by about 40%, whereas the induced increase in severed nerve was lost. cADPR is a useful context-dependent readout. Its bulk concentration cannot uniquely identify SARM1 or establish that cADPR is the damaging effector. Test CD38 separately. Require local NMN, absolute NAD and a SARM1-dependent catalytic change preceding the functional defect, with viable axons remaining. Stable whole-brain Sarm1 RNA does not exclude abnormal enzyme activity.

**Specificity comparison.** MY-9B versus MY-9A or WX-02-37 versus WX-02-17 directly tests stereoselectivity. [PMID 35994671, Figs. 2, 4 and 5, S19](https://pmc.ncbi.nlm.nih.gov/articles/PMC9436332/) reports about 300 nM half-maximal neurite protection for the active pair against vincristine in rat sensory cultures, with roughly tenfold weaker counterparts. C311 dependence supports an allosteric mechanism. The two pairs share a scaffold. They cannot serve as two independent biological confirmations. This tests prevention. Delayed activity against enzyme already activated needs a separate comparison.

**Recovery comparison.** [PMID 33406435, Figs. 2–4 and 7A,C](https://pmc.ncbi.nlm.nih.gov/articles/PMC8179325/) reports over 70% protection with DSRM-3716 started five hours after axotomy. In a separate rotenone washout paradigm 60% of axonal blebs regressed. Neither endpoint demonstrates restored firing. [PMID 38282024, Figs. 7–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC10823734/) shows delayed recovery of distal APP transport after Sarm1 knockdown in NMNAT2-null cortical neurons, with an early failure at DIV8 and later improvement at DIV12. Treatment began before the early readout. Neither model measures repeated WWOX transmission.

**Adverse direction.** [PMID 42380289, Figs. 1–2 and S1](https://www.nature.com/articles/s44386-025-00016-3) reports worse early outcomes with low exposure to RO-7529 in mouse inflammatory disease and opposite effects at higher exposure. The cell studies implicate partial engagement by base-exchange inhibitors under specific activation conditions. EV-99 is a useful contrasting allosteric probe. This is a reason to check partial engagement and withdrawal for each molecule, without transferring the effect to all inhibitors.

**Physiological cost.** [PMID 24744698, Figs. 1, 3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC3978259/) links Sarm1 knockdown to enhanced CA1 potentiation and impaired depression. [PMID 42913314, Figs. 1A and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13718798/) raises a concern about surface GluA1 downscaling with DSRM-3716. The no-inhibitor stimulated value comes from a different panel. A concurrent factorial interaction is missing. Require preserved physiological downscaling, first response, late evoked charge and subsequent recovery, with no excess spontaneous recruitment. Preserved morphology alone fails this test.

## 3. SLC25A51 | Transport, driving force and competing NAD pools

**Direct transport.** Human SLC25A51 restored labelled NAD uptake into transporter-deficient yeast mitochondria at 12.1 ± 2.8 pmol/min, versus 4.3 ± 1.5 with SLC25A52 ([PMID 32906142, Figs. 3e and 4a–c](https://pmc.ncbi.nlm.nih.gov/articles/PMC7718333/)). In HeLa cells the NR effect on mitochondrial NAD required SLC25A51. This supports a substrate challenge. NR has no demonstrated direct activating action on the transporter. Distinguish entry of intact labelled NAD from subsequent reduction to NADH ([PMID 33087354, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7577609/)).

**A decisive rival.** Dissipating membrane potential with FCCP or valinomycin removed the accumulation advantage, whereas oligomycin slightly increased relative mitochondrial NAD despite blocking ATP synthesis ([PMID 41270176, Figs. 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC12637306/)). These are mechanistic controls. Compare matrix import at comparable membrane potential, pH, mitochondrial content and cytosolic substrate supply. If the difference vanishes, a primary transport defect loses support. If entry recovers while ATP and the next response fail, test downstream oxidation or local glycolysis.

**Modulator search.** No selective direct small-molecule activator with verified neuronal transport gain was identified. MOTS-c changed BACH1-associated expression, transport and membrane potential together in placental endothelium ([PMID 42934731, S8E–I](https://pmc.ncbi.nlm.nih.gov/articles/PMC13711938/)). HINT2-dependent restoration of SIRT3 activity in HepG2 required the carrier ([PMID 40307568, Fig. 7j–l](https://pmc.ncbi.nlm.nih.gov/articles/PMC12130462/)). These are indirect mechanisms in other tissues. Compound 615 inhibits both this route and succinate dehydrogenase in leukemia ([PMID 41616775, abstract](https://pubmed.ncbi.nlm.nih.gov/41616775/), [correction](https://pubmed.ncbi.nlm.nih.gov/42556337/), correction content unresolved). Exclude it from positive transporter attribution. Cancer work supplies mechanistic context only.

**Compartment cost.** Carrier overexpression lowered nuclear and cytosolic NAD and weakened damage-associated ADP-ribosylation in U2OS cells ([PMID 37587695, Figs. 1E–F and 4E–F](https://pmc.ncbi.nlm.nih.gov/articles/PMC10516648/)). In mouse liver, the increase in mitochondrial NAD occurred without a detected cytosolic decrease ([PMID 41266821, Fig. 3j](https://pmc.ncbi.nlm.nih.gov/articles/PMC12727530/)). A [neuronal preprint, abstract only, PMID 42926506](https://pubmed.ncbi.nlm.nih.gov/42926506/) suggests that preserving matrix NAD under SARM1 stress can support glycolysis. Thus measure nuclear repair, distal glycolysis and matrix NAD jointly. Compare residual DNA damage at matched initial burden and survival. Lower PAR alone is ambiguous.

## 4. Compounds | Different ways to fail a second train

**NAM merits its own arm.** Adding nicotinamide (NAM) at removal of a SARM1 activator improved basal respiration and ATP-linked measures in human iPSC-derived dopaminergic neurons after onset ([PMID 40473123, Fig. 4D–E](https://pmc.ncbi.nlm.nih.gov/articles/PMC7617922/)). This is a comparison with washout alone. It does not separate replenishment from other NAM actions. In injured axons, introducing nicotinamide riboside (NR) abolished protection by nicotinic acid riboside (NaR) plus FK866 ([PMID 34403688, Figs. 2E, 4 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8571713/)). NMN shifted the half-inhibitory concentration of NaMN from 93 to 147 µM. NaR and NR must be kept separate. An interaction with covalent allosteric inhibitors remains untested.

**Best paired comparison found.** Mouse glaucoma [PMID 33318177, supplementary Fig. S7A–E, p. 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC7776900.1/pnas.2014213117.sapp.pdf#page=8) compares untreated disease, pyruvate, NAM and the pair. Approximately 70%, 50%, 43–44% and 30% of nerves show moderate or severe damage, respectively, from visual reading of the bars. Multiplicative expectation from the single arms is about 31% (50 × 43.5 / 70). Superiority over each single on anatomy does not require synergy. The retinal functional panel lacks a reported direct pair versus both singles contrast. This is an external injury precedent for NAM plus pyruvate, with no demonstration for NR plus pyruvate, cortical inhibitory output or WOREE.

**Reserve alternative.** NAM plus creatine reduced malonate-associated lesions in rat striatum ([PMID 10727643, abstract and Fig. 2](https://pubmed.ncbi.nlm.nih.gov/10727643/)). The study does not demonstrate faster phosphocreatine replenishment or a gain in repeated responses. [PMID 12701813, abstract](https://pubmed.ncbi.nlm.nih.gov/12701813/) reports similar recovery with glucose, lactate or pyruvate after high potassium in intact slices. Keep glucose constant. Require verified loading before interpreting creatine. An increase in Slc6a8 or Ckb RNA may reflect compensation, unmet demand or composition.

| Observed state to establish in WWOX | Informative research comparison | What would reverse the choice |
|---|---|---|
| Distal NAD falls, catalytic SARM1 confirmed | MY-9B against MY-9A, with and without precursor, plus independent catalytic control | No functional increment over the active single, paradoxical injury or impaired synaptic adaptation |
| Cytosolic supply adequate, matrix uptake poor | Compare carrier dependence with preserved versus depressed potential and matched substrates | Normal transport after potential matching redirects to energetics |
| Adequate initial PCr, slow replenishment and usable carbon | NAM and pyruvate separately and together versus vehicle. NR as separate precursor reference | Loss of benefit at equal spike output, slower DNA repair or no gain over both singles |
| Low initial PCr, verified creatine uptake | Compare creatine preload and the precursor independently and together | Higher total creatine without usable PCr, extra pathological spikes or unchanged next response |

**Common functional test.** Compare first recruitment, cumulative axonal spikes, absolute late inhibitory and excitatory charge, and the next evoked response in each biological replicate. Evaluate the unrestricted output first to expose suppression. Then compare recovery at equal delivered work, pH and initial depletion. Report absolute PCr, ATP/ADP and fraction restored, (PCr at time t − nadir)/(pre-train PCr − nadir), only with resolvable depletion. Improved preservation can coexist with unchanged refill speed. An interaction and an increment over both single arms are separate estimands. These are experimental questions for pediatric models.

## Reproduction and limits

Run Python 3.12 with NumPy from this directory. The fetcher retrieves selected public features via byte ranges and the animal crosswalk. It does not download the full expression matrix. The scripts do not export cell-level records.

```sh
python3 fetch.py /tmp/wo-mosaic-cache
python3 -B mosaic.py /tmp/wo-mosaic-cache /tmp/wo-check
python3 -B challenge.py /tmp/wo-mosaic-cache /tmp/wo-check
for file in support.tsv mosaic.tsv challenge.tsv
do
    cmp "$file" "/tmp/wo-check/$file"
done
```

[Input hashes](inputs.sha256) pin the public snapshot. The scripts check label frequencies, names of extracted features, sample counts, animal sex against S3 and near-integrality after inverse log1p and scaling by total UMIs/10,000. [Support](support.tsv) separates observed nuclei from common weight. Mean expression per 10,000 is averaged within stratum and arm, then weighted by the smallest of the three arm sizes. [Tables](mosaic.tsv) include one, five and ten depth bands, omissions, 4,000 litter resamples of the fixed-support contributions (seed 20261225) and age sensitivities. These are descriptive ranges conditional on captured nuclei.

[Challenge](challenge.tsv) uses 4,000 random guide/non-target reassignments conditional on cell counts within each ten-band stratum, retaining safe-arm coverage and pairing the same draws across genes. Two-sided tails use add-one correction. Standardize the weighted difference by its finite-population permutation SD, then compare to the largest absolute statistic among 20 outcomes per draw excluding Wwox. The separate 256 sign patterns across eight litters assume symmetric independent litter contributions. Neither diagnostic is a confirmatory test. Assignment, animal effects, cell survival and cell-state labels can break exchangeability. The four masks overlap and secondary contrasts were selected after inspection. No pooling with earlier models. No equivalence conclusions from a small contrast.

## Additional circuit checks

[Inhibitory function under load](inhibition.md) compares PV labelling, Npy expression and a matched functional counterexample. Loss of Sarm1 can protect structure while an evoked response worsens in a peripheral model with impaired glial metabolism.

[Stage and reserve](transition.md) compares human and mouse WWOX models with developmental and seizure controls. It asks which changes could reflect the relative abundance of neural populations.

[Independent challenges](challenge_state.md) tests age and an alternative genetic perturbation, and checks whether a successful SARM1 injury control predicts recovery during repeated stimulation.

[Raw-read challenge](reads.md) rechecks the six organoid libraries and the apparent advantage of a riboside precursor. [Compound and substrate review](fuel.md) asks whether mitochondrial NAD, SIRT3 and pyruvate use constrain repeat output, and whether CoQ10 adds anything beyond the pair.

[Why pyruvate can help for different reasons](shuttle.md) checks age, LDH subunits, shuttle compensation and the difference between total NAD(H) and redox recycling.

## If the strongest study is set aside

This is a sensitivity check on the decision. Remove all uses of the same experiment together. An alternative mechanism can remain testable after the reason for preferring it has gone.

| Evidence removed | What remains | Decision under that omission |
|---|---|---|
| [Mouse glaucoma, PMID 33318177](https://pmc.ncbi.nlm.nih.gov/articles/PMC7776900/), including the supplementary nerve comparison | [Single-agent responses](shuttle.md) and a [three-component mixture against vehicle](fuel.md) cannot identify the added value of NAM over pyruvate | Withdraw preference for the pair. If NAD availability still limits recovery with pyruvate, retain a four-arm comparison to test the increment. If the single restores function, stop adding components. |
| [NMNAT2 neuropathy preprint, PMID 42926506](https://pubmed.ncbi.nlm.nih.gov/42926506/), all figures | NAD transport and excessive consumption remain distinct possible causes. The dossier loses its direct functional bridge from greater carrier expression to a peripheral response in this model | Measure both processes. No functional preference for import over SARM1 inhibition follows. Even with the preprint, two stimulation sites and two readouts in one model do not establish better propagation or unchanged SARM1 catalytic rate. See [measurements and limitations](resilience.md). |
| [Postnatal mosaic, PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), including every match and alternative scale | [P17 and human measurements](decisions.md) still show that tissue and lineage matter. The matched hippocampal comparison with hundreds of other perturbations disappears | Do not select creatine from the RNA pattern. Low starting phosphocreatine with demonstrable uptake would independently justify a loading comparison. |

The decisive measurement is the incremental next response at comparable work, with acceptable excitation, inhibition and recovery. No transcript quotient, survival count or peripheral response substitutes for that measurement in a developing WWOX-deficient circuit.

[Next analysis · Pyruvate, LDH, GPD2 and antioxidant recovery](redox_fork.md) compares hippocampal nuclei with tissue, tests transfer to a second mouse model and defines a conditional choice of research partner.
