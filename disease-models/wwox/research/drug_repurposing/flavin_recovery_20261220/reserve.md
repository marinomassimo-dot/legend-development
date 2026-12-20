# Creatine, phosphocreatine and sustained responses in WWOX loss

20 December 2026 · [Bulk estimates](reserve_bulk.tsv) · [Nuclear estimates](reserve_nuclei.tsv) · [Targeted checks](reserve.py)

**Decision.** Keep an explicit hypothesis in the Atlas. During quiet intervals, impaired phosphocreatine (PCr) availability or transfer could leave a network able to respond once but less able to sustain subsequent responses. The public WWOX evidence reviewed does not establish either the energetic defect or that particular response pattern. This question concerns ongoing demand outside discharges. Myelination and seizure peaks are separate endpoints.

## Where the WWOX data end

**Tissue and stage.** Mean knockout minus reference log₂(1 + abundance). Units are CPM for [week-15 human cerebral organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) and summed transcript TPM for mouse [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) and [hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681). Counts are libraries. Values across species should only be compared descriptively.

| Context | Reference / KO | GAMT | GATM | SLC6A8 | CKMT1 combined | CKB |
|---|---:|---:|---:|---:|---:|---:|
| Human, WiBR3 background | 2 / 4 | −0.39 | +0.89 | +0.35 | −0.30 | −0.36 |
| P17 neuronal deletion, cortex | 4 / 3 | −1.04 | −0.78 | −0.40 | −0.11 | −0.31 |
| P17 neuronal deletion, hippocampus | 2 / 3 | −1.47 | −0.28 | −0.46 | −0.92 | −0.62 |
| P17 Nestin deletion, hippocampus | 2 / 2 | −1.63 | −1.33 | −0.86 | −0.83 | −0.68 |
| P17 global null, hippocampus | 3 / 2 | −1.08 | −0.33 | −0.40 | −0.57 | −0.44 |

GATM supplies guanidinoacetate (GAA), GAMT converts GAA to creatine and SLC6A8 supports uptake. The divergent human GATM and SLC6A8 signals weaken a uniform shortage model. The human GATM estimate is particularly sensitive to low counts. [Oligodendrocyte synthesis in other systems, PMID 34418357](https://pubmed.ncbi.nlm.nih.gov/34418357/) and the [previous Gamt decomposition](../continuous_compounds/creatine/README.md) make a cell mixture explanation credible. Changes in cell proportions accounted for about half of the fall in that marker-assigned mouse analysis.

Relative to a five-gene neuronal panel, human GAMT, CKMT1 and CKB shift to +0.016, +0.106 and +0.048. With a second, synapse-enriched panel they remain −0.309, −0.219 and −0.277. Neither reference measures equal maturation. Mouse cortical Ckmt1 crosses zero under a single omission. The hippocampal comparison is more consistent within these data.

**Supplement check.** [Repudi et al., PMID 33914858, supplementary workbooks](https://doi.org/10.1093/brain/awab174) reuse the mouse groups above. File012 row 10858 combines neuronal deletion cortex and hippocampus (6 vs 6 total), with a single Ckmt1 log₂ fold change of −0.12 and adjusted P = 0.764. File013 row 2524 combines three hippocampal deletion models (7 vs 7 total), with −0.44 and adjusted P = 0.0202. Neither statistic estimates neuronal deletion hippocampus alone. The neuronal deletion hippocampus columns recur across both workbooks. Do not count the workbooks as replications.

Recomputing mean log₂(1 + normalized count) differences within the tissue and genotype labels in columns O–Z of File012 and O–AB of File013 gives the following descriptive check. These are separate from the fitted statistics and from TPM. Compare directions within a column definition.

| Transcript and workbook rows | File012 neuronal cortex | File012 neuronal hippocampus | File013 neuronal hippocampus | File013 Nestin hippocampus | File013 null hippocampus |
|---|---:|---:|---:|---:|---:|
| Gamt, 114 / 161 | −0.819 | −1.154 | −1.133 | −1.481 | −0.946 |
| Gatm, 8148 / 7323 | −0.692 | +0.108 | +0.130 | −1.170 | −0.101 |
| Slc6a8, 11107 / 5928 | −0.157 | −0.055 | −0.032 | −0.601 | −0.174 |
| Ckmt1, 10858 / 2524 | +0.143 | −0.520 | −0.497 | −0.559 | −0.334 |
| Ckb, 11879 / 6498 | −0.058 | −0.207 | −0.184 | −0.409 | −0.196 |
| Gpd2, 2177 / 15960 | −0.547 | −0.426 | −0.403 | +0.307 | −0.032 |

Cortical Ckmt1 and neuronal hippocampal Gatm reverse compared with TPM. The hippocampal Ckmt1 decrease survives this comparison across models. Hippocampal Gpd2 differs by deletion model. Its pooled File013 estimate (−0.03, adjusted P = 0.929) cannot settle a neuronal effect. These data nominate the hippocampus for a functional check. They provide no CK protein or reserve measurement.

**Two loci, one protein.** [CKMT1A](https://www.ncbi.nlm.nih.gov/gene/548596) and [CKMT1B](https://www.ncbi.nlm.nih.gov/gene/1159) encode the same ubiquitous mitochondrial creatine kinase. Sum the human abundance estimates before transformation. The mouse comparison uses Ckmt1. Across four full coding models in [Ensembl release 99](https://ftp.ensembl.org/pub/release-99/fasta/homo_sapiens/cdna/), 417 residues match and the coding sequences differ only at bases 1056 and 1086. Of 1,166 possible fully coding 86-base windows, 116 cover at least one difference, 56 both. This geometry cannot estimate actual assignment rates. Ends can carry additional information.

In [six single-end runs](https://www.ebi.ac.uk/ena/browser/view/PRJNA657175), a separate read check used pairs of transcriptome-discriminating 31-mers at least eight starts apart on either orientation. The KO shift in mean within-library log₂(A/B) was −0.197 for coding support and +0.189 for 3′ untranslated support. Both coding hits may depend on one base. Transcript ends, annotation and coverage can affect allocation. Counting A and B separately would overstate replication. This sensitivity reuses the same six libraries. The submitted estimates and the coding-window calculation below are sufficient to retain only a family-level interpretation.

**Cell-type check.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), P17 neuronal deletion, hippocampus, one aggregate per arm. In marker-assigned excitatory nuclei, Ckmt1 falls while Ckb rises in all four sensitivity analyses. Slc6a8 rises (+0.356 primary) and Gamt has only 31 and 19 UMIs. Neither the tissue Gamt drop nor the tissue Ckb drop can be assigned uniformly to these cells.

| Excitatory subset | Ckmt1 | Ckb | Ckmt1 minus Ckb | Ckmt1 minus mitochondrial panel |
|---|---:|---:|---:|---:|
| Depth and detected class markers | −0.308 | +0.361 | −0.669 | −0.350 |
| Finer depth bins | −0.264 | +0.369 | −0.632 | −0.307 |
| Depth alone | −0.309 | +0.360 | −0.670 | −0.338 |
| At least two class markers | −0.145 | +0.310 | −0.455 | −0.247 |

The mitochondrial panel is exploratory. Under the stricter marker rule Ckmt1 is only 0.024 log units below the median of similar transcripts, with 1,144 of 2,421 falling at least as far. Ckb is 0.394 above its matched median, with 65 of 1,000 rising as far. Matching on both arms instead gives 1,085/2,405 and 73/853. These are descriptive backgrounds, not tests of significance. The cytosolic shift is the more distinctive observation. Compensation, nuclear RNA handling and redistribution of subtypes remain possible. Inhibitory Ckmt1 reverses from +0.559 to −0.145 under the stricter rule. Astrocytes have only 13 and 18 Ckmt1 UMIs in the primary comparison. These analyses reuse two pools and provide no estimate of between-animal variance.

## Physiology and contrary evidence

**WWOX recordings.** [Repudi et al., PMID 34747138, Fig. 3A–B and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC8649866/) recorded spontaneous cortical firing at P18–21. The authors describe cell-attached recordings starting after a spike. PCr in the pipette establishes neither cytosolic replacement nor endogenous PCr. [Steinberg et al., PMID 34268881, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/) measured spontaneous field spectra at week seven. These cannot define the fraction of cells recruited by a first stimulus. [Breton et al., PMID 34634460, Fig. 6 and supplementary response analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) found enhanced pyramidal firing during current steps. This challenges general failure to fire and leaves persistence after matched recruitment unresolved. No matched WWOX measurement of CK protein, enzyme activity, resting exchange and response persistence was located.

| Transfer evidence | What it distinguishes |
|---|---|
| [Mouse B-CK deletion, PMID 12059977, abstract](https://pubmed.ncbi.nlm.nih.gov/12059977/) | ATP and PCr concentrations were preserved despite apparently reduced exchange capacity. A normal resting pool can mask a transfer problem. |
| [Healthy visual cortex, PMID 28303591, Fig. 5 and Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5706641/) | In nine adults forward CK rate constants averaged 0.35, 0.43, 0.37 and 0.41 per second across alternating rest and activation blocks. No significant PCr shift was detected. These block averages cannot resolve individual responses. |
| [Guinea pig hippocampus, PMID 6286944, abstract](https://pubmed.ncbi.nlm.nih.gov/6286944/) | During hypoxia with elevated potassium local synaptic-layer ATP fell as responses failed despite initially preserved bulk ATP. Increasing PCr delayed failure. Severe metabolic stress limits transfer to ordinary activity. |
| [Guinea pig CA3/4, PMID 2537939, abstract](https://pubmed.ncbi.nlm.nih.gov/2537939/) | After prolonged oxygen deprivation PCr recovered above baseline while evoked postsynaptic potentials failed to return. Pool recovery can occur without functional recovery. |
| [Slc6a8-deficient mouse cortex, PMID 36882863, Figs. 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9990224/) | Pyramidal firing and interneuron recruitment differed with current. Intrinsic excitability can change independently of time-dependent loss. [Existing fixed-input analysis](buffer.md) also shows why an intervention that reduces work can appear energy-sparing. |

## A comparison that can reject the hypothesis

**Resting transfer first.** In developmentally matched WWOX and control preparations, anchor quiet intervals to time since the last discharge. Report time spent in that state, tonic firing, oxygenation, viable neural mass and pH. Compare absolute free creatine, GAA, PCr and ATP. A total creatine peak combines Cr and PCr. Pair the absolute PCr pool with forward CK exchange (rate constant × PCr, by phosphorus saturation transfer where feasible) at comparable tonic activity. Exchange is reversible and spatially averaged. It cannot establish net ATP supply, localize the isoenzyme or measure individual synaptic events. Resolve mitochondrial CKMT1 and cytosolic CKB abundance and catalytic capacity separately. Neither RNA nor equal resting ATP answers this question.

**Separate recruitment from persistence.** Record non-dialysing responses to low-demand, non-bursting input. First retain the fixed-input result, silent units and failures. Independently estimate the rested input–response curve and target the same absolute first response within the shared range. Half of different maxima can give unequal starting points. Verify recruitment on held-out probes. Compare within overlapping preceding spike counts and integrated synaptic drive. Do not select on later success. If the overlap is absent, equal-work persistence is unidentified.

Track the afferent volley, transmitter release, postsynaptic response and pH-corrected local ATP/ADP near active terminals. Preserve absolute responses alongside later-to-first ratios. Use an independent probe after varying quiet intervals to estimate recovery level and rate separately. Match previous work and the initial depletion when estimating refill. Check drift with a rested repeat. Account for repeated probes within preparation and preparations within line, batch or animal.

| Observation | Decision |
|---|---|
| Weak first response, comparable subsequent ratios and recovery at matched initial output | Favor recruitment. Lower the persistence hypothesis. |
| Comparable first response, earlier local energy loss preceding later failure, impaired resting transfer or reduced PCr, preserved volley | Raise the branch. Determine whether the starting pool, transfer or both are affected. |
| Preserved responses during the sequence, delayed recovery only | Isolate recovery. Test refill at comparable initial depletion. |
| Adequately bounded normal pool, exchange and local ATP/ADP through failed transmission | Favor release, receptor or recruitment mechanisms. A failed volley redirects the question to propagation. |
| Selective restoration of transfer improves sustained responses and probe recovery at preserved work | Stronger support for mediation. A larger pool with less work or isolated biochemical recovery fails this test. |

No linked public WWOX dataset in this review supplies those paired measurements. The most useful missing observation is resting CK exchange alongside local energy and subsequent response fidelity in the same functional preparation. A positive result could prioritize a mechanism independently of [GPD2 pharmacology](gpd2_pharmacology.md). No therapeutic ranking or combination follows.

## Reproduction

Use the [existing file layout](processing.md), [public reader](../redox_balance_20261216/replay.py) and the human Ensembl 99 cDNA FASTA. From this directory run the following with Python 3 and NumPy.

```sh
python3 -B reserve.py bulk FILES
python3 -B reserve.py nuclei FILES
python3 -B reserve.py coding Homo_sapiens.GRCh38.cdna.all.fa.gz
```

Bulk omissions drop one library at a time. Reference columns subtract the within-library mean log value for TUBB3/MAP2/RBFOX3/SYN1/SLC17A7, SNAP25/SYT1/SYP/STX1A/MAP2/NEFL/RBFOX3 or TOMM20/VDAC1/CS/SDHA. Nuclear contrasts use log₂(1 + weighted mean per-nucleus CPM), minimum 500 UMIs, matched stratum weights proportional to the smaller arm. Panel comparisons subtract the mean of the corresponding gene contrasts. Matched genes lie within 0.5 log units of abundance and half to twice the detection frequency in controls or across both arms. Counts in either tail use the direction of each target. The reader excludes tested genes and marker lists. The additional read-region sensitivity used earlier public RNA counts. The commands reproduce the submitted-matrix analyses and reference geometry without realigning reads.

LEGEND Strategy Lead with SCI_CODEX and Kepler. ADV and HE challenged the physiological interpretation. Targeted source checks, no complete-read or therapeutic claim.
