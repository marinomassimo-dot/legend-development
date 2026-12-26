# WOREE | Does PDH reactivate in the right cell?

26 December 2026 · Research comparison 13 · Public evidence only

**Decision.** Weaken the assumption that pyruvate plus dichloroacetate (DCA, prescription drug) would restore neuronal oxidation in WOREE. Retain the pair at joint research priority 6 because it has external component comparisons. The unresolved trade-off is that increasing pyruvate oxidation in glia could reduce lactate available to neurons. Supplied pyruvate might replace that fuel only if neuronal entry and downstream oxidation work. The separate [injury outcomes and safety limitations](hiftransfer.md) still apply.

## A lower phosphatase to substrate ratio has several explanations

PDP1 helps reactivate the pyruvate dehydrogenase complex by removing inhibitory phosphate. We tested the concern raised in [review 12](hiftransfer.md) against competing denominators, kinase expression, developmental state and cellular location. All RNA folds below are loss over control unless specified. Measurements from repeated gates and omissions share biological material.

**Excitatory comparison.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), PMID 33914858. Across three P17 hippocampal excitatory selections, Pdp1 was 0.675–0.719, Pdp1/Pdha1 0.438–0.619 and Pdp1 relative to the geometric mean of Pdhb, Dlat, Dld and Pdhx was 0.559–0.625. The state-matched gate contains 134 control and 80 loss Pdp1 UMIs before weighting. Mcu and Mpc1 were 0.741 and 0.586. Each is a separate possible limit on the response to activity. No measurement of matrix calcium, transport, enzyme assembly or phosphorylation. One pooled matrix per genotype.

**Tissue challenge.** Same study family, PMID 33914858. Relative to Pdha1, coding-centred Pdp1 was 1.178 in [Syn hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and 0.695 in [Syn cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682). P17 astrocyte and inhibitory gates had only six and two mutant Pdp1 UMIs in the pattern comparison. An excitatory finding cannot identify the limiting step for interneurons.

**Kinase counterweight.** [Postnatal mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb), preprint PMID 42039528. Wwox-targeted hippocampal glutamatergic nuclei against non-targeting and safe controls on five depth bins showed Pdp1 at 0.836 and 0.889, 89 guide UMIs, eight litters. All single-litter omissions were below one on this support. With ten bins this was 0.981 and 0.933 and omissions could cross one. Pdk2 also fell to 0.764 and 0.812 on five bins, leaving Pdp1/Pdk2 about 1.09. Mcu and Mpc1 were near one. Coordinated decreases could leave net phosphorylation unchanged. RNA ratios cannot calculate net activity or the speed of reactivation.

**Denominator challenge.** [Human WWOX-deficient organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881, four KO and two WT libraries in one background. PDP1 was 0.934 by CPM and PDHA1 2.023. Their ratio was 0.462 (single omissions 0.409–0.521). Against all five complex genes the estimate was 0.808, against the four excluding PDHA1 it was 0.929 (0.887–0.962). PDPR/PDP1 was 1.772. PDPR protein binding and phosphatase activity remain unmeasured.

**Local reference.** In these same libraries PDHA1 and PDK3 were higher in all eight cross-group library pairs. Other measured protein-coding genes assigned to their respective cytobands had median folds of 0.857 (nine) and 0.995 (twelve). A uniform regional rise fits poorly. This small, post hoc check cannot resolve cell composition, allelic expression or gene-specific dosage. [Developmental controls](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE118697), PMID 36202854, were separate H9 cultures. Month 1 over month 5 for PDP1 was 1.028 in GAD and 0.813 in VGLUT gates. Under strict exclusions only 7 and 16 matched profiles per library remained. No maturity correction is imposed.

## The failure could move between cells

**Dephosphorylation challenge.** [PMID 20544852](https://pmc.ncbi.nlm.nih.gov/articles/PMC2915787/), rat cortical cultures, Figs. 2D and 5A–C. Despite more PDP1 in astrocytes, forced dephosphorylation with recombinant PDP1 increased PDC activity by over 300% in astrocyte lysates and about 25% in neuronal lysates. Neurons already had higher specific activity. The in vitro headroom differs sharply even with the same biochemical intervention. This does not assign a ceiling to developing Wwox neurons.

**Cost to glia and neurons.** In Figs. 4B–D of the same study (PMID 20544852), DCA lowered astrocyte lactate production and showed neuronal toxicity in the range effective for PDK inhibition in that culture system. No equivalent exposure or toxicity in WOREE can be inferred.

**Calcium alternative.** [PMID 27909264](https://pmc.ncbi.nlm.nih.gov/articles/PMC5536808/), Figs. 5–6. Global MCU-null mouse cortical neurons had about threefold total PDH phosphorylation, similar basal oxygen consumption and lower spare respiratory capacity. Stimulation could still reduce phosphorylation. This extreme model separates reserve from resting respiration and leaves parallel routes open.

**Functional warning.** [PMID 30809587](https://pmc.ncbi.nlm.nih.gov/articles/PMC6390195/), Figs. 2–4. In mice, DCA lowered brain PDH phosphorylation. Exposure during training worsened spatial acquisition, including path length, with no detected difference in speed (P = 0.11). A separate retrieval comparison did not show the same effect. This result opposes using dephosphorylation alone as a success endpoint. It does not isolate a lactate mechanism.

**Conditional replacement.** [PMID 31286064](https://pmc.ncbi.nlm.nih.gov/articles/PMC6606643/), Fig. 2a–e. Pyruvate rescued memory after hippocampal MCT1 or MCT4 knockdown in rats. The rescue failed after MCT2 knockdown. These experiments tested substrate replacement and memory. No DCA combination or WWOX loss was tested.

**Decision test.** Resolve substrate delivery and regulation in parallel. Compare glucose held constant with vehicle, each component and the pair. Check extracellular lactate, neuronal labelled pyruvate entry, mitochondrial uptake, site-specific phospho/total PDH relaxation and active versus fully dephosphorylated PDC. Follow actual oxidation, ATP/ADP, PCr and inhibitory output after equivalent spike work. If fully activated activity stays low, examine complex amount, thiamine diphosphate and lipoylation before invoking kinase excess. If only glial oxidation improves while neuronal substrate supply or second-train inhibition deteriorates, reject the pair. If neuronal uptake is intact and supplied pyruvate offsets a measured fall in glial supply, ask whether the pair still beats pyruvate alone. Faster phosphorylation reversal without better flux and function fails.

## Reproduction and scope

[Context](pdp_context.tsv) · [Ratios](pdp_ratios.tsv) · [Mosaic](pdp_mosaic.tsv) · [Organoids](pdp_organoid.tsv) · [Bands](pdp_bands.tsv) · [Opposing controls](pdp_compete.tsv) · [Age](pdp_age.tsv).

Use the public inputs and gates of [review 12](hiftransfer.md), [review 6](nrfwindow.md) and [input hashes](pdp.sha256). From repository root with D pointing here, run the two commands in order.

```sh
python3 -B "$D/pdp.py" "$MOSAIC" "$AGE" "$OUT"
python3 -B "$D/pdp_check.py" "$OUT"
```

[Band definitions](pdp_check.py) use exact HGNC protein-coding locations from the 22 October 2026 snapshot (SHA256 72bfe0c05800163c040a2cf663c70501f9ac9236469fbd0b552f2cd37a4d7f67). Only positive counts across libraries were eligible. Shared observations and exploratory contrasts. Targeted results and figure legends. Atlas PDP1 at a99eb252 offered no direct evidence. No clinical inference.
