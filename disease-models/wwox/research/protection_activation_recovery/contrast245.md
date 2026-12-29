# Can bulk glial changes and ketone responses be assigned to one mechanism?

**Decision.** Separate the source of Hcar2 from neuronal sensitivity and keep bicarbonate handling and junctional redistribution as competing explanations. Split the functional endpoint into initial recruitment, sustained output and re-entry. [Plan](plan245.md) · [Prior study](program244.md)

## 1. Recheck the receptor signal

**Normalized signal.** In [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), hippocampal Hcar2 counts span 8–65 in controls and 37–315 in P47T. The geometric ratio is 3.26 raw, 3.61 per total count, 3.62 after regional positive-gene median centering and 3.76 giving equal weight to sex tags. Eight of 100 label allocations preserving the sex-tag counts have at least the observed absolute log contrast. Three of the nearest hundred genes by log abundance rise at least as much. These are exploratory references after a selected signal. The 10 design tags recur across regions. They give no independent confirmation. [Regional data](target245.tsv)

**Cell identity.** Hippocampal Clec7a and Cst7 rise 2.14 and 2.75 times under median normalization while Aif1 and P2ry12 give 1.07 and 0.87. The Hcar2 association with the reactive panel after removing the group mean is 0.68 but it falls to 0.23 within the five mutant tags. The set includes genes expressed outside microglia. The analysis is incomplete for regions where any marker has a zero. [Context](reactive245.tsv)

**Sparse transfer.** Coding Hcar2 is detected in one of two controls and two of three S-KO hippocampal libraries in [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and two of four versus three of three cortical libraries in [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682). [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) organoid Salmon counts average 0.5 and 2.66 per library. Even the Nestin contrast with all four positive has arm means below 0.1 TPM. No stable cross-model estimate. [No offset applied](replicate245.tsv)

## 2. Test the connection between Slc4a4 and Gja1

**Shared background.** Cortex correlation across tags falls from 0.79 to 0.32 after removing genotype means. In hippocampus it is 0.49 after centering, with control and mutant correlations of −0.29 and 0.95 respectively. After division by separate astrocyte panels A and B the pooled within-genotype correlation becomes 0.16 and the rank association −0.18. Prefrontal cortex changes from 0.42 to −0.67. The data support checking joint failure in mutants while leaving direction and cellular cause open. Correlations at this sample size are sensitive to individual tags. [All denominators and omissions](within245.tsv)

## 3. Which part of a ketone response is electrical?

**Different requirements.** In [PMID 17409226, Results, Figs. 1–3 and text on supplemental Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6672398/), firing in nigral GABAergic neurons slowed with R rather than S beta-hydroxybutyrate. Slowing was absent after Kir6.2 deletion. Transport of the two forms and receptor occupancy were not matched. [PMID 41305866, dentate data](https://pmc.ncbi.nlm.nih.gov/articles/PMC12954166/) instead supports a requirement for HCAR2 in a different compartment. Neither experiment allocates the effect to a single universal pathway. Compare signaling with cell-specific receptor loss at matched intracellular substrate, labeled TCA entry, local energy and initial spikes. A response lost with receptor disruption while oxidation persists would separate the two routes.

## 4. Pyruvate can change the measurement itself

**First response.** In [PMID 24326389, Results referring to Supplementary Fig. 2A–C and Fig. 6D](https://pmc.ncbi.nlm.nih.gov/articles/PMC3948126/), switching from glucose to pyruvate decreased the single-pulse field integral by 31 ± 9% in 45 experiments despite preserved presynaptic volley. A1 blockade did not remove the effect. No significant difference was detected in total train integral. The CA1 neuronal pH change distribution peaked at 0.05 (115 cells), with gradual recovery reported. No simultaneous measurement of local extracellular pH or astrocyte pH established mediation. The replacement design cannot predict the sign of a glucose-preserving supplement.

**Chemical control.** In [PMID 9364052, Figs. 3 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC6573585/), half of peroxide remained after two minutes with excess pyruvate in a buffer without cells. The reaction slowed in more acidic solutions. The pH range included 5.4 and cannot quantify an effect near physiological pH. Compare acellular peroxide decay at measured pH with intracellular redox recovery and weak activation in intact tissue. An antioxidant claim for a combination needs an increment over each constituent.

**Reproduction.** Run python3 disease-models/wwox/research/protection_activation_recovery/covary245.py OUT from root with pinned public inputs as in cycles 176 and 178. Two runs yielded identical files. Use the symbol table at its pinned release. Empty entries can include missing mappings. Panels A (Aldh1l1, Glul, Aqp4, Sox9) and B (Aldoc, Slc1a3, Slc1a2, Atp1a2) are imperfect negative controls. Targeted results and legends only. Supplemental effects above come from main-text descriptions. No participant-level, clinical, co-exposure or functional WWOX inference.

## Next four

1. Does the apparent Slc4a4–Gja1 relationship in mutants survive a robust check for individual tags and broad shared glial covariation?
2. Which sign of local pH change is expected at the first response versus re-entry, and does it vary across compartments?
3. Can intact pathways show a lower weak response when energetic capacity rises, despite matched extracellular glucose?
4. Which intervention best separates a pH effect from altered adenosine signaling or peroxide consumption?
