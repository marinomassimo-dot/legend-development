# Addendum A1 to the measurement brief on variant interference: an arm for the two in-frame exon-deleted WWOX products (exons 6 to 8; exon 7) (draft 1, 2026-12-04)

Hypothesis level. A design for a cultured-cell measurement on two protein products defined by the literature; it gives no treatment guidance, makes no statement about any person and is not medical advice. It concerns a class of gene variants (a reference genotype class) and carries no individual-level information. **No amount, concentration, titre or schedule of any plasmid, vector or compound appears anywhere in this text**: constructs enter only as ratios of the two species measured in the cells, and every absolute choice belongs to the executing laboratory. No experiment has been run and no result of this design exists.

**What this is.** A separate, optional addendum to "Measurement brief: does a patient-class WWOX variant protein lower the amount, solubility or function of an added wild-type WWOX copy in a WWOX-deficient human cell line? (Interference test, first measurement)", version 1.1 of 2026-12-04 (sha256 `995515de6e0a2a007f3668fc1d4dd7e9f5db65274242aeae4dd9a08e8ce1a76a`; called *the brief*, its sections cited as "brief section N"). The brief is unchanged; its requested work is complete without this addendum. A repaired version of the brief (1.2) is being prepared by someone else; this addendum is written against 1.1 and re-uses only items that the repair is not expected to move (species, ratios, margin, labels, controls, the qualification). Where the two texts differ about the arm, this addendum governs the arm only; where they differ about anything else, the brief governs.

**Register.** This is a draft for the operator's decision. Whether it is offered as an invitation to assess or as a request to run is an open question of the programme; the sentences below say what the laboratory *would* read and report, commit no person or budget, and carry no sentence about who pays or by when.

## A0. The question, in one paragraph

Among children with severe WWOX disease, some carry an allele that removes a whole exon-level block of the protein while keeping the reading frame: the loss of exons 6 to 8 (180 of the 414 amino acids) or of exon 7 alone (62 amino acids). In every held table that prints the type of an in-frame allele, such alleles are exon-level, not single-codon [H:ADV-447]. **Nobody has measured the protein that such an allele would make** [Section A2 gives the searches]: whether it is made at all, whether it stays soluble, and whether it gets in the way of a wild-type copy. The brief already runs, in a WWOX-null human cell line, an amount-and-solubility measurement of three missense variants beside a tagged wild-type copy at graded ratios. This addendum adds two constructs to that same measurement. The result would say which of three things is true of each product in that system: **it is not made or does not persist (unstable), it persists and leaves the added wild-type copy alone (stable, inert), or it persists and lowers the amount, solubility or partner engagement of the added copy (stable, interfering)**. Zero animals. The exon-7 deleted product is also exactly what skipping exon 7 would make, so the same result bears on one idea held in the programme's notes about that route (Section A8).

**What is not asked:** patient-derived cells or any neural or animal system; any vector or compound; any amount of anything; any variant other than the two products; a measurement of the product's own catalytic function (no qualified readout exists, Section A3); a statement about any person.

## A1. Terms carried from the brief (so this text can be read on its own)

*Species*: the **added wild-type species** carries tag A; the **variant species** (here a deleted product) carries tag B; both tags sit at the same end of every construct. *Condition*: one combination of what is put into the cells, run in at least two wells. *Run*: one independent experiment (own day, passage and mixes); **the run is the replicate unit**; *k* is the number of runs of a stage. *R* (reference arm): wild-type species beside empty vector at the same wild-type input and the same total input as every variant arm; every comparison is against the R of the same run, harvest and gel. *Ratio* (variant : wild type) is read from the tags in the lysate; nominal ratios **1:8, 1:2, 1:1, 3:1**. *Fractions*: total, soluble, pellet; *pellet share* = pellet / (soluble + pellet). *Dual-tag calibrator*: one construct carrying tags A and B that gives a molar standard on every gel. *N*: null floor (empty + empty). *Margin* **M = 0.80** (a 20 percent shortfall of the wild-type species; a convention with no biological justification held, UNCONFIRMED; the laboratory may propose a wider M before the first variant well, never below 0.67). *Labels* (one scale, per allele, ratio, statement): **EQUIVALENT** (one-sided 95 percent lower bound of the geometric-mean ratio to R at least M; for pellet share, upper bound of the difference at most 0.10), **ADVERSE** (point estimate below M and upper bound below 1; for pellet share, difference above 0.10 with lower bound above 0), **NOT SHOWN** (neither); **SIGNAL** (ADVERSE at one nominal ratio) and **CONFIRMED** (ADVERSE at two or more ratios of one statement, or a SIGNAL that recurs in a planned repeat). *Statements*: Q1a wild-type amount in the soluble fraction, Q1b in the total fraction, Q2 pellet share, Q3 partner engagement of the wild-type species per total tag A (a WW1-dependent readout; no readout that depends on the catalytic domain can be qualified today), Q4 specificity (the catalytic-dead full-length construct **D** at two ratios and the unrelated load protein **U** do not depress Q1a, Q1b, Q3 or raise Q2), Q5 association by pull-down (discovery only; a negative says nothing). *Validity conditions*: V1 qualification passed; V2 the variant species is detected above N; V3a the reduction series shows the readout can see a loss of size M; V3b **a candidate interference control reads ADVERSE on that readout (required for any statement of "no interference" and for any GO)**; V4 variant alone at the readout; V5 analysis locked before codes are broken; V6 cell health; V7 co-expression per cell reported. *Brief outcomes* O1 to O9 (O2 and O3 interference CONFIRMED; O5 not specific; O7 interference-detection not demonstrated; O9 variant species not detected). Pull-down and mRNA reads are *investigated only* and discriminate nothing.

## A2. What is held, by content, and what is not found (all checks 2026-12-04)

| What | Source and depth | Bearing |
|---|---|---|
| In-frame alleles in the held cohort tables are exon-level: 7 of 7 in one series; 16 of 17 pathogenic or likely pathogenic in-frame records of the gene-level ClinVar extract (records, not patients; not deduplicated) | [H:ADV-447 result and table T1; the series is Piard 2019, PMID 30356099, text and supplementary table] | why the arm exists; counts are floors for "recurrent" and ceilings for "independent" |
| Exons 6 to 8 removed: exon 5 joined directly to exon 9 in frame, shown by cDNA in one heterozygous carrier | [E: White 2012, PMID 22071891, PMC3283189, [doi 10.1038/ejhg.2011.204](https://doi.org/10.1038/ejhg.2011.204); abstract] | the transcript exists in that carrier; **no protein was measured** |
| Natural transcripts lacking exons 6 to 8 in tumour cells (RT-PCR): carcinoma, myeloma and breast lines and tumours; ovarian ("variant 4", low level); lung (loss in 28 of 44 samples); hepatocellular lines (an aberrant product correlated with altered expression; protein decreased or undetectable on Western blot in lines with mRNA down-regulation); cervical; a colon line with one allele missing exons 6 to 8 | [E: PMIDs 11719429, 11896615, 15870886, 16116962, 15266310, 33688485, 18273838; abstracts only] | the product has been looked for as transcript; the one protein statement (liver lines) is for the native gene in mixed lines and says nothing about a Δ6-8 band |
| "Proteins encoded by such aberrant transcripts display an abnormal nuclear localization" (exons 5-8 or 6-8 deleted transcripts, in transfected cells, abstract) | [E: Bednarek 2001, PMID 11719429, no PMC id; abstract; method not read] | the nearest published protein-level observation of a Δ6-8-type product: **localisation only**; amount, solubility and co-expression with wild type are not stated in the abstract |
| A "WwoxΔ5-8" splice variant not phosphorylated by Ack1 and not degraded in that system | [E: Mahajan 2005, PMID 16288044, [doi 10.1158/0008-5472.CAN-05-1127](https://doi.org/10.1158/0008-5472.CAN-05-1127); abstract] | **a different product**: exons 5 to 8 total 647 nt, 647 mod 3 = 2, so that deletion is out of frame (exon lengths of ADV-416 section 5, script in this folder); it is not the in-frame product, and its stability claim does not transfer |
| The exon 6-8 isoform "possibly" acting as a dominant-negative inhibitor of full-length WWOX | [E, hypothesis: Ludes-Meyers 2003 review, PMID 14526170, abstract; Gourley 2005, PMID 15870886, abstract: "may interfere ... in a dominant negative fashion", variant 4 co-expressed with variant 1 associated with worse survival] | a proposal, never tested by a co-expression of the kind of the brief |
| Exon 7: the only single exon whose skip keeps the frame (186 nt); product 352 residues; no measured exon-7 skip and no natural exon-7-lacking isoform found | [H:ADV-416 result section 5; Europe PMC title-abstract query recorded there] | the exon-7 deleted product is the product a skip of exon 7 would create |
| Antibodies: three reagents of the programme's epitope census lie wholly before residue 173 (aa 32-110; aa 16-93 or 12-94; exons 1-5, aa 1-172); one spans both deletions (exons 1-7, aa 1 to about 280); **0 of 17 reagents lie wholly beyond residue 230** | [H: antibody epitope census 2026-09-22, rows A1, A2, A6, A5; HELD-ANALYSIS] | which reagents can read a product (Section A4) |

**Absence statement.** A measurement of the amount, solubility or co-expression-with-wild-type of a WWOX protein lacking exons 6 to 8 or exon 7 (patient allele or engineered) was **not found after**: PubMed through the connected tools (every term must match, so zero counts are weak): "WWOX exon 6-8 deletion protein" (8 records, all read at abstract level: PMIDs 16116962, 37974179, 22071891, 33688485, 15266310, 11719429, 15870886, 18273838), "WWOX isoform dominant negative co-expression" (0), "WWOX exon 7 skipping" (0), "WWOX in-frame deletion protein stability" (0); the held splice-transcript, NMD and antibody censuses and the allele-class files of the programme by the strings "Δ6-8", "exon 6-8", "exons 6-8", "Δ5-8", "isoform", "in-frame" and "exon 7" (hits opened: the rows above); the programme's brief on this interference question and its source notes by "dominant negative", "co-express" and "sequester" (brief section 13). **Not "never"**: primary papers were not opened, only abstracts; the 2001 and 2005 papers above may describe a blot or a co-transfection not visible in their abstracts.

## A3. The two products, and three readings of what the arm would show

| | Exons 6 to 8 deleted | Exon 7 deleted |
|---|---|---|
| Protein change as printed in the allele table | p.His173_Met352del (c.517_1056del; 540 nt; 180 residues) | p.Pro203_Arg264del (c.606_791del; 186 nt; 62 residues) |
| Product | 234 residues; about 20 kDa smaller than full length (110 Da per residue, rough) | 352 residues; about 7 kDa smaller |
| Kept | the N-terminal region with both WW domains (residues 1 to 172) and the last 62 residues (353 to 414) | residues 1 to 202 and 265 to 414 (150 C-terminal residues) |
| Lost, relative to the residues the brief names | Q230, N232, S260, Y293 and K297 (the residue of the Q230P allele and all four candidates for the catalytic-dead construct **D**) | Q230, N232 and S260; Y293 and K297 are kept (numbered 231 and 235 in the product) |
| The two missense alleles of the brief | P47 (P47T, WW1) lies before both segments and G372 (G372R) lies after both, so **both are kept by both products**; neither product is a carrier of either missense allele | the same |

**Choice of D (an addition to the brief's rule).** The brief draws D from N232A, S260A, Y293F or K297A, never S281A or T266A, and not N232A in the Q230P arm. N232 and S260 lie inside **both** deleted segments, so for this arm D is **Y293F or K297A** (the same D for every allele, as the brief prefers). Both lie inside the exons 6 to 8 segment; that is stated as a limit, not corrected.

**Three readings** (each with an observable and a counterexample; none is a result):

| Reading | What it says | Predicts for the product (V0) and for the added wild-type species | Counterexample that removes it |
|---|---|---|---|
| **U, unstable or insoluble product** | the product is not made, is made at a small fraction of wild type, or sits in the pellet; it does not reach the ratios | product amount at a small fraction of the added wild type at the same input, or not detected, or pellet share raised; wild-type species at R at every ratio that is reached | product amount with a lower bound at or above M **and** pellet share like wild type |
| **S, stable, inert** | the product persists in soluble form and does not engage the added copy | product amount and pellet share like wild type; wild-type species EQUIVALENT at all four ratios; D, U also EQUIVALENT; V3a and V3b passed | any CONFIRMED ADVERSE row at a ratio the product reaches |
| **I, stable, interfering** (variant-specific route that this design cannot divide into association and other routes; a positive pull-down supports association) | the product lowers, traps or occupies partners of the added copy | wild-type amount or soluble share falls, or pellet share rises, or partner engagement per total tag A falls, as the ratio rises, **with D and U unaffected** | EQUIVALENT everywhere with V3a and V3b passed, or the same fall with D or U (that is the brief's explanation C, a load or partner-competition effect, which a WW-domain-intact product could produce and which D, also WW-intact, would show too) |

Which readouts discriminate and which are only investigated is as in the brief: wild-type amount, solubility and pellet share against ratio (Tier 1) separate I from S; D and U separate C from I; partner engagement per total tag A separates "no effect on the molecule" from "each molecule engages less". **New to this arm and discriminating U from S: the product's own amount and pellet share against the added wild type at the same input (Section A5, Tier 0)**; the integrity read, the optional turnover read, the pull-down, the variant species' amount at the ratios, the mixed-lysate control, the second harvest, mRNA and cell health do not discriminate any row and no outcome is predicted for them.

## A4. What is expressed, and how a product is detected

**Constructs** (coding sequences by reference transcript and isoform named on the order sheet; one promoter and one backbone for all, one tag end for all): the exons 6 to 8 deleted product and the exon 7 deleted product, each with tag B and, for the tag-swap control, with tag A: **four constructs added to the brief's "about 16"**. cDNA only: there is no intron, so this arm reads the fate of the protein, **not** splicing and not decay of a transcript. The laboratory sequences each construct across the junction and states the residue at the junction (the fused codon is read from the cDNA, not assumed; UNCONFIRMED).

**Tag end.** The deletions are internal, so both ends of the product exist. A tag at the C-terminal end plus an antibody to the retained N-terminal region reads **both ends of one molecule**; an N-terminal tag reads the same end as the antibody, which cannot see C-terminal clipping. The brief leaves the end to the laboratory after the tag controls; **this arm prefers the C-terminal end if the tag controls allow it** and, if not, reports the integrity read as one-sided.

**Reads** (tags are primary, as in the brief):
1. **Tag B (and tag A in the swap)** on total, soluble and pellet fractions, on a standard curve of a pooled R lysate on the same gel, converted to molar by the dual-tag calibrator.
2. **An antibody to the retained N-terminal region** (candidates from the programme's census, availability and suitability the laboratory's: aa 32-110; aa 16-93 or 12-94; exons 1-5, aa 1-172) on the total fraction of V0, V0-swap, R and N. The reagent that spans both deletions (exons 1-7) is **not assumed** to read either product at wild-type efficiency and is not used for amount. The two phospho-Y33 reagents of the census read only the phosphorylated form and are not used for amount. Because no census reagent lies beyond residue 230, the retained C-terminal stretch cannot be read by antibody; the tag at that end is the only read of it.
3. **Size**: the product runs about 20 kDa or about 7 kDa below the full-length lane of the same gel; the exon 7 difference is small, so each product is read **beside its own tag lane and the full-length wild-type lane of the same gel** and never inferred from antibody alone.
4. **Integrity** (investigated only): a band read by the tag and by the antibody at the expected size is **intact**; any further species read by one of the two reads only is reported with its share of the lane, without a label.
5. **Turnover** (optional, investigated only): the amount of each product, and of tagged wild type as comparator, at two or more times after new protein synthesis is stopped by a method and times the laboratory chooses and shows to work on wild type; no label. It separates "made little" from "made and lost", which Tier 0 alone cannot.

**Validity conditions added for the arm.** **AV1**: on tagged wild type (R and the tag controls of the brief) the antibody and the tag read the same band, and neither reads N. **AV2**: both product constructs are verified across the junction and the product runs at a size consistent with the cDNA (a band at an unexpected size makes that product's statements UNRESOLVED, never a negative). A failed AV1 or AV2 makes the statements it governs UNRESOLVED.

## A5. Readouts, labels and rules, fixed here before data

**Tier 0 (new): the product itself.** Per product, from V0 and V0-swap against R of the same run, harvest and gel, both in molar units by the calibrator, at the same input and the same total input:
- **p** = product amount in the total fraction divided by added wild-type amount in R: the geometric mean over runs of the within-run ratio, one-sided 95 percent t interval with k − 1 degrees of freedom, the run being the unit.
- **PRODUCT AT WILD-TYPE LEVEL**: lower bound of p at least M. **PRODUCT LOW**: point estimate of p below M and upper bound below 1. **PRODUCT NOT DETECTED**: signal not above N in any run on both tags (V0 and V0-swap). **NOT SHOWN**: none of these.
- **Pellet share of the product** against the pellet share of the wild-type species in R: **PELLETED** if the point estimate of the difference exceeds 0.10 and its lower bound exceeds 0; **SOLUBLE LIKE WILD TYPE** if the upper bound is at most 0.10; otherwise NOT SHOWN. (0.10 is the brief's convention, UNCONFIRMED.)
- **Product state** (one per product, decided in this order): ABSENT (NOT DETECTED) → LOW (PRODUCT LOW; the amount is reported as p with its interval; whether "low" is poor making or fast loss is separated only by the optional turnover read) → STABLE, PELLETED (AT WILD-TYPE LEVEL and PELLETED) → STABLE, SOLUBLE (AT WILD-TYPE LEVEL and SOLUBLE LIKE WILD TYPE) → UNSETTLED.

M is the brief's convention carried to a new quantity; **no biological justification of 0.80 for a product's abundance is held**; the state is a label of what this host makes from a cDNA, not a measurement of any native product (Section A7).

**Tier 1 and Tier 2 (as in the brief): the added wild-type species.** Q1a, Q1b, Q2, Q3, Q4 and Q5 are read at the four nominal ratios **that the product reaches**. A ratio is *reached* when wells fall in its bin by the brief's bin rule as the repaired text states it. For a LOW product the ratios above those reached are reported as *not reached* and never placed in a bin; for such a product the brief's rule for a scarce variant applies unchanged (1:8 and 1:2 are treated as inside the band for any statement that rests on a no-effect reading; a statement about all four ratios needs all four). Q3 is read on the one qualified domain only: **partner engagement of the wild-type species per total tag A (WW1)**; the arm makes **no statement about the catalytic domain**, and every statement of it says "tested for the WW1 readout only". **V4**: V0 and V0-swap are read on the same Tier-2 readout; the products keep the WW domains, so a residual engagement by the product itself is expected and, if present, the brief's additive expectation applies and both readings are reported.

**Rows.** Four ratios × (Q1a, Q1b, Q2, Q3) = **16 rows per product** (the brief counts 20 per allele with a second Q3 domain that cannot be qualified). Q4 adds 12 rows (D1, D2 and U on the same four statements) shared by every allele and both products and counted once.

## A6. Controls, and how the arm adds to the brief's conditions, runs and counts

**Controls reused unchanged from the brief:** R and R2, N, the reduction series L1 and L2, the tag controls TC1 and TC2, U, D1 and D2 (D as chosen in A3), the candidate interference controls P, the pellet-sensitivity control PC, the mixed-lysate control MIX, the second harvest H2, the dual-tag calibrator, the co-expression-per-cell measure (V7). **No new shared control and no new qualification run.** The comparator for the product is the added wild-type species in R, so no extra wild-type-tag-B condition is needed.

**Conditions added per product (8, the same list as every allele of the brief):** V0 (product alone, tag B), V0-swap (product alone, tag A), wild type + product at the four ratios (4), wild type + product 1:1 at the second harvest (1), MIX (1). **Step A** = the first two (the product read); **Step B** = the other six (the interference rows).

**Order of work (each step can end the run for a product).** Step A for both products is read in the same runs as the brief's first variant stage. A product that is ABSENT or whose V2 fails ends there (the brief's O9 rule: a finding about the construct and host). **Step B** is added to the brief's second variant stage for each product that passed V2. Alternatively the whole arm can be run in the brief's second stage (full, Option 1) or as a third stage of its own (Option 2). Each product is read on its own; one product's result neither releases nor blocks the other, nor any allele of the brief. k is the brief's k for the stage that carries the arm; the arm does not raise k (below).

**Counts, delta only** (script `arm_counts_adv451.py`, output `OUTPUT_ARM_COUNTS_ADV451.txt`; the script first reproduces ten printed cells of the brief's Tables 2 and 2b and runs the grid k = 3 to 8 **including 7**; the brief's v1.1 counts after qualification are 138 at k = 3 and 230 at k = 5):

| Option | Added per run | Added at k = 3 | Added at k = 5 | Total after qualification, k = 3 / k = 5 | Independent runs in all (4 qualification + stages), k = 3 / k = 5 |
|---|---|---|---|---|---|
| Step A only (both products, in stage 1) | 4 | 12 | 20 | 150 / 250 | 10 / 14 (unchanged) |
| Step B for one product that passes | 6 | 18 | 30 | + 18 / + 30 to the line above | unchanged |
| **Full arm in stage 2 (Option 1), both products** | 16 | **48** | **80** | 186 / 310 | 10 / 14 (unchanged) |
| Own stage (Option 2), both products (shared 11 repeated) | 27 | 81 | 135 | 219 / 365 | 13 / 19 |

Constructs +4 (to about 20); wells at least two per condition; **animals 0**; no new host; no new qualification run. A product that is ABSENT costs only Step A.

**What the arm does to k.** Smallest k with a product of one-row reaches of at least 0.80 at true ratio 1.00, per product, grid 3 to 8 (independence assumed; same convention as the brief's Table 2b):

| Planning SD of the per-run log ratio | 16 rows (this arm, one product) | 28 rows (arm + shared Q4) | 20 rows (brief, per allele, two Q3 domains) |
|---|---|---|---|
| 0.06 | 4 | 4 | 4 |
| 0.08 | 4 (0.88) | 5 | 4 |
| 0.10 | 5 (0.86) | 6 | 5 |
| 0.12 | 6 (0.80, at the threshold) | 7 | 7 |
| 0.15 | above 8 | above 8 | above 8 |

Reading: a product needs **no more runs than an allele of the brief at the same spread**, because it has fewer rows; the stage's k is still set once, before the stage's first variant well, from the measured spread and never extended. At k = 3 a whole-product EQUIVALENT remains unlikely and the likely outcome is the brief's O8-type "margin not met"; the **product state of Tier 0 does not depend on that** (it needs no whole-allele product), so Step A is informative at the brief's floor of three runs.

## A7. What each outcome would favour, and the decision it opens (research decisions only)

**Order of evaluation, per product.** (1) **Validity**: V1, V3a, V5, V6, AV1, AV2. If V1, V3a, AV1 or AV2 fail → **X0, no reading**. (2) **Product state** of Tier 0. (3) **Interference rows**, on the ratios reached, with Q4. **No sentence of the form "no interference" or "the product is inert towards the added copy" and no dated line of Section A8 that rests on a no-effect reading is available unless V3a and V3b are both passed for the readout it rests on**; if V3b fails the interference result is **X7**. (4) Outcomes below are exclusive in this order.

| Outcome | Favours | Would show (this host, this construct) | Would not show |
|---|---|---|---|
| **X0** validity failed (V1, V3a, V5, V6, AV1 or AV2) | none | no reading: the assay or reagents need repair | anything |
| **X1** product state ABSENT, validity passed | **U** | the cDNA product is not made or does not persist in this host at the input range tried | anything about the native allele's transcript, product or level; the cause (translation, decay, tag) |
| **X2** product LOW, no ADVERSE CONFIRMED at the ratios reached (V3a, V3b passed) | **U**, with the reached ratios read as S | the amount as a fraction p of wild type with its interval, and interference excluded to the highest ratio reached (R\*, the brief's wording) | equivalence at ratios not reached; whether low is poor making or fast loss unless the turnover read was run |
| **X3** STABLE, SOLUBLE; all rows EQUIVALENT at all four ratios; Q4 EQUIVALENT; V3a and V3b passed | **S** | a product that persists, stays soluble and leaves the added wild-type species at R in amount, solubility and WW1 partner engagement, to a ratio of 3:1 | any catalytic-domain function of the product; that the same holds at native level or in a neuron; any statement without V3b |
| **X4** product present (LOW or STABLE) with Q1a, Q1b or Q2 ADVERSE CONFIRMED inside the band, Q4 EQUIVALENT | **I** | the product lowers or aggregates the added copy at a ratio inside the band | the mechanism (a positive pull-down supports association) or a size in a person |
| **X5** only Q3 ADVERSE CONFIRMED (partner engagement per total tag A falls without a loss of protein), Q4 EQUIVALENT | **I or C**, read with Q4 and Q5 | per-molecule loss of WW1 partner engagement without loss of protein | which of association or competition; anything about the catalytic domain |
| **X6** STABLE, PELLETED, with or without A4 or A5 | **I through trapping**, or an aggregating species | an amount like wild type held in the pellet; reported beside the Q2 row | whether the aggregate sequesters the added copy (that needs Q2 ADVERSE) |
| **X7** V3b not passed (no candidate interference control depressed the readout) | none | product state (Tier 0) stands; interference is **not demonstrable** in this run | that there is no interference; GO is unavailable |
| **X8** D or U ADVERSE on the same statement as a product arm | **C**, a load or partner-competition effect | the effect is not product-specific (D only: not allele-specific; U: the arms are UNRESOLVED) | a product-specific effect |
| **X9** none of the above, margin not met | none | estimates and intervals with R\* | equivalence |

If a result fits none of X0 to X9 the study reports "not settled" with every estimate; no outcome is chosen after the data. Fixed expectations of the programme before reading any data (a prior, not evidence): U more likely than S or I for both products; I the least likely; the data may say otherwise.

## A8. Decisions each outcome opens, for the OTH-IF row and for the exon-7 skipping lead

**What the two decisions are.** (a) The **OTH-IF row** of the programme's strategy-by-allele-class matrix (the in-frame exon-level class of the OTHER column, ADV-447): for each strategy line, the cell currently depends on one unmeasured property, that the product exists, is stable and is inert; the matrix codes those cells C (conditional). (b) The **exon-7 skipping lead** (ADV-416, ADV-421): skipping exon 7 would create the exon-7 deleted product for alleles with a stop in exon 7; the route assumes that product is made, persists and is useful. This arm can bear on **two of the three** properties (persists; does not interfere) and on **none of the third (useful, that is functional)**.

| Outcome | OTH-IF row (programme writes a dated line) | Exon-7 skipping lead (exon 7 product only) |
|---|---|---|
| **X1, X2** (U) | the cells that depend on "the product persists" are coded as **leaning null-like for the product tested, in this system only**, with p reported; the native-level question stays open (patient-derived or edited cells) | one of its two necessary conditions is **not met in this host**: the lead is held, with the finding named; not closed (native level, a skipped transcript with its own context) |
| **X3** (S) | the cells are coded **C with the product named as persistent and inert towards the added copy, tested for WW1 partner engagement only**; function stays unmeasured | both necessary conditions (persists; does not interfere) are met in vitro; the lead continues to the one question this arm cannot ask: whether the product does anything |
| **X4, X5, X6** (I) | the row is coded **conditional with a named monitor**: replacement-by-addition does not carry the "reaches every class" wording for this class; the brief's own consequence for O2 and O3 applies | skipping would create an interfering product: **the lead is NO-GO as stated**, until a design that removes or corrects the product, or a test at the ratios a partial skip would give, is stated |
| **X7** | wording only; product state recorded; no interference statement | wording only |
| **X8, X9** | wording only | wording only |

Each line is a research decision about the programme's own claims; none is a statement about a person or a clinical action. A single cell-line over-expression result is a reason to look, not a result about the organism.

## A9. What is NOT answered

1. **Patient-derived or edited cells**: the amount of a product made from the allele in its own locus, with its own promoter, transcript level and cell type. The cDNA arm reads protein fate at a heterologous level; the ratio of product to wild type in a carrier is not derived here (the brief's own derivation of ratios from added-copy levels does not apply to a product made from a native allele).
2. **Reinitiation of translation at the methionine at residue 114** after a start-loss variant (a different class, not a deletion product): not tested; every construct here starts at the first methionine.
3. **Deep-intronic and other splicing effects** (the one deep-intronic likely pathogenic record of the gene-level extract; whether an exon-6-to-8 or exon-7 skip occurs in a given cell): a cDNA has no introns and the arm tests no splicing outcome.
4. **Function of the product** beyond WW1 partner engagement: no catalytic-domain readout is qualifiable; the exons 6 to 8 and exon 7 products both lose catalytic-region residues.
5. A child with **two different** alleles, any other variant, safety, delivery, or any statement about a person.
6. **A further measurement, named and not requested:** the colon line HCT116 is described to carry one allele with exons 6 to 8 removed and to express the deleted transcript allele-specifically (PMID 18273838, abstract); whether that line makes a deleted protein is not stated in the abstract and its WWOX status is a complex rearrangement. Reading it with the N-terminal reagents of A4 would be a no-new-construct look at a native-locus product (feasibility UNCONFIRMED; nothing is requested).

## A10. Effect on the joint plan's sharing candidates (versions 1.3 and 1.4; not edited)

| Item (v1.4 ids) | Effect of adding the arm | Verdict |
|---|---|---|
| SC21 (construct work and host verification shared with the RNA brief's optional protein follow-on for wild type and Q230P) | the arm adds four constructs that the RNA follow-on does not use; no shared construct is added or removed | **unchanged** (KEEP, conditional on the null-host answer) |
| SC22 (one written epitope list across briefs, list only) | the list gains a second use: the three N-terminal reagents are the **only** census reagents that can read the products, and the reagent spanning both deletions is not assumed to | **unchanged** (KEEP, list only); one line may be added to the list |
| SC23 (the tagged human lysate as a human source for the replacement brief's control A3) | the products are deleted proteins, so no closer to a measured human source | **unchanged** (REJECT) |
| SC24 (neural host reused for a neural stage) | the arm requests no neural stage | **unchanged** (KEEP, conditional, no saving now) |
| New candidate | none: the arm uses the brief's host, wild-type constructs and controls; **no tissue and no animal is shared or saved** | none proposed |
| Sixth-row counts | with the full arm in stage 2 (Option 1): conditions after qualification 186 at k = 3 and 310 at k = 5 (plan v1.4: 138 and 230); in all 234 and 358 (plan: 186 and 278); independent runs unchanged (10; 14) | the row text would change by these numbers; **no animal, litter or slice sum changes** |
| Decisions | D23 (M) and D24 (k) apply unchanged; PQ6 and L13 (host; readout per domain) unchanged; **one new decision for the operator**: carry the arm as Step A only, as the full arm, or not at all | wording and one added line, for the owner of the next plan version |

## A11. Validation rule (research decisions only)

| Element | Statement |
|---|---|
| **Decision named** | Whether the interference brief carries an arm for the exons 6 to 8 and exon 7 deleted products, and which measurement on the OTH-IF row is made first. |
| **Minimum useful result** | Step A for both products in a null host with qualification passed (V1, V3a, V3b), constructs verified across the junction (AV2), the product read by tag and by an N-terminal-region antibody beside the full-length lane (AV1), p with its interval and the pellet share against R in k runs of the stage, the margin and k written before the first variant well, every culture's exit status; reported as a product state per product. |
| **GO action** | The operator carries Step A for both products with the brief's first variant stage and Step B for each product that is detected; the OTH-IF row's first measurement is the product's amount and solubility in this system, and the programme writes the dated lines of Section A8 for whichever outcome (X0 to X9) follows. |
| **NO-GO consequence** | The arm is not carried; the OTH-IF measurement stays a named laboratory question in the allele-class table (protein of a patient allele in cells carrying only the deleted allele); the exon-7 lead stays with no protein-level evidence; nothing in the brief changes. |
| **Inconclusive use** | V1, V3a, AV1 or AV2 fail, or a product is UNSETTLED: wording only; the failed condition and what was learned about the constructs and reagents are recorded; no dated line on the row or the lead. X7 (V3b not passed) is inconclusive for every interference statement and conclusive for the product state. |
| **What it does not decide** | Safety or efficacy in any person; any amount, route or schedule; the function of either product; the reach of any other strategy; whether to run the brief itself. |

## A12. Sources and identifiers (resolved against PubMed metadata 2026-12-04; depth ABSTRACT unless stated; none opened at full text for this addendum)

| # | Source | Depth |
|---|---|---|
| S11 | White S et al., Eur J Hum Genet 2012, PMID 22071891, PMC3283189, [doi 10.1038/ejhg.2011.204](https://doi.org/10.1038/ejhg.2011.204) | ABSTRACT |
| S12 | Bednarek AK et al., Cancer Res 2001, PMID 11719429 (no PMC id; no DOI in the metadata) | ABSTRACT |
| S13 | Mahajan NP et al., Cancer Res 2005, PMID 16288044, [doi 10.1158/0008-5472.CAN-05-1127](https://doi.org/10.1158/0008-5472.CAN-05-1127) | ABSTRACT |
| S14 | Gourley C et al., Int J Oncol 2005, PMID 15870886, PMC4166600, [doi 10.3892/ijo.26.6.1681](https://doi.org/10.3892/ijo.26.6.1681) | ABSTRACT |
| S15 | Ludes-Meyers JH et al., Cytogenet Genome Res 2003, PMID 14526170, PMC4150470, [doi 10.1159/000072844](https://doi.org/10.1159/000072844) | ABSTRACT (review) |
| S16 | Park SW et al., Br J Cancer 2004, PMID 15266310, PMC2364795, [doi 10.1038/sj.bjc.6602023](https://doi.org/10.1038/sj.bjc.6602023); Zhou Y et al., 2005, PMID 16116962, [doi 10.1007/BF02873566](https://doi.org/10.1007/BF02873566); Alsop AE et al., Genes Chromosomes Cancer 2008, PMID 18273838, [doi 10.1002/gcc.20548](https://doi.org/10.1002/gcc.20548); Driouch K et al., Oncogene 2002, PMID 11896615, [doi 10.1038/sj.onc.1205273](https://doi.org/10.1038/sj.onc.1205273); Srivastava S et al., 2020, PMID 33688485, PMC7936073, [doi 10.22088/IJMCM.BUMS.9.4.273](https://doi.org/10.22088/IJMCM.BUMS.9.4.273) | ABSTRACT |
| S17 | Piard J et al., 2019, PMID 30356099, through the programme's ADV-447 counts | HELD-ANALYSIS |
| H | The programme's own records: ADV-447 (class table, counts), ADV-416 (exon geometry, exon-7 product), ADV-421 (decision map), ADV-436 (readout limits), ADV-449 (cold read of the brief), the antibody epitope census (2026-09-22) | HELD |

Programme words used above are those of brief section 2; origin tags: [E:] a published source says it; [H:] the programme's own record says it (can be wrong or circular); [P:] a source states part and the rest is inference; [N] this addendum's inference.
