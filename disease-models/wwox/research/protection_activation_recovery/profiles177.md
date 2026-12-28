# Cycle 177 · What reaches the interneuron?

[Loop 4](discovery_loop_4.md) · Strategy Lead, Keplero, SCI_CODEX and Galeno · Explore First 3.5. Public datasets and targeted results only. No full article reads or clinical inference.

**Decision.** Separate entry, extracellular processing and actual use. Lower Slc38a5 deserves a developmental serine comparison before attributing the transport signature to astrocytic glutamine retention. A separate failure could occur after GSH has already left the donor. Priority still rests on distinguishing routes before combining substrates.

**Trace.** The Atlas map returned no match for finding:par-hy176 at 2cd4d2b26b09cb9f088e54b18d0bb6d360a273fe. Direct [cycle 176](route176.md) lookup at ac0ee48fc identified scarce endothelial support and a mismatch between tissue and nuclei. We tested composition-sensitive reference genes and chromosome effects. Comparisons in one study family and alternative gates count once.

## 1. Timing and selective recruitment

**Input window.** [PMID 25855185](https://pmc.ncbi.nlm.nih.gov/articles/PMC4388929/), Results on mediodorsal thalamic recruitment. In mouse cingulate cortex, PV cells reached peak spiking after 5.46 ± 0.13 ms and SOM cells after 18.99 ± 1.77 ms (three versus four cells, three animals per group). The jitter comparison was a trend. [PMID 31021319](https://pmc.ncbi.nlm.nih.gov/articles/PMC6517031/), results on excitation-dependent delays and subthreshold gain, connects input strength to inhibitory timing in a different circuit. A change of recruited subtype can move the apparent delay without a change inside either subtype. Compare responses within a defined pathway at equal input, retaining missed spikes. Rescue of early inhibition by timing alone remains untested in Wwox.

## 2. Is reduced transport RNA exceptional under a cell-composition challenge?

**Reference profiles.** [PMID 25186741](https://pubmed.ncbi.nlm.nih.gov/25186741/) and [GSE52564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52564). In our seven-class mouse cortical reference, Slc38a5 mean FPKM is 379.76 in endothelial samples versus 2.79 in astrocytes. Slc38a3 is high in both (330.83 and 445.80). Glul is also abundant in microglia in this reference. Relative proportions in the reference are not fractions of tissue RNA or universal cell identities. Independent developmental evidence for endothelial L-serine transport comes from [PMID 37812701](https://pmc.ncbi.nlm.nih.gov/articles/PMC10589673/) for Slc38a5 and [PMID 42756628](https://pmc.ncbi.nlm.nih.gov/articles/PMC13583979/), Fig. 2G–H, for Slc38a2. In the latter model brain serine uptake declined by 45% in pups with endothelial loss. Residual transport and different substrate preference are plausible.

**Specificity.** We compared each coding TPM fold in [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) cortex and [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) hippocampus against the median fold of 50 other genes with similar seven-class distribution and pooled expression. Values below one represent a relative reduction. These are exploratory checks against a reference, not estimates of fold change inside a cell type.

| Gene | Cortex / peers | Hippocampus / peers | Cortical assignments as extreme, single / any in panel, out of 35 |
|---|---:|---:|---:|
| Slc38a5 | 0.294 | 0.700 | 1 / 1 |
| Slc38a3 | 0.547 | 0.965 | 2 / 18 |
| Gclm | 0.742 | 0.515 | 7 / 35 |
| Ggt1 | 0.627 | 0.575 | 2 / 28 |
| Abcc1 | 1.340 | 2.417 | 11 / 35 |
| Rhot1 | 0.800 | 0.831 | 5 / 35 |

Cortical Slc38a5 has a raw coding fold of 0.200 versus a peer median of 0.682. The relative fold spans 0.201–0.446 on single-library omission at fixed peers and 0.290–0.312 over all 128 single-reference choices. Across both distance definitions and all three neighborhood sizes no single-reference ratio exceeds 0.325. The whole panel was informed by prior work. Assignments require exchangeable libraries and do not adjust for the choice of questions across cycles. The hippocampal panel maximum exceeds or matches the Slc38a5 statistic in 10/10 assignments. This limits generalization.

**Chromosome check.** Slc38a5 maps to chromosome X in the pinned mouse annotation. Using all transcripts in cortex it has a loss/control fold of 0.200 versus a median 0.941 across 511 other jointly positive X-linked labels. No other X label fell as far. In the low-Xist, multiple Y-marker subset the relative fold is 0.056 (two control, one loss), and 0.496 in the remaining libraries (two per arm). This cannot exclude sex, litter, developmental stage, differences in vessels or delayed maturation. The screen does not assign sex.

**Delivery.** [PMID 26661195](https://pmc.ncbi.nlm.nih.gov/articles/PMC5094305/), Fig. 2B–C. In awake mice the labeled fraction at 25 minutes was 64 ± 2% in plasma versus 3.8 ± 0.9% in hippocampal dialysate without a corresponding increase in total interstitial glutamine. [PMID 25074745](https://pmc.ncbi.nlm.nih.gov/articles/PMC4269725/), Table 1, shows normalized labeling of cortical glutamate and GABA after 60 min of infusion (3.9% and 3.4%, four animals). Label entry, a larger available pool and a selective gain in inhibition are different outcomes. Contrast with the developing transporter model in [cycle 176](route176.md). No oral WOREE exposure follows.

## 3. Extracellular GSH can rise while the recipient loses its benefit

**Recipient failure.** [PMID 9880576](https://pmc.ncbi.nlm.nih.gov/articles/PMC6782200/), Figs. 2 and 7, Table 2. Neuronal GSH with astroglia reached 165% of the no-glia comparison at 24 h. Acivicin removed the neuronal increment while extracellular glutathione reached 234 ± 67% of untreated coculture. [PMID 11746430](https://pubmed.ncbi.nlm.nih.gov/11746430/), abstract, distinguishes neuronal use of cysteinylglycine from free cysteine plus glycine after aminopeptidase inhibition. This supports a precursor route. It does not show carbon transfer into released GABA.

**Donor alternative.** [PMID 16539673](https://pubmed.ncbi.nlm.nih.gov/16539673/), abstract, reports 50% higher cellular GSH in Mrp1-deficient astrocytes and a contribution of Mrp1 to both GSH and GSSG export. [PMID 26469940](https://pmc.ncbi.nlm.nih.gov/articles/PMC5580048/), Figs. 5–6, reports only 13% of WT labeled GSH in mutant astroglial conditioned medium in an Atm model. Higher donor GSH after NAC did not establish higher export. [PMID 9350503](https://pubmed.ncbi.nlm.nih.gov/9350503/), abstract, localizes GGT immunoreactivity differently in rat endothelial membranes and mouse astrocyte endfeet. The cortical reference has low Ggt1 counts and does not resolve protein location.

**Split prediction.** An export defect predicts retained donor GSH and little new extracellular label. A processing defect predicts extracellular GSH with reduced generation or utilization of cysteinylglycine. An acceptor defect predicts poor neuronal synthesis even when usable precursors arrive. Follow GSH sulfur and glutamyl carbon independently of glutamine-derived carbon. Require absolute GSH pools, GSSG and released GABA alongside timely inhibition. The Abcc1 and Ggt1 RNA signs justify a test, but bulk tissue, a nonselective inhibitor and different mouse models cannot show that export increased or cleavage failed in Wwox.

## 4. Fewer occupied terminals can coexist with preserved inhibition

**Positioning.** [PMID 34190042](https://pmc.ncbi.nlm.nih.gov/articles/PMC8294849/), Figs. 2G, 4J–L and 5F. PV-specific Miro1 loss reduced mitochondrial occupancy from 74% to 51%. Ten repeated 2 s light trains at 40 Hz produced no detected reduction in evoked inhibitory peak amplitudes or recovery (21 and 24 recordings, four animals each). Gamma frequency nevertheless shifted from 31 to 37 Hz. Residual mitochondria, direct recruitment and compensation remain possible. This weakens a positional explanation by itself and keeps network timing open. [PMID 12122046](https://pmc.ncbi.nlm.nih.gov/articles/PMC6757942/), Fig. 4, supports a separate calcium-dependent explanation at an excitatory terminal. Compare local ATP, residual calcium and synchronous versus late charge per verified spike before attributing functional changes to PCr.

**Paired orders.** Retain both orders. Glutamine plus pyruvate remains a discriminating comparison with separate single arms. Glutamine plus creatine remains on hold. Resolve neuronal GSH after NAC plus sulforaphane and residual terminal ATP demand after NAC plus creatine. Neither an increase in extracellular GSH nor organelle counts warrants a promotion. No new combination or evidence of joint exposure.

## Public replay

Run from the root with an existing empty OUT directory and the public inputs in [manifest](profiles177.sha256) and [shared manifest](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). The [profile script](profiles177.py) uses xlrd, NumPy and the [pinned coding reader](tissue176.py). Run profiles177.py, labels177.py and chrom177.py in that order with OUT as their sole argument. Compute all outputs from the raw references and Wwox matrices.

- [Origins](origin177.tsv) use the first sheet of two purified reference files per class, averaging each pair, excluding duplicate uppercase symbols. Whole cortex reference files are hash-checked only. Mpc2 lacks an exact shared name. The seven classes exclude pericytes. Cultures, stages and transcript annotations differ across studies.
- [Comparisons](compare177.tsv) and [sensitivity](stress177.tsv) use squared Hellinger distance on the reference distribution plus the squared difference of label-blind mean log2 TPM divided by 64. Sensitivities remove the expression term, change k to 20 or 100 and substitute one file per class. Require positive tissue TPM throughout and summed reference expression ≥1. Exclude the whole candidate panel from peer selection. No offsets. Neither similar shape nor matching adjusts for every compositional source.
- [Assignment script](labels177.py) and [results](labels177.tsv) enumerate all 35 cortical and 10 hippocampal labelings. Count absolute log2 fold relative to peers at least as large as observed and the corresponding maximum across 30 targets. Shared observations and exploratory selection preclude confirmatory inference.
- [Chromosome script](chrom177.py) and [results](chrom177.tsv) use all transcript labels, single-chromosome annotation, Xist below 1 TPM and at least two of Ddx3y, Kdm5d, Uty and Eif2s3y at or above 1 TPM for the first subset. The remainder is deliberately unclassified.

**Next four questions.** Do timing and release diverge under physiological input despite normal direct stimulation? Is the Slc38a5 signal specific to severe neuronal deletion or preserved in P47T? Is an extracellular processing mismatch reproducible outside this tissue family? Are mitochondrial calcium and creatine-dependent buffering distinguishable during recovery?
