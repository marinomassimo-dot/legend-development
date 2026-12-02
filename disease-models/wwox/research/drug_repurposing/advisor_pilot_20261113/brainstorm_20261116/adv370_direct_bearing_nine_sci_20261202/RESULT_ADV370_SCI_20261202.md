# RESULT ADV-370, the nine direct-bearing records read as far as lawful sources reach (SCI, 2026-12-02)

Window: one fresh SCI window, no mandate bound, no delegate used (the work was nine abstracts, one open full text and a
scripted scan of open citing papers; a delegate would have cost more than it saved). Predictions fixed before any abstract
was opened: `PREDICTIONS_ADV370.md`. Per-record table: `TABLE_NINE_ADV370.md`. Computation: `exon_skip_check_ADV370.py`
(output `exon_skip_check_ADV370.output.txt`). No receipt promoted, no registry or queue edited, no outside contact.
Measured cost: last section. Not medical advice; no dose or exposure figure appears anywhere in this folder.

## 1. Headline

1. **An RNA-level datum on the exon-5 region already exists in the literature, but on a deletion, never on a point change.**
   PMID 25403906 (Ben-Salem 2015, one child with a homozygous genomic deletion encompassing exon 5) prints, in its
   PubMed abstract, a cDNA Sanger result "exon 5 skipping leading to a frame-shift", a stop "at amino acid position 212"
   and a low mRNA level in the child (a moderate level in one further tested family member, against one healthy control). PMID 22071891 (White 2012,
   one patient, deletion of exons 6 to 8) has the exon 5 to exon 9 junction sequenced from lymphocyte cDNA (now read in
   its PMC body, section 3). Neither tests whether c.410G>A (first base of exon 5) alters splicing. **P1 stays UNMEASURED
   for c.410G>A.** Across the nine abstracts, one open full text and 75 open citing full texts, no RNA result for c.410G>A
   or for any exon-5 or intron-4 acceptor point variant was found (section 5, negatives with strings and corpus).
2. **A number does not reproduce.** The 25403906 abstract gives the premature stop of the exon-5-skipped transcript at
   residue 212. Computed on the RefSeq record NM_016373.4 (exon table read from the GenBank exon features, not from ClinVar),
   skipping exon 5 (c.410 to c.516, 107 nt, frameshift) gives the first stop at residue 138, a protein of 137 residues
   (residues 1 to 136 unchanged, residue 137 Ala instead of Gly). No skip of any one to three of exons 2 to 8 gives 212.
   Label: DIFFERENT NUMBER (my computation against the authors' printed number). A second-hand table (Ehaideb 2018,
   Table 1) repeats the 212 unchanged, so the number is being propagated, not re-derived.
3. **Which PDFs to ask the operator for: two, in this order.** (1) Ben-Salem 2015 (25403906), (2) Mignot 2015 (25411445).
   Section 6 gives the exact question for each of the nine. 22071891 needs no PDF; 31056747 and 32037574 are already
   held at passage level in `analysis/route_recovery_wave2_20260923.md`; 27121845 needs none.
4. **Two corrections to what the briefs assumed.** (a) ADV-367 listed the seven closed records as "no free full text", which is
   true, but every one of the nine already has an abstract-level row somewhere in the repository and three (31056747, 32037574,
   31669195) have passage-level retrievals (section 2b). 25403906, the one that matters most, is row T-3 of the NMD census but
   is absent from the ADV-365 P1 row's list of nearest analogues. (b) The held note that PMC3283189 "returned a zero-length body"
   does not hold on 2026-12-02: the PMC article page returned the body (HTTP 200).

## 2. Prediction check (honest scoring)

| Prediction (fixed first) | Outcome |
|---|---|
| Two most likely RNA-datum records: 31056747 and 22071891; third 25403906 | **Both named records hold an RNA datum** (31056747: aberrant transcripts in the patient's colon; 22071891: cDNA exon 5 to 9). The third, 25403906, carries the most relevant datum of the nine. Four records of nine have an RNA result at all (the fourth is the oncology record 11896615). |
| No abstract settles the RNA outcome of any allele bearing on c.410G>A or the exon-5 region (about 85 percent) | **Right for c.410G>A and for any point variant; wrong for "the exon-5 region" as I worded it.** 25403906 settles the transcript structure of an allele that deletes exon 5 (at abstract level), and 22071891 shows the exon-5 donor in use. I had not expected an exon-5 deletion record among the nine. |
| Compound-heterozygous case reports and the genotype-phenotype series are DNA-level only | Confirmed at abstract level for 31669195, 32037574, 34034642, 25411445, 27121845. |
| 11896615 is a tumour-transcript record with no germline claim | Confirmed. |
| Held readings already existed for part of the nine | Not predicted explicitly; found: section 2b. |

### 2b. What the repository already held (so none of this is counted as new)

| PMID | Held depth before this window | File |
|---|---|---|
| 25403906 | abstract, row T-3; "unrecoverable by these routes" | `analysis/wwox_nmd_assay_census_20260922.md`; on the operator PDF wishlist with 27121845 (`research/operator_pdf_wishlist_20261021.md` line 64) |
| 31056747 | passage level, 7 of 9 chunks, no receipt; row T-4 | `analysis/route_recovery_wave2_20260923.md` section 5.3; NMD census |
| 32037574 | passage level, complete case report, no RNA work; no receipt | `analysis/route_recovery_wave2_20260923.md` sections 3 and 5.7 |
| 31669195 | table passage; mis-transcription Q230P/G230P noted | same file section 5.6 |
| 25411445 | abstract, row T-10 (no RNA reported); the registry says the corpus holds it "at no depth at all" | NMD census; `registries/claim_registry_current.md` near line 632 |
| 22071891 | abstract, B-1 | `analysis/splice_allele_rna_evidence_20260922.md` |
| 11896615 | title and abstract scope, "Outside" | `analysis/wwox_splice_transcript_census_20260921.md` line 78 |
| 27121845, 34034642 | abstract only | ADV-135 route results; the G410C allele second-hand through a held review |

## 3. The nine, in one table (full version with access routes: `TABLE_NINE_ADV370.md`)

Species is human in all nine. n is as printed and its unit is stated.

| PMID | Allele class | Assay | n (unit) | Settles RNA for the exon-5 region? |
|---|---|---|---|---|
| 31056747 | germline homozygous insertion, 3'UTR (second-hand, section 5) | RT-PCR, aberrant transcripts in normal colon (abstract); control colon of a mutation-free patient: full length only (held passage) | 1 patient; 1 control sample | No |
| 31669195 | c.173-2A>G (canonical acceptor) with c.775T>C p.Ser259Pro | exome only | 1 infant | No |
| 32037574 | c.229_230+2del (donor) with c.1065dup | exome; held passage: no RNA work | 1 patient | No |
| **25403906** | homozygous genomic deletion encompassing exon 5 | cDNA Sanger; mRNA quantification (tissue and replicates not printed in the abstract) | 1 child, 1 family member, 1 control | **Product only**: exon-5-lacking, out of frame, low level; stop residue unreconciled (212 printed, 138 computed) |
| 27121845 | p.G410C (exon 9 on the held reading), homozygous missense | SNP genotyping, exome | 3 families; 514 control chromosomes | No |
| **22071891** | heterozygous deletion of exons 6 to 8 (in frame) | lymphocyte cDNA, one primer pair across the junction, Sanger (Fig. 2b); MLPA with a probe per exon | 1 patient (a second family member is reported to carry the deletion; no RNA from that person is printed) | Donor of exon 5 used; says nothing on the exon-5 acceptor |
| 25411445 | 8 alleles: 4 deletions, one 4-bp frameshift, one missense, 2 nonsense | array CGH, Sanger, NGS; no RNA word | 5 patients, 4 families | Not from the abstract |
| 34034642 | "three variations... two novel mutations", unnamed | clinical exome, Sanger | 6 patients | No |
| 11896615 | no germline allele; two alternative transcripts in tumours | RT-PCR expression study | n not in the abstract; breast tumours and cell lines | No |

For 22071891 the body (PMC article page, 21,589 characters after tag removal, read 2026-12-02): RNA "extracted from
lymphocytes obtained from the index case", cDNA with random hexamers, one primer pair across the deletion, 35 cycles, Sanger;
Fig. 2b legend: "primers were designed to amplify a PCR product across the predicted breakpoint. Sequence analysis shows that
exon 5 is spliced directly onto exon 9." Results: "The deletion is predicted to generate an alternative, in-frame mRNA
product... This alternative transcript was verified by sequencing cDNA derived from matched lymphocytes." The text contains
no wild-type or control cDNA lane (searches for "control", "wild", "band": 0 hits). This is a read of a PMC HTML page, not a
ledger complete-read; no receipt.

## 4. The skip product, computed (the one new number of this increment)

`exon_skip_check_ADV370.py` reads NM_016373.4 from NCBI efetch (public, no key, 2026-12-02). Exon table from the GenBank
exon features: exon 1 c.-124 to c.107; 2 c.108 to c.172; 3 c.173 to c.230; 4 c.231 to c.409; **5 c.410 to c.516 (107 nt,
107 mod 3 = 2)**; 6 c.517 to c.605; 7 c.606 to c.791 (186 nt, the only in-frame internal exon); 8 c.792 to c.1056; 9 c.1057
to c.2116. This matches the exon table the held RNA file derived from ClinVar annotation (that file said no sequence database
was reachable on its date), so the held exon arithmetic now has its primary-source check. Cross-check against a second-hand
number: Dong 2023 (PMC10652538) writes the exon 6 to 8 deletion as c.517_1056del, His173_Met352del, which equals exons 6 to 8
in this table (residue 173 = codon c.517 to c.519).

First stop after skipping one exon: exon 2, residue 46; exon 3, 60; exon 4, 103; **exon 5, 138**; exon 6, 239; exon 8, 316;
exon 7 is in frame (186 nt; the protein loses 62 residues and the stop at 353 is the natural stop). Exons 5 plus 6:
166; 4 plus 5: 82. No combination of one to three of exons 2 to 8 gives 212. The protein of the c.409 to c.517 join would keep
both WW domains (residues 1 to 136 unchanged) and lack the SDR domain; a transcript with a premature stop that early is a
candidate for nonsense-mediated decay (prediction, not a measurement).

**Two explanations for 212 versus 138, one observable, one counterexample (fixed before reading anything on it):**
(a) the authors' "exon 5" and breakpoints differ from NM_016373.4 exon 5 (numbering, a larger deletion, a different
transcript); (b) the number is a derivation error carried in the abstract. Observable: the junction sequence and breakpoints
in the PDF. Counterexample to (a): a junction that reads c.409 joined to c.517. Counterexample to (b): a junction that is not
exon 4 to exon 6.

## 5. Citing papers, 2026-12-02 (every statement here is SECOND-HAND)

Method: Europe PMC `CITES:<pmid>_MED AND OPEN_ACCESS:Y` for each of the nine: 5, 4, 5, 22, 12, 9, 35, 3 and 14 open
citing records (order of the table in section 3, 109 pairs, 75 distinct PMC ids). All 75 full texts were fetched as XML
(`fullTextXML`). For each pair the reference was found by PMID, DOI or title fragment and the sentences around every
in-text citation were read; in addition the whole body of all 75 texts was searched by string. The matching is loose (a
title fragment such as "RARS2" matches other RARS2 papers, so counts of "cites" are not citation counts), tables are
flattened, and papers that cite only in a table appear with zero in-text sentences. A restatement below is a sentence a
citing author wrote; it is never counted as the cited record's own result.

| Cited record | Restatement found | Citing paper and locator | Adds a datum? |
|---|---|---|---|
| 25403906 | table row "MicroDEL removing exon 5" / "Frame-shit resulting in a stop codon at amino acid position 212" | Ehaideb 2018 (PMC6368664), Table 1, columns aligned by position | No: repeats the abstract number; the 212 propagates |
| 25403906 | other 20 open citers cite it for phenotype ("early termination codons", prenatal features, "case in the Emirates") | Elsaadany 2016 (PMC4975905), Iacomino 2020, Steinberg 2021 and others | No RNA restatement found |
| 31056747 | allele given as c.1425_1426insGTAAA "in the WWOX 3'UTR region"; and as NC_000016.9:g.79245877_79245881dup | Zhang 2026 (PMC12767083), Lee 2023 (PMC10353088) | Allele location only. Past the end of the CDS of NM_016373.4 (CDS 1245 nt), so consistent with the held 3'UTR reading and irrelevant to exon 5 |
| 22071891 | "heterozygous in-frame deletion of exons 6 to 8" | Piard 2019 (PMC6752669) | Frame statement only; no cDNA restatement |
| 22071891 | exon 5 spliced onto exon 9 found independently as a natural alternative in human hepatocellular carcinoma lines (Fig. 3 legend "abnormal fusion between exon 5 and exon 9"; "Fragment A lacked exons 6-8 and contained an intronic insertion of 96 bp") | Park 2004 (PMC2364795, Br J Cancer) | A separate primary observation of the same junction, not a restatement |
| 11896615 | "the WWOX delta6-8 isoform (Bednarek 2001; Paige 2001; Driouch 2002) lacking exons 6-8" | Park 2004 (PMC2364795), Results on Fig. 3A and B | Grouped citation of three papers; cannot be assigned to Driouch's own panel; so which exons Driouch's two transcripts lack stays abstract-level |
| 25411445 | columns for the five alleles of the Mignot family: "131-KB DEL, 82-KB DEL, 157-KB DEL, c.1005G>A, 4-BP DEL" with "Deletion encompassing exon 1-5 / exon 6-8 / exon 6 / Trp335* / frameshift and premature termination" | Ehaideb 2018 (PMC6368664), Table 1; column attribution by position, not verified | If the attribution holds, one Mignot deletion removes exons 1 to 5 (including exon 5) and none has RNA work: this is the strongest reason to read Mignot; it is a pointer, not a datum |
| 25411445 | exon 6-8 deletion "theoretically produces a protein with normal WW domains" | Dong 2023 (PMC10652538) | A prediction, not RNA |
| 27121845 | "point mutations... Alkhateeb et al., 2016" in a list | Liu 2018 (PMC6104168) | None; the RARS2 papers that cite the title fragment are about another gene |
| 31669195, 32037574, 34034642 | cited for compound-heterozygous state, for the existence of the cohort, and for respiratory cause of death | Steinberg 2021, Banne 2021, Battaglia 2023, Teplyshova 2024 | No RNA restatement |

**Negative with date, query and corpus:** no RNA result for c.410G>A (c.410, 410G>A, G137, Gly137, "minigene") was found on
2026-12-02 in the full text of the 75 open citing papers of the nine (Europe PMC XML). The string G137/Gly137/c.410G>A occurs in
three of them and only as a variant listing: Piard 2019 (p.(Gly137Glu) in three families; its own text: "All missense
pathogenic variants but one (P3; p.[Ser318Leu]) are interpreted based on in silico studies without experimental evidence (no
RNA or protein sequence analyzed)"), Banne 2021 (a table row: c.410G>A with c.953C>T in a compound heterozygote) and Zhang 2026
(a variant list). "Minigene": 0 hits. This does not search the whole literature; ADV-365's own PubMed negative stands as it was.

## 6. Ranking for manual-PDF acquisition and the exact question for each

Ranking rule fixed in `PREDICTIONS_ADV370.md`: what a full text could change for P1 and the held RP-015 note; ordinal, no score.

| Rank | PMID | Why this place | Exact question to ask the PDF |
|---|---|---|---|
| **1** | **25403906** Ben-Salem 2015, J Mol Neurosci 56:17 to 23 | The only record with an RNA result at the exon-5 region; held only at abstract; the printed stop (212) does not reproduce against the RefSeq record (138); every skip-readout of c.410G>A would be designed against this product | (a) Genomic breakpoints and the transcript and exon numbering behind "exon 5". (b) Tissue or cells used for RNA, primer positions by exon, and the cDNA electropherogram: the junction sequence and whether a wild-type or retained-intron product appears beside it. (c) How the stop at residue 212 was derived. (d) The mRNA quantification: amplicon, reference gene, replicates, and the values for the child, the second family member and the control. (e) Whether any NMD inhibitor was used (the abstract says only "presumably subject to NMD"). |
| **2** | **25411445** Mignot 2015, J Med Genet 52:61 to 70 | Held at no depth; carries the missense and the P47 lineage that RP-015 relies on; a second-hand table says one deletion covers exons 1 to 5; closed on HAL (notice only) | (a) A table of all 8 alleles with HGVS, exon boundaries and zygosity. (b) Does any allele fall at or next to c.410 (exon 5, the intron 4 acceptor or the c.409+ donor)? (c) Which allele is the missense, and was cDNA or RNA examined for any patient or carrier? (d) Was any breakpoint mapped by cDNA? |
| 3 | 34034642 Havali 2021, Neurol Res 43:744 to 750 | The abstract names nothing; a full text would list the variants | List every variant (HGVS, exon or intron); flag any at exon 5, intron 4 or an acceptor or donor; was any RNA assay done? |
| 4 | 31669195 Yang 2019, Int J Dev Neurosci 79:45 to 48 | c.173-2A>G is a canonical acceptor allele, the nearest in class to the c.410 acceptor region, but the abstract is exome only | Was any transcript analysed for c.173-2A>G? In Table 1, which residue is the reference genotype's missense allele (Q230P or G230P) and from which cohort row? |
| 5 | 11896615 Driouch 2002, Oncogene 21:1832 to 1840 | Tumour isoforms; second-hand says the shorter one is the delta 6-8; a transcript lacking exon 5 in tumours would show that this junction exists naturally | Which exons do the two alternative transcripts lack (gel and sequence panel)? Is exon 5 absent from either? How many tumours and cell lines carry each? |
| 6 | 31056747 Xu 2019, J Pathol 249:19 to 25 | Held at passage level; the allele is in the 3'UTR, so it cannot bear on exon 5; only the supplement could add | Supplement only: which exons are missing in transcript variants III to VI; is any of them exon-5-skipped? |
| 7 | 32037574 Su 2020, Int J Dev Neurosci 80:157 to 161 | Held passage: no RNA work | None needed. If a PDF is anyway obtained: confirm no RNA assay in Figs. 1 to 3 |
| 8 | 27121845 Alkhateeb 2016, Metab Brain Dis 31:901 to 907 | Exon 9 missense, excluded by the reviewing authors, no RNA | None needed; the wishlist entry (line 64) can stay or be dropped by the operator |
| 9 | 22071891 White 2012, Eur J Hum Genet 20:348 to 351 | Already read from PMC (section 3) | None. Only the Fig. 2b image (electropherogram) is not text; it is on the PMC page |

**Request to the operator, minimal:** Ben-Salem 2015 (25403906) and Mignot 2015 (25411445). If only one: Ben-Salem. Neither can by
itself settle c.410G>A; they fix the skip product and show whether any exon-5-region allele ever had RNA examined, which is
what the planned assay needs as its reference.

## 7. What this changes (proposals; nothing edited)

1. **ADV-365 P1 row:** after "nearest measured analogue is exon 5 loss at the c.516+1G>A donor (patient blood RNA; abstract level, M-2)" add the second measured exon-5 product, 25403906 (genomic deletion, cDNA Sanger, abstract level, stop residue not reproduced), and the primary-source exon table (section 4). The conclusion "unmeasured for c.410G>A" is unchanged. If the owner of that file wants it, this is a one-sentence dated line; I did not edit another assignment's file.
2. **RP-015 next_action** is a long log (ADV-365 already proposed a one-sentence lead); I propose no further dated note from here. The PDF request in section 6 is the only new action.
3. **NMD census row T-3** (25403906): "stop at amino acid position 212" should carry a DIFFERENT NUMBER flag against NM_016373.4 (section 4). Not edited.
4. **Held note on PMC3283189 "zero-length body"** (B-1): dated 2026-09-22; superseded on 2026-12-02 by a read of the PMC page. Not edited.

## 8. Routes that failed or refused (recorded, not retried)

Europe PMC `fullTextXML` for PMC3283189: HTTP 500. NCBI efetch (db=pmc): front matter plus the publisher notice that full text is not downloadable as XML. Europe PMC `?pdf=render`: HTTP 403, HTML block page. HAL (hal-01686391, Mignot): `submitType_s = notice`, no file. Norwegian repository record for Driouch (handle 11250/4234580): metadata only, no associated file. No classifier or safeguard stop occurred. A shell `pkill -f` by pattern killed the session's own shell once (the router's warning about waiting by process name); the scan was restarted as a background job and finished.

## 9. Method and limits

- One deliberate gap: the abstracts are PubMed text; none of the eight closed records was read beyond it, and the held passage-level readings (31056747, 32037574, 31669195) are earlier-window retrievals I did not re-verify.
- The 75-paper scan is a loose-matching pass (section 5); a restatement that sits in a figure or in an image-only table would be missed.
- The exon-skip computation assumes NM_016373.4 is the transcript the authors meant; the authors' numbering is exactly what the PDF question (a) asks.
- Abstract numbers are carried with their record and unit; none is carried from a workbook or figure.
- The "two explanations, observable, counterexample" for each group are in `PREDICTIONS_ADV370.md`; for the 212 number in section 4.

## 10. Measured cost

`session_model_census.py --json` on this window's own transcript (the project folder also holds other windows' transcripts, so `--dir` would
mix them): 89 turns, all claude-sonnet-5-5, effort high on 89 of 89, no model change mid-run; first-turn context 32,137, peak context 205,633,
mean 119,264; cache creation 194,927, cache read 10,419,460, output 70,164. No delegate, no spend, no paid service. The census was taken before
the commit and the final message, so it undercounts by a few turns.
