# PREREG — ADV-610 question B (graded loss G versus one interface S), written before any table is built

Written by SCI (fresh window, no mandate), 2026-12-09, reference genotype class only. Nothing below is medical advice.
What I had seen before writing this: ADV-607 section 2B and ADV-609 section 6 (text only), the PAPER 018/040/117/042
registry headers (PMIDs resolved: 018 = 36779245; 040 = 33916893; 117 = 30356099; 042 = 24369382). I have opened NO
allele table, NO per-patient row and NO structure file in this window.

## A. Fixed from ADV-607 section 2B (verbatim in substance, not reworded)

* G (graded): both mild alleles retain partial amounts of the activities the null loses; severity tracks residual function.
* S (specific): the mild alleles each remove one interaction (P47T: WW1 peptide binding; G372R, outside WW1, a different
  one); severity tracks which interface is lost, not how much.
* Prediction: if S, severe-end missense alleles of PAPER 018, 040, 117 sit at buried or highly conserved positions of the
  same domain as G372R, while G372R sits at a less conserved or more exposed position, so position separates mild from
  severe within the domain. If G, no positional feature separates them and rank by predicted destabilisation tracks
  severity.
* Strong counterexample: severity varies within an allele (CLAIM 017 Addition). If within-allele variance is as large as
  between-allele variance, no allele-level predictor, G or S, explains the spectrum; modifiers dominate.
* Rejecting observation, S: severe and mild SDR-domain alleles indistinguishable by position and conservation AND a
  within-allele spread larger than the between-allele spread. G: a clean positional split within one domain.

## B. Operational rules fixed by me now (new in this file; they define terms ADV-607 left open)

1. Unit of observation = one patient with a held phenotype class, grouped by FAMILY. Siblings of one family count as ONE
   unit for within-allele comparison (shared modifiers); a family counts once even if reported by two papers
   (patient-overlap notes in the registry are honoured).
2. Severity scale, ordinal, assigned only from what the held text states: 3 = death before 5 y or WOREE-class DEE with no
   development; 2 = DEE (any) surviving 5 y or later, or developmental delay with intractable seizures beyond infancy;
   1 = SCAR12-class (ataxia, intellectual disability, later-onset or controlled seizures, ambulation). A patient whose
   held text does not allow a class is "not classed" and is excluded from the spread, and counted in a separate column.
3. Within-allele spread = mean absolute difference in scale between all pairs of different families that carry the SAME
   genotype (same missense allele(s), same zygosity). Between-allele spread = the same quantity over pairs of families
   with DIFFERENT genotypes. Compound-heterozygous patients are reported in the table but enter the within/between
   computation only as their own genotype string.
4. STOP RULE (fixed): if at least 3 genotypes have >= 2 independent families with classed patients and
   within-spread >= between-spread, I STOP after step 1 and write that as the result; steps 2 and 3 of the order are then
   not run, and the structure file is not read. If fewer than 3 such genotypes exist, the spread test is UNDERPOWERED:
   I say so, report the numbers anyway, and run step 2 only as a position-and-conservation read marked "exploratory, not
   a test of S or G", because the counterexample is then neither confirmed nor rejected.
5. A cell is "held" only if I opened the held text (files/ full text or supplement text) and name paper, table, row. A
   cell filled from a registry summary or a dossier is marked "second-hand", never "held".
6. Any step change after this file is dated and appended below; nothing above is edited.

## C. Step 3 (only if step 1 does not STOP): is any adult null or conditional contrast held for P47T-only versus null-shared
genes (ADV-607 step 3)? If none, the sentence says so with the strings and corpus searched.

## D. What each outcome changes (fixed in advance)
* STOP (within >= between): the allele-level dose-versus-interface reading cannot be decided from held human data; B
  stays open; the P47T mouse is NOT relabelled; CLAIM 017's genotype-aware sentence is flagged as having no mechanistic
  footing in these tables (a lead, not an edit).
* Survives and a clean positional split: S gains, interface-specific row enters the portfolio as a NEW COMBINATION,
  novelty still to check.
* Survives and no positional split: G gains (dose), supports expression-raising levers.

## Log of dated changes (append only)

* 2026-12-09 ~08:40Z, DATED CHANGE 1 (made AFTER I had opened Oliver Table 1/2, Piard Supplemental Tables 1-2 and
  Banne Table S1, so it is not blind to the data; stated so the reader can discount it). Rule B.2 as written has an
  ambiguous clause ("WOREE-class DEE with no development"): every classed patient in the held severe-end tables is
  profound, non-ambulant and non-verbal, so that clause would put all of them in class 3 and make any within-allele
  spread zero by construction. Clarified reading, used as PRIMARY: class 3 = death before 5 y; class 2 = DEE with last
  known age >= 5 y (alive or dead); class 1 = SCAR12-class; alive and younger than 5 y = CENSORED, not classed. The
  LITERAL reading (all DEE = 3, SCAR12 = 1) is run as a SENSITIVITY and both are reported. Unit = family; siblings
  count once. Genotype group = same missense allele(s) plus zygosity class.
* 2026-12-09 ~08:40Z, DATED CHANGE 2 (step 2 source): a public AlphaFold monomer for Q9NZC7 (v2.0, 01-AUG-25 header)
  is ALREADY HELD at disease-models/wwox/analysis/data/WWOX_Q9NZC7_AlphaFold.pdb, with a held ThermoMPNN saturation
  table, so step 2 reads the held file: no outside structure fetch is made. Conservation (MSA) is NOT held except an
  ESM-2 scan for Q230 alone; no tool is installed here, so conservation is reported "not held" for every other residue.
