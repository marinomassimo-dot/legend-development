# Cycle 347 · The bulk auxiliary subunit shift does not identify a Pvalb shortage

**Decision.** Deprioritize the simple Kcns3 shortage in cortical Pvalb-labelled cells. Preserve a role for composition, localization and oxidative modification. Test whether expression helps predict the actual timing of firing beyond passive membrane properties.

**Modifier.** Revisit [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [public guide screen](https://cells.ucsc.edu/?ds=whole-brain-perturb). In 98 Wwox-guide cortical Pvalb profiles, 85 detect Kcns3 (243 UMIs). The transcript ratio is 1.047 against non-targeting controls and 1.021 against safe-targeting controls. Pvalb itself is 1.019 and 1.026. These descriptive results do not confirm a shortage within the selected population. They cannot exclude a specific age, subpopulation or activity dependence. [Cycle 346](transfer346.md) is a different perturbation and preparation.

**Pore partners.** Kcnb1 ratios are 1.18/1.26 and Kcnb2 1.53/1.57 but only 28/31 targeted UMIs support those estimates. They do not measure assembly with Kv9.3. [PMID 22442077](https://pubmed.ncbi.nlm.nih.gov/22442077/), abstract, links oxidation of Kv2.1 to oligomer formation and apoptosis under stress in a different model. There is no evidence here of that modification in Wwox-deficient PV cells. Gpx1 is 0.58/0.63 while Gsr is 1.17/1.20. More available glutathione need not mean faster peroxide removal. Require a separate measure of utilization and useful recruitment.

**Contributors.** Acan is 0.998/0.979 with 209 targeted UMIs. Gria4 is 1.003/0.986 with 1,065, and Nptxr 1.176/1.242 with 120. Nptx2 contributes only eight UMIs in the targeted Pvalb group, compared with 437 across 407 matched cortical excitatory profiles (ratios 0.962/1.020). No contact was traced. A donor–recipient distinction remains plausible. Neither secretion nor surface protein can be inferred.

**Support.** Kcnc1, Kcnc2 and Kcnc3 are detected in 98, 98 and 97 tagged PV profiles and give ratios of 0.999, 1.039 and 0.997 to non-targeting controls. Kcnc4 yields only eight detections and eight UMIs. The main Kcnq5 ratio is 1.254/1.293. Depth band count matters. Matching by predicted group instead of subclass creates identical ratios in this PV selection and contributes no new evidence. Same eight litters as [341](joint341.md). Wwox transcript ratio 0.77 versus non-targeting is compatible with incomplete perturbation. No assumption of verified null cells.

## Public replay

[Code](modifier347.py) · [additional SHA256](modifier347.sha256) · [results](modifier347.tsv). Run python3 modifier347.py CACHE OUT with the [248 cache](oxidant248.sha256) and the additional public UCSC features. Within source, batch, subclass and depth fifths, weight by the smallest of three arms. Use ratios of weighted counts to weighted total UMIs. [Cycle 248](redox248.md) averaged per-profile CPM instead. This accounts for small differences with the same inputs. Omit one litter and keep support fixed. Compare one or ten bands, and the alternative label where shown. Omission bounds do not include selection uncertainty. The results are exploratory and do not estimate protein stoichiometry.

## Next four

1. Does Kcns3 improve prediction of interspike interval variability in Pvalb motor cortex cells from unseen mice?
2. Does combining Kcnq5 and glutathione-pathway RNA improve prediction of first-spike latency over either separately?
3. Does adding extracellular or recipient markers help, and do they predict the same endpoint?
4. Is any incremental gain maintained in the warm follow-up and with exons plus introns?
