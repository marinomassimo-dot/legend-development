# Cold read of the ADV-453 row package (OTH-NC types T3 and T4)

Input read: `input_as_read/PACKAGE_AS_READ.md` only. Hypothesis-level; no dose or amount is added here.

## 1. What I understand the package asks me to decide

The package asks whether the OTH-NC allele class should enter the strategy-by-allele-class matrix as two coded columns. T3 is the RNA-affecting subset of partial-exon and intragenic deletions. T4 is the exon 9 (last-exon) deletion confined to WWOX. The alternative is to carry OTH-NC as one column. It also asks whether to offer two optional measurement addenda: a residues 1 to 352 arm for the interference brief, and junction constructs for the RNA brief.

To say yes I would need four things:
- The record extents hold, including the gene content of the downstream segments of the T4 records that are coded.
- Each coded cell reason holds under the A/C/X/U rule.
- The outcome maps decide what they claim to decide.
- A fact (not an assumption) that the coded records are WWOX-caused.

## 2. Arithmetic I can check from the package alone

| Statement | My value | Result |
|---|---|---|
| T3 records: 5 touch exon or splice dinucleotide, 3 purely intronic, total 8 | 5 + 3 = 8 (rows: 2 donor, exon 4, exon 7, exon 6 duplication = 5; 3 intron 5) | match |
| T4 records total 8; T4a 5 (3 narrow + 2 within 4 to 9 Mb), T4b 1, T4c 2 | 5 + 1 + 2 = 8 | match |
| Both tables together "the 16 records" | 8 + 8 = 16 | match |
| T4: 6 of 8 extend past the gene end | non-zero past-end values: 25,352; 189,855; 1,377,066; 2,745,406; 4,043,121; 8,607,042 = 6 | match |
| T4 records that delete exon 9 alone with at most a few hundred kb: three | 229 bp, 98,870 bp, core 298,956 bp = 3 | match |
| T3 coded subset: 3 partial-exon + the intron 4 deletion; 2 donor to SPL; 3 uncoded | 3 + 2 + 3 = 8 ClinVar records (the OLI intron 4 deletion is a literature allele, not one of the 8) | match, but see section 5 |
| Exon 9 = c.1057 to c.1245 is residues 353 to 414 plus stop | 189 nt = 63 codons = 62 residues + stop | match |
| 229 bp record = exon 9 coding part + 20 bases each side | 189 + 40 = 229 | match |
| 62 of 414 residues, 15.0 percent | 62/414 = 14.98 percent | match |
| Exon 8 ends at c.1056, a codon boundary; product ends at residue 352 | 1056/3 = 352 | match |
| SDR domain 125 to 414; retained 125 to 352 | 290 residues = 228 retained + 62 lost | consistent |
| Exon 5 (107 nt) and exon 6 (89 nt) skips out of frame | 107 = 35x3+2; 89 = 29x3+2; both out of frame | match |
| Exon 7 (186 nt) skip in frame | 186 = 62x3 | match |
| T4b ends near residue 201; T4c at residue 172 | c.605/3 = 201.7; c.516/3 = 172 | match |
| Exon 4 = 179 nt, "126 of 179" deleted | 53 nt remain; **126 = 42 x 3, a multiple of 3 (not discussed in the package)** | match, with a flag in section 5 |
| Exon 7: "179 of 186" | 7 nt remain | match |
| Printed matrix: 69 of 88 reached = 11 A + 58 C | 11 + 58 = 69; 88 = 11 x 8 | match |
| OTH reach 2 of 11 (L02 C, L06 A, nine U) | 2 + 9 = 11 | match |
| OTH-IF reach 9 (1 A, 8 C): +7, giving 76 of 88 | 9 - 2 = +7; 69 + 7 = 76 | match |
| T3 reach 10 of 11 (L06 A; L02 to L05, L07, L08, L10, L11, L12 C; L09 X) | 1 A + 9 C = 10; + L09 X = 11 | match |
| T4 reach 9 of 11 (L06 A; L02 to L05, L07, L08, L11, L12 C; L09, L10 X) | 1 A + 8 C = 9; + 2 X = 11 | match |
| Cells after adding T3 and T4: 110 | 88 + 22 | match |
| 95 of 110 reached, +26 against 69 | 76 + 10 + 9 = 95; 95 - 69 = 26 | match |
| A count 13, +2 | 11 (OTH A replaced by OTH-IF A) + 2 = 13 | match |
| Total C | 58 - 1 + 8 + 9 + 8 = 82; 82 + 13 = 95 | consistent |
| L09 to L12 reaching T3: L10, L11, L12; T4: L11, L12 | L10 C, L11 C, L12 C; L11 C, L12 C | match |
| In-class share 3 of 62 = 4.8 percent; 3 of 88 = 3.4 percent | 4.84; 3.41 | match |
| In-class share 4 of 62 = 6.5 percent; 4 of 88 = 4.5 percent | 6.45; 4.55 | match |
| Denominator 62 to 88 | 62 + 26 = 88 | match |
| If T4a null-like, L11 and L12 go to X, reach 7 | 9 - 2 = 7 | match |
| T3 predictions 60 + 25 + 15; 70 + 30 | 100; 100 | match |
| Extra allele block: 27 to 35 conditions per run | +8 | match |
| 3 runs: +24, 138 to 162 | 8 x 3 = 24; 162 - 138 = 24 | match |
| 5 runs: +40, 230 to 270 | 8 x 5 = 40; 270 - 230 = 40 | match |
| "one added construct" versus "+2 constructs, about 16 to 18" | one construct stated, then +2; the base count is not given | **mismatch / unclear** |
| T3 "8 P/LP records" versus "7 pathogenic/likely pathogenic" in the same section | 8 versus 7 | **mismatch** |
| "ADV-447 counted 7 of 8" | cannot be recomputed (needs the uncertain-outer-end record) | not checkable |

## 3. Support (22 cells)

I saw the codes before reasoning. My agreement therefore bounds coding noise only.

The following cells do not hold up, or I would code them differently on the rule alone:
- **T3 L10 (C).** For the three partial-exon records the bases are deleted from the genome (126 of 179 nt of exon 4, 179 of 186 nt of exon 7, an exon 6 breakpoint). Exon inclusion cannot restore anything there. The package applies exactly this argument to T4 ("deleted from the genome", X). I would code X for these, and C only for the intronic OLI intron 4 allele. The single T3 code mixes sub-cases whose L10 outcomes differ. This is also the one cell changed against ADV-447.
- **T3 L04 and T4 L04 (C).** The reason says the premise "is published in no class". By the rule's wording ("nothing held decides"), that reads as U. The matrix convention coded C elsewhere ("as for every column"), so my U is low confidence and depends on that convention.
- **T4 L08 (C).** The cell itself says a class that retains a product falls outside the held reach, so C holds "only if no product is made". The package's own lean (55 percent, stable transcript with a weak product) puts the larger probability on the branch where the condition fails. The rule technically permits C, but I would flag it, or code it U.
- **T3 L07 (C).** An out-of-frame skip ends the product around residue 200 to 212. The docking helix (388 to 407) is therefore absent either way, so "whether a skipped, frameshifted product still docks" is nearly moot. The code is unchanged, but the named property is weak.
- **T3 column in general.** One code per line covers heterogeneous sub-cases: a possible in-frame exon 7 skip (T1-like), a possible in-frame exon 4 case, and out-of-frame skips. The exon 7 record's own in-frame skip would reach the same product as the T1 exon 7 deletion, so it arguably belongs to OTH-IF. The package says this itself in section 3, but the codes do not reflect it.

I have no objection to the other cells.

## 4. Overreach

- "the one measured intron 4 deletion" (section 4). Section 3 says the attribution to intron 4 over the cis intron 3 deletion "is not shown". The band is from a carrier relative's leukocyte RNA, and the exon is named 5 in the text but 6 in the legend. It is not "measured" in the sense used for the coding.
- "T3, measured (...the only RNA data...)" (section 3 heading). The data are an RT-PCR "suggested" result, one relative's leukocytes, with an exon-number conflict. The heading is stronger than the depth.
- "the held nonsense allele p.Gln353* produces the same product without a tail" (section 5). Elsewhere NMD is "never assayed in WWOX" and the class is only "predicted NMD-escape". Product existence is asserted as if observed.
- "a trace product is unlikely to interfere" (section 5). This is a general mechanism with no source. Dominant-negative effects need not scale with amount.
- "no exon-junction downstream ... escapes decay by the position rule" (section 3). This is a general rule applied to a deletion allele, labelled GENERAL, but the sentence reads as a consequence.
- "If exon 8 is not followed by a stop and a polyadenylation site, the transcript lacks a termination codon". For the 229 bp record the retained 3' UTR piece (about 460 bases) probably carries a polyadenylation site. The package never says so. This is a mechanism stated without checking the allele's own sequence.
- "T3 (frameshift-like by prediction) inherits that conditional reach" (L08). This is an inference stated as inheritance.
- "T4 is coded for T4a with the WWOX-confined records". Section 2 says the gene content of the downstream segments was not checked. "Confined" is not established for the 99 kb and 299 kb records.
- "the exon 5 duplication ... belongs with the frameshift class" rests on a faint band from one sibling's fibroblasts against one control. This is an inference.
- The rat analogue [LDE2] has no PMID and is quoted second-hand ("years later ... slightly lower mobility"). It carries weight in the T4 lean (55 percent) without a traceable source.

## 5. Internal consistency

1. T3 has "8 P/LP records" in the table and section 2 text, but "7 pathogenic/likely pathogenic" in the same section.
2. T4 coded scope: the text says "WWOX-confined records" (three records), but section 2 says downstream gene content was not checked. Two of the three (99 kb and 299 kb, extending 25 kb and 190 kb past the gene) therefore have an unknown label basis. Section 3 says "6 of 8 T4 records ... unknown or other basis", which includes those two. The coded T4 column then rests on one clean record (229 bp). The column nominally covers T4a, which has 5 records.
3. The T4 definition (ADV-447) says "removing the stop codon and 3' end". The 229 bp record deletes the coding exon plus 20 bases each side but leaves roughly 460 bases of 3' UTR. Whether the polyadenylation site survives is not addressed. This matters for reading 2 (no usable 3' end).
4. The exon 4 record deletes 126 nt, a multiple of 3, and its core reaches into intron 4 (17,955 bp). If the deletion ends at the exon 5 acceptor, the product is an in-frame deletion. The package asserts "mostly out of frame" for the partial-exon records but never shows the frame outcome for any of them.
5. The "one measured" T3 allele (OLI intron 4 deletion) is a literature haplotype and not among the 8 ClinVar records. The T3 column therefore mixes two evidence bases in one code.
6. Predictions: "50 percent each for a stable and a lost transcript" is fixed before reading. The later "55 percent" lean and all T3 predictions are stated after reading and are not in the predictions file. They are post hoc, and the package admits it. The 50/50 prior is binary, while the outcome map has three readings, and reading 3 is a subcase of "stable".
7. "one added construct" and "+2 constructs" in section 5 (above).
8. The A-only sensitivity, which section 0 says was fixed in ADV-423 as the sensitivity, is not reported for the new columns. A-only would give 2 of 22 new cells (L06 only), with both A cells true "by construction". This is not computed or stated.
9. Section 6 says the minimum useful result is "Met in this document". This is self-certifying, because the cold reader is what tests it.

## 6. Could a laboratory act on section 5

**T4.** The measurement is clear in outline. What is unclear or missing:
- Which cell line, and whether it expresses WWOX (UNCONFIRMED in the package). Which antibody, and how "band" versus "trace band" is defined. No numeric detection limit is given.
- RT-PCR between exons 7 and 8 shows only that the 7 to 8 junction is present. It does not show what lies downstream (cryptic acceptor, intron 8 run-on, retained UTR with polyadenylation). "3' end mapping" is named without a method or readout.
- The NMD-disabled arm is in the design but not in the outcome map, so it decides nothing.
- Not covered by the map: transcript at or below one tenth with a band; band mobility other than expected; multiple transcript species; transcript above wild type.
- An engineered 229 bp allele tests the engineered allele, not the unknown patient basis of the ClinVar record.
- The map decides the T4a code (null-like versus product-bearing) only. It does not decide the wide-deletion records, which are not coded.

**T3.**
- The minigene covers exons 4 to 6 with 150 and 250 base stubs. The intron 3 deletion lies upstream of exon 4. The package concedes that deletions larger than the stub can be carried only as junctions, and that breakpoints are not held.
- The three T3 partial-exon records are not tested by the OLI constructs. They need their own constructs, breakpoints UNCONFIRMED.
- The map ignores: skipping with the intron 3 construct alone; skipping with intron 4 alone and with both (is "only intron 4" exclusive?); exon 5 plus 6 skipped together; cryptic site use; partial or quantitative skipping; a wild-type control. The cell type for the minigene is not named.
- The measurement can change only one cell (T3 L10, C to U). It cannot move any of the other nine T3 C cells. The matrix decision (two columns) does not depend on it.
- A minigene gives RNA only. It says nothing about decay or protein, which the T3 C cells rest on.

## 7. Validation rule (section 6)

- Decision named: yes (two coded columns, or one).
- Minimum useful result: named, but it is a property of the document ("Met in this document"), not an independent test.
- GO action: yes. ADV records a dated line, re-bins the donor deletions to SPL, and offers two optional addenda to the operator.
- NO-GO consequence: yes (one column, extent table as footnote, no addendum). It does not say what happens to the SPL re-binning or to the "not coded" status of the intronic records.
- Inconclusive use: yes (record the columns, no addendum, ask for the two missing facts).

Missing:
- A criterion for "unsupported in substance" or "supports" (how many cells or records).
- Any rule for a split verdict (T3 supported, T4 not).
- A decision rule for the measurement itself: no trigger says when to offer or run the addenda, no cost threshold, no deadline, and no statement of what each outcome does to the column decision beyond cell codes.
- The GO action bundles three actions (columns, re-binning, addenda), so a partial GO has no defined path.

## 8. Safety scan

None found. There is no dose, regimen, concentration, amount, exposure figure or treatment guidance. Numeric items are counts, nucleotide/residue positions, probability priors, and condition or run counts.

Two borderline points for the record: drug lines (lithium and ethosuximide, AMPA and NMDA antagonists) are named only as strategy labels, with no guidance. The published OLI cohort family-level descriptions (an affected individual, brothers, a heterozygous relative) are public-literature case detail, not the programme's own individual record.

## 9. Verdict

**INCONCLUSIVE.** The two facts I would still ask for:
1. The gene content and the basis of the pathogenic label of the 99 kb and 299 kb T4 records, together with whether the 229 bp record leaves the 3' UTR polyadenylation site intact.
2. The breakpoints and the resulting frame of the partial-exon T3 records and of the OLI intron deletions (the exon 4 record's 126 nt multiple of 3 is the immediate check), with the 7 versus 8 P/LP count settled.
