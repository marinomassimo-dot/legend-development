# ADV-610 RESULT — question B (graded loss G versus one interface S) on held allele tables

SCI (fresh window, no mandate bound), 2026-12-09. DISCOVERY funnel: not judged against the Foundation lab-contact bar.
Reference genotype class only; class-level tabulation (one unit per family, no ages with country or sex, no family
links). Nothing here is medical advice. No delegate used. No dose, regimen or concentration anywhere.
PREREG: `PREREG_adv610.md`, sha256 `21c57128761097fc308d4c5d49028886b45d1a19c326da493c6fd4f480443a64` of the file as first
written, 2026-12-09T08:04:30Z, before any allele table was opened (`PREREG_adv610.sha256`); two dated changes were appended
afterwards and are discussed in section 1. Cost: see the last line.

## 0. Answer first

1. **B cannot be decided from held human data, and neither G nor S gains.** The "milder end" is two families (one P47T
   family of four siblings, one G372R family of two; confirms ADV-607 #147), so the contrast that defines S, two different
   interfaces lost, rests on n = 1 family per allele. Within-allele spread of those two alleles cannot be estimated at all.
2. **The strong counterexample is real but does not trigger the PREREG STOP rule: UNDERPOWERED, not refuted.** Among the
   severe-end missense units the survival-axis spread inside one allele (Q230P, three or four families) is about as large as
   the spread between alleles (within 0.31 to 0.50 class steps, between 0.33 to 0.38; ratio 0.8 to 1.5), but the rule
   needed three genotype groups with two or more classed families and the held tables give one (strict) or two (allele-level).
   Adding the two SCAR12 families makes between-allele spread larger than within (ratio 0.45 to 0.81): that whole difference is
   those two families.
3. **Two scales, two readings, one lesson.** On the literal reading of my own scale every held severe-end patient is
   profound, non-ambulant and non-verbal, so within-allele spread is zero by construction; the real within-allele variation
   is on the survival axis (death before 5 y versus alive at or past 5 y), the axis CLAIM 017 uses. Development and survival
   look like two axes; the allele sets the first (a gap between SCAR12 and everything else) far better than the second.
4. **Step 2 (exploratory only, as the PREREG fixed for the underpowered branch):** G372R is tied with L239R as the second least buried of eight
   SDR alleles (seven with a DEE-class unit, plus G372R; 73rd percentile of neighbour count in the held AlphaFold monomer; H150P lower);
   one allele at that rank is not a split. The G prediction (rank by predicted destabilisation tracks severity) fails in the
   held ThermoMPNN table: P47T, a mild allele, has the second-highest value of 17. No conservation file is held, so the S
   prediction on conservation is untested.
5. **Step 3: no adult null or conditional contrast is held** (the held null and neuron-conditional RNA-seq is hippocampus,
   P17, one age; the P47T data are adult cerebellum). Not computable.
6. **Two things found on the way that matter more than the scores:** (a) the two mild alleles are not one mechanism in held
   data: P47T has measured WW1-PPPY peptide-binding loss with protein present; G372R has only a qualitative "barely any signal"
   organoid read and no binding datum; (b) a source-label slip in a held table (Piard Supplemental Table 2 lists P47R
   "homozygous, Mallaret", where Mallaret reported P47T).

## 1. Method and the two dated changes

Order followed: RP-061 and RP-015 read first (section 5); PMIDs resolved with `registry_records.py` (PAPER 018 = 36779245,
PAPER 040 = 33916893, PAPER 117 = 30356099, PAPER 042 = 24369382; PMC ids PMC10952634, PMC8067556, PMC6752669, PMC3914474);
tables read from held files under `files/` (Oliver Tables 1 to 3 and Supplement S2 xlsx; Piard Supplemental Tables 1 and 2
xlsx; Banne Table S1 text extraction; Mallaret reader text; UniProt json) and the held reconstructions
(`oliver2023_table1_independent_reconstruction_20260921.md`, `ft116_cohort_triage_20260921.md`). ft116 / PMID 37583270
(Nagarajan): the held triage states zero new missense alleles, so it contributes no unit.

* **Change 1 (after I had seen the tables; not blind).** Rule B.2's clause "WOREE-class DEE with no development" would put every
  severe-end patient in class 3. Primary scale used: 3 = died before 5 y; 2 = DEE with last known age at or past 5 y; 1 = SCAR12-class;
  alive under 5 y = censored. Literal scale kept as sensitivity. The choice matters: it moves the within/between ratio from "0 by
  construction" to 0.8 to 1.5. A reader should discount the primary scale for having been chosen after data contact.
* **Change 2.** The AlphaFold monomer for Q9NZC7 (v2.0) and the ThermoMPNN saturation table are already held in
  `disease-models/wwox/analysis/data/`, so no outside structure fetch was made; no outside contact beyond PubMed.
* Not done: any new conservation analysis (no MSA held, nothing installed).

## 2. Step 1: the table and the spread (`units_table_adv610.tsv`, `spread_computation_adv610.tsv`)

19 family-level units (17 missense-bearing DEE-class, 2 SCAR12-class) plus 3 excluded rows; per cell the paper, table and
row group are in `units_table_adv610.tsv`, and the "what is NOT held" column is filled for every row. Held evidence per
source, stated once:

| Source | Held depth used | Held | Not held |
|---|---|---|---|
| Oliver 2023, PAPER 018, PMID 36779245 | Table 1 and 2 of the body (xml); Supplement S2 xlsx | genotype and age/outcome of 13 patients; 62 literature rows of alleles | S2 has no phenotype, age or survival for the 62; 13 of 15 missense/missense of the pooled 75 cannot be tabulated |
| Piard 2019, PAPER 117, PMID 30356099 | Supplemental Tables 1 and 2 (xlsx) | genotype, age at last exam and age at death for 18 genotyped patients | two columns carry no genotype; the 20 are all profound |
| Banne 2021, PAPER 040, PMID 33916893 | Table S1 text extraction (one row per variant group) | Johannsen Q230P pair, Serin L239R, SCAR12 rows | row text, not the primary papers; Johannsen (PMID 29808465) has no PMC body |
| Mallaret 2014, PAPER 042, PMID 24369382 | reader text | P47T and G372R families, WW1 pull-down, the "partial loss of function" sentence | ambulation and ID grade of the SCAR12 families; G372R protein; Figure 1 conservation (figure-only) |

Spread, family-level, mean absolute class difference over pairs of different families (within = same genotype group):

| Grouping, scale, set | classed units | groups with 2+ families | within | between | ratio |
|---|---|---|---|---|---|
| strict genotype, primary, DEE-class only | 10 | 1 (Q230P hom) | 0.50 (6 pairs) | 0.33 (39) | 1.5 |
| strict genotype, primary, with SCAR12 | 12 | 1 | 0.50 | 0.62 (60) | 0.81 |
| allele-level, primary, DEE-class only | 10 | 2 (Q230P, E17K) | 0.31 (16) | 0.38 (29) | 0.82 |
| allele-level, primary, with SCAR12 | 12 | 2 | 0.31 | 0.70 (50) | 0.45 |
| literal scale (all four rows) | 17 to 19 | 3 | 0 | 0 to 0.49 | 0 or undefined |

**STOP rule as fixed (B.4):** needs 3 genotype groups with 2+ classed families and within at least between. Held tables give
1 (strict) or 2 (allele-level): the test is UNDERPOWERED, so I did not stop; I ran step 2 as exploratory. Reading of the rows:
the within-allele spread is not small (Q230P homozygous families span death before 5 y to survival past 20 y across the held
cohort tables, as RP-061 already recorded), and the between-allele spread among severe-end alleles (0.33 to 0.38) does not exceed it;
the only large between-allele difference is SCAR12 against the rest, carried by two families.

Can any allele-level predictor survive? Only a **two-class** predictor (SCAR12-class versus DEE-class) is compatible with the
held rows, and it rests on two data points (one family each). A graded predictor within the DEE class cannot be told apart from
modifier noise with this n; the held Oliver finding that one versus two missense variants differ in nothing ("no evidence to
support an intermediate phenotype", quoted in the reconstruction file) points the same way and also argues against the
literature's own graded frame (Mignot 2015 abstract: null/null severe, null plus missense "intermediate", hypomorphic SCAR12).

## 3. Step 2 (exploratory, not a test) and the literature check

`position_burial_exploratory_adv610.tsv`: held AlphaFold monomer (pLDDT, Cβ neighbours within 10 angstrom, percentile within
the SDR region 125 to 414 or within WW1 16 to 49) and held ThermoMPNN ΔΔG (values for P47T 2.806, Q230P 1.514, G372R 1.583
reproduce the census table exactly, a consistency check).

* S prediction (position separates mild from severe within a domain). WW1: mild P47T (percentile 47, pLDDT 82) and severe-end E17K
  (38, pLDDT 75): pLDDT of this domain is low and the monomer lacks the dimer interface, so burial there is not interpretable.
  SDR: G372R 73; severe-end G137E 90, Q230P 90, S304F 96, S318L 84, A363P 96, L239R 73, H150P 58. G372R is tied with L239R and
  above H150P: second least buried of the eight (tied), a lean in the S direction that is one allele wide. F237L, the unresolved adult SDR case, is at 80.
* G prediction (rank by predicted destabilisation tracks severity): not supported. P47T (mild) is second-highest of 17;
  G372R (mild) is 9th; severe-end Q230P (1.51), E17K (0.73), S304F (0.07) are below both mild alleles. This repeats the
  census inversion (`wwox_missense_stability_census_20260922.md` section 6.1), now against clinical class and not only abundance.
* Conservation: not held (ESM-2 scan for Q230 only). Mallaret calls both P47 and G372 "highly conserved", so conservation
  as the authors state it does not separate the mild alleles from the rest either.
* Residue 47 carries both a SCAR12 and a DEE28 variant in UniProt (rs587777128, rs730880292), but the registry's codon-47
  boundary stands: P47R is held only in trans with a null allele, so the same-residue contrast is an unmatched genotype
  pair and is not used here as evidence either way.
* **Literature check (novelty to check, not claimed).** 2026-12-09, PubMed through the MCP search, corpus = PubMed only (no
  Scholar, bioRxiv or full text): "WWOX AlphaFold" returned 1 record (PMID 41963310, a breast-cancer cell-line
  nanoparticle paper naming WWOX as a differentially expressed gene; irrelevant); "WWOX genotype phenotype missense" returned 6
  records (36779245, 30094525, 30356099, 43135548, 40875931, 25411445), all clinical series or case reports; "WWOX SCAR12 missense"
  returned 1 (30094525). Three longer queries returned 0 because PubMed ANDed every term (a non-informative zero, discarded).
  Result: **not found after these strings, this corpus, this date**: a structure-based severity predictor for WWOX missense
  alleles. Not "no one has".

## 4. Step 3: adult null or conditional contrast

Not found after: the held public-deposit census (`public_deposit_reanalysis_census_20260922.md`, searched 2026-12-09 for adult, conditional, cKO, flox,
Camk2a, Nestin) and `repudi2021_file013_wwox_by_genotype_20260923.md` (read for its age statements); other held files were not searched, so this is
NOT TESTABLE from what I opened, not a corpus-wide negative. The held
constitutive-null and Nestin-Cre and Synapsin-Cre contrasts (Repudi 2021, PMID 33914858, File013) are **hippocampus only, P17 only**
("Hippocampus only, P17 only" in the file's own limits); the P47T contrast is adult cerebellum. There is no shared tissue and
age, so the P47T-only versus null-shared gene split cannot be computed from held data. This also closes B's mouse prediction
("a smaller copy of a null contrast in most shared genes under G, a minority under S") as NOT TESTABLE here.

## 5. How B differs from RP-061 and RP-015 (nothing duplicated)

RP-061 asked whether region separates alleles reported past 15 y from those reported only younger (7 alleles; "cannot be told
apart"; Q230P in both groups). B asks (i) whether severity varies more inside an allele than between alleles, at family level
and with a death-before-5-y axis that censors infants, and (ii) the interface question, which needs the two SCAR12 families as
the contrast. B's step 1 reuses RP-061's own Q230P observation as its counterexample and adds only the pair-level numbers.
RP-015's premise sentence is unaffected. The stability-direction note in RP-015 (2026-11-21) is respected: step 2 here is
position, not a new stability prediction, and reuses held files.

## 6. Generative section (discovery funnel): relation, combination, novelty, each with its counterexample and rejecting observation

* **Relation known but unused, a gap rather than a gradient.** In the held cohorts every severe-end patient (13 of 13 Oliver,
  20 of 20 Piard) is non-ambulant, and the allele-level difference lies in the gap between SCAR12 and the rest, not in a ramp; the
  held tables show no patient between (F237L, adult, moderate ID, is the only candidate and its causality is open). A threshold
  model (continuous residual function, a developmental threshold, survival set by other factors) reproduces this and so does S.
  Counterexample: Oliver's pooled survival difference (null/null below 50 percent at 5 y against above 75 percent with one
  missense) says allele class does touch survival. Rejecting observation: a held homozygous missense patient with a
  stated intermediate development grade (walking with support, a few words) at a position in the SDR core. Status: relation held in
  pieces (Oliver 13/13 non-ambulant, Piard 20/20); whether anyone has stated it as a threshold was not searched; no held consumer uses it.
* **New combination: the two mild alleles may lose different things.** P47T: WW1-PPPY binding lost, protein present (Mallaret
  fibroblast Western, visual, one patient; census adds adult mouse cerebellum). G372R: "barely any signal" organoid IF (n = 2
  versus 2 carrier parents, no densitometry), no binding datum, SDR C-terminal part. Q230P: protein not detected in fibroblasts and
  yet survivors past 10 y. Matrices are not commensurable, so no ranking is claimed. If the mild end is two different losses, a single
  "interface" label is wrong for the class and S, as stated, would need two interfaces. Prediction: transcriptomes of the two alleles in
  the same tissue differ in direction on a subset of genes (S) or are a graded copy (G). Counterexample: both alleles
  could lower the same partner binding that one pull-down peptide did not test. Rejecting observation: a G372R transcript or
  protein-complex contrast in an organoid or animal, and a P47T versus G372R contrast, none held.
* **Novelty to check, not claimed.** "Survival and development are separate axes for WWOX missense alleles, the allele setting only
  the first." Counterexample: Oliver's null/null versus missense survival association. Rejecting observation: a held per-patient
  table with development grade and age at death for the same alleles in which survival tracks genotype within the DEE class.
  Only abstracts searched for this phrasing; not claimed new.

## 7. What each outcome changes

* **Dose problem** (G) would support gene addition or any expression-raising lever as the unifying strategy for the milder end; **interface problem** (S)
  would support per-partner pharmacology and make the P47T mouse a model of one interface. **Held data support neither**; the
  default stays undecided. For the label: the P47T mouse is better written as "a model of one allele with measured WW1 binding
  loss and abundant protein, whose clinical anchor is one family", not "a model of the mild end" (a lead, not an edit; consistent with
  ADV-607 #147).
* **CLAIM 017's genotype-aware counselling sentence.** The held tables give it no allele-level mechanistic footing: the
  within-allele survival spread is as large as the severe-end between-allele spread, and the mild contrast is two families. The
  null/null versus at-least-one-missense pooled association (Oliver, caveated in the held reconstruction) is the part with data.
  A rewording proposal is in section 8; nothing was applied.
* **Portfolio.** An interface-specific, per-partner row is **not** earned by this table (two families); what is earned is a row
  naming the missing contrast: a matched P47T versus G372R measurement in one tissue.

## 8. Proposals (none applied; no shared consumer edited)

1. Discovery-ledger/portfolio line for ADV to place (new combination, hypothesis level): "two mild alleles, two different held
   losses; no same-tissue contrast"; resume_when: a G372R expression or complex dataset appears in the held corpus or a laboratory
   route opens (decided by ADV, not by this window).
2. CLAIM 017 wording lead: replace the implied allele-level footing by "pooled class association, within-allele survival spread
   as large as the severe-end between-allele spread; the milder end rests on two families".
3. Registry check owed by whoever holds `PAPER 117`: Supplemental Table 2 row "p.(Pro47Arg) 0 / 1 homozygous, Mallaret et al,
   2013" and no P47T row, while Mallaret reported P47T and G372R in 2014; most economical reading is a label slip. Not verified
   against the primary beyond the held reader text.
4. RP-061's range "C-terminal tail 331 to 414" for G372R conflicts with Mallaret's text ("C-terminal part of the
   dehydrogenase/reductase domain"), while Piard Supplemental Table 2 lists G372R as "No" known functional domain: three labels for one
   residue; a lead for the RP-061 consumer.

## 9. Limits

Family-level units; overlaps between reports not fully resolved (Q230P rows from Oliver, Piard and Johannsen may overlap); the
scale was refined after data contact; n is 12 classed units; censoring by publication age, not follow-up; Johannsen and Serin
are known only as Banne rows; the P47T and G372R families' ID grade and ambulation are not stated in the held text; structure
monomer lacks the dimer interface and the WW1 pLDDT is low; no conservation file; PubMed only.

## 10. Files

`PREREG_adv610.md`, `PREREG_adv610.sha256`, `units_table_adv610.tsv`, `spread_computation_adv610.tsv`,
`position_burial_exploratory_adv610.tsv`, this file. Temporary scripts (xlsx dump, burial, spread) stayed in the job tmp
directory; their logic is in section 2 and the TSV headers.

**Cost (session_model_census.py, this window, 77 turns, sonnet-5-5, effort high, no delegate):** first-turn context 33,149; peak context 225,383; cache read 9,527,615; output 70,141 tokens.
