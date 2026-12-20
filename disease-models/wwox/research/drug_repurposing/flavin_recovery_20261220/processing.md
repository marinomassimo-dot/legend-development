# Extracellular flavin handling in WWOX models

20 December 2026. **Test external processing separately from intracellular ATP-dependent conversion.** A recurrent mouse Alpl transcript signal suggests a way to distinguish the two explanations. The signal is strongest in selected mouse contexts. It has not been linked to an enzyme deficit, riboflavin entry, seizure control or drug response in WWOX.

## The entry question

Shichinohe et al., [PMID 36309091](https://pmc.ncbi.nlm.nih.gov/articles/PMC9694112/), Figs. 1, 4 and 5, separated extracellular FAD → FMN by CD73 (NT5E) and FMN → riboflavin by alkaline phosphatase. In human SH-SY5Y cells with defective GPI anchoring, intracellular total B2 was lower with extracellular FAD or FMN relative to the rescued cells. With free B2 the difference was small. Oxygen consumption was lower under FAD provision. The comparison disables multiple surface proteins and follows vitamin depletion. It cannot isolate ALPL in a developing neuron. Figure 4D displays intracellular amounts and 4E the residual medium by axes and Results. The caption interchanges the descriptions. Figure 5 reports a representative run with two measurements per condition. In Fig. 4F the medium B6 products separate most visibly with external FAD. Production, export and dephosphorylation all contribute.

**Implication.** A phosphorylated product on the label does not guarantee delivery of that same molecule past the intestine, the blood–brain barrier or the neuronal membrane. This mechanism is especially relevant if comparing extracellular sources. A loss at this step alone would not explain poor conversion of freely available intracellular riboflavin by RFK. Neither the oral route nor impairment of GPI anchoring was tested in the WWOX cohorts below.

## WWOX data and rival explanations

**Newborn-derived neurospheres.** In [Hussain et al., PMID 30290271, Table 1 and Supplementary Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7104842/#SD1), Alpl is present at Sheet1 row 232 (ENSMUSG00000028766.10), log2 fold change −1.5654 and reported FDR 0.0000104. This verifies the table entry against the workbook. The authors selected 283 differentially expressed genes. Absence of other genes from this table is uninformative. The samples were cultured hippocampal neural progenitors derived from newborns. They do not place a change before a seizure in intact brain.

**Bulk and reference sensitivity.** Differences below are knockout minus control mean log2(1 + abundance), using summed transcript TPM for mouse and CPM for the organoid. The external series is a separate missense model. The vascular column subtracts the mean log shift of eight endothelial-associated genes. It is a proxy sensitivity and does not estimate expression per endothelial cell. The range drops a single library at a time from this last comparison. The vascular analysis was added after the initial contrast was known.

| Source and tissue | Control / affected | ALPL | NT5E | ALPL relative to panel | Relative omission range |
|---|---:|---:|---:|---:|---:|
| [Week-15 human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) | 2 / 4 | −0.093 | +0.272 | −0.568 | −0.748 to −0.378 |
| [P17 neuronal deletion cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) | 4 / 3 | −0.888 | −0.047 | −0.518 | −0.599 to −0.431 |
| [P17 neuronal deletion hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) | 2 / 3 | −0.482 | −0.226 | −0.452 | −0.940 to +0.036 |
| P17 Nestin deletion hippocampus | 2 / 2 | −0.494 | −0.048 | −0.058 | −0.169 to +0.053 |
| P17 global null hippocampus | 3 / 2 | −0.155 | −0.046 | +0.140 | −0.107 to +0.387 |

In the organoid series the original ALPL omission range spans −0.278 to +0.075. The large relative difference comes mainly from the denominator increasing. The construct has no demonstrated functional vascular bed, so this is a negative control for overinterpreting adjustment. It shares all inputs with the [entry comparison](organoid.md). In neuronal deletion cortex, the target falls relative to every individual member of the main panel. Restricting to the dominant Alpl transcript ENSMUST00000030551.10 retains a decline (−0.926). Against two exploratory venous markers the cortical difference shrinks to −0.033, changing sign on the log scale without the offset. In hippocampus a four-transporter reference reverses the relative direction. Vascular subtype, cellular state, injury and maturation remain plausible alternatives. Source studies include [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/) and [PMID 33914858](https://doi.org/10.1093/brain/awab174).

**Nuclear resolution.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) has one pooled hippocampal matrix per arm. There are just 28 and 11 Alpl UMIs across 3,182 and 2,920 nuclei passing the depth threshold. At least two of the eight vascular markers are detected in 70 and 99 nuclei, with one and zero Alpl UMIs. This cannot identify the responsible cell type. Zero in a sparse subset does not establish absence.

**Separate allele.** In the [GSE215425 deposited matrix](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), [PMID 36828035](https://pubmed.ncbi.nlm.nih.gov/36828035/), P47T hippocampus versus wild type (5 vs 5 libraries) is −0.338 for Alpl and −0.475 relative to the same endothelial panel. The latter remains lower with equal sex weighting (−0.506) and with each alternate panel. The cerebellar result is much smaller (relative −0.012). We used all 37 deposited libraries by their labelled region, independent of the study's filtered regional sheets. Regions may share animals. This is a separate context and allele. It cannot establish a developmental trajectory for the deletion model.

**Human vessel availability.** The [Zhou et al. microvessel proteome, PMID 41449219](https://doi.org/10.1038/s41598-025-31224-6), supplementary workbook 3, sheet 2 columns IR and EHL, lists positive ALPL and NT5E abundance in 34/34 samples for each. The 17 developmental samples are included. Brain microvessels contain multiple cell types. This is evidence of protein presence outside WWOX. It cannot resolve surface activity or delivery across the barrier. [Yang et al., PMID 32612231, Fig. 4d–e](https://pmc.ncbi.nlm.nih.gov/articles/PMC8331074/) provide a mouse vascular context. Age and cargo matter.

## What this could mean for vitamin B6 and ATP

**Two reasons to resist a simple deficiency story.** In the human organoids, PNPO rises relative to PDXK (+0.640 on the same log scale). In P17 Syn hippocampus both decrease and their relative shift is only +0.011. FMN-dependent PNPO capacity and phosphorylation by PDXK have to be resolved separately. The [pyridoxine review](../continuous_compounds/pyridoxine/gaba.md) also distinguishes PLP-dependent GABA formation from degradation. In [Cruz et al., PMID 28072448, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5339068/), P7 whole-brain GABA means in wild type, heterozygous and null Alpl mice were 1,169, 1,165 and 702 nmol/g (11, 12 and 9 mice). The heterozygote mean is close to wild type. Full Alpl deletion also lowered adenosine. The study could not measure PLP with the NMR method. Reduced WWOX-associated RNA cannot be substituted for an Alpl null.

**Different ATP compartments.** In [Sebastián-Serrano et al., PMID 27466191, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5291194/), P2X7 receptor perturbation modified survival in Alpl-null mice. PLP also attenuated agonist-evoked receptor current in slices. The behavioral seizure observations are distinct from a continuous EEG endpoint. In contrast, [PMID 29551976, Fig. 2B and 5C](https://pmc.ncbi.nlm.nih.gov/articles/PMC5841270/) reports CSF ATP in heterozygotes at 57% of wild type, with less pannexin-1 protein. Release as well as degradation matters. Extracellular purinergic signalling and the intracellular MgATP available to RFK are separate questions. Neither study establishes a therapeutic direction in WWOX.

## Decision and replay

At equal delivered extracellular exposure, a deficit confined to phosphorylated precursors, with impaired extracellular processing and normal intracellular conversion from free B2, would prioritize entry. A deficit persisting at equal intracellular free B2 would redirect attention to enzyme capacity, energy, loss and use. A normal response in properly exposed neural cells would weaken the case for changing B2 formulation. No clinical regimen or adjunct follows from these RNA contrasts.

[Handling](handling.tsv) · [Nuclear sensitivity](nuclei.tsv) · [Vascular references](vascular.tsv) · [Vascular nuclei](vascular_nuclei.tsv) · [Workbook and transcript checks](crosscheck.tsv). See [handling.py](handling.py), [vascular.py](vascular.py) and [crosscheck.py](crosscheck.py). Supply the original GEO and Ensembl inputs under the standard LEGEND files tree. The [input checksums](../continuous_compounds/creatine/inputs.tsv) cover the reference and GSE156243, GSE158681/2/4. Supply GSE215425_processed_data.csv.gz under FILES/deepening_downloads/gse215425. Place the [Hussain workbook](https://pmc.ncbi.nlm.nih.gov/articles/instance/7104842/bin/NIHMS1555635-supplement-Supplementary_Table_2.xlsx) and [microvessel workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12800244.1/41598_2025_31224_MOESM3_ESM.xlsx) in INPUT_FOLDER. The latter two files are checked against their original hashes. The last column of the Zhou rows is the workbook peptide count.

```sh
python3 -B handling.py bulk FILES | cmp - handling.tsv
python3 -B handling.py nuclei FILES | cmp - nuclei.tsv
python3 -B vascular.py bulk FILES | cmp - vascular.tsv
python3 -B vascular.py nuclei FILES | cmp - vascular_nuclei.tsv
python3 -B crosscheck.py INPUT_FOLDER FILES | cmp - crosscheck.tsv
```

The main reference comprises Cdh5, Pecam1, Cldn5, Flt1, Kdr, Esam, Erg and Robo4. Alternative panels are listed in the follow-up script for descriptive sensitivity only. Both RNA readers reuse LEGEND's [original five contrasts](../gene_compass_discovery_20261216/transfer.py) and [nuclear classifier](../redox_balance_20261216/replay.py). Values labelled direct use the log without a pseudocount where defined. UMI counts are unweighted over shared strata, whereas CPM and detection use the minimum common stratum sizes as weights. No regression on cell counts, batch adjustment or independent animal inference is possible from the two nuclear matrices.
