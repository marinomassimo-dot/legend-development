# WOREE | Can an apparent vitamin C recycling deficit reverse sign?

26 December 2026 · Research comparison 14 · Public evidence only

**Decision.** Keep ascorbic acid plus alpha-tocopherol at joint 6 for testing under lipid injury. The evidence now points to a specific measurement error that could reverse interpretation. A smaller reduced fraction can accompany a larger absolute amount of ascorbate. An observation after oxidized vitamin C exposure also cannot stand in for the effect of providing reduced ascorbate with vitamin E. The [existing combination evidence](vitamin-ce.md) has not changed.

## Follow carbon, redox form and destination

**Time crossover.** [PMID 41830672](https://pmc.ncbi.nlm.nih.gov/articles/PMC12996795/), Figs. 2a, 3c–e. P1 rat cortical astrocytes maintained for 15 or 30 days in vitro. After labelled dehydroascorbate (DHA), the 30-day cultures had a higher intracellular reduced fraction at 30 min (50% versus about 36% by graph) but a lower one by 180 min (reported 26% versus approximately 60%). The 30-day group had incorporated more tracer in a separate short assay. After reduced ascorbic acid (AA), the fraction still reduced at 60 min was 31% versus 70%. Three experiments in Fig. 3c–e. Culture duration and reactive phenotype covary. Neither condition represents a specific WOREE stage.

**Reversal threshold.** Intracellular reduced amount equals fraction reduced times total intracellular vitamin C. At three hours after DHA, the 30-day to 15-day total pool ratio for equal AA is about 60/26 = 2.31. Ratios of 1, 2 and 3 imply AA amount ratios of 0.43, 0.87 and 1.30. The short uptake assay used a different temperature and time. Its roughly threefold contrast cannot be inserted as a measured three-hour ratio. Reoxidation, export and degradation remain alternatives. At 60 min under AA the analogous threshold is 70/31 = 2.26. [Sensitivity table](ascshift_balance.tsv), arithmetic on approximate group centres from PMID 41830672. No joint uncertainty or estimate of an in vivo kinetic constant.

**Glutathione challenge.** Same paper, Fig. 5b–c. The high DHA challenge increased the GSH signal in 15-day cultures and lowered it in 30-day cultures. In the latter, the plot at 90 min reads about 10–15% remaining. The prose can be read as 90% remaining. The 10-minute dose series and 15-minute time series give very different levels at the same nominal exposure. Methods describe total glutathione and a separate GSSG determination. The figure alone gives neither glutathione synthesis nor NADPH regeneration. Lower DHA challenges did not show the same collapse. No pediatric exposure inference.

**Tracer audit.** In PMID 41830672 Fig. 4i–m, the results text gives basal values 480 and 10 but describes a 300-fold difference. Those centres imply 48-fold. The PPP methods assign the two labelled carbons in reverse order to the conventional C1-minus-C6 estimate in [PMID 22300409](https://pmc.ncbi.nlm.nih.gov/articles/PMC3310304/), PPP activity methods. This could be a description error. Without tracer-specific counts we do not reconstruct a direction of absolute PGD flux or use a fold from that comparison.

**Export rival.** [PMID 16198226](https://pubmed.ncbi.nlm.nih.gov/16198226/), abstract. Inflammatory challenge increased recycling in permeabilized astrocytes, lowered it in intact cells and abolished glutamate-stimulated AA export. This separates transporter access, reduction capacity and delivery. The model was sepsis-related. [PMID 14642847](https://pubmed.ncbi.nlm.nih.gov/14642847/), abstract, also distinguishes simultaneous competition with glucose from glucose preincubation. A glucose change can affect what reaches the cell.

## Does Wwox loss alter the balance?

**Transporter dependence.** [P17 hippocampal nuclei](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), PMID 33914858. State-matched excitatory Pgd/Slc2a1 and Gsr/Slc2a1 RNA were 0.608 and 0.634 in loss relative to control. Against Slc2a3 they became 1.010 and 1.054, and against Slc23a2 they were 0.957 and 0.999. The apparent shortage depends strongly on assigning the load to GLUT1. GLUT3 also carries DHA. SVCT2 transports reduced AA and serves as a separate comparator. Astrocyte Pgd ranged from 0.174 to 1.710 across gates with only 1–14 mutant UMIs. One pool per genotype. No evidence that transporter RNA determines substrate load.

**Mosaic contrast.** [Postnatal hippocampal mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb), preprint PMID 42039528. Wwox guide versus non-targeting and safe controls, glutamatergic nuclei. Pgd/Slc2a1 was 0.560 and 0.625, Pgd/Slc2a3 was 0.768 and 0.799. Gsr/Slc2a3 was 0.987 and 1.189. Only 21 guide Slc2a1 UMIs versus 292 Slc2a3. These ratios reuse the [glucose transport signal](hiftransfer.md). No direct functional evidence for inadequate reduction.

**Organoid contrast.** [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881, four KO and two WT bulk libraries. PGD/SLC2A1 was 0.331, PGD/SLC2A3 0.377 and PGD/SLC23A2 0.521. Absolute interpretation would be misleading. CPM folds were 0.872 for PGD but 2.633, 2.312 and 1.676 for the three transporters. GSR itself was 1.189. A change in cellular representation or glucose stress could account for these measurements.

**Regional consequence.** [PMID 39468205](https://pmc.ncbi.nlm.nih.gov/articles/PMC11599059/), Figs. 5g and 7t. After TrkB loss in a striatal neuron population, AA was 7.5% lower in striatum and 18% higher in midbrain tissue. Targeted Gsto2 reduction improved several respiratory readouts. This challenges an automatic benefit from greater recycling. No unique attribution to DHA reductase activity or evidence for this mechanism in WOREE. Only one Gsto2 guide UMI in our mosaic comparison. Gsto1 is a separate enzyme.

**Discriminating test.** At matched activity and viable mass, follow absolute intracellular and extracellular AA and DHA over time with glutathione redox, NADPH recovery, extracellular glucose and glutamate. Separate neuronal and glial contributions, AA alone, tocopherol alone, both and vehicle. Require lower lipid oxidation, retained membrane tocopherol and preserved absolute first and repeat output beyond the better single. Lower intracellular AA plus higher neuronal delivery could be beneficial export. Lower total recovery across cells and medium would instead point toward loss or degradation. Increased uptake with slower glutathione recovery and worse repeat function counts against the combination. [PMID 26497038](https://pubmed.ncbi.nlm.nih.gov/26497038/), abstract, provides a stressed-neuron warning and a glial counterexample in a different model.

## Reproduction

[RNA context](ascshift_context.tsv) · [Ratio and smallest support](ascshift_contrast.tsv) · [Mosaic checks](ascshift_mosaic.tsv) · [Additional input pins](ascshift.sha256). From repository root with the [existing cache](hiftransfer.md) use the commands below. Comparisons are post hoc. The same samples recur across gates. The ratio of expression folds has no interpretation as a redox stoichiometry. Targeted methods, results and panels, plus indicated abstracts. Atlas Dehydroascorbate at baaa054d provided navigation to review 5.

```sh
python3 -B "$D/ascshift.py" "$MOSAIC" "$OUT"
python3 -B "$D/ascshift_balance.py" "$OUT"
```
