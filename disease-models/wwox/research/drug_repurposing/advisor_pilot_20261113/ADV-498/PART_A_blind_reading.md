# ADV-498 Part A: blind reading of the seven rendered cards (written 2026-12-05 before any source, repair note, register row, delta or earlier ADV result was opened)

Text read: the seven cards extracted from the local Pages build of landed main 59805bae0 (see the result file for the build). Concentration values are not copied into this file (operating limit); where a sentence carries one, it is shown as `[conc]`. Nothing here has been checked against a source: every statement below is a reading of the card text alone, and a "possible problem" is a candidate for Part B, not a finding.

## What I had seen before writing this part (stated exactly)

- The assignment ADV-498 in full. That text itself quotes: the counts from ADV-493 (28 settled, 6 partly done, 2 NOT SETTLED), the sentence labels C1/C2/C5, R2, A1/A2, T1, and one register line (baricitinib `reviewed_delta_20261204.md` line 18, "more GFAP/Iba1 in KO CA3").
- The roadmap Standing-method bullets "External contributions and the discovery loop" and "Three checks before writing not held".
- Two git log subject lines at the landed commit: "ADV-493 result updated to the merged main 0c80b01ab; section hash 46322873, only the seven cards change" and the ADV-495 line (242 cards, two changed: fenfluramine and pridopidine). No body or diff of either.
- The file names inside `advisor_pilot_20261113/` (listing only), the help texts of the build tools, the first 40 lines of `section_check.py` and `dose_scan.py`.
- My own predictions file. The build log (42 files). Character counts of the seven extracted cards.
- NOT seen: ADV-493_result.md, any repair note, any delta, any register row, any primary paper, any earlier ADV result, the held ADV-407 worktree.

## Baricitinib

(a) A visitor learns: the compound is kept as a laboratory probe for whether inflammation contributes to a myelin deficit; in five children with a different disease baricitinib was detectable in cerebrospinal fluid at a fraction of the blood level (11 samples); its potency differs between two phospho-STAT readouts in human blood; a mouse Stat3 deletion in the oligodendrocyte lineage did not change developmental myelination while loss of gp130-Klf6 signalling did; in Wwox-null mouse CA3 at P19 neuronal WWOX restoration reduced astrocyte and microglia markers, and whether Wwox-null CA3 is higher than wild type is explicitly NOT SETTLED; a second JAK inhibitor (peficitinib) changed ensheathment by human cells in one panel.

(b) Possible over-reads:
1. "kept as a laboratory probe to ask whether an inflammatory signal contributes to the myelin deficit without removing trophic signals that first sheaths may need" can be read as a property of the drug (spares trophic signals); the uncertainty paragraph and the fold say the opposite (broad inhibition may remove them). Ambiguous scope of "without".
2. The CSF sentence is an availability/penetration statement for children; the limit "This is not a WWOX exposure" is present but sits after the number and the child group is a different disease. Acceptable if kept; the fraction of blood level has no stated basis (paired or not).
3. "In human whole blood the inhibitory potency ... differs between IL-6 pSTAT1 and IL-6 pSTAT3 readouts" carries no direction and no number, so the reader learns nothing usable and cannot tell why it is listed.
4. "Deleting Stat3 ... left developmental myelination ... unchanged ... whereas loss of gp130-Klf6 signalling impaired it": the link from these mouse results to what the compound does is never stated; a reader may take the first as "blocking STAT3 is safe for myelination".
5. The peficitinib sentence says peficitinib "lowered the share of O4+ ... cells ensheathing" under three conditions. The comparator (cytokine without drug? control?) is not defined, and the reader cannot tell whether lowering is toward or away from the control level; with the next sentence (IFN-γ raises ensheathment, TNF alone does not) this can be read as a drug effect that is good, or one that is bad. "A peficitinib-alone arm is in the same panel with no annotated comparison" tells the reader nothing about what the arm shows.
6. No sentence reads as dosing or a recommendation. "Retain as a conditional laboratory probe; no pediatric WWOX study of this compound is proposed here" is plain.

(c) Numbers and apparent sources: five children, 11 CSF samples, a median in molar units (the card says it is the authors' mass concentration converted by us; "three-figure" is unclear, probably three significant figures), a 10-20% fraction of blood level (basis unstated); P19, 3 mice per genotype and 3 sections each (replicate unit stated; "per genotype" does not say which genotypes were compared); Fig. 3E-G; peficitinib Fig. 6A and Fig. 1A of Mohammadnia 2026; donors not stated (stated as such). Species stated for each item except the Frémond children (human, implied) and the Traves blood (human, stated).

(d) As a whole: the "What is still uncertain" paragraph is about 330 words and carries four separate topics (Repudi glia, peficitinib lowering, Fig. 1A, the arm-alone remark) in one block; it is the hardest to read of the seven in the uncertainty slot. JAK is never expanded; CA3, O4+, GFAP, Iba1, CNTF/LIF (fold) are not defined. The NOT SETTLED marker reads as a plain disclosure (it names what is unsettled and why: the chart could not be viewed) but sits inside a 90-word sentence, so it is easy to miss. The linked PDF is labelled as a 28 November version not updated for the 4 December corrections: the label discloses the lag, but I cannot tell from the card what changed since (see the PDF question below). Sentence "Retain as a conditional laboratory probe" opens the fold in programme jargon.

## Creatine monohydrate

(a) A visitor learns: a transcript screen in knockout mouse cortex and human organoids did not meet a prespecified joint decrease; two supplementation trials (healthy children, brain creatine by MRS, abstract level; adolescent and young-adult females with SSRI-resistant depression, tiny arms) are summarised, the second one with a recalculation showing a 10-point apparent difference vanishing under a different reference; an independent recalculation of single-nucleus data shows lower Gamt within cell classes in the knockout with a composition caveat; the key measurement is missing and "is a gap, not a negative"; a list of other WWOX metabolic readouts (resazurin in neural progenitors, oxygen consumption in fibroblasts, lactate in fly head, respiration under high glucose) with their limits; an explicit "Not found after" search statement.

(b) Possible over-reads:
1. The card never says what the intervention in the two trials was or what the arms were (creatine versus placebo is implied by the card name only); "one active arm" implies several active arms; "7 days" is a duration of an unnamed administration (borderline regimen-type information; ADV decides whether duration counts).
2. The depression trial is not cited at all (no author, year or identifier); the healthy-child trial is cited by a surname only; a visitor cannot find either.
3. "fell to about zero, within a rounding range of about ±3.5 points": a ±3.5 point rounding range from printed means looks too large to be a rounding range; the derivation is not visible. Also an arm-level recalculation of a ratio from group means is itself an inference; it is labelled "our recalculation ... not published values", which is good.
4. "found lower expression of Gamt ... within cell classes in the knockout after dropping any one class" from "one pool per genotype" reads as a finding stronger than one pool can support, although the pool and the weighting caveat are stated in the same sentence. It also seems to sit against the first sentence (transcript screen did not meet the joint decrease): the card never reconciles a screen that "did not meet" with a lower Gamt.
5. "The only WWOX measurement of reductive capacity in neural cells that we hold is the resazurin signal" is a categorical sentence ("only") with no search strings of its own; the later "Not found after" covers a different query (glycolysis, lactate, respiration, ATP) and its own wording is bounded ("in the records read").
6. "It is a gap, not a negative" is a plain limit sentence. No sentence reads as a recommendation or availability claim.

(c) Numbers and apparent sources: 67 children aged 10-12, 7 days, MRS subsample (Merege-Filho, abstract); 13-20 years, 28 completers, 6-8 per arm, +9.1% against -0.7% "as printed", about 10 points, about ±3.5 (depression trial, unnamed); one pool per genotype, nine shared cell classes (snRNA-seq, mouse hippocampus, juvenile); Kośla 2019 Fig. 2, one vector, human neural progenitors from an ES line; PMIDs 25012504 (knockout MEFs), 35328751 (human skin fibroblasts), 30755385 (muscle-specific knockout), 42909904 (adult Drosophila head, Lucas-Clarke 2026), 35984507 (neuroblastoma-derived line, Carvalho 2022); a PubMed query of 2026-12-05 with "2 hits". Replicate unit is stated for the snRNA (pool), the trial arms and the shRNA (one vector); not stated for the children trial analysis.

(d) As a whole: one paragraph of about 600 words for "What the analysis found", containing nine separate statements; it is the least readable card. The order mixes three levels (screen, supplementation trials, WWOX metabolic literature) and the "gap, not a negative" sentence falls in the middle rather than at the end. Undefined for a visitor: prespecified joint decrease, shRNA, Seahorse, Warburg, pH control, Gamt (partly defined), "resazurin" (named, not defined). The fold contains only links (no text), unlike the other cards.

## Radiprodil

(a) A visitor learns: partial NMDA-receptor block can be used to ask whether late recurrence falls without losing early recruitment; fitted maximal inhibition in Xenopus oocytes expressing rat receptors is 29% (Han 2022), 45% (Banke 2026, same assembly, other protocol) and 82% for GluN2B-only; the 29% was checked against its paper; 45% and 82% are NOT SETTLED because they come from a repository table and the full text could not be opened; a three-infant uncontrolled series in a different condition; a native-neuron precedent at abstract level; a mouse cortical-slice late signal blocked by d-APV.

(b) Possible over-reads:
1. The fold repeats "45% (SEM 10 points, 8 oocytes)" and uses it in "so whether a 40% block is reachable is not settled" without the NOT SETTLED marker; a visitor who opens only the fold gets an unmarked value.
2. "whether a 40% block is reachable" in the fold introduces 40% without saying where it comes from (it matches the native precedent in the body, not a stated target); it can be read as a target block level.
3. "At [conc], reconstructed rat 2B/2B and 2A/2B ... current inhibition is 74% and 24%" (fold): the source of the "reconstruction" is not named (which paper, which figure); labelled model point estimates, uncertainty not propagated. A concentration appears in a statement about inhibition (not an exposure, but a figure the reader may carry).
4. "A phase 1b series of three infants with infantile spasms (a different condition; no control group) cannot separate drug effect from the natural course (Auvin 2020)" never says what was found; it reads as a limit on an unstated claim, and it tells a reader the compound has been given to infants (availability-type information) with the limit attached.
5. The Bretón sentence says the late signal "is larger than in controls and is suppressed by ... d-APV" as plain fact, then gives "97 ms, SD 31, in 6 animals" and then says "the animal numbers for the genotype comparison and the d-APV test are in the supplement": the reader cannot tell which group the 6 animals belong to, and the numbers for the comparison are deferred, so the claim "larger than controls" has no stated n and no statistic on the card.
6. "A reduction of recurrence with initial recruitment and inhibition preserved ... would raise its research priority" is a conditional about a future result; plain, not a claim.

(c) Numbers and apparent sources: 29% (Han 2022, supplementary figure, fitted, no error); 45% (SEM 10 points, 8 oocytes) and 82% (SEM 9 points, 16 oocytes) (Banke 2026, from a repository table, not the paper); about 40% maximal native inhibition (Liu and Gibb 2026, PMID 42596612, abstract level, neonatal male rat substantia nigra slices); three infants (Auvin 2020); P13-P17, about 97 ms, SD 31, 6 animals (Bretón 2021, Fig. S3); 74% and 24% at a stated concentration (fitted curves). Replicate unit is oocytes (stated); animals (stated); the Han value has no n.

(d) As a whole: the NOT SETTLED marker reads as a plain disclosure, clearly worded and placed at the end of the paragraph it qualifies; it is the better of the two markers. Length is acceptable but the uncertainty paragraph (about 230 words) holds four items. Undefined: GluN2A/GluN2B/GluN2B-only, tagged/untagged, "ceiling", d-APV, P13-P17 as ages, Q05 (fold).

## OV329

(a) A visitor learns: the verdict is "retain as a preclinical ABAT comparator and park pediatric WWOX trial priority"; a sponsor mouse poster reports brain ABAT activity over time after single and repeated exposures (dosing details not reproduced here); a sponsor phase 1 poster in healthy adults reports a TMS inhibition measure moving toward more inhibition on day 7 in two muscle series (groups of about 4 to 15, descriptive, p values within group); this is not evidence about WWOX or children.

(b) Possible over-reads:
1. The card never says what the mouse poster found (direction, persistence), yet the title is "persistent GABA aminotransferase inhibition ...". The body supports a topic ("reports activity over time"), not "persistent inhibition"; the title carries a claim the body does not state.
2. "This is a drug-effect signal in healthy adults" is stronger than "descriptive; the figure's p values concern within-group changes": a within-group change on drug with no stated placebo comparison is not a drug-effect signal by the card's own limit. "moved toward more inhibition" is an observation; "drug-effect signal" is an attribution.
3. "two muscle series" is opaque; "groups of about 4 to 15" does not say the unit (participants?).
4. "the dosing details are in that poster and are not reproduced here" is a plain disclosure of an omission; it is acceptable, and it does not reproduce a dose. It also points the reader to a source for dosing; ADV decides whether that is acceptable.
5. "park pediatric WWOX trial priority" as the first sentence of the "What the analysis found" slot is a programme verdict, not a finding; it can be read as there being a pediatric trial being considered.

(c) Numbers and apparent sources: December 2023 (poster date), day 7, groups of about 4-15 (Tsai poster; mouse numbers absent). No other numbers. Species stated (mouse; healthy adults).

(d) As a whole: short and readable; the fold duplicates the body paragraph verbatim and adds a research question, so a visitor who opens it reads the same text twice. Undefined: "sponsor poster" is clear; "ABAT" defined; "parent drug" defined; "safety bridge" defined. No NOT SETTLED marker here.

## Calcitriol

(a) A visitor learns: a glial vitamin D-receptor response might support oligodendrocyte maturation; "this is tested here only in rat cell culture"; neonatal rat oligodendrocyte-lineage cultures with charcoal-stripped serum showed a raised share of MBP-carrying cells among Olig2-positive cells at two nominal culture concentrations (4 cultures; de la Fuente 2015), with the rise stated in the text for the higher concentration and the lower read from the figure; conventional serum gave no detectable increase; juvenile local exposure and an adult brain hormone assay on small samples are unverified.

(b) Possible over-reads:
1. "this is tested here only in rat cell culture": "here" can be read as "by this programme"; the programme did not run the culture. The intended meaning (the evidence held is rat cell culture only) is not what the words say.
2. "no detectable increase" with conventional serum is a flat negative with no n, no concentration range and no statistic.
3. "Differentiation and colocalization leave durable first sheaths unresolved" is cryptic (colocalization of what?).
4. Fold: "the sample sizes in that calculation are tissue masses, not amounts of drug, and the calculation is in the dossier": reads as a defensive aside; "sample sizes" for tissue mass is confusing (sample size normally means n); "could miss a hormone level of the adult size" is jargon. A visitor cannot tell what the calculation concludes.
5. The card never states that calcitriol is the active vitamin D hormone, though the text moves between "calcitriol", "the hormone" and "the adult brain hormone assay".
6. "stripped-serum pre-exposure" (fold) appears nowhere in the body (body says "grown with charcoal-stripped serum"). "minerals" (what minerals) is undefined.
7. A nominal concentration range in culture is given; it is not an exposure and is labelled nominal.

(c) Numbers: two nominal culture concentrations (a range, [conc]); 4 cultures (replicate unit: cultures; species: neonatal rat); de la Fuente 2015, PMID 26644513; the rise at the higher concentration "is in the text" but is not given on the card. "Xuan et al." has no year.

(d) As a whole: short; one real fault is the reliance on dossier-side calculations the card cannot show; the tissue-mass sentence is the one least readable in the whole set.

## Amlexanox

(a) A visitor learns: amlexanox is "reported in other work to promote readthrough of premature stop codons"; in the Toledano 2024 reporter screen in HEK293T cells the WWOX p.Arg264Ter reporter gave about 13- to 15-fold its untreated signal with three other compounds; amlexanox has no value on this reporter row (no column) and in the library pilot the authors could not reproduce its published readthrough (validation outcome No); not a test on WWOX; the reporter does not measure mature RNA, full-length product or function in neurons.

(b) Possible over-reads:
1. The first claim about amlexanox ("reported in other work to promote readthrough") has no citation and is the first impression; the failure to reproduce comes two paragraphs later. Order of claim and limit is reversed relative to the other cards.
2. "has no column in the per-variant screen table" uses workbook words (column, row, table) for a reader who has no table; it can be read as "tested and absent" or "not tested"; the card says "no value", not which.
3. "validation outcome No" is a table label without the label's meaning for a reader.
4. "about 13- to 15-fold ... with three compounds" gives no replicate unit; fold values for a reporter are presented as precise.
5. "so the stop-codon context gives a readable signal on this reporter" is a plain limited statement.
6. The title "Conditional comparator for nonsense-allele readthrough" for a compound whose only data on the card are negative or absent: the card is honest in the body; the title reads as the programme's category.

(c) Numbers and apparent sources: 13- to 15-fold, three compounds named (G418, 2,6-diaminopurine, clitocine), Toledano 2024, PMID 39174735, HEK293T (human kidney); replicates not stated.

(d) As a whole: shortest apart from BTX-A51 and clearly worded; the "What would move it forward" sentence is dense jargon (stop-spanning and distal peptide, isogenic corrected line, transcript-null control) with none defined.

## BTX-A51

(a) A visitor learns: BTX-A51 is a multi-kinase inhibitor "reported to suppress Wnt and MYC expression"; the primary paper (Steinberg 2026, PMID 42397075) used it to test whether lowering MYC changes neuron production after WWOX loss; in one differentiation of one WWOX-knockout stem-cell clone, the NEUN-positive share in cerebral organoids was higher with the compound, read from a plotted supplementary panel (6 and 7 organoids), with a labelling and unit caveat; one clone, no treated wild-type arm, no patient line; a fraction can rise while neuron number falls.

(b) Possible over-reads:
1. "reported to suppress Wnt and MYC expression" has no citation.
2. "was higher with BTX-A51 than without" has no size and no statement of whether a test was run; the reader cannot tell if "higher" is distinguishable from noise. The limits that follow are good (one clone, unit unclear).
3. Species is not stated (human stem cells, human organoids implied by NEUN and "patient-derived").
4. "6 and 7 organoids" does not say which arm has which count, and "the legend labels the two knockout arms identically" is a very specific, not self-explanatory remark.
5. The fold says "this card does not suggest any clinical use": a plain disclaimer; acceptable.
6. Whether MYC was actually lowered in the organoids is not stated, so the reader may read the NEUN result as evidence for the MYC route.

(c) Numbers and apparent sources: 6 and 7 organoids (supplementary panel read from the plot), one clone, one differentiation, Steinberg 2026 PMID 42397075.

(d) As a whole: the shortest and the clearest after amlexanox; undefined: NEUN, MYC (partly: "a transcription factor"), Wnt, "statistical unit".

## Across the seven

- NOT SETTLED markers: baricitinib (inside a long sentence of a 330-word paragraph; plain wording) and radiprodil (end of its paragraph; clear). Both read as plain disclosures, not noise. The radiprodil marker is not carried into the fold.
- "tested here" (calcitriol) and "Reviewed corrections" links are internal-process wording.
- Four of seven cards (baricitinib, creatine, radiprodil, calcitriol) carry a sentence whose evidence is a calculation or a reading held elsewhere ("in the dossier", "read from the figure") and cannot be checked from the card; that is declared each time.
- Citations a visitor cannot resolve: the unnamed depression trial (creatine), Merege-Filho (surname only), Xuan et al. (no year), Lin et al., Tsai et al., "Auvin 2020" (no identifier).
- No sentence in the seven reads as a dose, regimen or recommendation, apart from the "7 days" duration (creatine) and the pointer "dosing details are in that poster" (OV329), both to be judged by ADV.
- The baricitinib card links a PDF whose label says it is a 28 November version "not updated for the 2026-12-04 corrections". The dose scan reads html/json/js only, not PDFs. Open question for Part B: does the linked PDF carry any dose or exposure figure the cards no longer carry, and is it in the Pages build?

## Blind-level count

Cards with at least one candidate REPAIR at blind level: all seven carry at least one candidate; the strongest candidates are OV329 (title claims persistence the body does not state; "drug-effect signal" against within-group), baricitinib (peficitinib direction and comparator; "without removing"), creatine (uncited trial; ±3.5 rounding range; unreadable paragraph), radiprodil (fold repeats an unmarked 45%; Bretón n), calcitriol ("tested here"; tissue-mass sentence), amlexanox (uncited first claim; "no column"), BTX-A51 (uncited MYC claim; no size or test for "higher"). Whether each survives Part B is not known.
