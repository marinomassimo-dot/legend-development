# WOREE | Does substrate choice survive a check of the underlying reads?

**Result.** Keep nicotinamide plus pyruvate as a conditional experiment if substrate use is intact and refill is slow. The apparent RNA advantage of the nicotinamide riboside route in one human system fails to transfer cleanly to the mouse comparisons. Check the fate of the precursor before interpreting a change in total NAD. [Functional and compound review](fuel.md) · [Earlier organoid analysis](transition.md) · [Overview](README.md)

## 1. Recount the six libraries independently of Salmon

**Technical replication.** Across 252,931,601 single-end reads from [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), the strongest result is still very low NPY RNA. With the more stringent sequence rule the two controls have 59 and 160 supporting reads. The four WWOX KO libraries have zero to two each, three in total. The mean per million ratio is 0.0061. With the looser rule it is 0.0089. With the original Salmon estimates expressed per million it is 0.0135. This reduces concern about assignment of ambiguous fragments alone. It adds no independent samples.

**Library support.** In each control 525–541 different NPY windows are covered on stringent reads, versus 0–73 in KO. Using the number of distinct first matching windows as a rough complexity check gives 0.0093. Overlapping windows are dependent and reads have no molecular barcode in this check. These figures cannot distinguish a clone-specific property from altered developmental composition or within-cell regulation. [PMID 34268881, Fig. EV1 and Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/) reports the editing and protein checks. Even WWOX itself gives a KO/WT ratio of 1.395 in the stringent RNA recount. Gene-body fragments need not come from a transcript capable of producing functional protein.

**Sensitivity table.** Each entry is a KO/WT ratio of arithmetic means. Columns one to three use per-million counts within the respective data type. The final column divides each stringent count by the geometric mean of that library's SYN1, SNAP25, SYT1 and MAP2 stringent counts before comparing groups. Those four are themselves lower (ratios 0.66–0.78). This alternative denominator tests dependence on neuronal markers. It cannot adjust for all cell states.

| Gene | Salmon CPM | Any 31 | Span 51 | Span 51 / neuronal reference |
|---|---:|---:|---:|---:|
| NPY | 0.013 | 0.009 | 0.006 | 0.009 |
| POU3F4 | 0.008 | 0.010 | 0.011 | 0.017 |
| TAF9B | 0.019 | 0.195 | 0.181 | 0.257 |
| GAD1 | 11.570 | 11.173 | 11.470 | 18.145 |
| SLC32A1 | 10.215 | 10.571 | 10.810 | 17.334 |
| SARM1 | 1.129 | 1.167 | 1.162 | 1.640 |
| NMNAT2 | 0.602 | 0.629 | 0.629 | 0.895 |
| SLC25A51 | 0.976 | 1.042 | 1.085 | 1.559 |
| SIRT3 | 0.985 | 1.006 | 1.010 | 1.436 |
| NAMPT | 0.780 | 0.791 | 0.755 | 1.079 |
| NMRK1 | 1.152 | 1.111 | 1.219 | 1.717 |
| NADK2 | 0.696 | 0.732 | 0.688 | 0.971 |
| SLC16A7 | 0.686 | 0.870 | 0.567 | 0.808 |
| MPC1 | 0.884 | 0.893 | 0.883 | 1.266 |
| MPC2 | — | 0.890 | 0.915 | 1.299 |
| CKB | 0.780 | 0.786 | 0.789 | 1.118 |
| SLC6A8 | 1.295 | 1.296 | 1.305 | 1.877 |
| SLC7A11 | 0.653 | 0.729 | 0.489 | 0.683 |
| SLC1A1 | 0.880 | 0.876 | 0.870 | 1.242 |
| GSS | 1.126 | 1.138 | 1.151 | 1.625 |

A dash marks a gene outside the earlier Salmon panel. POU3F4 also stays low. TAF9B differs markedly in magnitude across methods. Thus confirmation for NPY cannot be extrapolated to all low-count rows. The [full table](reads.tsv) gives total counts and single-omission ranges. A missing range indicates an undefined denominator in at least one omission.

**What weakens.** There is little support here for a large uniform SLC25A51 or SIRT3 RNA decrease. A lower NMNAT2 estimate moves towards one under neuronal referencing. Omitting one library then permits either direction (0.732–1.151). An increase in SLC6A8 persists, but the apparent fall of CKB reverses with this denominator. Check transport, phosphocreatine and recovery rather than inferring that creatine is either needed or sufficient.

**What stays open.** SLC16A7 falls to 0.870 or 0.567 depending on sequence stringency. SLC7A11 likewise gives 0.729 or 0.489. Both remain below one relative to all four neuronal markers separately in the strict recount. The neuronal denominator is particularly unsuitable for assigning SLC7A11 to astrocytes. Keep cellular entry of pyruvate and exchange of cystine and glutamate as separate tests. Tissue GSS is 1.151 under the strict rule. That does not exclude limited glutathione synthesis in one class of neuron under load.

## 2. Try to falsify a precursor choice

**Prediction under challenge.** If the human contrast represents a general shift toward direct salvage of nicotinamide riboside (NR), NMRK1 should be relatively spared or elevated against NAMPT across Wwox models. In the strict human recount, NMRK1 is 1.219 and NAMPT 0.755. Their quotient is 1.61. This is a comparison of two aggregate folds. It is not a flux ratio.

**P17 check.** Reuse the [P17 study family, PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) and the same lineage/overlap calculation as [the inhibitory analysis](inhibition.md). These are pooled nuclear profiles from [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), one pool per genotype. Report matched KO/control ratios of per-nucleus counts per million. The table deliberately includes mitochondrial use as a competing explanation.

| Excitatory-enriched gate | Weight | Nmrk1 | Nampt | Nmnat2 | Slc25a51 | Sirt3 | Mpc1 | Mpc2 | Gpd2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Broad | 969 | 0.671 | 0.732 | 0.753 | 0.964 | 0.779 | 0.568 | 0.974 | 0.990 |
| Exclusive | 806 | 0.684 | 0.735 | 0.774 | 0.935 | 0.798 | 0.505 | 0.933 | 0.903 |
| Strict | 592 | 0.793 | 0.782 | 0.822 | 0.904 | 0.792 | 0.536 | 0.922 | 0.931 |

**Sparse inhibition.** In the broad inhibitory group the overlap weight is 48. Only two control and zero KO Nmrk1 UMIs remain on support. The corresponding Nampt counts are seven and four. This is inadequate for choosing a precursor for interneurons. There are also only five control and one KO Pnp UMIs on broad excitatory support. An unobserved route cannot be assigned zero activity.

In [P17 neuronal deletion bulk](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), centred hippocampal coding ratios for Nmrk1 and Nampt are 1.124 and 1.034. In [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) they are 1.252 and 1.178. In the [separate postnatal mosaic](mosaic.tsv), matched excitatory guide/non-targeting ratios are 0.906 and 0.999 at ten depth bins. The direction is not stable. The P17 Mpc1/Mpc2 contrast deserves a direct transport measurement, especially because the human bulk data do not reproduce the same separation.

**Biochemical rival.** [PMID 36265580, Figs. 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9667316/) shows that purine nucleoside phosphorylase can cleave NR to nicotinamide in mammalian systems. The strongest data here come from non-neuronal cells and peripheral tissues. NMRK1 cannot identify how much NR reaches NMN directly in a particular neuron. Even direct NMN production still requires conversion to NAD. In [low-NMNAT2 axons, PMID 39352636](https://pubmed.ncbi.nlm.nih.gov/39352636/), the response to NR could be adverse. Also keep nicotinic acid riboside (NaR) distinct. In an independent injury paradigm, both NR and NaR alone delayed degeneration without preventing it [PMID 30257945, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6196523/).

**Decision rule.** Compare NAM and NR only with verified intracellular exposure and a time-resolved read of axonal NMN, NAD and SARM1 activity, alongside mitochondrial NAD and the next functional response. An early NMN rise coupled to accelerated local consumption argues against further precursor loading in that state. If matrix NAD recovers on both yet only one improves labelled pyruvate use and repeat output at the same work, favour that substrate pairing in the model. If the outcomes stay comparable, retain the simpler intervention.

## 3. Reproducibility and boundaries

The optional independent recount takes substantial bandwidth. [ENA manifest](ena.tsv) from [PRJNA657175](https://www.ebi.ac.uk/ena/browser/view/PRJNA657175) lists six FTP paths, sizes and checksums. The program resolves group assignment from experiment IDs in GEO, checks each compressed file against ENA length and MD5, and checks decompressed read count and length (86). Input volume is 12,391,912,328 bytes plus reference files. Only one FASTQ at a time is necessary. A transient transfer may resume within a run. Completed per-library summaries are cached and checked against [SHA-256](read_cache.sha256).

[Counter](expression_check.cpp) uses canonical 31-base words in [Ensembl release 99 human cDNA and noncoding RNA](https://ftp.ensembl.org/pub/release-99/fasta/homo_sapiens/). A word is usable only if the reference associates it with a single target symbol, and the entire word in the read is at least Q20. A read supporting two panel genes is discarded. Any 31 needs one qualifying word. Span 51 requires 21 consecutive qualifying windows assigned to the same gene. It does not require that one transcript contain that entire span. This is a panel check with no genomic alignment, no novel isoform recovery, no strand inference and no molecular deduplication. Windows unique within these references need not be unique in the genome. CKMT1A and CKMT1B are not two independent enzyme confirmations.

Use Python 3.11+, NumPy, curl and a C++17 compiler with zlib. Run from the input cache described in the [overview](README.md) with ROOT set to this directory. The first command uses only existing P17 inputs. The synthetic self-check runs separately with no downloads.

```sh
mkdir -p out
python3 -B "$ROOT/salvage.py" out
(cd "$ROOT" && python3 -B test_counter.py)
python3 -B "$ROOT/reads.py" read-cache out
python3 -B "$ROOT/viewref.py" read-cache out
```

[Bulk](salvage_bulk.tsv) · [nuclei](salvage_nuclei.tsv) · [coverage](coverage.tsv) · [reference sensitivity](viewref.tsv). The synthetic check compares the implementation against brute-force enumeration on 5,000 randomized strings including reverse complements, shared windows, low-quality bases and ambiguous assignments. It verifies counting logic only.
