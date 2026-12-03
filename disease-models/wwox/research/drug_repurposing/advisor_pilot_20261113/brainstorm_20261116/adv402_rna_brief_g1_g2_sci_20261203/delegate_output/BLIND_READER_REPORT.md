# Blind-reader report: claims C1 to C18 against the extracted lines

Reader had only the five files of delegate_input. Hypothesis-level, non-medical. Tally of overall verdicts: SUPPORTED 8 (C1, C2, C3, C4, C6, C10, C12, C17); PARTLY 10 (C5, C7, C8, C9, C11, C13, C14, C15, C16, C18); NOT SUPPORTED 0; OVERREACH 0. Some sub-parts inside PARTLY claims are NOT SUPPORTED or OVERREACH and are named below.

Number key: REPRO = reproduced from the lines; ARITH = by arithmetic; NOT IN LINES = a number the claim gives that no line carries.

## G1 claims

**C1. SUPPORTED.**
- R1: "`pSpliceExpress` Count 0 ("PhraseNotFound"); `Exontrap` Count 0"; the Gateway/insulin title query "Count 0"; the exon-trap title query "returned no Id list"; status "NOT REACHED: no open GenBank-format record ... by these strings".
- Numbers: 0, 0, 0 REPRO. The 83 hits for "pET01" are bacterial contigs, which the lines call unrelated.
- Small mismatch: the claim and the row's term list include "pET01 exontrap", but the result is reported only for "pET01". One further query was rate-refused and replaced. The claim is correctly worded as "with the strings tried".

**C2. SUPPORTED, narrowed to "the text returned".**
- R2: "no nucleotide sequence in the text; Table 1 and Figures 1 to 4 are not in the text returned". Also "Not in the text returned: the sizes of the vector exons, the sequence of the vector, Table 1, the figure legends."
- The lines say the returned text lacks these. They cannot say the paper's figures or tables lack them.
- R2 also says Europe PMC flags the record "as not open access", while the claim says "open full text". This is a labelling tension only.

**C3. SUPPORTED.**
- R3: "Please log in to download or copy sequence data"; "LOGIN-GATED. Route stopped. The 'Analyze Sequence' links were not followed".
- Numbers: none in the claim.
- The page lists "Addgene-Verified Full Sequences (1)" and "Partial Sequences (2)". The "Sequences (3)" line is consistent with that.

**C4. SUPPORTED.**
- Section 3.2: "amplifying the ccdB/CmR element from the pDONR221 vector ... subcloned into the multiple cloning site of Exontrap vector (Mobitec) using XhoI and XbaI restriction sites ... insulin exons derived from Rattus norvegicus."
- The claim omits the intermediate pCR4 TOPO step. That is harmless.
- "Cassette" is the claim's word for "element".

**C5. PARTLY.**
- Supported part: Section 3.3 "four guanine residues at the 5' end followed by (ii) the 25 bp attB1 site (forward primer) or attB2 site (reverse primer), followed by (iii) at least 18-25 bp of template-specific sequence (Table 1)." The lines also say Table 1 is not in the text returned.
- Not checkable: "agrees with what the brief uses". The brief's primer design is not in the folder, so agreement cannot be audited.
- Narrower statement: the paper says "Typically" and "at least 18-25 bp". The claim's "18 to 25 bp" drops "at least".
- Numbers: 4, 25, 18-25 REPRO.

**C6. SUPPORTED.**
- R2 and R4: no vector sequence or exon sizes in any source. R3 is gated. The R4 datasheet has "no sequence, no vector size". The patent primers are "unreadable figure placeholders".
- 222 and 109 are not in the G1 lines at all. 222 appears only in the claim text and in the "own geometry check" as V1. 109 (V2) appears only in the claim text.
- The "derived from rat Ins2 cDNA positions" part rests on the claim's own context and the geometry-check paragraph (exon lengths [43, 201, 202], junction 244|245). It is not independently visible.
- F10 carries primer sequences, but "the sizes are in the figure and were not read".

**C7. PARTLY** (quotes and arithmetic reproduced; one interpretive step rests on an unstated convention).
- Quotes verbatim in the lines: "a part of the second exon with the 5' donor splice site ... and the complete last insulin exon with the 3' acceptor splice site". Primer 3' end "179 bp away from the donor splice site of the 5' insulin exon" and "71 bp away from the acceptor splice site of the 3' insulin exon". "insulin fragment (250 bp)". The patent text also says the vector is pL53In, not pET01 or pSpliceExpress, as the claim states.
- ARITH, using only the claim and line numbers:
  - Exon 2 = 43 + 1 to 43 + 201 = cDNA 44-244, length 201. Exon 3 = 245 to 244 + 202 = 446, length 202. Both match the claim and the own-check.
  - The patent 5' primer 3' end is 244 − 179 = nt 65. This is inside exon 2 (44-244) and leaves 21 nt upstream of it within the exon.
  - The patent 3' primer 3' end is 244 + 71 = nt 315, inside exon 3 (245-446).
  - 179 + 71 = 250 matches the "250 bp" text.
  - V1 forward: 86 < 179. V2 forward: 29 < 179. Both fall inside the retained 179 nt.
  - V1 reverse: 97 < 202. V2 reverse: 34 < 202. Both fall inside exon 3. V1 reverse is 97 > 71, so it lies beyond the patent's own 3' primer. The claim does not say otherwise.
- Interpretive step the lines do not settle: "lie 179 nt before the donor" and "the 250" are equated as 179 + 71. A fragment from the 5' ends of the primers would be longer than the 3'-end-to-3'-end distance by the two primer lengths. For V1, 86 + 97 = 183, and 222 − 183 = 39. If V1 is the F10 pair, whose lengths I count as 20 and 19 nt, that is 39. So the brief's V counts primer lengths, while the patent's 250 equals 179 + 71 with no primer lengths. The two conventions are not the same; I flag this as an ambiguity, not an error.
- The patent's own sum is also loose: "(600 bp) exactly to the insulin fragment (250 bp) plus the trapped C-delta 3 exon (340 bp)" gives 590, not 600. So 250 is approximate, which supports the claim's own caveat that it "does not test the 222 or the 109".
- Not stated in the lines: whether the patent's rat gene is the same gene (the Ins2 lengths) used for the exon lengths. The patent says "rat preproinsulin gene".

**C8. PARTLY.**
- Supported: "222 NOT REACHED; 109 NOT REACHED", consistent with C6. Four G and attB tails are in the Section 3.3 text. Table 1 was not seen.
- Not supported as worded: "insert read from vector exon 2 into exon 3" is not a verbatim line. The lines support only the architecture:
  - 3.1: "two constitutively expressed insulin exons, which are spliced together".
  - 3.5: recombination sites "are located in the intron in the final construct".
  - F10: "two constitutive rat insulin exons flanking a an intron modified for Gateway cloning".
- The word "confirmed" is also too strong for a paper sentence that begins "Typically".
- Narrower: the paper's text describes the primer-tail design and an exon-intron-exon architecture. It does not describe read order or position numbers.

## G2 claims

**C9. PARTLY.**
- REPRO: PubMed queries returned 5 and 2 records, 7 in total (A1 to A7). A third query returned 0. The F8 PMID 29560374 equals A7's PMID. F1 to F7 and F9 to F12 have PMIDs 34938315, 35833796, 32126153, 41544168, 28266585, 24121633, 36543542, 23055939, 30418605, 29701768 and 24167553. None of these is among A1 to A7 or B1 to B4. So the overlap is exactly one.
- Label point: "CAMK2A/B" is the abstract label. F8 is CAMK2A only. F7 (CAMK2B, PMID 36543542) is a different paper and is not in the 7.
- Not shown by the lines: per-row provenance that each of the other 11 came from the full-text search. The lines say only that four Europe PMC searches (43, 283, 52, 33 records) produced a list and that 16 full texts were fetched from "a bounded priority subset chosen from titles".
- The generalisation "a PubMed abstract search alone under-retrieves" rests on one abstract search of three narrow AND queries. The 283 Europe PMC hits were restricted to open access. It is a reasonable inference for this query, not demonstrated for PubMed in general.
- One example: A1 writes "SHSY5Y" without the hyphen, so the SH-SY5Y query would not match its abstract on that term. That is my observation and the lines do not state it.

**C10. SUPPORTED.**
- F1: "transfected into HEK293, SH-SY5Y, and 1321N1". F3: "transient transfection in HEK293 and SH-SY5Y cells". F4: "transfected them into Neuro-2a, human embryonic kidney (HEK) 293T, and SH-SY5Y cell lines". F6: "compared splicing efficiencies of the wild-type P3A construct in pSPL3 in COS, SH-SY5Y, HEK293, and HeLa cells". F7: "transfected into N2A (mouse), HEK, HeLa, and SH-SY5Y (human) cells". F2: "Hep3B and SH-SY5Y neuroblastoma cells". A1: "the abstract states no per-host difference".
- Caveat: for F6 the other-host results are not visible (see C14d). For F2 the Hep3B-versus-SH-SY5Y outcome sentence is ambiguous: "The results showed a similar splicing pattern for both variants" could mean similar between the two variants or similar to Hep3B.

**C11. PARTLY.**
- Supported: F1 lines. "exon 8 skipping occurred in the A allele minigene ... but not in the G allele (WT) in any cell type." "In HEK293 and SH-SY5Y cells, MT considerably increased the frequency of exon skipping". "A variant induced exon skipping in HEK293 and SH-SY5Y cells, but not in 1321N cells". Vector: "pAc-GFP1-C1 vector ... exons 7, 8, and 9 and the internal introns".
- "In any cell type" is read by the claim as qualifying the G allele. The later sentence supports that reading, but see Ambiguities.
- "The only row found": F2's variant is c.243+3A>G (intronic) and F3's are 3' splice-site region intronic variants. F8's c.817-1G>A is an acceptor -1 variant, in Neuro-2a only. F4's variant class is "a coding SNP regulating an alternative splice" and the lines do not give its position in the exon. So the "only" is not excluded for F4 by the lines, and it covers only the records read.

**C12. SUPPORTED** (scope-restricted as the claim itself says).
- F2 and F6 are labelled "pSPL3 (two-exon exon-trap vector)" in SH-SY5Y. F9: "exon trap pET-01 vector (Mobitec)" in "HEK293 cells". F10: "pSpliceExpress" in "293T cells".
- 16 = 12 (F1 to F12) + 4 (TREM2, STUB1, SMN2, AGRN) REPRO.
- Qualifier: 14 or so further pSpliceExpress user records were fetched and not scanned by topic, and are "part of no count". So "records read" means the 16.
- F9 names "Neuro2A (earlier study cited)" but that study is not stated to have used pET-01.

**C13. PARTLY.**
- Supported: F1: "exon 8 skipping occurred in A ... but not in the G allele (WT) in any cell type", with SH-SY5Y listed among the cell types. F3: "these exons are retained in the vast majority of the transcripts from the wildtype minigene construct", following "in both cell lines". F6: "1:1 ratio in SH-SY5Y cells, as in human skeletal muscle". The phrase "the normal product" is the claim's term, not a quotation from the lines.
- Not supported or too strong: "No row reports a failed wild-type reporter in a neural host" is an absence statement over bounded extracts. F2's extract says "the wild-type pattern in SH-SY5Y is not described in a sentence extracted". F5's human minigene (a wild-type human sequence) gave exclusion of 65% in Neuro2a against 37-40% in human lines. That is not "failed" but is a reporter outcome that differs by host.
- F6's 1:1 is a measured ratio for an alternative exon with a tissue comparator, not a "normal product" for a constitutive exon.

**C14. PARTLY.**
- (a) Supported: "use of this cryptic 3'ss is more pronounced ... SH-SY5Y cells and exon skipping is more prevalent in the HEK293 cells" (construct C4). The parenthetical "same direction of the main variant effect in both lines" fits construct C2 ("in both cell lines consistently that c.1722-11T>G clearly leads to exon 16 ... skipping"). It is not stated for C4, which is the construct the host difference concerns.
- (b) Supported: 40, 37, 39 (SK-N-SH, HEK-293, HeLa) against 79 and 65 (Mouse Fibroblast, Neuro2a). REPRO. "Percent of exon 8T exclusion for the human minigene". The 79 is a non-neural mouse line, so the contrast follows mouse rather than neural lineage (see below).
- (c) Supported: "A variant induced exon skipping in HEK293 and SH-SY5Y cells, but not in 1321N cells".
- (d) OVERREACH as a "host difference reported": the lines report no difference. They show "data not shown" for other lines, which is missing data, not a difference. The F6 sentence is "(, and data not shown)", with a stripped figure reference before it. So whether all three lines are unshown or only some is not determinable from the sentence.
- (e) Supported: B1: "the U1-5'antisense construct, which exhibited the highest exon-skipping efficiency in PC-12 cells, induced E9a inclusion in HEK-293T and 661W cells". It is an effector on an alternative exon, as the claim notes.
- Concordance counterpoints: F4 "demonstrating consistent cis-regulatory effects regardless of cellular context". F7 "independent of the cell line and species and thus of the trans-acting environment". Both REPRO.

**C15. PARTLY.**
- Supported: F12 "Transfection efficiency was monitored by checking and counting GFP-fluorescent cells" with "the efficiency value is not in the sentence". F1, F2, F3 and F12 notes say no efficiency in the extracted sentences. B rows: "All five abstracts: no transfection efficiency is stated".
- Not in the lines: the "search of eight of the fetched texts for the phrases ..." The count of eight, the phrases and the result are not in any file in this folder, so it cannot be audited. The statement that "the abstracts of the 12 PubMed records read give none" is explicit only for the five B abstracts. A1 to A7 are quoted as fragments with no efficiency statement either way.
- Overreach in the last sentence: "no precedent ... is available from these sources". The extracts are sentence samples, not full methods, so the lines support only "none in the extracted sentences".
- Numbers: 12 = 7 + 5 REPRO. The 8 is NOT IN LINES.

**C16. PARTLY.**
- Supported: A5 "Neuronal differentiation downregulates PTBP1 expression and promotes the coordinated inclusion of Y and Z exons". F9 "although nPTB (exon 10) was found to be a key target of Srrm4 in the Neuro2A cells, it was spliced normally in the vestibular maculas of bv/bv mice". The F9 note confirms it is an endogenous-transcript comparison and not a minigene one.
- Not supported by the quoted lines: the A3 statement that the pseudoexon "was removed on neuronal differentiation". The A3 lines say only "a region upstream of pseudo-exon 6p was identified that is essential for correct splicing" and the factors "produced efficient splicing in the minigene assay". "(differentiating)" appears only in the host column.
- Overreach: "a cell line's behaviour for a regulated exon does not transfer to tissue". F9 shows one exon not transferring, plus "81%" of tissue defects "had not been reported in an earlier study" in the cell line. That is a narrower, one-gene statement.
- "For a constitutive exon this does not apply" is the claim's inference, not a line. "No row tests a constitutive exon's first-base variant against a differentiated neuronal state" is consistent with the files.

**C17. SUPPORTED.**
- F10: "skipping of the 143 bp exon 33 ... near constitutive exon"; "when the Alu is present, the exon is skipped significantly more often, 45.2%, compared to only 20% when the Alu is not present (P < 0.001)". The 1743 bp is in the extractor's note.
- All numbers REPRO. The "replicate unit not stated" statement is correct. What the percentages are percentages of (spliced products, presumably) is not stated.

**C18 (overall PARTLY; sub-items given).**
- (i) PARTLY.
  - Supported: F1, F3 and F4 report concordant allele effects between a HEK-class host and SH-SY5Y, qualitatively. The F2/F6 exon-trap usage is correctly stated.
  - Overreach on the "exon-level variants" wording: F7 tests species sequences of alternative exons with no variants. F4's variant is a coding SNP regulating an isoform. F3's variants are intronic 3' splice-site-region variants. Only F1 is a first-base exon variant.
  - "Transfects" is unevidenced as a rate (C15).
  - F1's third human line, 1321N1, was not concordant.
  - F2's SH-SY5Y data are compared with Hep3B only ambiguously, and F6's HEK/HeLa data are "not shown".
- (ii) SUPPORTED, scoped to records read (C12). The 43-record pSpliceExpress list is mostly "NOT_READ, not a negative".
- (iii) OVERREACH on the label "WEAKENED". The lines give one contrary row (F5, an alternative terminal exon with an alternative 3' splice site, vector not stated, replicate unit not stated) and two concordant rows including Neuro-2a with human or cross-species sequences (F4, F7; F13 TREM2 for an effector). That is mixed, not weakened. Also, F5's non-neural mouse fibroblast (79%) is as high as Neuro2a (65%), so the contrast tracks species more than neural lineage.
- (iv) PARTLY. The lines support "no row tests a neuron-type programme" and A5/F9 support that programmes are state- and tissue-dependent. But F3 chose SH-SY5Y as a line "with a potentially different splice profile that better represents the effects of the mutations in neuronal crest-derived cells", and F2 chose it "given the relevant role of the PTS gene in the central nervous system". So the authors saw SH-SY5Y as adding a different trans-acting environment, not only host concordance. "Concordance of the host" is also not a quantity any row measures.
- (v) OVERREACH on "the evidence favours". The lines show host-dependent baselines and partial outcomes (F5, F3 C4, B1) and host-independent ones (F4, F7). They contain no comparison of calling rules. "Favoured" is a design inference, not an evidential result. The host-dependence of the baseline (F5, F10) does make a per-host wild-type reference a reasonable design.

## Counterevidence

- Against C18(i):
  - F1: "A variant induced exon skipping in HEK293 and SH-SY5Y cells, but not in 1321N cells". A third human line did not show the effect, so a "NORMAL" call in an unlucky second host can be false-normal for a real variant.
  - F3: "exon skipping is more prevalent in the HEK293 cells" while the cryptic 3'ss use is "more pronounced" in SH-SY5Y.
  - A2: the SH-SY5Y result is set against HepG2 only through an earlier paper ("a cross-paper comparison, not a head-to-head").
- Against C18(iii): F5 "much higher in mouse (Mouse Fibroblast and Neuro2a, 79% and 65% ...) compared to human cell lines (... 40%, 37%, and 39% ...)". For it, F7 "independent of the cell line and species". F4 "regardless of cellular context".
- Against C18(iv): F3 and F2 rationale sentences above. Also F2: "The recognition of the pseudoexons by the splicing machinery may vary depending on the tissue analyzed, due to tissue specific differences in splice factors".
- Against C18(v): F4 and F7 concordance, which does not need a per-host reference.
- Against C13's "no row reports": F5's human minigene in Neuro2a, 65%.
- Against C12 and C18(ii): F7 describes a design with the insert "cloned between two constitutive exons" in N2A and SH-SY5Y, but the vector name is not stated. Whether that counts as a third source depends on an unstated vector name.

## What the lines support that the claims do not say (at most five)

1. F7 and F9 both describe the insert "between two constitutive exons". F7 ran that design in N2A and SH-SY5Y, so a two-flanking-exon design in a human neural host may have a third source (vector unnamed).
2. The brief's 222 minus (86 + 97) = 39 equals the F10 primer lengths (20 + 19) if V1 is the F10 pair. That reproduces the brief's own cDNA-position derivation. It is not an independent check of the vector.
3. The patent's 250 uses 3'-end-to-3'-end distances, while the brief's V counts primers (C7).
4. F5 shows a high exclusion in a non-neural mouse line (79%) as well as Neuro2a (65%), so the shift follows species more than lineage.
5. F10 shows a 20% baseline skipping of a near-constitutive exon in the reference vector in 293T, a baseline that a host-specific wild-type reference would have to absorb.

## Ambiguities

- F1: "exon 8 skipping occurred in the A allele ... but not in the G allele (WT) in any cell type". "In any cell type" could qualify the A-allele skipping, which would then contradict 1321N1. The later sentence resolves it toward the claim's reading.
- F2: "The results showed a similar splicing pattern for both variants" is ambiguous (between variants, or between hosts).
- F3: "retained in the vast majority of the transcripts from the wildtype minigene construct" may refer to both cell lines or to the first-mentioned pair only.
- F5: percentages are percent exclusion of exon 8T for the human minigene. "SH-N-SH" and "SK-NSH" appear as printed. The figure reference was lost.
- F6: "(, and data not shown)" has a stripped figure reference, so which lines are shown is unknown. F10: the 20% and 45.2% denominators are not stated.
- Patent: "away from the donor splice site" (3' end distances, direction inferred); "(250 bp)" measured with or without primers; the 590 versus "600 exactly" sum. Also the rat gene identity (Ins1 or Ins2) and whether pET01 or pSpliceExpress shares the precursor's exon retention.
- V1 and V2 offsets: "86 nt before the junction" can be counted inclusive or exclusive of the 3' end nucleotide, which shifts V by 1.
- R1: the claim lists "pET01 exontrap" among strings tried but the result is reported only as "pET01". R2: "open" text while Europe PMC flags the record as not open access.
- A7/F8: the "CAMK2A/B" label covers one PMID (CAMK2A), while F7 (CAMK2B) is a different paper.
