# Which GABA deficit closes?

**Comparator.** [PMID 37620341, Fig. 4g and ELISA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10449845/), [Fig. S4i and S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC10449845.1/41467_2023_40861_MOESM1_ESM.pdf#page=6), [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10449845.1/41467_2023_40861_MOESM9_ESM.xlsx). Two human forebrain organoid lines, each with control and two PCCB knockdowns. Day 60 lysate GABA, two organoids pooled per sample, three hours of α-ketoglutarate (α-KG) versus PBS. The same control enters G1 and G2 within a line. Five to eight sheet entries per condition. This is one experiment family outside WWOX.

**Recalculation.** In U2F, control mean GABA rises from 115.76 to 142.06 pg/mg. In U1M it rises from 69.09 to 82.95. Define gap closed as the difference between the two shifts divided by the control minus knockdown difference at baseline. For comparison, ignoring movement in the control yields the penultimate column. These are ratios of group means on the absolute assay scale.

| Line and contrast | Knockdown PBS → α-KG | Gap before → after | Increment beyond control | Omit one entry, increment | Ignoring control shift | Gap closed |
|---|---:|---:|---:|---:|---:|---:|
| U2F G1 | 67.18 → 103.79 | 48.58 → 38.27 | +10.31 | +5.98 to +14.07 | 75% | 21% |
| U2F G2 | 91.45 → 119.92 | 24.30 → 22.14 | +2.16 | −1.33 to +5.93 | 117% | 9% |
| U1M G1 | 58.98 → 69.31 | 10.10 → 13.64 | −3.54 | −4.15 to −2.58 | 102% | −35% |
| U1M G2 | 50.03 → 72.46 | 19.06 → 10.49 | +8.57 | +7.28 to +10.38 | 118% | 45% |

**Sensitivity.** The treated group remains below its treated control in all four contrasts. The decrease of the gap in U1M G2 and the increase in U1M G1 survive individual omissions. Yet U1M G1 changes sign with medians (+0.74), and its ratio of relative shifts is 0.979. A small absolute baseline gap magnifies percentages. Standard errors for the four increments, if entries were independent, are 12.35, 9.52, 1.95 and 3.38. Missing batch and pairing information prevent confirmatory inference. The defensible result is a common pool response and a variable increment.

**Energy.** U2F relative ATP averages 1.000, 0.518 and 0.710 (NC, G1 and G2). Relative oxidant signal averages 1.000, 1.352 and 1.249. Succinyl-CoA averages 196.55, 93.78 and 106.47 ng/mg. These are different panels of Fig. 4b–f. No corresponding recovery of those endpoints with α-KG is documented here. Inferring de novo synthesis or inhibition from bulk GABA would require separate evidence.

**Network.** U2F network firing means relative to control are 1.803 and 3.440, while normalized synchrony measures are 0.559 and 0.618. In U1M they are 2.454 and 1.783 versus 0.349 and 0.310. Fig. 5 and S5 are separate older samples seeded on day 160. Recording began seven days later. The source sheets lack sample identifiers and some columns differ in length. No electrophysiological rescue by α-KG was established. Count the wells and independent lines separately from entries.

**WWOX boundary.** [PMID 34268881, Fig. 1E–F](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/) reports higher GAD67 in WWOX-deficient organoids. [PMID 34634460, Fig. 4G–H](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) reports smaller spontaneous inhibitory currents in a different mouse model. [Cycle 207](specificity207.md) did not establish reduced Pccb in cortical Pvalb-labelled cells. First establish which of recruitment, synchronous charge per spike and total charge fails. Neither a shared deficiency nor its reversal follows from these models.

**Availability.** [PMID 6699641, abstract](https://pubmed.ncbi.nlm.nih.gov/6699641/) found slow label incorporation into GABA despite fast α-KG conversion to glutamate in synaptosomes. [PMID 6126832, abstract](https://pubmed.ncbi.nlm.nih.gov/6126832/) found readier conversion of glutamine to GABA. The organoid bath does not establish a salt, formulation or brain exposure appropriate to WWOX. α-KG remains a bypass control. Retain glutamine plus pyruvate as a diagnostic comparison and C7 plus βHB on hold. Neither pair has shown incremental benefit here.

[Plan](plan208.md), [fetch](fetch208.py), [digest](208.sha256), [reader](reader198.py), [calculation](gaba208.py), [summary](summary208.tsv), [increments](rescue208.tsv), [energy](energy208.tsv). Targeted results, legend, methods, workbook and supplement. Next check redundant firing endpoints, synchrony denominators and missingness, rate dependence and compound interpretation.
