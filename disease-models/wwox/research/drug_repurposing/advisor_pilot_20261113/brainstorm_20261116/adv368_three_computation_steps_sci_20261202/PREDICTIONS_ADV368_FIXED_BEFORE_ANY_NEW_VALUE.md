# ADV-368 predictions, fixed before any further value (SCI, 2026-12-02, written about 20:05 UTC)

Hypothesis level. Not medical advice. Allele-class level only (WWOX c.410G>A, p.Gly137Glu); no individual-level detail; no dose, regimen or exposure figure of any drug.

## Disclosed leak, before anything else

While testing which public services answer a plain request (Ensembl VEP REST with the SpliceAI option, a 15 kB JSON printed truncated to 1500 characters), I read the precomputed SpliceAI delta scores that Ensembl serves for `chr16:78164183 G>A` (GRCh38, WWOX c.410G>A): **DS_AL 0, DS_AG 0.02, DS_DG 0, DS_DL 0** (positions 2 and 2). This was seen **before** this file was written. Consequence: any prediction below about the SpliceAI score of the **target** is contaminated and is marked CONTAMINATED; it is not scored as a blind prediction. Predictions about every control, about MaxEntScan on the target, and about steps 2 and 3 were fixed with no value seen. Nothing else from the predictors was read.

## Step 1: splice prediction for c.410G>A (first base of exon 5; exon 5 = c.410 to c.516, 107 nt, a frameshift if skipped)

Two explanations for what the scores will show:
- **E1, tolerated.** The acceptor of intron 4 is strong enough that the first-exonic-base G>A (a weak position in the consensus) lowers the score modestly; predictors place c.410G>A among variants with no strong effect.
- **E2, silent predictor.** The scores are low for this variant, but the calibration will show that first-exonic-base acceptor-side changes with published skipping or cryptic use are also scored low by the same predictors (a known blind spot at that position), so a low score carries no information about the RNA.

Predicted observables:
- P1-a (CONTAMINATED): SpliceAI maximum delta score for c.410G>A below 0.2.
- P1-b: MaxEntScan acceptor (23-mer, 20 intron + 3 exon bases) score of the reference at exon 5 at or above 6, and the alternate lower by 5 to 25 percent (a weak reduction, not a loss).
- P1-c: the held measured analogue c.516+1G>A: SpliceAI donor-loss delta at or above 0.9; MaxEntScan donor score lower by at least 70 percent.
- P1-d: the held negative p.Ser318Leu (c.953C>T, deep exonic, 104 nt from the donor): SpliceAI maximum delta at or below 0.05.
- P1-e: in the control set (rule below), at least one control with a published skipping or cryptic-site outcome at the **first exonic base of an acceptor** will have a SpliceAI maximum delta below 0.2 (false negative). That is my E2.
- Conclusion rule fixed now: the prediction for c.410G>A moves premise P1 toward "folded missense" only if the calibration separates the controls (every first-base acceptor-side control with skipping or cryptic use scores at or above 0.5 and every one without scores below 0.2). Otherwise P1 stays UNMEASURED and the prediction is recorded as non-informative. My expectation: it does not separate (E2).
- Counterexample that would break E2: all first-base acceptor-side controls with an aberrant outcome score at or above 0.5.

Control-set rule (fixed now, before any control score): variants at the **first exonic base of an acceptor or the last exonic base of a donor**, in genes other than WWOX, whose RNA outcome (RT-PCR or minigene) is published in a PubMed-indexed paper with abstract or full text I can open; take outcomes as the paper states them; classes: (i) skipping or cryptic-site use, (ii) normal splicing reported; include both donor-side and acceptor-side positions and both classes; every control named with its source and PMID; none dropped after its score is seen (any exclusion is listed with the reason). Controls are found by PubMed searches for exon-boundary exonic variants with RNA studies and taken in the order the search returns them, until at least 4 per class are in hand or the search is exhausted; scores are not consulted when choosing.

## Step 2: mitochondrial localisation of WWOX in public data (strategy N4)

Two explanations: (E1) WWOX is a mostly cytosolic and nuclear protein that is transiently associated with mitochondria in stress; inventories built on purified organelles or proximity labelling will not list it. (E2) a stable minority mitochondrial pool exists and appears in at least one unbiased inventory.
- P2-a: WWOX is not in MitoCarta3.0 (human), 85 percent.
- P2-b: the Human Protein Atlas subcellular entry for WWOX does not list mitochondria as a main or additional location, 60 percent.
- P2-c: UniProt Q9NZC7 lists mitochondrion in the subcellular location field with a literature-level (not by-similarity) evidence code attached to an immunolocalisation paper from the 2000s, 70 percent; the region 209 to 273 stays by similarity.
- P2-d: the net statement will be "literature-level support from immunolocalisation, no inventory-level support", so H7 and the PDH arm keep a localisation premise of low strength, not a refuted one.
- Rejecting observation (given in the assignment): WWOX absent from mitochondrial inventories and from mitochondrial fractions in the proteomic papers already held. A negative carries date, query and corpus.

## Step 3: replay of block fraction against burst incidence (Breton 2021, PMID 34634460)

Setting, from ADV-355 section 8 and the dossier: spontaneous bursts are abolished by d-APV; the delayed evoked response falls to about 0.41 of baseline at the highest stimulus (graph read, Supplementary Fig. S3C, six knockout slices; not a printed number); baseline burst rate 2.29 per minute (Results, median inter-burst interval 26.2 s converted) or 0.84 per minute (Supplementary Table S1). Free parameters named before any computation: the position of a burst threshold on the delayed-response scale, the slice-to-slice spread of that threshold, whether the d-APV used gives complete block, and the mapping from the evoked highest-stimulus readout to spontaneous bursts.
- Two competing mappings: **G (graded)**: burst incidence is proportional to the remaining NMDAR-dependent drive, so a reduction of incidence by x needs a block fraction f = x. **T (threshold)**: bursts occur while total delayed response stays above a slice-specific threshold lying between 0.41 and 1.0 of baseline; the f needed for a given reduction depends on where the threshold sits and cannot be fixed from printed numbers.
- P3-a: the two mappings agree only at f = 0 and f = 1; for a 50 percent reduction G needs f = 0.5, T needs anything from near 0 to near 1 depending on the free threshold, so the printed numbers do not choose between them.
- P3-b: the choice of baseline rate (2.29 or 0.84 per minute) changes the observation time and burst counts needed to see a stated reduction (a factor of about 2.7) but not the block fraction required, because f is defined on fractions; I expect the comparison table to show this and the two rates not to matter for f.
- P3-c: with G, a block of 30 percent of the NMDAR-dependent component should give a 30 percent reduction of incidence; with T, the same block gives 0 percent reduction if the threshold sits below 0.82 of baseline (1 minus 0.59 x 0.3, using the graph-read 0.41 and complete d-APV block), and abolishes bursts above it.
- Rejecting observation (for the pair): in new matched slices, a partial block that reduces the NMDAR-dependent late charge by about half and reduces burst incidence by less than a fifth rejects G; a reduction by more than four fifths at about half block rejects G in the other direction and needs a T with a threshold near the baseline.
- This is arithmetic on printed numbers, not a simulation of the report's construction.

No score of any predictor, and no printed value of the paper beyond the numbers named above, was used to write steps 2 and 3.
