# 2 · What is actually local?

**Decision.** Preserve both inhibitory and excitatory preparations in a research comparison. Treat the apparent NADSYN1 deficit as a conditional branch in excitatory nuclei. Co-fractionation alone cannot identify the presynaptic compartment. No compound result in a WWOX-null terminal follows from these tables.

## 2.1 Fraction identity and protein coverage

[Kaulich et al., PMID 40858553](https://doi.org/10.1038/s41467-025-63119-5), methods on sorting, DIA-NN and synaptosome statistics, Figs. 6–7, [Supplementary Data 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12381143.1/41467_2025_63119_MOESM4_ESM.xlsx), [PXD054879](https://www.ebi.ac.uk/pride/archive/projects/PXD054879). These are normal adult mouse hippocampal preparations. One biological replicate uses tissue pooled from two mice. There are five replicate labels across each of seven anatomical preparations, three regions and four layers. The layers and regions do not define 35 independent animals.

**Provenance correction.** The community SDRF and raw file inventory recover 35 P2 and zero P3 run names from the original synaptosome SDRF. The *processed* DIA-NN table recovers all 70 including all 35 P3. Every label maps directly to one run. P2 was gated on membrane dye regardless of tdTomato and includes synaptosomes. P3 additionally required the reporter. This is an enrichment contrast with shared material. It cannot give an absolute presynaptic concentration.

I checked all 1,689,840 precursor rows in the deposited synaptosome report. Among 35 P3 runs, two or more distinct unmodified sequence identities per gene after strict filtering support NAMPT in 35, SARM1 in 33, WWOX in 15, mitochondrial NAD transporter SLC25A51 in 27, and neither NMNAT2 nor NADSYN1 in any run. At the single-sequence threshold, the first three counts become 35, 34, 20. The joint two-sequence signal occurs in 15. All 15 also contain DLG4 and GFAP. Protein co-occurrence in these runs cannot establish co-localization within any bouton. Both retention of postsynaptic material and residual glial material matter.

Using run-median-centered log2 unique-gene MaxLFQ, P3 minus matching P2 among jointly observed pairs gave medians of +0.343 for NAMPT (26 of 30 positive), +0.192 for SARM1 (19/30), +0.511 for WWOX (8/11), +0.548 for SYN1 (33/34), +0.648 for DLG4 (32/34), −0.803 for GFAP (2/34) and +0.551 for AQP4 (25/29). The discordant glial markers challenge a blanket purity argument. Differential missingness, shared pools and uneven depth preclude abundance inference from positive counts. These descriptive medians use a different filter from the publication.

**Coverage control.** The authors’ tissue table lists two unique peptides for NMNAT2, 33 for SARM1, 25 for NAMPT and eight for WWOX. The corresponding regional synapse table lists no NMNAT2 row, then 14, 10 and two peptides respectively. Among 830 other single-symbol, single-group tissue proteins with exactly two peptides outside our panel, 164 appear in the regional synaptic table and 161 in the layer table. These tables also filter out proteins enriched in unsorted controls. An omission is weak evidence of absence. Additional matching on observed tissue abundance is reserved for the next check.

## 2.2 Do inhibitory terminals deserve exclusive priority?

[van Oostrum et al., PMID 37918396](https://doi.org/10.1016/j.cell.2023.09.028), [S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10686415.1/mmc2.xlsx) sheet 1 row 2280 and [PXD039946](https://www.ebi.ac.uk/pride/archive/projects/PXD039946). Hippocampal WWOX in Gad2-labeled synaptosomes relative to mixed P2 was +0.660 log2 (adjusted p 0.0218). But the direct Camk2a versus Gad2 contrast was −0.431 (0.233), and Gad2 versus Syn1 was +0.422 (0.228). SampleAnnotation lists seven Gad2, seven Camk2a and six Syn1 sorted hippocampal runs. This supports checking the inhibitory arm without assigning subtype specificity.

[S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10686415.1/mmc4.xlsx) sheets 1 and 6. SARM1 was enriched in Gad2-sorted dentate material against that region’s P2 (+0.753 log2, adjusted p 0.00283). The direct CA1-minus-dentate **difference in enrichments** was −0.633 (adjusted p 0.365, fold-filtered adjustment 0.197). NAMPT gave −0.363 (0.566 and 0.314). These do not resolve regional selectivity. In [S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC10686415.1/mmc5.xlsx), cortical PV versus SST yielded SARM1 +0.478 and NAMPT −0.877, with missing fractions 0.598 and 0.794 and adjusted p 0.285 and 0.229. No selection of PV on this basis.

PXD039946 and PXD054879 are different depositions with related technology. Different fractions, denominators, ages and filters prevent counting them as two replications of a subtype effect. Neither tests loss of WWOX.

## 2.3 Direct model sensitivity

[GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) has 3,182 S-control and 2,920 S-KO hippocampal nuclei, one released matrix each. This is a conditional mouse model. Individual nuclear genotype and complete loss in each cell are unverified. Marker-enriched nuclei do not establish terminal protein or catalytic activity.

Within excitatory-enriched nuclei, matching depth and marker state retained 1,270 and 1,076 nuclei in 122 common strata with total weight 935 per group. KO/control weighted CPM ratios were NMNAT2 0.791, NAMPT 0.779, SARM1 0.740 and NADSYN1 0.204. Within-pool NAMPT/NMNAT2 changed by 0.985 and SARM1/NMNAT2 by 0.936. Parallel declines undermine the idea that lower NMNAT2 RNA by itself predicts disproportionate SARM1 activation. In the inhibitory set, total weight 129 per group, NMNAT2 was 0.980 and NAMPT 0.692 (24 vs 16 UMIs). The latter is too sparse to prescribe a subtype-specific probe.

NADSYN1 had 73 versus 13 unweighted UMIs in the shared excitatory strata, from 69 versus 13 positive nuclei. Weighted detection changed by 0.218 while counts among positives were 1.063 versus 1.000. Finer depth bins gave 0.169, stricter identity 0.218 and leaving out each stratum in turn 0.159–0.269. Of 997 other single-feature genes within a factor 1.25 in **both** mean CPM and detection averaged across arms, four declined at least as much. At factors 1.10 and 1.50 the counts were 1/353 and 6/1,918. These are exploratory ranks for an already noticed gene. Pool, processing, nuclear retention and genotype are confounded. There is no animal-level test.

## 2.4 What would this change for a precursor?

[GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) S-hippocampus gave Nadsyn1 0.990 (two vs three libraries), [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) cortex 1.566 (four vs three) and [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) organoids 0.999 (two vs four from one hESC line). These challenge generalization of the nuclear result. P17 datasets are a shared study family.

[GSE126075](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126075) H9 shRNA CAGE gave 2.485 in progenitors and 0.515 in neuronal cultures. Among 999 neuronal genes with similar pooled mean, 725 had an equally low or lower ratio. A shift in the reference distribution can explain the apparent human agreement. One library per condition, different silencing, no confirmation of a maturation switch. [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) P47T hippocampus, cortex, prefrontal cortex and cerebellum gave 0.957, 0.993, 0.894 and 0.986 using only the verified GEO column names. A different allele, age and material, not independent animals across regions.

**Provisional branch H-RS-03N.** A deamidated precursor may attenuate SARM1 via NaMN yet fail to refill NAD if the final NaAD amidation step has little reserve. NaR enters through riboside kinases. Nicotinic acid instead needs NAPRT. Both routes converge upstream of NADSYN1. The simpler rival is sparse nuclear sampling with intact terminal conversion. Distinguish labeled NaMN, NaAD and NAD together with an amidated comparator, terminal energy and late response per arriving impulse. Normal conversion at matched entry retires the proposed bottleneck. A rise in NaAD alone can also reflect compartmental access or energy limitation.

## Reproduction and follow-up

See [methods](methods.md) for all inputs and transforms. Next check tissue abundance and compartment leakage, genotype-specific precursor evidence, transcriptional regulation versus distal enzyme supply and the cost of replacing one entry route by another.
