# ADV-376 result: vector-anchored primers and product sizes for the RNA readout brief (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Gene and variant class only (WWOX c.410G>A, p.Gly137Glu); no individual-level detail; no drug, dose or concentration. No mandate bound or touched.

Cost (session_model_census, own project folder, 55 turns of this window, model claude-sonnet-5-5, effort high): peak context 171,629; cache read 5,378,488; output 59,490. One delegate (sonnet, medium): 34,051 tokens, 6 tool uses. No spend, no outside contact, no login used.

Outcome of the check on the assignment: **G1 closed for the design, with one stated assumption that the laboratory must confirm on the vector sequence file** (the file needs a login and was not downloaded). The brief now carries a dated section 13 at its foot (history kept) and is sendable subject to that confirmation.

## What was found

1. **The vector.** Addgene 32485 pSpliceExpress is a Gateway destination vector (public map, 6,920 bp; attP1, attP2, ccdB, chloramphenicol and ampicillin resistance; the vector exons are not annotated). Per the vector paper (PMID 18930792, PMC2821805) the insert sits in the intron between two constitutive rat insulin exons (named exons 2 and 3 of rat insulin 2 in the 2021 review, PMID 34068052, PMC8152502); cloning is by BP recombination of an insert made with attB-tailed primers.
2. **Vector-anchored primers.** A published pair in the two vector exons, used in 293T cells (Payer et al., NAR 2019, PMID 30418605, PMC6326789): V1. Both primers match the rat Ins2 transcript exactly and once; insulin-only product V = 222 nt. A short pair V2 designed here (untested): V = 109 nt. Neither pair has a site in WWOX (minimum mismatches over 30 human WWOX transcript cDNAs: 5 or more for every primer). The V1 reverse primer is within 2 mismatches of human INS; mock-transfected and no-RT controls are written into the brief.
3. **A second design gap, G1b, found while reading the vector structure.** The brief's M2 insert starts at the first base of exon 4 and ends at the last base of exon 6, with no acceptor in front of exon 4 and no donor behind exon 6, so the "exons 4+5+6" product it predicts is not a prediction for that construct. Repair: M2' = intron 3 last 250 nt + M2 + intron 6 first 150 nt (1,575 nt). M1 (607 nt) and the exon 8 control (765 nt) are unchanged. Untested: that these flanks are enough.
4. **Sizes.** Every outcome is V + the insert-exon nt (tables in section 13.5 of the brief; `receipts/minigene_sizes.txt`). Examples, M2' with V1 / V2: normal 597 / 484; exon 5 skipped 490 / 377; acceptor at c.412 (2 nt lost) 595 / 482; exon 4 skipped 418 / 305; exon 6 skipped 508 / 395; all three skipped 222 / 109. M1 with V1 / V2: normal 329 / 216, exon 5 skipped 222 / 109, c.412 acceptor 327 / 214. Exon 8 control: 487 / 374 normal, 222 / 109 skipped. For M1, exon 5 skipped equals the "no insert exon" band by construction.
5. **Nine exonic AGs, not three.** The mutant exon 5 contains nine AG dinucleotides (acceptor-use would lose 2, 17, 58, 70, 76, 81, 84, 99 or 102 nt); the earlier brief named three. The eight upstream intron-4 AGs add 66, 82, 100, 145, 185, 188, 195 and 227 nt (equal to the earlier list).
6. **Which readout separates the 2-nt product.** Capillary fragment analysis of a fluorescently labelled primer at single-nucleotide resolution, plus Sanger sequencing of every band (agarose is not enough). The short pair V2 is preferred for it (482 against 484 instead of 595 against 597); this is an expectation of the method, not a result.

## Predictions against outcome (file `PREDICTIONS_ADV376_FIXED_BEFORE_COMPUTING.md`)

| Prediction | Outcome |
|---|---|
| P1 (post-hoc, disclosed: the published primers were placed on the rat transcript before the file was written) V = 222 | 222; same by the blind reader |
| P2 no WWOX site with 3 or fewer mismatches; V1 forward not within 3 mismatches of INS | holds: WWOX minimum 5 (V1 R), 6 (V1 F); INS 5 (V1 F). Not predicted and found: V1 reverse is 2 mismatches from INS; V2 forward 4 from INS (no V2 candidate with 5 or more existed in the window, so the threshold was 4) |
| P3 M2 lacks an exon-4 acceptor and an exon-6 donor inside the insert (G1b) | confirmed by the insert ends (first and last 20 nt are exon sequence); the splice consequence is a reading of the vector structure, not an experiment |
| P4 sizes are V + insert-exon nt; M1 skipped = V | confirmed |
| P5 2-nt product needs fragment analysis; a shorter amplicon is better | stated as method expectation; V2 gives 109 against 222 for the insulin-only product |

## Blind recompute (one delegate, sonnet, medium)

The delegate saw only the sequences and the rules (`DELEGATE_BRIEF_BLIND_RECOMPUTE.md`) and wrote `delegate_blind/`. It reproduced V1 = 222, V2 = 109 and every product size in the three constructs for both pairs (checked by me: every size of my tables occurs in its file; spot rows read one by one), the first check (exons equal the CDS), and found the nine exonic AGs. One difference was in my own receipt, not in its work: my first catalogue print was truncated to six exonic AGs by a slice; fixed, rerun, now nine. Its Task 3 paragraph contains an unfinished draft sentence about duplicate lengths; its script output (no duplicates) is the statement I used and my script gives the same.

## Limits

Vector sequence file not read (login, not used); vector exons assumed intact rat Ins2 exons; V2 untested; specificity is a transcript-level ungapped scan only; insert primers not ordered; sufficiency of the M2' flanks untested; the brief section 5 controls are unchanged except for the sizes in 13.5. Not touched: the frozen RP-045 prediction, the sealed ADV-174/ADV-175 material, any mandate, SCI_CODEX.

## Files

`COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md` (in `../adv369_rna_readout_brief_sci_20261202/`, section 13 and a dated line in section 12); this folder: `PREDICTIONS_ADV376_FIXED_BEFORE_COMPUTING.md`, `DELEGATE_BRIEF_BLIND_RECOMPUTE.md`, `delegate_blind/`, `receipts/minigene_sizes.py` and `.txt`, `receipts/insert_primers.py` and `.txt`.
