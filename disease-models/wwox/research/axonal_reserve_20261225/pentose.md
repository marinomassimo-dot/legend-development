# WOREE | A fall in RPIA could be adaptive, costly or incidental

26 December 2026 · Research comparison 17 · Aggregate public evidence

**Decision.** Preserve the direction of RPIA as an open question. The hippocampal signal survives several checks and merits an activity measurement. In a separate genetic model a decrease can be protective. This strengthens the case for testing G6PD dependence without promoting pyruvate plus AG1 (experimental probe) or trying to restore RPIA by default.

## Direct loss evidence

**Regional test.** [Wwox postnatal mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb), preprint PMID 42039528. Guide-associated Rpia in hippocampal glutamatergic nuclei was 0.704 and 0.705 relative to non-targeting and safe controls on five depth bands. Weight 100, 53 guide UMIs. In the remaining regions combined, weight 1,049 with 808 guide UMIs, results were 1.051 and 1.028. Wwox itself was less reduced there (0.929 and 0.923 versus 0.794 and 0.727). Effective perturbation strength, sampling and region remain entangled. No formal region interaction.

**Sensitivity.** Same source. Six of eight litter contrasts were lower against both controls using normalized counts. Every single-litter omission remained below 0.75. With detection the ratios were 0.761 and 0.713. With raw UMI per matched unit, 0.783 and 0.792. Among 840 other targets with all eight litters and weight 75–125, respectively 13, 9 and 48 were as low as Wwox on both comparators for normalized signal, detection and raw UMI. These reuse cells and controls and are not calibrated tests. After adding guide depth the ratios were 0.619 and 0.892 and one omission reached 1.006. See [review 16 gates](carbon_return_mosaic.tsv). The discovery was post hoc.

**Mouse transfer.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), PMID 33914858. Across P17 hippocampal excitatory gates Rpia was 0.578–0.685. [Syn hippocampal](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortical tissue](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) were 0.704 and 0.659. One study family. G6pdx in the state-matched excitatory comparison was 0.703 versus 1.226 and 1.103 in the mosaic, with only 26 and 16 mutant or guide UMIs. Taldo1 was close to one in both neuronal comparisons. The proposed protective machinery could differ across stages.

## Can developmental composition reverse the sign?

**Age challenge.** [H9 GSE118697](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE118697), PMID 36202854. In matched GAD and VGLUT gates month 1 versus month 5 RPIA was 3.08 and 2.19, PGD 1.77 and 1.85, TKT 0.82 and 0.60. Each age has two libraries. With additional glial and precursor exclusions RPIA remained higher at 2.00 and 2.56. Only 51 and 48 weighted profiles per library remained with these exclusions.

**Prediction challenge.** [WiBR3 GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881, had RPIA 1.359 and PGD 0.873 by CPM in four KO and two WT bulk organoid libraries. We forced the H9 age mixture to match the first value, then asked what the second could be. With two-library age means in each single gate, PGD must lie between 1.13 and 1.21 in GAD or 1.25 and 1.29 in VGLUT. Both miss even the highest PGD single omission (0.900). Allowing both gates to change their relative weight gives a much wider interval, 0.864–1.531, which contains 0.873. Reference-library choice further widens it. This is a retrospective compatibility check, with PGD already seen.

**Joint challenge.** We then required one mixture to reproduce RPIA, PGD, TKT, RPE and TALDO1 together. With the main gates no combination of the four age means or the eight individual profiles fits within a multiplicative factor of 1.10. After excluding possible glial and precursor admixture, the eight profiles can fit within 1.05 even at unchanged overall GAD and VGLUT shares. That witness assigns about 53% of KO and 5% of WT reference weight to one early VGLUT library. Such freedom can absorb technical variation. These are mathematical possibilities under an incomplete reference set. The weights do not estimate actual cell fractions or correct the human result. We cannot claim a conserved human decrease.

## The strongest reason to avoid a simple correction

**Protective counterexample.** [PMID 22040003](https://pmc.ncbi.nlm.nih.gov/articles/PMC3257417/), Methods and Fig. 4B. Two lines with neuron-directed rpi reduction showed whole-fly NADPH of 0.36 versus 0.25 for the driver control and 0.26–0.27 for the respective transgene controls in pmol/µg protein (three measurements per bar). In Fig. 7Q a separate adult photoreceptor comparison with polyglutamine toxicity improved intact ommatidia from 38% to 72–90%. Whole-fly NADPH cannot locate the source or establish the mediator in the eye.

**Conditional protection.** In the same study Fig. 5K–M, G6PD knockdown removed the protection of rpi reduction in the 108Q eye model and G6PD overexpression alone partially protected. The results referring to supplementary Fig. 4 report that transaldolase knockdown also suppressed rescue. The supplementary panel was not independently scored. These data support dependence in that model. They do not prove a specific carbon trajectory, mammalian transfer or benefit from further G6PD activation when PGD limits flux.

**Opposite cost.** [PMID 24970317](https://pubmed.ncbi.nlm.nih.gov/24970317/), abstract. Ribitol increased superoxide and antioxidant enzyme activity in a separate rat cortical study without inducing detectable protein or lipid oxidation. Metabolite exposure is distinct from partial Rpia reduction. Check polyols alongside the redox state if pentose handling is disturbed.

**Prediction.** If the decrease is protective, lower RPIA should coincide with preserved oxidative recycling, G6PD and TALDO1 dependence, rapid NADPH recovery and better repeat function. If it is costly, watch for a fall in ribose 5-phosphate availability, phosphoribosyl pyrophosphate (PRPP), de novo nucleotide formation or NAD⁺ salvage despite preserved NADPH. Either pattern could be secondary to developmental state. Measure carbon destination, PRPP, NAD⁺ and NADPH kinetics, absolute inhibitory function at fixed work and glutamate. Do not select AG1 on the basis of G6PD dependence alone. A required enzyme can have sufficient spare capacity.

## Reproduction

[Regional check](pentose_regions.tsv) · [Specificity](pentose_specificity.tsv) · [Age profiles](pentose_age.tsv) · [Conditional bounds](pentose_mix.tsv) · [Joint fits](pentose_joint.tsv) · [Feasible examples](pentose_witness.tsv). Use [review 15 aggregate inputs](cofactor_human.tsv), [mosaic pins](carbon_return.sha256), [shared solver](pooltransfer_hull.py) and [human cache](nrfwindow.md) from repository root.

```sh
python3 -B "$D/pentose.py" "$MOSAIC" "$AGE" "$OUT"
python3 -B "$D/pentose_mix.py" "$OUT"
python3 -B "$D/pentose_joint.py" "$OUT"
```

Single-gene bounds enumerate vertices at fixed RPIA and equal total mixture weights. Missing or zero inputs remain unresolved. Joint fits allow equal total weights with either fixed or free lineage shares. The witness indexes GAD first then VGLUT and within each, month 1 then month 5. Exclusions require a separating inequality. Solver timeouts remain undetermined. This comparison assumes commensurable within-gene folds across platforms and shared cell profiles, and omits many actual cell states. Fold tolerances are sensitivity choices. Targeted results and legends. Atlas RPIA at 91c76b10 offered no direct evidence.
