# How much FAD can a WWOX-deficient neuron use?

20 December 2026 · LEGEND secondary analysis · [RNA comparisons and replication checks](shuttle_transfer.md)

**What can be predicted today.** The most reproducible prediction concerns relative RNA abundance. In selected WWOX models GPD2 falls relative to several other FAD users. A loss of the corresponding respiratory reserve is a testable extension. None of the WWOX neural data reviewed here quantify the fraction of FAD bound in working enzymes or the rate at which they transfer electrons. An effect on either quantity remains open.

## Quantities that separate the explanations

| Question | Quantity | Interpretation |
|---|---|---|
| How much is made? | Newly formed intact FAD per unit time and viable neural mass, corrected for precursor enrichment, pool changes and loss | Follow labelled riboflavin through FMN and FAD over time. Net accumulation alone confounds production with removal. |
| Where does it go? | Newly labelled intact FAD on a particular enzyme divided by all newly labelled intact intracellular FAD at the same time | Allocation of surviving label. Include bound material in the denominator, quantify recovery and account for compartment carry-over and recycling. |
| How much enzyme is loaded? | Moles of bound FAD per mole of available binding sites, labelled and unlabelled | Distinguish enzyme loss from incomplete occupancy. Preserve noncovalent binding during recovery and quantify covalently attached SDHA flavin separately. |
| What work can it do? | Total substrate-supported catalytic capacity and rate per unit enzyme, with matched electron acceptor and mitochondrial content | One bound cofactor can turn over repeatedly. Electron flow cannot be divided by FAD synthesis to obtain a percentage used. |
| Does this matter during firing? | Achieved electrical work, ATP/ADP recovery and response to a second challenge | Compare both fixed input and overlapping achieved output. Retain failures, account for viable mass, maturation, preceding activity and energy cost. |

A small newly incorporated fraction can coexist with adequate occupancy of long-lived enzymes. Conversely, rapid incorporation can reflect rapid replacement of damaged protein. The time course of the labelled cofactor needs a corresponding measure of enzyme turnover. [Formation and analytical limits](formation.md) · [ATP and ADP](competition.md)

## Two separate predictions for WWOX

**GPD2 capacity.** Test first whether glycerol-3-phosphate oxidation per viable neural mass falls more than succinate oxidation in cortical preparations. Measure both activities individually. The RNA comparison is strongest in neuronal deletion cortex and adult P47T parietal cortex, while the human organoid result is sensitive to neuronal composition. If the GPD2 signal reflects enzyme abundance, absolute capacity should be lower with preserved loading and activity per remaining molecule. Normal absolute capacity in independently matched preparations would weaken this prediction even if the RNA contrast reproduces.

GPD2 feeds electrons to ubiquinone from the outer face of the inner mitochondrial membrane ([PMID 24587137](https://pmc.ncbi.nlm.nih.gov/articles/PMC3933693/), Figs. 5–6). Measure its activity separately from downstream respiration. A matrix FAD measurement alone cannot establish GPD2 loading. In [rat hippocampal cultures, PMID 35999055](https://pmc.ncbi.nlm.nih.gov/articles/PMC9525167/), Fig. 6J–L, the baseline ATP/ADP comparison concealed a dependence during recovery when both the malate–aspartate shuttle and mitochondrial calcium uptake were inhibited. Increased reliance on GPD2 in WOREE would require independent evidence that alternative routes cannot meet demand. Comparable basal respiration could coexist with impaired reserve. A broad respiratory defect, including unrelated inputs, would argue for a shared downstream limit.

**Complex II assembly.** In two P17 hippocampal deletion comparisons, SDHAF4 falls relative to SDHA and to a mitochondrial reference. This gives a second prediction, lower assembled complex II per unit SDHA with potentially preserved flavination. The direction fails to generalize to constitutive loss or to the organoid, and the contrast attenuates in the pooled nuclear data. Measure native complex II and succinate-to-quinone activity alongside flavinated SDHA. Preserved assembly and activity would remove this particular concern. A fall in both routes could conceal a deficit if only their ratio were reported.

[PMID 24954416](https://pmc.ncbi.nlm.nih.gov/articles/PMC4126880/), Fig. 2B–C, shows that SDHAF4 depletion can impair complex II despite retained subunits in mouse myoblasts. [PMID 38212624](https://pmc.ncbi.nlm.nih.gov/articles/PMC10784507/), Figs. 2–3, distinguishes cofactor attachment from assembly in biochemical and cell experiments. These provide explanations to distinguish in neural data. Neither establishes that the assembly mechanism is involved in WWOX.

## What would change the riboflavin decision?

| Result at comparable physiological demand | Most informative next comparison |
|---|---|
| Lower new FAD formation per available precursor, less loading on several retained enzymes | Compare formation and loss at matched intracellular B2, FMN and ATP/ADP. A formation hypothesis gains support if loading, activity and repeat responsiveness improve together. |
| Whole-cell formation preserved, mitochondrial label low | Separate compartment delivery and retention from total synthesis. Examine several clients and their accessible pools. |
| Enough FAD, normal loading and activity per molecule, too little GPD2 protein | Estimate the capacity limit from protein abundance. Check turnover because earlier poor loading may itself destabilize the protein. |
| Loaded SDHA but little assembled complex II | Evaluate assembly and integrity before assigning the limitation to FAD supply. |
| Direct enzyme activities preserved but several respiratory inputs impaired | Test shared quinone and downstream respiratory capacity, substrate access and redox state. For glutathione reductase, distinguish FAD loading from NADPH supply. |
| Protein, loading and capacity preserved with normal recovery | Deprioritize the FAD explanation in that context. |

**An upper bound.** For one enzyme at fixed substrate and acceptor conditions, let r be the test/reference protein ratio, f the reference fraction loaded and q the relative turnover of a loaded molecule. If only occupancy can change, maximum relative capacity is r × q / f, for f greater than zero. At r = 0.60, q = 1 and f = 0.90, full loading could yield at most 0.67 of reference capacity. If f were 0.50 the same ceiling would be 1.20. Both are hypothetical. RNA cannot substitute for r. Changes in stability, assembly or substrate supply invalidate a loading-only ceiling. [Sensitivity grid](cofactor_bounds.tsv) · [Calculation](cofactor.py)

The [earlier creatine association](creatine_shuttle.md) concerns untreated disease comparisons versus a separate exposure study in healthy mice. For any proposed energy partner, compare baseline, B2, partner and both within each genotype. Test the interaction directly. Better ATP recovery without higher labelled FAD formation or restored loading would support a separate energy effect. Higher ATP with fewer successful responses would be compatible with reduced work. No combination or clinical benefit is established.

## External tests of the assumption that FAD predicts function

**Different responses within one tissue.** In [Slc25a32 K235R homozygous mouse muscle, PMID 35727412](https://pmc.ncbi.nlm.nih.gov/articles/PMC11072207/), Fig. 5A shows mitochondrial FAD near half the control value. Fig. 7 gives the following approximate ratios to wild type under the corresponding assay condition. FAD was added to the assay. These are aggregate bar readings from different measurements, without paired animal inference.

| Enzyme | Activity without added FAD | Activity with added FAD | Protein amount |
|---|---:|---:|---:|
| SBCAD | 0.21 | 1.10 | 0.94 |
| SCAD | 0.06 | 0.18 | 0.21 |
| MCAD | 0.10 | 0.12 | 0.45 |

Protein scarcity could account for much of the remaining SCAD limitation. MCAD retains a larger unexplained gap. These measurements do not measure molecular occupancy. Separate denominators, small groups and imperfect graph readings preclude precise effects. The divergence challenges a common proportional rule even with a compartment-enriched FAD measurement. [Graph coordinates and reading sensitivity](cofactor_bars.tsv) use the 1200-pixel figures, panel axes, ±1 pixel for zero and ±2 for the tips. The upper segment of Fig. 7A uses its own extrapolated zero. This uncertainty covers digitization only.

**Neural controls.** In [mouse neural retina, PMID 35738087](https://pmc.ncbi.nlm.nih.gov/articles/PMC9233280/), Figs. 1D and 2B, flavins were depleted by P90. No significant scotopic amplitude reduction was reported at P90 or P120. Both waves fell at P180. The biochemical baseline and age-matched electrical comparisons use different references. No equivalence or transferable threshold follows. In [human neural precursor cultures, PMID 29226080](https://pmc.ncbi.nlm.nih.gov/articles/PMC5715241/), Figs. 1B, 3 and 4, extractable FAD increased from 3.83 to 4.69 amol per cell alongside changes in nuclear LSD1 and differentiation. This illustrates a possible use outside respiration. It does not measure occupancy or bioavailability in mature WWOX neurons.

**Decision rule.** A prediction based only on FAD amount would merit use if it predicted enzyme-specific activity and recovery in held-out neural preparations across maturation and workload, with little improvement from adding protein, loading and compartment information. No such validation was found here. These are targeted source checks and secondary analyses, with no therapeutic ranking change.
