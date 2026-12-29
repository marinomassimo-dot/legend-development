# 7 · What remains after controlling for the neuronal state?

**Decision.** Put neuronal pyruvate entry ahead of a claim that NAM and pyruvate act independently. Do not select a consumer inhibitor from transcript ratios. In the human knockout organoid series the direction of SARM1 relative to NMNAT2 differs from the mouse conditional hippocampus. This makes compartment-specific activity particularly informative.

## 7.1 Entry and matrix access

[Source GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684). One P17 S-KO and one S-control hippocampal matrix, without independent animals available for this comparison. I extended [the previous matching](cycle2.md) at the same time as challenging it with two panels not containing the enzyme or transport targets. Broad excitatory nuclei, loss/control RNA per million. Weights sum to the smaller group within each common stratum.

| Additional balance after depth and state | Shared weight per group | Retained control / loss nuclei | Slc16a7 | Mpc1 | Nmnat2 | Nampt | Sarm1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| None | 935 | 1270 / 1076 | 0.561 | 0.543 | 0.791 | 0.779 | 0.740 |
| Count of 12 vesicle markers detected | 725 | 998 / 868 | 0.561 | 0.551 | 0.815 | 0.750 | 0.800 |
| Count and activity marker bin | 535 | 731 / 665 | 0.574 | 0.564 | 0.815 | 0.694 | 0.897 |
| Exact marker identity and activity bin | 104 | 122 / 119 | 0.613 | 0.579 | 0.781 | 1.131 | 1.307 |

In the 535-weight comparison, Slc2a3 and Mpc2 were 0.858 and 1.035. This favors investigating two different transport steps. The Slc16a7–Mpc1 double-positive fraction fell from 32.24% to 15.69%, closely following the products of marginal detection within strata (32.45% and 15.88%). This does not isolate a subgroup with coordinated failure. Many strata have only one observation on the smaller side, so agreement with a product can partly be mechanical. Even with the original 935 weights, joint detection was 31.52% and 14.41% against 31.39% and 14.78%.

The inhibitory contrast with both counts retained only 70 and 75 nuclei at weight 55. Slc16a7 0.390 and Mpc1 0.677 versus Nmnat2 0.978. Sparse detection and restricted support preclude an excitatory versus inhibitory preference. Marker counts capture neither release nor excitability. Conditioning on changes caused by WWOX loss may remove genuine effects.

## 7.2 Is this a generalized collapse?

[Context plan](context_plan.md), [panel results](context_modules.tsv). With vesicle count balance at 725, median ratios across sufficiently observed genes were 1.072 for glycolysis, 1.013 for axonal transport, 1.171 for respiration, 0.938 for vesicle machinery and 0.617 for the activity panel. Of 10,000 abundance and detection matched gene panels, 53 had activity medians as low. After stricter cell identity the corresponding activity comparison becomes 1,061 of 10,000. The draws are descriptive, with replacement and reuse of the same pools. They give no evidence of independent replication. Slc16a7 and Mpc1 each had one of 100 comparable genes as low versus 16 for Nmnat2 and 21 for Nampt. RNA maintenance cannot certify ATP production, mitochondrial access or transport of active protein.

**Additional evidence check on normal material.** [PMID 40858553](https://doi.org/10.1038/s41467-025-63119-5), [PXD054879](https://www.ebi.ac.uk/pride/archive/project/PXD054879), re-read 7,277,573 precursor rows. All 70 synaptosome runs have rows. SR_P2_4 has 127 rows and no passing protein-group Q among 69 eligible positive precursors. This explains 34 usable P2 in abundance tables versus 35 annotated. All 35 P3 remain. With two unique sequences per protein, NAMPT, SARM1, SLC16A7, MPC1 and MPC2 occur together in 19 of 35 P3, falling to six after extra quality filters. Adding WWOX gives 11 and four. All 11 and all four also support DLG4 and GFAP. Joint coverage validates an assay opportunity, without establishing shared localization. This does not remove all potential matching between runs.

## 7.3 Human organoids give a different consumer signal

[GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), overall design and six-column Salmon table. Week 15, one WiBR3 background, four knockout versus two retained control libraries. Two control samples failed quality control. The geometric comparison uses log ratios within library without a pseudocount. Values below show omission of one library per arm simultaneously in all eight ways. The resulting single WT versus three loss comparisons are stress tests.

| Human RNA comparison | Knockout / control | Omission range |
|---|---:|---:|
| SLC16A7 / vesicle panel | 0.750 | 0.651–0.851 |
| SLC16A7 / SLC2A3 | 0.296 | 0.277–0.316 |
| NAMPT / vesicle panel | 0.852 | 0.761–0.986 |
| NMNAT2 / vesicle panel | 0.671 | 0.438–0.973 |
| SARM1 / NMNAT2 | 1.845 | 1.212–2.905 |
| PARP1 / NMNAT2 | 2.183 | 1.551–3.035 |

**Rival.** The vesicle panel itself is at 0.912. Developmental and astroglial panels are at 1.257 and 1.391. SARM1 relative to the astroglial panel falls to 0.811. PARP1 relative to the same panel is 0.960. This sensitivity cannot assign either enzyme to glia. In [conditional mouse hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), Sarm1/Nmnat2 and Parp1/Nmnat2 are 0.873 and 0.574. In [conditional cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) they are 1.020 and 0.727. The Slc16a7/Slc2a3 shift in mouse hippocampal bulk is less stable at 0.891 (0.640–1.222 by omission). The adult P47T hippocampus has Slc16a7 near one in the deposited counts. Keep allele, age and cell composition separate. No brain-wide transport deficit is established.

## 7.4 Can a precursor escape the problem?

At weight 535, Nmrk1, Adk and Nadsyn1 ratios were 0.657, 0.781 and 0.173. The last signal is sparse. These values cannot identify the limiting activity. NAM as an amidated reference avoids the final deamidated amidation step and still requires NAMPT and terminal adenylation. NR requires uptake and a route to NMN. NRH adds the unresolved oxidation step. A fall in evidence for one route cannot establish another. Compare the early accumulation of isotope in the intermediate with its subsequent appearance in the oxidized and reduced dinucleotide pools, separately from the disappearance of old label. If neither route transfers label to NAD while terminal ATP is low, test energetic coupling before adding a second substrate.

## Reproduction

Use the [same public inputs](methods.md). Run `context.py GEO_ROOT P47_ROOT CACHE`, `fuel.py GEO_ROOT/GSE158684`, `references.py GEO_ROOT P47_ROOT` and `fraction_qc.py CACHE` with Python and NumPy. CACHE contains the two prior filtered caches or their source archives. Use inflate64 for fresh decoding. The additional filter checks posterior error probability and gene-group Q at most 0.01, evidence greater than decoy evidence and positive MS2 scan ID. The 100-gene neighborhoods use absolute log differences in average abundance and, for nuclei, detection. Gene panels require at least five supported members, with one mapped feature and at least ten weighted UMIs per arm in nuclei. The body of this report selects contrasts explicitly. [Support](fuel_support.tsv), [marginals](fuel_marginal.tsv), [co-detection](fuel_joint.tsv), [bulk references](library_reference.tsv), [omissions](library_context.tsv), [peptide filters](context_joint.tsv) and [all denominators](context_audit.tsv) retain the alternatives.

**Next.** Can NaR directly inhibit SARM1 while serving as a precursor? What does high versus low substrate change? Can intracellular conversion and binding be separated? Does the best direct inhibitor avoid paradoxical activation during incomplete exposure?
