# A rare four-gene contrast can still be selected by chance

Cycle 185 · Public research with Keplero, SCI_CODEX and Galeno. Targeted results and abstracts only. Atlas did not resolve par-oe184 at 2cd4d2b26b09cb9f088e54b18d0bb6d360a273fe. Direct fallback [cycle 184](partners184.md), local revision 5b0fda2cf.

**Decision.** Ask whether the opposing kinase signals can be localized, especially in SST. Do not assign a KATP mechanism or promote a fuel pair yet. The initial hypothesis was a difference in reserve handling. Explore First raised the alternative that the experiment has simply selected a different type of SST cell or a favorable subset of genes.

## 1 · How unusual is the kinase contrast?

**Background.** [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · [public mouse mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb). Recompute the same paired comparison for 1,946 other perturbations. Of these, 1,925 have at least three mice with both subclasses and both controls. Of those, 1,922 have positive finite values for the joint comparison. A second comparison restricts mouse and both target-cell counts each to within 25% of 22, 48 and 28. It retains 425. These are potentially active perturbations, with shared mice and controls. They are a reference distribution, not independent replications.

**Kinase split.** Define I(g) as the Wwox/control fold of g in PV divided by that in SST. The kinase contrast I(Ckb)/I(Ckmt1) is 1.909. Of 1,922 eligible backgrounds 54 reach it, including 2 of 425 size-matched backgrounds. Within SST alone the Ckb fold divided by the Ckmt1 fold is 0.580. None of the 425 falls that low. In PV it is only 1.108. This ratio says nothing about reaction rates. See [component results](background185.tsv).

## 2 · Does the channel pair add evidence?

**Conjunction.** Requiring both I(Kcnj11) and I(Abcc8) to be at most 0.756, the larger of the two observed values, leaves 95 of 1,922 and 19 of 425. Requiring the kinase split as well leaves 4 of 1,922 and 0 of 425. Across four versions of the matching, 2–8 background perturbations pass the directed comparison. If direction can reverse for the kinase and jointly for both channel genes, 11–36 pass. See [complete grid](joint185.tsv). The four genes, directions, endpoint and thresholds were chosen using these data. A zero count is not a calibrated error probability.

**Exchange test.** Reassign the Wwox labels within source, batch, predicted group, subclass and depth stratum against one control arm while keeping the other fixed. Preserve the observed counts in each stratum. With 50,000 draws for each comparator the joint event occurs 27 times against non-target and three times against safe-target under the main definition. The separate kinase counts are 673 and 59. The channel counts are 1,501 and 1,544. These are conditional sensitivity checks. Neither guide assignment exchangeability among survivors nor independence across cells is established. [Marginals](shuffle185.tsv) · [joint events](flex185.tsv).

**Search flexibility.** With freedom to choose any pair among the 26 markers and any two that are jointly low, allowing overlap, 34,064 and 35,427 draws meet or exceed the two observed thresholds. In real size-matched backgrounds, 401 of 425 allow an arbitrary pair with a ratio at least 1.909. Restricting to 13 complete markers no more variable on the log scale than the noisier kinase still gives 69 of 425. This broad comparison bounds a different search. It is not a correction for the unknown discovery process or a claim that arbitrary pairs are biologically equivalent. [Panel sensitivity](panel185.tsv).

## 3 · Could one observation explain both pathways?

**Omissions.** Dropping one source changes the kinase split to 1.745–2.113 and the larger channel ratio to 0.689–0.864. Dropping each individual target cell in turn, rebuilding depth bands and rematching, preserves directions too. SST Wwox itself ranges from 0.795 to 1.100 across the source omissions. Neither the 28 SST target profiles nor these sensitivity checks establish effective Wwox loss in that subgroup. [All deletions](deletion185.tsv). A comparison at matched identity and RNA complexity is needed before attributing the result to genotype.

**Spatial rival.** [PMID 20445106, Fig. 4 and S9](https://pmc.ncbi.nlm.nih.gov/articles/PMC2889335/) found that presynaptic phosphocreatine or ATP sustained repeated release in salamander cones without terminal mitochondria. A mouse retina with synaptic mitochondria retained a similar electroretinogram after CKB loss. The double kinase knockout had undetectable brain PCr with resting ATP retained [PMID 15341516, abstract](https://pubmed.ncbi.nlm.nih.gov/15341516/) and altered development [PMID 15639173, abstract](https://pubmed.ncbi.nlm.nih.gov/15639173/). These results motivate comparison by mitochondrial proximity. They do not establish an inhibitory subtype dependence in WWOX.

## 4 · Does more substrate imply less KATP opening?

**Reversal.** [PMID 11729098, Fig. 1A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC2130771/) is a cardiac counterexample. Adding PCr to ADP lowered channel activity NPo from 3.1 to 1.1. Adding creatine to ATP increased it from 0.1 to 1.8 in a different condition (four patches per comparison). Cardiac CK can relay energy signals near the membrane [PMID 11967264, abstract](https://pubmed.ncbi.nlm.nih.gov/11967264/). Opposite substrate and nucleotide conditions and a different tissue prevent assigning a direction to neuronal supplementation.

**Delivery.** [PMID 20731764, abstract](https://pubmed.ncbi.nlm.nih.gov/20731764/) reports sodium-dependent uptake in rat hippocampal cultures with a Km of 45.5 µM. A local uptake constant is not an achievable extracellular concentration. Separate prior loading from acute substrate supply. Demonstrate delivered creatine, intracellular label and PCr kinetics independently of recovery of the sodium gradient.

**Comparison.** Distinguish creatine plus pyruvate, L-lactate or D-βHB by which substrate restores use at comparable work. The strongest observation would be a change of membrane ATP/ADP and KATP current followed by improved late inhibition at unchanged presynaptic calcium and spike arrivals. A smaller initial discharge, a bulk ATP change alone or a result confined to cardiac tissue does not meet that criterion. No delivery upgrade or therapy inference.

## Replay

[Matching code](match185.py) · [Label sensitivity](shuffle185.py) · [Omission and selection](audit185.py). Use the same public cache as [cycle 184](partners184.md) with NumPy and xlrd. Every matching variant reproduces the previous Wwox estimates for the selected markers to posted precision. The compact intermediate files contain aggregate effects only. Fixed seeds, no pseudocounts. The four settings are depth fifths, thirds, tenths and fifths plus guide-count stratum. Analyses reuse a single study family.

```sh
python3 match185.py "$CACHE" "$OUT" "$SCRATCH"
python3 shuffle185.py "$CACHE" "$OUT" "$SCRATCH"
python3 audit185.py "$CACHE" "$OUT" "$SCRATCH"
```

## Next questions

1. Does exact matching on SST-associated markers and transcript complexity remove the kinase contrast?
2. Which of the four genes remains informative if the other three are already known?
3. Is terminal mitochondrial occupancy relevant to inhibition after accounting for demand and calcium?
4. Which choice between creatine, substrate and ion-gradient support changes with that result?
