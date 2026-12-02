# ADV-356 predictions, fixed before any verification value was computed (SCI, 2026-12-01)

Hypothesis level; not medical advice; variant-class level only; no dose, regimen or exposure figure of any drug appears in this package.
Written after reading the external report (dose and exposure quantities masked on reading) and after reading what LEGEND holds (dismissal ledger, Q230P analyses, registry records, PubMed abstracts for the unread pY33 papers), and BEFORE: any UniProt request, any computation on the held AlphaFold file, any full-text re-read of a paper for a number, and any delegate dispatch.

## Central question (ADV-356 Part 5)

Is the pharmacology of residual WWOX function separable by genotype class (Q230P versus G137E), and which measurement separates it?

## Two plausible explanations

* **E1, allele-class separation (the report's reading).** Q230P is a folding or clearance lesion (low steady-state protein, proteostasis-responsive); G137E is a cofactor-site lesion of a folded protein whose WW domains and PPxY surface are intact (scaffold-competent, not proteostasis-responsive, Src-axis-relevant). Predicted observable, in one matched expression system with the same tag, promoter and lysis: steady-state level Q230P clearly below G137E; Q230P level rises under proteasome, lysosome or CMA blockade while G137E level is near wild type; G137E retains WW1-dependent partner binding; wild-type NAD(H) binding is lost in G137E only.
* **E2, no separation at the level the report claims.** Structural-context classes (burial, helix propensity, motif distance, AlphaMissense) do not predict measured WWOX missense abundance, and the Q230P datum that exists is an abundance endpoint of a soluble-lysate Western blot, not a fate. Both alleles are reduced or both are insoluble, or G137E is also destabilised because dinucleotide-fingerprint lesions in SDR folds often destabilise the fold; the Src-axis direction is itself unsettled (opposite signs in 15070730 and 32185845, different assays). Predicted observable under E2: G137E steady-state level is not near wild type (or Q230P is not rescued by blockade), and WW1 partner binding of G137E is reduced; the report's genotype table would then not predict pharmacology.

## Strong counterexample to E1 (held, named before analysis)

LEGEND's own census (`wwox_missense_stability_census_20260922.md`, verdict section) found that across the six WWOX missense variants with any protein-level measurement, ThermoMPNN predicted stability was inverted against measured abundance (highest predicted destabilisation had normal protein; the lowest had the only demonstrated accelerated turnover, a benign-class variant). A structure-derived "mode of failure" label has therefore already failed once as a predictor of WWOX abundance in this repository. The report's own limitation sentence concedes that the folding-versus-binding-site split "rests on structural context rather than on the score".

## Predicted verification outcomes (stated before any value)

| # | Item | Prediction |
|---|---|---|
| 1 | Report: "no published functional data exist for Q230P" | DIFFERENT: one abundance endpoint exists (patient fibroblasts, Johannsen 2018, PMID 29808465, held at full text), interpretable only as "not detected in the soluble RIPA fraction"; none for G137E |
| 2 | Report: "no knock-in model" | Expected true for Q230P and G137E; to be searched with strings and date, not asserted |
| 3 | 15070730 versus 32185845 | The two assays differ (cell co-IP with Src and a Tyr33 mutant versus in-vitro ITC and fluorescence anisotropy with synthetic phosphorylated WW1 and a p73 peptide); the report's "complex recruitment" reading is its inference, not data; 32185845 is abstract-level only (no PMC id) |
| 4 | Independence of the pY33 apoptosis evidence | At least 4 of 12514174, 16219768, 18371080, 15664696 share one senior investigator (Chang NS); 24899407 is independent but hepatocellular, not neuronal; 18371080 (adult rat brain, neuroblastoma line) and 15664696 (adult retina) are neuronal; none is developmental |
| 5 | 30356099 counts | Q230P: four carriers in the new series (report says four families: possible difference); G137E: the dossier already notes "3 families" in the secondary table against two in the primary table; ascertainment is by molecular diagnosis in epileptic-encephalopathy patients, protein consequence "not based on experimental evidence" |
| 6 | 17019711 | Combined DNMT plus HDAC inhibitor in an epigenetically silenced lung cancer line; valproate is not tested; DIS-003 and the valproate line are not changed |
| 7 | GxxxGxG at 131 to 137 | REPRODUCED from UniProt Q9NZC7 (one match) |
| 8 | PPxY at DVL2 565 | REPRODUCED from UniProt O14641 |
| 9 | Torsions and H-bond distances | Within about 2 degrees and 0.1 angstrom of the report's values if its model version matches the held file; the held file's version may differ |
| 10 | 620 orthologues, AlphaMissense values, CNS MPO, Dirichlet weights | NOT TESTABLE FROM HELD DATA (orthologue count is date-dependent; the others are the report's constructions, named once and not imported) |
| 11 | Revival triggers | DIS-003 not fired; DIS-004 not fired for 4-PBA (no HDAC-free comparator, no CMA confirmation in WWOX); DIS-006 already fired in its own earlier form; DIS-007 not fired (no validated catalytic-lesion exemplar); no new trigger from this report |

## Falsifiers

Row 4 falls if three or more of the four papers have no author in common. Row 6 falls if valproate or a single-agent HDAC inhibitor is in the paper. Row 7 and 8 fall if the regular expression returns zero or several matches. Row 11 changes if the report supplies a measurement (not a rationale) that meets a trigger text.
