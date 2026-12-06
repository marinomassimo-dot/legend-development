# ADV-566 follow-up (a) (b) (c): IT48-Q01 text, WO-23 re-search, open-access lists (IT, 2026-12-06)

Hypothesis level; nothing here is medical advice. PubMed items according to PubMed, with DOI links. Access facts are from the Europe PMC REST `search` (`EXT_ID:<pmid> AND SRC:MED`, `resultType=lite`, run 2026-12-06 21:10 UTC); "isOpenAccess" is Europe PMC's flag, not a licence check.

## (a) IT48-Q01

Checked by content: the row's blocking_reason **already** said the 'route not run' wording is stale (PRESIDIO-006, 2026-11-15) and that two string sets had run; my earlier note that the text was stale misread it. I added one dated line (2026-12-06) stating that no step is waiting to be run and that the blocker is a second peer-reviewed measurement at a stated P13-P17 window. No status change.

## (b) WO-23: does any document pair a Tau phospho readout with a beta-catenin readout under GSK3 inhibitors of different classes in one neural system?

Earlier search (IT35, nb2, 2026-11-08): 3 PubMed strings plus an access check; three papers left unreached (PMIDs 16014628, 14511119, 39798400); the row said "not re-searched since 2026-11-01" (superseded by that run).

New PubMed search, 2026-12-06 (PubMed tool): `(GSK3[Title/Abstract]) AND (tau[Title/Abstract]) AND (beta-catenin[Title/Abstract]) AND (non-ATP-competitive OR ATP-competitive OR substrate-competitive OR allosteric)`: 4 records (40866602, 33218072, 20831597, 11696357). A natural-language string (inhibitor classes, comparison) returned 0 records (PubMed AND-joined it). Not found after: these two strings, PubMed, 2026-12-06; abstracts only for the other three; this is not an absence claim.

| PMID (DOI) | What it is | Fits the question? |
|---|---|---|
| 33218072 ([10.3390/ijms21228709](https://doi.org/10.3390/ijms21228709), Rippin 2020, Int J Mol Sci, **open access, PMC7698860**) | substrate-competitive GSK-3 inhibitor ("4-4") designed by virtual screening; tested in SH-SY5Y and mouse hippocampal primary neurons (from 1-day-old pups) | **Half**: see below |
| 11696357 ([10.1016/s0014-5793(01)02990-8](https://doi.org/10.1016/s0014-5793(01)02990-8), Culbert 2001, FEBS Lett) | PC12 cells, ATP-competitive SB-216763 and SB-415286 against FRAT1 overexpression; tau and beta-catenin readouts in the abstract | already abstract-read 2026-11-08 (`FTR-20261108-11696357-97`); PC12 cells, a protein-based second arm, not a small-molecule class pair |
| 20831597 ([10.1111/j.1471-4159.2010.06988.x](https://doi.org/10.1111/j.1471-4159.2010.06988.x), Soutar 2010, J Neurochem) | cortical tissue lacking both GSK3 isoforms; phosphorylation of tau residues and beta-catenin altered; one ATP-competitive inhibitor used on isoform sensitivity | not an inhibitor-class comparison |
| 40866602 ([10.1007/s00204-025-04174-1](https://doi.org/10.1007/s00204-025-04174-1), Liu 2025, Arch Toxicol) | review of GSK-3 inhibitor classes | no primary data |

**Targeted read of PMC7698860 (open-access full text via Europe PMC `fullTextXML`; the passages on tau and beta-catenin, Figure 7 legend and Methods 4.8 were read, not the whole paper; no read receipt was recorded; this is a question-driven partial read):**
* Mouse hippocampal primary neurons (1-day-old pups), 4 h treatment: **beta-catenin** immunostaining rose after both the substrate-competitive compound 4-4 and the ATP-competitive CHIR99021 (Figure 7B; signal per cell, mean of 60 cells, one-way ANOVA with Dunnett's test; the legend states the cells as the unit).
* **Tau Ser396**: reduced "following treatment with 4-4" (immunoblot, Figure 7C, three independent experiments, Student's t-test). The text, legend and Methods name **no CHIR99021 arm for tau**.
* So the paper pairs the two classes for the beta-catenin readout and gives the tau readout for one class only: **the paired design the question asks for (both readouts under both classes in one neural system) is not met by this paper**. It is the closest document found and it is a half-match: ATP-competitive and substrate-competitive, beta-catenin in both, tau in one, neurons, mouse hippocampal culture. Concentrations are in the paper and are not carried here.
* Limits: one compound ("4-4") out of five designed; the abstract's "reduced tau phosphorylation" is for that compound; the full text figure images were not inspected, only text and legends.

Effect on the row: PARTLY-ANSWERED remains; one dated line added to WO-23 naming the half-match and its limit. No change of rank, direction or compound.

## (b) IT59-Q05 supply-list papers: open-access check

| Paper | PMID | Europe PMC | Result |
|---|---|---|---|
| Song and Moyer 2018, J Neurophysiol | 28978762 | PMC5866461, isOpenAccess N, hasPDF N | not open access; PMC record is the abstract only (as the earlier search recorded) |
| Routh et al. 2022, J Neurophysiol | 36129187 | PMC9576169, isOpenAccess N, hasPDF N | same |
| Wang et al. 2016, Int J Neural Syst | 27464853 | no PMC copy, N | not reachable |
| Huggenberger et al. 2009, Cereb Cortex | 18775844 | no PMC copy, N | not reachable |

None is open access, so none was read (per the instruction, a read only if open access, and per the standing rule no PDF request). IT59-Q05 stays as it is.

## (c) The 22 CORPUS rows with only partial or abstract receipts: is a complete text obtainable? (list only, nothing read)

| Group | Rows | Count |
|---|---|---|
| Open access in Europe PMC (isOpenAccess Y, PMC full text) | P318 (25649963), P372 (36498839), P231 (29164763), P237 (25789010), P239 (31123603), P278 (32764489), P283 (25612104), P289 (41141138), P325 (22615609), P348 (41124647), P360 (22479346), P361 (25891642), P379 (25708809) | 13 |
| In PMC with a PDF but not flagged open access (a free copy exists; the licence was not checked) | P229 (27339895), P287 (18620777), P299 (24308844), P313 (30335523), P357 (19366691) | 5 |
| No PMC copy found (publisher access only) | P277 (17909041), P304 (25738261), P307 (16061658), P316 (22842668) | 4 |

13 + 5 + 4 = 22. Reading any of the 13 or 5 to a complete read would need a manifest, locators, a receipt and a PAPER record each; none was started. Registry relevance of these rows is mostly Tier C LOW (non-neural cancer papers) except P318 and P372 (Tier B), so the 13 open-access rows are not all worth a complete read; that triage is ADV's.

## (b) addendum, same day (ADV triage item 3): Rippin 2020, Figure 7 image inspected

ADV asked for a complete read of Rippin 2020 only if it was needed to close WO-23 with the compound/CHIR pair. It is not: the one thing that could close it is a CHIR99021 lane in the tau blot, and the image answers that. The Figure 7 JPEG (`ijms-21-08709-g007.jpg`, from the Europe PMC `supplementaryFiles` zip of PMC7698860; the direct `europepmc.org/.../bin/` URL returned HTTP 403, 5,187 bytes, a result) shows panel C with two groups only, Ctrl and 4-4 (ptau, tau and beta-actin bands; bar graph ptau/beta-actin as fold of Ctrl, 4-4 about 0.6, one asterisk), **no CHIR lane**. Panel B shows NT, Ctrl, 4-4 and CHIR on beta-catenin (fold of control read off the bar graph: 4-4 about 1.45 with two asterisks, CHIR about 1.65 with three; approximate, read from the plot, not from a table). So the half-match stands and WO-23 stays PARTLY-ANSWERED. No complete read was started and no receipt recorded for PMID 33218072; the image check is a targeted look, not a read.
