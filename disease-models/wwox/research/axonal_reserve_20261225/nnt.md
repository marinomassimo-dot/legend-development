# WOREE | Can the mitochondrial NADP pool keep up with NADPH recycling?

26 December 2026 · Research review 10 · [IDH1](idh1.md) · [GCL and ATP](gclreserve.md) · [Combination review](../resilience_combinations/README.md)

**Decision.** Separate the amount of NADP(H) that mitochondria can hold from the speed at which they reduce NADP⁺ to NADPH. Keep nicotinamide plus pyruvate as a first research comparison for energy recovery with demonstrable substrate use. Its ability to restore antioxidant reserve remains unresolved. Additional NAD⁺ can fail to expand the pool if NADK2 is limiting. More NNT could recycle a smaller pool or, under different energetic conditions, draw it down. No WWOX flux, combination response or clinical benefit was measured here.

## Two models point to a balance worth testing

**Hippocampal contrast.** In the [postnatal mouse mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb), preprint PMID 42039528, Wwox-targeted glutamatergic hippocampal nuclei have Nnt/Nadk2 RNA 1.869 times the non-targeting reference and 2.242 times the safe-targeting reference. The components were 1.331/1.344 for Nnt and 0.712/0.599 for Nadk2. The ratio compares matched means per gene. It does not require both to be detected in a nucleus. 117 guide nuclei entered matching, 101 remained, equivalent weight 100 from 40 animals across eight litters. Nnt contributed 116 UMIs, Nadk2 37. The same contrast across other glutamatergic populations was only 1.091/1.043, with less Wwox reduction. [Regions](nnt_regions.tsv) · [Litter sensitivity](idh1_influence.tsv)

**How unusual.** Two of 840 other perturbations with comparable coverage reached both Nnt/Nadk2 contrasts, also two using summed counts and seven using detection. By comparison, 158 reached both Nnt/Idh2 contrasts on normalized abundance. This is post hoc, with a shared control population and an unknown search denominator across research cycles. The counts are neither probabilities nor independent replications. [Specificity](nnt_specificity.tsv)

**Fragility.** Nnt remained directionally higher across nine matching designs, but fell to 1.027 against the safe reference after accounting for mitochondrial read fraction. Nadk2 reached 1.036 with 20 depth bands and 0.947 against non-targeting after guide depth matching. These change the supported cells as well as the adjustment. [Sensitivity](nnt_robust.tsv)

**Human transfer.** In week 15 [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881, the geometric bulk KO/WT fold for the within-library NNT/NADK2 ratio was 1.675, or 1.578–1.834 omitting one library. All four KO libraries exceeded both retained controls. Of 15 assignments of two controls, one reached that absolute log contrast. NADK2 alone also separated all eight comparisons. NNT alone did not. NADK2 fell to 0.694 on CPM but was 0.999 against SYN1, SNAP25, SYT1 and MAP2. Reference choice and a changed cell mixture are serious rivals. This human tissue model is one cell background with two WT exclusions, and differs from the later targeted mosaic. [Human comparisons](nnt_human.tsv) · [Reference sensitivity](idh1_transfer.tsv)

## A failed replication opportunity

**Annotation audit.** In P17 [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), PMID 33914858, both deposited Nnt identifiers together contain one UMI in 3,182 control nuclei and zero in 2,920 S-KO nuclei. Excitatory strata were empty for this readout. The shorter model ENSMUST00000223268.1 has no 31- or 75-base window exclusive to its identifier against the other Nnt models in the GRCm38 release 92 cDNA reference. This does not diagnose read rejection in the nuclear pipeline. [Features](nnt_nuclei.tsv) · [Window audit](nnt_annotation.tsv)

**Tissue conflict.** The same annotation used to inspect bulk RNA provides no complete start-to-stop ORF longer than 835 residues in the six models, against 1,086 residues in reviewed mouse [UniProt Q61941](https://www.uniprot.org/uniprotkb/Q61941/entry). Estimated total Nnt TPM in the Syn hippocampus and cortex was lower, centred folds 0.688 and 0.666. Reads supporting shared sequence can be real even when isoform assignment is ambiguous. Neither the direction nor the reference establishes intact protein. [Series](nnt_arms.tsv) · [Gene sums](astrostate_tissue.tsv) · [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) · [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682)

**Strain check.** The C57BL/6J five-exon deletion can eliminate NNT protein ([PMID 16804088](https://pubmed.ncbi.nlm.nih.gov/16804088/), abstract). Assigning it to the mosaic from the imaging strain would be wrong. [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), animal and injection methods, distinguishes C57BL/6J imaging from the Cas9 cross used for sequencing. Verify actual Nnt alleles, protein and activity by preparation. No allelic inference from the reference sequence alone.

## What could reverse the interpretation?

**Substrate dependence.** Isolated rat brain mitochondria removed peroxide at 3.6 without substrates and 19.8 nmol/min with malate and glutamate. With those substrates plus palmitoyl-CoA the rate was 2.6. The inhibitor is imperfect. In N27 cells an approximately 75% activity reduction coincided with roughly 25% lower NADPH ([PMID 24722990](https://pmc.ncbi.nlm.nih.gov/articles/PMC4140916/), Table 1 and Figs. 3–4). This does not demonstrate pyruvate efficacy. In congenic mouse brain mitochondria, impaired detoxification depended on substrate context and age, with lower NNT activity in synaptic than nonsynaptic fractions ([PMID 30281804](https://pubmed.ncbi.nlm.nih.gov/30281804/), abstract).

**Contrary direction.** Under cardiac pressure overload reverse NNT used reducing power to support NADH at the expense of antioxidant capacity ([PMID 26256392](https://pubmed.ncbi.nlm.nih.gov/26256392/), abstract). This is an alternative to challenge in neurons. Postnatal hypoxia–ischemia caused less injury but more oxidative DNA damage in C57BL/6J than C57BL/6N mice, with other genetic and physiological differences ([PMID 27620649](https://pubmed.ncbi.nlm.nih.gov/27620649/), abstract). Neither assigns a benefit to reversing or blocking neuronal NNT.

**Pool test.** At matched initial recruitment, cumulative work and viable mass, compare absolute mitochondrial NADP⁺ plus NADPH, their reduced fraction, NADH, pH, membrane potential and ATP/ADP across two demands. Check GSH recycling separately from synthesis, peroxide removal and the next inhibitory response. Retain glucose and compare vehicle, each constituent and the pair. Measure uptake, oxidation and dependence on NADK2 versus NNT.

| Result with verified target engagement | Next decision |
|---|---|
| Small absolute pool with preserved reduction fraction, selectively restored with NADK2 function | Investigate limited pool formation before adding more substrate |
| Normal pool with slower reduction following a burst, sensitive to NNT function or substrate availability | Investigate recycling and compare IDH2 redundancy |
| NADH is preserved at the expense of NADPH during depolarization | Require directional flux and dependence on NNT before assigning reversal |
| NADPH improves while inhibition weakens, or only because activity falls | Reject useful functional recovery |
| Same recovery in matched loss and control despite the RNA contrast | Close the proposed bottleneck under that demand |

## Reproduction and scope

[Public cache](pgd.md) and [input hashes](idh1.sha256). From the replay root run `python3 -B "$D/nnt.py" "$MOSAIC" "$OUT"` and `python3 -B "$D/nnt_human.py" "$OUT"` using this directory as D. [Mouse code](nnt.py) · [Human code](nnt_human.py). Mosaic eligibility requires all eight litters and shared weight 75–125. The weighted cell comparison uses 10,000-scaled counts, whereas the detected and count comparisons replace that quantity at fixed weights. All conditional summaries reuse their original sample families. Literature checks cover the indicated passages or abstracts. Atlas topic NADK2 at 511cebaf was a navigation aid.
