# WOREE | Two thiamine-dependent routes to a slower recovery

26 December 2026 · Research comparison 15 · Public evidence only

**Decision.** Add thiamine plus pyruvate as a conditional substrate and cofactor comparison at joint 13. Keep thiamine plus biotin on hold. The case for checking active cofactor distribution is stronger than the case for changing either vitamin. No WWOX-specific thiamine deficiency or combination response has been established.

**Why check this.** The previous [PDH analysis](pdp.md) raised a possibility that dephosphorylation might leave oxidation impaired. TPK1 forms thiamine diphosphate (ThDP, also called TPP). SLC25A19 supplies mitochondria with this cofactor. A cellular supply limitation could affect both cytosolic transketolase (TKT) and mitochondrial enzymes. A mitochondrial import limitation could spare cytosolic TKT. A change in the nonoxidative pentose pathway could affect substrate recycling for oxidative NADPH production. TKT itself does not produce NADPH. The direction matters because carbon may also be used for biosynthesis.

## Two mouse comparisons point to different steps

**Mosaic.** [Postnatal hippocampal glutamatergic nuclei](https://cells.ucsc.edu/?ds=whole-brain-perturb), preprint PMID 42039528. Wwox guides versus non-targeting and safe controls on five depth bins had Tpk1 at 0.538 and 0.559. Ten guide UMIs, overlap weight 100 and eight litters. Single-litter ranges 0.346–0.670 and 0.350–0.657. With an additional guide-depth match, only seven guide UMIs remained. Slc25a19 was 1.174 and 1.175 in the main comparison and Tkt 1.107 and 0.963. A generalized decrease in the entire pathway fits poorly.

**Specificity.** Same mosaic. Among 843 other targets with overlap weight 75–125 and at least six litters, 46 had Tpk1 equally low or lower against both references, 16 by detection and 25 by Tpk1/Slc25a19. The two references share guide nuclei. These post hoc counts include perturbations with potential biology, shared controls and unequal detection. They are descriptive and cannot supply a probability of causation. The low numerator remains the dominant limitation.

**Opposite distribution.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), PMID 33914858. P17 S-KO hippocampal excitatory nuclei across three gates had Slc25a19 at 0.659–0.769 and Tkt at 0.635–0.778. Tpk1 varied from 0.789 to 1.112. In the state comparison the mutant support had 84, 107 and 290 respective UMIs. Ogdh was 1.039. Inhibitory nuclei had only five mutant Slc25a19 and five Tkt UMIs in the pattern gate. No neuronal class ranking follows. One pool per genotype.

**Regional scope.** Same study family, PMID 33914858. Coding-centred [Syn hippocampal tissue](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) had Slc25a19 at 0.776 and Tkt at 0.714. [Syn cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) had 1.008 and 0.906. The corresponding Tpk1 comparison is unavailable with this transcript filter. Concordance between the hippocampal measurements is useful localization within one study family.

**Human check.** [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881, four KO and two WT organoids from WiBR3. TKT 0.781 by CPM (0.759–0.821 after single omissions), SLC25A19 0.868 and TPK1 0.952. All three are higher relative to the geometric mean of SYN1, SNAP25, SYT1 and MAP2 at 1.124, 1.248 and 1.370. Relative TKT/PGD is 0.895 across these libraries. The maturity and cell mixture challenge remains substantial. SLC19A3 CPM was higher here and almost undetected in the mouse guide group. Neither is evidence for reduced transport into the brain.

## Counterexamples and causal probes from other models

**Matrix isolation.** [PMID 17035501](https://pmc.ncbi.nlm.nih.gov/articles/PMC1595310/), Table 1 and Fig. 7A,C. In Slc25a19-null mouse embryonic fibroblasts, mitochondrial ThDP fell below detection while postmitochondrial ThDP rose from 2.75 to 6.88 ng/mg total protein. Adding active cofactor directly to enzyme assays restored PDH and alpha-ketoglutarate dehydrogenase activity. This bypasses transport during the assay. A normal whole-cell pool or successful lysate rescue cannot establish rescue of living neurons.

**Developmental readout.** [PMID 28706281](https://pmc.ncbi.nlm.nih.gov/articles/PMC5509691/), Figs. 2D and 3. In primary hippocampal neurons, Tpk1 knockdown reduced normalized total dendritic length to 0.62 and TPK1 expression restored it to 1.00. Slc25a19 knockdown also impaired dendritic growth at later time points. Genetic rescue is distinct from vitamin replacement or recovery from a burst of activity.

**Redox separation.** [PMID 19686241](https://pubmed.ncbi.nlm.nih.gov/19686241/), abstract. In dietary thiamine deficiency, mouse cortical and hippocampal transketolase activity declined. At day 14 hippocampal NADPH was lower. PDH, alpha-ketoglutarate dehydrogenase and G6PD did not show a significant activity change. This challenges an obligatory PDH-first model. It does not show PGD flux or prove TKT mediated the entire NADPH effect. [PMID 3139833](https://pubmed.ncbi.nlm.nih.gov/3139833/), abstract, also reports no significant change in rat brain total PDH activity in a different deficiency model.

**Reverse causation.** [PMID 30008376](https://pubmed.ncbi.nlm.nih.gov/30008376/), abstract. In thiamine-deficient primary mouse astrocytes PDH activity fell, pyruvate accumulated and limiting its accumulation attenuated HIF-1α stabilization. Thus a HIF-like response could follow poor pyruvate use. This is separate from direct [Wwox regulation of HIF](hiftransfer.md). No evidence that adding pyruvate has this effect in WWOX neurons.

**Biotin comparison.** [PMID 34586830](https://pubmed.ncbi.nlm.nih.gov/34586830/), abstract. In Huntington disease mice with a measured striatal TPP problem the pair prevented TPP deficiency and attenuated motor and anatomical abnormalities. [PMID 26095097](https://pubmed.ncbi.nlm.nih.gov/26095097/), abstract, an open comparison in a distinct genetic thiamine transporter disorder with ten participants per group, reported faster crisis recovery (two versus three days), without demonstrated longer-term superiority over thiamine alone on recurrence, dystonia or imaging. No extrapolation to WOREE or equivalence claim.

## What changes a compound decision

**Partner test.** Measure cell-specific and mitochondrial ThDP alongside TKT, active and fully dephosphorylated PDH, alpha-ketoglutarate dehydrogenase, lipoylation and substrate uptake. Measure baseline enzyme activity before adding saturating cofactor. High cytosolic ThDP with low matrix ThDP argues for import failure. If cytosolic TKT alone is impaired, measure nonoxidative carbon return, nucleotide synthesis, oxidative pathway flux and NADPH recovery before prioritizing extra substrate. If both compartments are low, require that extracellular thiamine actually raises the missing intracellular pool. A low transcript is insufficient.

Only if cofactor restoration leaves a substrate limitation should pyruvate be tested for increment. Use vehicle, each component and the pair at fixed glucose and equal delivered work. Require greater neuronal oxidation and recovery of ATP/ADP, PCr and second-train inhibition than the better single without extra glutamate, lactate accumulation or pathological activity. If thiamine alone restores the response, pyruvate has no established added value. Reopen biotin only with evidence for an additional biotin-sensitive defect. No clinical recommendation.

## Reproduction

[RNA context](cofactor_context.tsv) · [Mosaic](cofactor_mosaic.tsv) · [Contrasts](cofactor_contrast.tsv) · [Specificity](cofactor_specificity.tsv) · [Human references](cofactor_human.tsv). Use the [same public inputs](pgd.md), [target hashes](cofactor.sha256), [shared reader](ascshift.py) and [specificity comparison](specificity.py) from the repository root.

```sh
python3 -B "$D/cofactor.py" "$MOSAIC" "$OUT"
python3 -B "$D/cofactor_recheck.py" "$MOSAIC" "$OUT"
```

Exploratory aggregate analyses with shared sources. No selection by clinical outcome. Atlas TPK1 at baaa054d offered no direct evidence. Targeted results, figure captions and indicated abstracts only.
