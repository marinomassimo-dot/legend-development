# ARC, EGR1 and NPTX2 rise in mouse neocortical slices during 4-aminopyridine epileptiform activity (PMID 38664009): an adverse control for gene-only screens, not a WWOX result

ADV disposition, 2026-12-17. Origin: a bounded retrieval and curation check requested by the strategy session (STRATEGY-64, local MEETING). At revision 3c4a33378 the public Atlas answered the compound name (dalfampridine, with its dossier) but returned no record for PMID 38664009, so the adverse control of the Gene Compass screen could not be found by its source. Class: DATA from a deposited table, not a WWOX model. No compound ranking, programme or treatment inference follows.

## What is kept
- Source: Vaughan et al., eNeuro 2024, PMID 38664009 (4-aminopyridine is dalfampridine, also written 4-AP, 4AP or fampridine; one Methods sentence misnames it "4-aminopyrimidine", while the abstract and the experiment identify 4-aminopyridine). Mouse C57BL/6, about 12 weeks, neocortical slices, 3 hours of exposure with intense epileptiform discharges, 8 exposed slices (5 male, 3 female) against 6 control slices (3 male, 3 female).
- Author-reported log2 fold changes, exposed over control, from Extended Data 3-1 (rows 36, 32, 25 and 2; the row numbers are those of the spreadsheet): Arc +2.45 (adjusted P 3.4e-8), Egr1 +1.26 (6.2e-9), Nptx2 +1.03 (1.7e-11), Npas4 +4.15 (2.0e-45). The paper's text lists Arc, Npas4 and c-Fos among the most upregulated immediate early genes (82 genes up, 28 down).
- The screen that uses this as an adverse control, with the same figures and the full table: `disease-models/wwox/research/drug_repurposing/arc_egr1_screen_20261214/extension13/README.md` (row on dalfampridine) and `disease-models/wwox/research/drug_repurposing/arc_egr1_screen_20261214/extension13/four_ap.tsv`; context in `disease-models/wwox/research/drug_repurposing/gene_compass_20261215/README.md` (paragraph on the risk of rewarding activity). Dalfampridine dossier: `disease-models/wwox/research/drug_repurposing/continuous_compounds/dalfampridine/README.md`.

## Why it matters
During epileptiform activity ARC and EGR1 rise. A gene-only readout that rewards a rise of ARC and EGR1 can therefore be met by hyperexcitability and must not be read as restored network function. This changes how a screen result is interpreted, not a ranking, and it does not decide the separate axonal hypothesis for dalfampridine.

## Verified by ADV (2026-12-17)
- The deposited table `eneuro-11-ENEURO.0520-23.2024-s003.xls` (public PMC open-data copy, sha256 e3b403d5eea7931f121833f8323e49a752ed6300020f4e0551a2fc88ecd6e87f) was read: the rows, names, log2 fold changes and adjusted P values above match `four_ap.tsv`. In the same table the statistic column has the opposite sign to the log2 fold change for every gene checked (for example Arc statistic -6.53 against +2.45), which the authors do not explain in the passages read.
- Passages read through the PMC text route (Methods, Results and the legend of Figure 3; figure images not seen, no read receipt recorded, not a complete read): the unit of analysis is the slice; the number of mice is not stated there, and the Introduction describes control slices taken from the same brains; the paper itself raises that the changes could come from the drug or from the induced activity.
- Direction: the text states upregulation for Arc (named among the largest) and for immediate early genes as a class (abstract). Egr1 and Nptx2 are not named in the text read; their direction rests on the author log2 fold change column and the heatmap direction described by the screen, not on the figure image, which ADV did not see.
- Not checked by ADV: Extended Data rows beyond these four genes, the Figure 3C image, a possible second heading of the same figure (the legend letters in the text read do not match the panel names used by the screen), and any independent replication.

## Limits that bind any use
- Not WWOX, not a rescue, not a treatment experiment: this is a stimulated state in healthy adult slices.
- Unit is the slice (8 against 6, five male and three female exposed); the animal count is not given in the passages read, and slices from shared brains are not independent animals.
- One dataset, one origin, shared with the Gene Compass screen. The opposite sign of the statistic column is unresolved: the direction follows the author log2 fold change and the paper's own wording.
- Drug effect and induced activity are not separated by the authors.
- Search aids: this note and its finding carry the names 4-aminopyridine, 4-AP, 4AP, fampridine and dalfampridine, the PMID and the accession PRJNA1032094.
