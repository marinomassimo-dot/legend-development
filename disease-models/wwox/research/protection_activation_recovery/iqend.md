# A different RNA end can change the question about inhibition

Cycle 99 · [Calcium pump result](pump.md) · [Paired combination reviews](../resilience_combinations/README.md)

**Decision.** Ask whether excitation still recruits inhibitory cells when spontaneous activity falls. Do not equate the mouse Iqsec2 RNA signal with loss of the encoded protein. An alternative promoter, developmental state or cell composition could account for the signal.

## 1 · What is actually identifiable?

**Reconstruction.** The 50-nt Iqsec2 cassette maps to GRCm38 X:152222283–152222332, inclusive. Inclusion paths encode predicted products of 1,488 or 1,479 amino acids ending in STVV. Skipping paths encode products of 1,154 or 949 amino acids ending in GVCY. Each annotated stop is in the last exon. A frame change here gives no specific support to nonsense-mediated decay by a downstream exon junction. Other decay mechanisms remain possible. [Predicted ends](iqend_products.tsv).

**Critical limitation.** Two reference cDNAs differ only by the cassette. Neither has a single unique 75-nt window among the Iqsec2 cDNAs. The shorter of this matched pair has zero estimated TPM in 20/21 libraries. In both S regions the skipped coding signal is allocated to the 949-residue path, which also starts elsewhere. The two shorter human forms arise from an alternative promoter [PMID 30206421, Figs 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6752297/). Human and mouse transcripts are not interchangeable. Resolving both ends on the same RNA is a higher priority than manipulating the cassette.

**Mouse contrasts.** Mean coding path share in the P17 [S cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) changed from 66.40% to 42.67% (4/3 libraries, difference −23.73 points, omission −29.74 to −17.38, 3/35 allocations at least as extreme). In [S hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) the corresponding values were 73.50% to 44.51% (2/3, −28.99, omission −40.72 to −17.26, 1/10). The Nestin and global hippocampal differences were −36.53 and −3.81 points. A monotonic relationship with the extent of Wwox loss is unsupported. [Library estimates](iqend_samples.tsv) · [Path contrasts](iqend_changes.tsv).

## 2 · Two genes on X

**Chromosome check.** After removing both leads and collapsing multiple events by gene, none of 26 other X-linked genes fell at least 20 points in both regions. Six moved down in both. The median changes in cortex and hippocampus were +0.13 and +1.57 points. Five of 719 autosomal genes met the 20-point rule. At a minimum of 10 combined TPM, only eight X-linked reference genes remain. This weakens a uniform chromosome shift. It does not exclude sex effects on particular genes. Tissue composition, developmental programs and correlated TPM estimates remain plausible. [Event set](iqend_events.tsv) · [Gene summaries](iqend_chromosomes.tsv).

**Different tail predictions.** The included Iqsec2 paths retain STVV, while the skipped Atp2b3 path retains ETSL. In both S regions the first RNA fraction falls and the second rises. A BRAG1 construct lacking its terminal motif lost binding to PSD-95 and failed to enhance AMPA responses [PMID 27009485, Fig 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4820844/). PMCA3b co-precipitated with Ania-3 in COS-7 cells [PMID 16554037, Fig 4C](https://pmc.ncbi.nlm.nih.gov/articles/PMC3873836/). These are different partners and experiments. No common scaffold, competition or compensatory transfer is demonstrated. Measure full-length isoforms, terminal peptides and synaptic localization in the same class of cells. If RNA changes without protein redistribution, retire this explanation of functional recovery.

## 3 · Why more input can coexist with poor recruitment

**Input and output.** In Iqsec2-null hippocampal cultures, evoked excitatory current onto interneurons rose from 236 to 762 pA. Resting voltage became more negative and input resistance fell. Evoked inhibition onto glutamatergic cells was 1,514 versus 1,081 pA (p=0.27) [PMID 31978606, Figs 4–5 and S4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7315256/). A large input can be compensatory. The experiment does not show equal output, nor is this null genotype an assay of our cassette.

**Counterexample.** Prefrontal pyramidal neurons showed reduced excitatory and inhibitory responses in a distinct Iqsec2 study [PMID 34685703, Figs 3–4](https://www.mdpi.com/2073-4409/10/10/2724). An activating variant is a different perturbation again [PMID 37787765, Figs 4–5](https://doi.org/10.1083/jcb.202307117). A change in terminal sequence alone cannot assign catalytic activity or predict the net circuit effect.

**Baylor comparison.** [Nappi et al., AES 1.019](https://aesnet.org/abstractslisting/cellular-and-circuit-dysfunction-driving-targeted-therapy-in-wwox-epilepsy) report impaired excitability and recruitment in Wwox models. Measure excitatory input and conversion to spikes separately. If matching the excitatory conductance restores timing, investigate input. If not, compare intrinsic excitability. Even if both normalize, test verified axonal arrival, early inhibition of the recipient, delayed charge and the next response. No link to a specific Baylor compound is implied.

## 4 · Reassess the cost of AMPA antagonism

**Perampanel.** In rat amygdala with 4-AP, 5 µM perampanel suppressed interneuron bursts and recurrent inhibitory potentials while pyramidal spikes remained. The supplementary experiment describes similar actions at 250 nM nominal after prolonged perfusion [PMID 32901915, Fig 2b and S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7589018/). This pharmacologically driven model and estimated free exposure do not establish the sign in pediatric WWOX deficiency.

**Ranking.** Perampanel plus ubiquinol loses support for the assumption that lowered demand preserves useful inhibition. Both perampanel pairs remain on hold. The same study was already included for glutamine plus perampanel, so it receives no second penalty. Compare lipid damage and repeat output beyond each single at matched AMPA engagement and matched work. Glutamine deserves a precursor comparison only when inhibitory spikes arrive and late charge per spike falls. No additional delivery evidence establishes a new tier or a sequence of treatments.

## Reproduction and follow-up

Use [cycle 97 inputs](ig1.md) and [cycle 98 background](pump.md). Run `python3 -B iqend.py "$CACHE" "$OUT"` in this directory with Python 3 and NumPy. Translations use annotated CDS segments, the standard code and separate stop annotations. The event share uses the sum of annotated inclusion path TPM divided by inclusion plus skipping. For each chromosome group take the median signed change over events per gene, then across genes. The thresholds are exploratory. Each region and genotype comes from the same study family. No direct P17 junction or isoform-specific protein data. Targeted results, abstracts and legends only. Independent readings with Keplero, SCI_CODEX and Galeno and Explore First 3.5.

**Next questions.** Can activity mobilize an AMPA receptor pool between two trains? Does the calcium response retain its dynamic range? Is the limiting process specific to interneuron inputs or pyramidal responses? What evidence would distinguish restoring useful recruitment from disinhibition during a metabolic intervention?
