# Does the GPD2 signal generalize?

20 December 2026 · [Functional predictions and decision criteria](cofactor.md) · [Earlier five comparisons](shuttle.md)

**Scope.** We tested a known RNA signal outside the original five comparisons. Before inspecting the new contrasts we specified the expected negative direction, a descriptive −0.20 log2 stress threshold, omissions, sex weighting where available, and alternative reference genes. The study is exploratory. The threshold is arbitrary. No model was trained to predict a response to riboflavin.

## WWOX comparisons

Each entry is the affected minus control difference in the mean within-library log2 ratio of RNA abundance. MAS is the geometric mean of GOT1, GOT2, MDH1, MDH2, SLC25A11 and SLC25A12, a proxy for the malate–aspartate shuttle. These columns use positive values without an offset. Negative values mean a relative decline. The P47T mutation models a different allelic context from the early deletions.

| Model | Control / affected libraries | GPD2 / MAS | GPD2 / SDHA | SDHAF4 / SDHA |
|---|---:|---:|---:|---:|
| [Week 15 human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) | 2 / 4 | −0.603 | −0.676 | +0.051 |
| [Syn1 deletion, P17 cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) | 4 / 3 | −0.689 | −0.599 | +0.117 |
| [Syn1 deletion, P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) | 2 / 3 | −0.533 | −0.488 | −0.869 |
| Nestin deletion, same series and region | 2 / 2 | +0.098 | +0.350 | −0.917 |
| Constitutive null, same series and region | 3 / 2 | +0.033 | +0.008 | +0.097 |
| [P47T parietal cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) | 5 / 5 | −0.326 | −0.325 | −0.069 |
| P47T hippocampus | 5 / 5 | −0.252 | −0.294 | −0.047 |
| P47T prefrontal cortex | 5 / 5 | −0.026 | −0.213 | −0.207 |
| P47T cerebellum | 4 / 3 | +0.039 | +0.015 | +0.479 |

**Regional challenge.** For comparability with the prior analysis we ran the primary stress test after adding one to within-library normalized abundance before taking logs. In parietal cortex GPD2 relative to MAS shifts by −0.324. Omitting one library per arm gives −0.358 to −0.280, or −0.386 to −0.285 under equal sex weights. In hippocampus it shifts by −0.251, with an omission range of −0.357 to −0.145. Only parietal cortex stays below −0.20 on every paired omission. Parietal cortex, hippocampus and prefrontal cortex differ despite carrying the same allele. The cerebellar direction changes under sex weighting. This argues against a single brain-wide prediction. We used the deposited counts with regional headers and no published differential-expression sheet. The cerebellar GPD2/SDHA shift without an offset also changes from +0.015 to −0.022 after equal sex weighting. The four regions belong to one series of 37 libraries and cannot be counted as independent replications. [P47T study, PMID 36828035](https://pmc.ncbi.nlm.nih.gov/articles/PMC10835625/), Fig. 6.

**The denominator matters.** Under this same transformation, comparing GPD2 with SDHA, ETFDH, DLD and GSR as a group gives −0.631 in organoids, −0.622 in Syn1 cortex, −0.543 in Syn1 hippocampus, −0.331 in P47T parietal cortex and −0.306 in P47T hippocampus. All five stay negative on every paired omission. Against the neuronal panel the organoid estimate is −0.177 and spans −0.416 to +0.058. Prefrontal cortex illustrates how SDHA alone can give a negative contrast even when the MAS comparison is near zero. None of the panels measures cell number.

**Search for alternative explanations.** Post hoc, using each individual MAS gene and all paired omissions, the sign remains negative in 150/150 parietal and 148/150 hippocampal P47T contrasts. Among similarly abundant genes 11.2% and 13.2% respectively decrease by at least as much as GPD2 alone. These fractions describe the expression background, without a significance interpretation. Under a provisional match on library suffix, the parietal versus prefrontal difference in GPD2 relative to MAS is −0.298, range −0.390 to −0.207. The suffix is not independent proof of animal identity.

**Assembly alternative.** The hippocampal SDHAF4/SDHA shifts in Syn1 and Nestin models survive paired omissions, at −1.423 to −0.369 and −1.211 to −0.623 respectively. Against the geometric mean of CS, VDAC1, TOMM20, HSPD1 and MDH2, SDHAF4 shifts by −0.927 and −1.000. The constitutive null gives +0.084. These use all mapped transcripts. The interpretation would change if different transcript products, cell composition or maturational stage explained the result. In Nestin hippocampus this pattern occurs without the GPD2 contrast. This makes an isolated GPD2/SDHA test insufficient to identify which respiratory route limits function.

**Nuclear countercheck.** [P17 hippocampus, GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [PMID 33914858, Fig. 3F](https://doi.org/10.1093/brain/awab174), has one nuclear pool per arm. After depth and marker balancing, Gpd2 relative to Sdha in assigned excitatory nuclei falls by −0.188 log2 with the offset and by −0.258 under a two-marker restriction. In inhibitory nuclei the corresponding changes are +0.189 and +0.717. In this last subset Gpd2 has 31 vs 47 counts. Excitatory Sdhaf4 relative to Sdha shifts by −0.070 and +0.054. The large bulk assembly signal does not carry over cleanly to these nuclei. Sparse expression, subtype selection and nuclear versus tissue RNA complicate attribution. Neither a PV-specific deficit nor a compensatory gain is established.

## Other genetic epilepsies

**Reconstitution comparison.** In [Scn1a mice, GSE171191](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE171191), [PMID 35013317](https://pmc.ncbi.nlm.nih.gov/articles/PMC8748984/), hippocampal Gpd2 relative to MAS shifts −0.270 in heterozygotes versus WT and +0.458 in the reconstituted group versus heterozygotes. The reconstituted group lies +0.187 above WT, so this is not exact normalization. Cortex gives −0.201, +0.192 and −0.009. In cortex Gpd2 alone shifts only −0.062 between heterozygotes and WT and crosses zero under omissions. Group sizes are 4/4/4 per region except for three cortical reconstitution libraries in the deposited matrix. These are different groups. A change after correction of a different genetic defect can reflect network state, intervening seizures or tissue composition. It does not show that GPD2 mediates recovery.

**Recent events.** We then tested a second [Scn1a series, GSE112627](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE112627), [PMID 30347190](https://pmc.ncbi.nlm.nih.gov/articles/PMC6287761/). In F1 heterozygotes at P24, three hippocampal pools with 3–7 observed seizures in the preceding 24 hours versus two pools without an observed seizure show −0.242 for Gpd2 relative to MAS. Rebuilding CPM from raw counts gives −0.240. Omission of one pool per arm retains the negative direction, yet individual pool ranges overlap. The groups are +0.174 without observed events and −0.067 with recent events versus WT. Pooling both mutant groups gives +0.030 versus WT. The contrast is hypothesis-generating. Severity may influence both measurements. Lack of an observed convulsion does not exclude other activity. Raw columns were matched by proportionality across the 20 analysis genes within F1 strata. Conflicting P24 129 labels were excluded.

**Another model.** In [Kcna1 mice, GSE264537](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264537), four libraries per genotype and diet, the knockout contrast for Gpd2 relative to MAS is −0.110 under standard diet and −0.104 under ketogenic diet. Both fall short of the magnitude threshold. This comparison does not address treatment efficacy.

## Metabolite check

**A mass alone is ambiguous.** In [MTBLS12344](https://www.ebi.ac.uk/metabolights/MTBLS12344), linked to [fly Wwox, PMID 42909904](https://doi.org/10.1093/braincomms/fcag385), the negative-ion masses consistent with glycerol phosphate and a triose phosphate both have repeat signal in all 12 pooled QC and 40 study files. Even a disjoint window met the scan criterion in every QC for each mass. The strongest supported 20-second windows have QC coefficients of variation of 8.82% and 6.48%. Peak identity remains unresolved. Dihydroxyacetone phosphate and glyceraldehyde 3-phosphate share a formula. Glycerol phosphate isomers also require separation. No genotype contrast was calculated from these ions. A resolved pool could reflect synthesis or another fate, including NAD+ regeneration during respiratory stress ([PMID 34270929](https://pubmed.ncbi.nlm.nih.gov/34270929/), abstract). It would still leave shuttle flux unresolved.

## Reproduction

Use the [previously documented public inputs](processing.md) and the additional GEO files named in the scripts. The first directory contains the verified WWOX inputs including deepening_downloads/gse215425. The second holds the GSE171191 and GSE264537 compressed matrices, GSE112627 normalized file and raw archive. The last points to the 58 negative-mode mzXML files. From this folder, with Python and NumPy, run the commands below.

~~~sh
python3 -B shuttle_transfer.py "$files" "$other" | cmp - shuttle_transfer.tsv
for k in event region context; do python3 -B shuttle_challenge.py "$k" "$files" "$other" | cmp - "shuttle_$k.tsv"; done
for k in bounds assembly bars; do python3 -B cofactor.py "$k" "$files" | cmp - "cofactor_$k.tsv"; done
python3 -B cofactor_nuclei.py "$files" | cmp - cofactor_nuclei.tsv
python3 -B shuttle_ions.py "$negative" | cmp - shuttle_ions.tsv
~~~

[RNA reader](shuttle_transfer.py) · [Results](shuttle_transfer.tsv) · [Sensitivity analysis](shuttle_challenge.py) · [Relative regions](shuttle_region.tsv) · [Expression background](shuttle_context.tsv) · [Recent events](shuttle_event.tsv) · [Complex II](cofactor.py) · [Assembly results](cofactor_assembly.tsv) · [Nuclear checks](cofactor_nuclei.py) · [Nuclear results](cofactor_nuclei.tsv) · [Ion reader](shuttle_ions.py) · [Ion support](shuttle_ions.tsv)

Each comparison uses within-study normalization. Organoid and P47T counts use CPM, P17 mouse bulk uses summed transcript TPM, GSE171191 uses deposited normalized counts and GSE264537 uses CPM. The neuronal reference contains TUBB3, MAP2, RBFOX3, SYN1 and SLC17A7. The abundance check includes genes within 0.5 of the GPD2 pooled mean log2(1 + abundance). Pair ranges omit one library in each arm. They are sensitivity checks, never independent samples or confidence intervals. Equal sex weighting requires both sexes in both remaining groups. No pairing by individual is assumed in the main comparisons. The ion screen maximizes QC files with at least three positive scans within five ppm, breaking ties by median summed QC intensity. This QC selection is optimistic and purely analytical.
