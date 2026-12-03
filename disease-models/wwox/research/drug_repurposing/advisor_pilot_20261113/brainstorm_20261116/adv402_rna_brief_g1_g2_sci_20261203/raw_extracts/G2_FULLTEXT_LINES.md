# ADV-402 G2: verbatim sentences from open full texts (Europe PMC full-text XML, fetched 2026-12-03, one request each; sentences extracted by `own_checks/epmc_fetch_scan.py`, `grep_xml.py`, `context_xml.py`)

How these were found: Europe PMC REST full-text searches (2026-12-03): `"pSpliceExpress" OR "pSpliceExpress vector"` (43 records, all listed in `own_checks/`); `("SH-SY5Y" OR "Neuro-2a" OR "Neuro2a" OR "N2a") AND (minigene OR minigenes OR "splicing reporter" OR "splice reporter") AND OPEN_ACCESS:y` (283 records, first 100 by relevance listed); the same cell names within 10 words of "minigene" (52 open records, all titles listed); the same cell names with an exon-trap term (33 records). Of these, 16 full texts were fetched and scanned (a bounded priority subset chosen from titles; the rest were not read: NOT_READ, not a negative). Sentence locators are the section headings printed; figure and panel references were stripped by the extraction, so a panel is named only where the sentence names it. Depth label for every row: FULLTEXT_OPEN.

Rows are keyed F1 to F12.

## F1 AKR1A1 c.753G>A at the first base of exon 8 (Iino K et al., Front Genet 2021; PMID 34938315; PMC8685500)

Hosts: HEK293 (human), SH-SY5Y (human), 1321N1 (human astrocytoma-derived line). Vector class: the gene's exons 7 to 9 with the internal introns, in the expression plasmid pAcGFP1-C1 (not an exon-trap vector). Variant class: first base of an exon.
- Results, section "Effect of the Mutation at the First Position of AKR1A1 Exon on Exon Skipping and Decrease in Enzymatic Activity": "To address whether the variant c.753G > A located at the first position of exon 8 in the AKR1A1 gene results in exon skipping, a minigene assay was performed."
- Same section: "We constructed minigenes by inserting AKR1A1 exons 7, 8, and 9 and the internal introns into the pAc-GFP1-C1 vector and by introducing the G > A mutation at the first position of exon 8."
- "The minigenes were transfected into HEK293, SH-SY5Y, and 1321N1 cells, and their products were confirmed by PCR."
- "The results showed that exon 8 skipping occurred in the A allele minigene (mutant [MT]) but not in the G allele (WT) in any cell type."
- "In HEK293 and SH-SY5Y cells, MT considerably increased the frequency of exon skipping compared to WT."
- Later in the text: "A variant induced exon skipping in HEK293 and SH-SY5Y cells, but not in 1321N cells" (the sentence as extracted begins "A variant"; the variant symbol was lost in extraction).
- No transfection efficiency and no replicate count in the extracted sentences.

## F2 PTS deep-intronic variants and a donor-region variant (Martínez-Pizarro A et al., Nucleic Acid Ther 2022; PMID 35833796; PMC9595628)

Hosts: Hep3B (human hepatoma) and SH-SY5Y (human). Vector classes: pSPL3 (two-exon exon-trap vector) and pCR3.1. Variant class: c.243+3A>G (donor region of exon 4) and a deep-intronic variant.
- Methods: "For minigene analysis, human hepatoma cells Hep3B and SH-SY5Y neuroblastoma cells were used."
- "The pSPL3 vector (Life Technologies) was used in the analysis of the c.243 + 3A>G variant."
- "Splicing analysis was carried out by polymerase chain reaction (PCR) amplification with FastStart Taq DNA Polymerase (Roche) using specific primers SD6 ... and SA2 ... for pSPL3 minigenes and PL3 ... and PL4b ... for the pCR3.1 minigene."
- Results: "Variant c.243 + 3A>G was analyzed in a minigene with exon 4 and flanking intronic sequences cloned in the pSPL3 vector."
- "As shown in the c.243 + 3A>G variant causes exon 4 skipping, consistent with the predicted decrease in splice score of the mutant 5'ss and with the results obtained in fibroblasts."
- "The recognition of the pseudoexons by the splicing machinery may vary depending on the tissue analyzed, due to tissue specific differences in splice factors, as evidenced in several studies."
- "Therefore, we subsequently analyzed the effect on splicing of both variants c.243 + 3A>G and c.164-672C>T in SH-SY5Y neuroblastoma cells, given the relevant role of the PTS gene in the central nervous system. The results showed a similar splicing pattern for both variants."
- Figure legend sentence: "(B) Scheme of the pSPL3 minigene used and RT-PCR analysis of WT and mutant (c.243 + 3A>G) minigenes in Hep3B and SH-SY5Y cells."
- No transfection efficiency in the extracted sentences; the wild-type pattern in SH-SY5Y is not described in a sentence extracted.

## F3 NF1 intron 15 variants (Wimmer K et al., Hum Mutat 2020; PMID 32126153; PMC7317903)

Hosts: HEK293 and SH-SY5Y. Vector: a minigene "RTB" with an internal exon 2 and a last exon 4 into which the NF1 fragments were cloned (Methods; a three-exon design). Variant class: 3' splice-site region variants of an NF1 exon.
- Methods: "The integrity of all final constructs was confirmed by sequencing of plasmid maxi-preparations that were used for transient transfection in HEK293 and SH-SY5Y cells. For transient transfection, the widely used HEK293 cells originally derived from embryonic kidney cells were used. In addition, the neuroblastoma-derived cell line SH-SY5Y with a potentially different splice profile that better represents the effects of the mutations in neuronal crest-derived cells such as Schwann cells or melanocytes were transfected."
- Results: "To confirm this assumption we tested the splice effect of the wildtype (construct C1 in Figure) and mutant sequences (construct C2 in Figure) in transcripts from minigenes transfected into SH-SY5Y and HEK293 cells."
- "RT-PCR amplification of transcripts from the minigenes showed in both cell lines consistently that c.1722-11T>G clearly leads to exon 16 (12a) or exons 16 (12a) and 15 (11) skipping, while these exons are retained in the vast majority of the transcripts from the wildtype minigene construct."
- "In contrast to the transcripts from the minigene construct C2 containing mutation c.1722-11T>G, only a small proportion of the transcripts from the minigene construct C4 with the double mutation c.1722-12_1722-11delinsGG lack exon 16 (12a) or show inclusion of the last 43 nucleotides of intron 15 (11), particularly when transfected into SH-SY5Y cells."
- "Differences in the composition of trans-acting splicing factors in the two cell lines may explain why the use of this cryptic 3'ss is more pronounced when the minigene construct C4 is transfected into the SH-SY5Y cells and exon skipping is more prevalent in the HEK293 cells."
- "Transfection experiments were performed at least in duplicate or triplicate." No transfection efficiency in the extracted sentences.

## F4 DOC2A rs3935873 and an alternatively spliced isoform (Zhou D et al., Sci Adv 2026; PMID 41544168; PMC12810641)

Hosts: Neuro-2a (mouse), HEK293T (human), SH-SY5Y (human). Vector: DOC2A minigene constructs "encompassing intron 5 through exon 8" (vector class not stated in the sentences). Variant class: a coding SNP regulating an alternative splice.
- "To functionally characterize the splicing regulatory effects of rs3935873, we engineered DOC2A minigene constructs encompassing intron 5 through exon 8 (including alternative rs3935873 alleles) and transfected them into Neuro-2a, human embryonic kidney (HEK) 293T, and SH-SY5Y cell lines."
- "Quantitative analysis revealed a significant allele-specific effect on the expression of the alternatively spliced DOC2A ΔVal217-Pro218 transcript, with the rs3935873 G-allele showing strong positive association across all cell models."
- "Specifically, cells carrying the GG-genotype of rs3935873 consistently had a greater abundance of DOC2A ΔVal217-Pro218 isoform compared with those carrying the AA-genotype in multiple assays [semiquantitative polymerase chain reaction (PCR) results in Neuro-2a cells are shown in , and results in HEK293T and SH-SY5Y cells are shown in fig. S4], demonstrating consistent cis-regulatory effects regardless of cellular context."

## F5 NDE1 human and mouse minigenes (Mosca S et al., Sci Rep 2017; PMID 28266585; PMC5339911)

Hosts: SK-N-SH (human neuroblastoma), HEK-293, HeLa (human), mouse fibroblast, Neuro2a (mouse). Vector: not stated in the extracted sentences. Exon class: terminal exon 8T with an alternative 3' splice site (alternative).
- "To extend our knowledge of the relationship between the two models, we transfected SK-NSH, Hek-293, HeLa, Mouse Fibroblast and Neuro2a cell lines with human and mouse minigenes that carried these sequences (see Materials and Methods, 2.1; 2.3) (, lanes 1-5)."
- "Interestingly the percentage of exon 8 T exclusion for the human minigene was much higher in mouse (Mouse Fibroblast and Neuro2a, 79% and 65% respectively, lanes 4-5) compared to human cell lines (SH-N-SH, Hek-293 and HeLa, 40%, 37%, and 39% respectively, lanes 1-3)." (percent exclusion of exon 8T; human minigene; one value per cell line as printed; the replicate unit is not stated in the sentence; the figure number was lost in the extraction)
- Methods: "Mouse minigene and Human minigene were transfected into Mouse fibroblasts and Neuro2a following standard protocols with a 3:1 FuGENE 6 Transfection Reagent:DNA ratio."

## F6 CHRNA1 exon P3A in pSPL3 (Rahman MA et al., Sci Rep 2013; PMID 24121633; PMC3796306)

Hosts: COS, SH-SY5Y, HEK293, HeLa. Vector class: pSPL3 (two-exon exon-trap vector). Exon class: alternative exon P3A.
- "The αP3A23'G>A in pSPL3 indeed reiterated the enhanced recognition of exon P3A in COS and SH-SY5Y cells, which suggested that exon P3A and its flanking intronic sequences are sufficient to regulate inclusion or skipping of exon P3A."
- "We also compared splicing efficiencies of the wild-type P3A construct in pSPL3 in COS, SH-SY5Y, HEK293, and HeLa cells (, and data not shown), and found that the P3A(-) and P3A(+) transcripts were expressed at a 1:1 ratio in SH-SY5Y cells, as in human skeletal muscle."
- "We thus obtained a faithful splicing system with SH-SY5Y cells and pSPL3 constructs for further mechanistic analyses."
- The values for COS, HEK293 and HeLa are "data not shown" in the sentence.

## F7 CAMK2B exons 16 and 17 between two constitutive exons (Franz A et al., Life Sci Alliance 2023; PMID 36543542; PMC9772828)

Hosts: N2A (mouse), HEK, HeLa, SH-SY5Y (human). Vector design: exon 16 and 17 sequences with adjacent introns "cloned between two constitutive exons" (a two-flank-exon design; the vector name is not in the sentences extracted). Exon class: alternative exons 16 and 17.
- Figure legend: "(D) Human (h), mouse (m), and frog (f) (Xenopus laevis) sequences of exons 16 and 17, including the adjacent introns, were cloned between two constitutive exons and transfected into N2A (mouse), HEK, HeLa, and SH-SY5Y (human) cells."
- Results: "The minigenes were transfected into various cell lines and the splicing patterns analyzed by radioactive RT-PCR with a vector-specific primer pair."
- "Transfection of the minigenes into various human and mouse cell lines revealed that the observed splicing pattern is independent of the cell line and species and thus of the trans-acting environment."
- Abstract-level sentence in the full text: "This regulation is independent of the trans-acting environment, as primate-specific exon skipping is also observed in mouse cell lines."

## F8 CAMK2A c.817-1G>A (Akita T et al., Ann Clin Transl Neurol 2018; PMID 29560374; PMC5846454)

Host: Neuro-2a (mouse) for the minigene. Vector: genomic DNA from exon 10 to exon 12 (class not stated in the sentences). Variant class: acceptor-site (-1) variant.
- "We confirmed that c.817-1G>A causes skipping of exon 11 leading to in-frame deletion (p.His273_Lys300del) and other two minor abnormal splicing resulting in frameshift using minigene assay because the expression level of CAMK2A in lymphoblastoid cells was extremely low."
- "Two independent clones of each wild-type and mutant allele minigene construct were transfected into Neuro-2a cells by Lipofectamine 2000 for 24 hrs."
- No HEK comparison in the extracted sentences.

## F9 Srrm4 and exon-trap pET-01 (Nakano Y et al., PLoS Genet 2012; PMID 23055939; PMC3464207)

Hosts: HEK293 (minigenes), Neuro2A (earlier study cited). Vector: "the exon trap pET-01 vector (Mobitec)", the parent of pSpliceExpress.
- Methods: "For minigene-based validation of Srrm4-dependent splicing events, alternative exons and adjacent ~300 bp intronic sequences were PCR amplified and subcloned into the exon trap pET-01 vector (Mobitec, see primers in )."
- "The minigines, Srrm4-encoding constructs, and the Srsf1-encoding plasmid were transfected into HEK293 cells using the Lipofectamine LTX and PLUS reagents (Invitrogen), and RNA was extracted from the cells 24 hours later."
- Results: "Each minigene construct contained an exon that was incorrectly spliced in the vestibular macula of bv/bv mice, the flanking intronic sequences (~300 bp), and two constitutive exons." and "Of the 54 alternative exons whose inclusion rates were found to be altered in the vestibular maculas of bv/bv mice, 12 were randomly selected for these minigene experiments."
- Neuro2A versus tissue: "The majority of splicing defects we found in the vestibular macula of bv/bv mice (81%) had not been reported in an earlier study that examined Srrm4 function in the Neuro2A cell line." and "Conversely, although nPTB (exon 10) was found to be a key target of Srrm4 in the Neuro2A cells, it was spliced normally in the vestibular maculas of bv/bv mice." (an endogenous-transcript comparison of a cell line with a tissue, not a minigene comparison)

## F10 Alu variants in pSpliceExpress in 293T (Payer LM et al., Nucleic Acids Res 2019; PMID 30418605; PMC6326789)

Host: 293T (human). Vector: pSpliceExpress. Not a second-host row; it is the host precedent of the vector and carries the published V1 pair.
- Methods: "The pSpliceExpress vector (, Addgene) contains two constitutive rat insulin exons flanking a an intron modified for Gateway cloning (Invitrogen)." and "Each vector was transfected into 293T cells using Fugene HD (Promega)." and "PCR was performed with primers binding within the rat insulin exons (5'-CAGCACCTTTGTGGTTCTCA-3', 5'-AGAGCAGATGCTGGTGCAG-3')."
- Results: "Exon 33 of this gene is a near constitutive exon, but EST data suggest that it is skipped in a minor transcript isoform; skipping of the 143 bp exon 33 would result in a frameshift in the mRNA open reading frame." and "Both spliced products are detected with and without the Alu insertion; however, when the Alu is present, the exon is skipped significantly more often, 45.2%, compared to only 20% when the Alu is not present (P < 0.001)." (NUP160 exon 33, a 1743 bp fragment; the replicate unit is not in the sentence)
- Figure legend: "Two bands of indicated sizes were quantified on an agarose gel after PCR with primers in the rat insulin (Ins) exons." (the sizes are in the figure and were not read)

## F11 ELP1 exon 20 and exon-specific U1 snRNAs (Donadon I et al., Hum Mol Genet 2018; PMID 29701768; PMC6030917)

Host: SH-SY5Y (minigene co-transfected with effectors). Not a host comparison in the sentences extracted.
- "C construct transfected into neuronal SH-SY5Y cells and evaluated the splicing rescue activity of eleven ExSpeU1s that bind intronic regions between position +4 and position +123 downstream of the 5' splice site of ELP1 exon 20."
- "(C) Results of co-transfection, of ELP1 minigenes along with ELP1-ExSpeU1s, in SH-SY5Y cells."

## F12 PCLO rs13438494 (Seo S et al., PLoS One 2013; PMID 24167553; PMC3805565)

Host: SH-SY5Y. Not a host comparison.
- "To investigate whether a deep intronic mutation, rs13438494, in PCLO affects splicing, we constructed minigenes with A and C alleles containing exon 24, intron 24, and exon 25 and transfected them into human SH-SY5Y cells."
- "Transfection efficiency was monitored by checking and counting GFP-fluorescent cells under an optic fluorescence microscope." (the efficiency value is not in the sentence)

## Records checked and not used as precedents (recorded, so that the reading is not repeated)

- PMC10325915 (SMN2-directed small molecules): SH-SY5Y appears only as the source of genomic DNA for a hybrid minigene; the minigenes were expressed in HeLa cells. Not a precedent.
- PMC11662494 (STUB1): SH-SY5Y transfected with plasmids "expressing mCherry tag"; the sentences read concern protein expression, not a splicing readout. Not a precedent.
- PMC5931963 (TREM2, U1 snRNA): "We also tested two different cell lines, COS-7 and Neuro2a. When the fl-NHD minigene was transfected with U1mut3, TREM2 expression was restored, as observed in HEK cells, indicating that U1mut3 was effective in multiple cell types." The readout is TREM2 expression restored by an effector, in HEK, COS-7 and Neuro2a; not a variant call on an exon. Kept as a lower-rung concordance line (row F13).
- PMC10139058 (AGRN; fetched, the sentences not read beyond the abstract) and PMC2361153 (LDLR; the Europe PMC XML returned HTTP 500, not retried): abstract depth only (G2_ABSTRACT_LINES, A2 and A5).
- The priority list fetched 16 records: 12 are rows F1 to F12, and 4 are the records of this section (TREM2, STUB1, SMN2, AGRN). An earlier fetch of the pSpliceExpress user list was stopped for slowness after about 14 records; those files were not scanned by topic and are part of no count. The other pSpliceExpress user records (43 in the Europe PMC list) were not read: NOT_READ, not a negative.
