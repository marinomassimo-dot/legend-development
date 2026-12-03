# ADV-402: vector sequence (G1) and second-host splicing precedents (G2) for the rank-1 RNA readout brief, from open sources (SCI, 2026-12-03)

Hypothesis level. Not medical advice. WWOX c.410G>A (p.Gly137Glu) is a variant class; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug. No mandate bound, no outside contact, no spend, no login, no PDF or contact asked of the operator, RP-045 and the sealed ADV-174/ADV-175 material untouched, no SCI_CODEX file opened. External-contribution intake: none. Predictions: `PREDICTIONS_ADV402_FIXED_BEFORE_ANY_SEARCH.md` (fixed before the first search). Depth label on every row: FULLTEXT_OPEN (the lines were read in an open full text), ABSTRACT, or NOT_READ.

## Decision first

1. **G1: the vector sequence was not reached by any open route** (six routes, each tried once, section 1). So **V = 222 (pair V1) and V = 109 (pair V2) are neither confirmed nor corrected**: they stay derived from rat Ins2 cDNA positions, which this window reproduced from the Ensembl record (360 - 139 + 1 and 300 - 192 + 1). What the open sources add: (i) the vector is the MoBiTec Exontrap vector with a ccdB/CmR cassette put into its multiple cloning site (vector paper, section 3.2), whose two exons are rat insulin; (ii) two open papers show the empty-vector band at about 200 bp and 235 bp on gels (primers not named in the text read; the two differ by 35 nt, so they come from different pairs or from gel sizing): within about 30 nt of the native lengths, not a measurement of this vector's exons; (iii) the open text of the original exon-trap patent describes a precursor that keeps the native donor of a partial exon 2 and the complete exon 3, with both V1 and V2 sites inside the retained regions (a consistency of geometry, not the pET01 sequence).
2. **One caution for V2 that no earlier read had**: the exon-3 vector primer printed in two independent open papers differs from the Ensembl rat Ins2 reference at cDNA 279 and 280, which are the last two bases (3' end) of the V2 reverse primer (`own_checks/map_unmatched_primers_mismatch_output.txt`); if the vector is native Ins2 there, V2 has no problem. Two readings (the vector differs from the reference there, or the printed primer tolerates two mismatches) are not separated by the text. V1 is published and matches exactly. The brief already has the right test (15.1 item 11 accepts V2 on wild-type bands, with V1 as fallback; 15.3 step 1 reads the vector sequence on arrival); the dated foot line points to it.
3. **G2: the evidence supports the realism of a human neural host as a second gate, leaves the specific vector untested there, and gives mixed evidence for the Neuro-2a fallback.** Four full-text rows run minigenes in HEK-class hosts and SH-SY5Y with concordant direction (F1, F3, F4, F7), two more use the exon-trap vector pSPL3 in SH-SY5Y (F2, F6); one of them (F1) is a first-exonic-base variant, concordant in HEK293 and SH-SY5Y but not seen in a third human line (1321N1). No record read uses pSpliceExpress or its parent pET-01 in SH-SY5Y or Neuro-2a; no numeric transfection efficiency is in any of 12 full texts; a NORMAL call in SH-SY5Y shows host concordance, not a neuron-type programme. The brief's existing rule (each host judged against its own wild type, 15.1 item 9 and 14.1 item 2) is consistent with the host-dependent baselines found; no change of rule.
4. **Text repair**: one dated foot line in section 12 of the brief (section 5 below). Body unchanged.
5. **Predictions** (section 2): G1 7 predictions, 5 hit, 1 partly, 1 not decidable; G2 6 predictions, 3 hit, 2 missed (G2-2, G2-5), 1 partly. The two misses are the informative ones.
6. **One blind reader** (one delegate, sonnet, medium, one follow-up message to the same delegate): on 18 claims, 8 SUPPORTED, 10 PARTLY, 0 NOT SUPPORTED, 0 OVERREACH at claim level, with named sub-parts overturned (section 4). The first drafts of C13, C14(d), C15, C16 and C18(iii) and (v) were narrowed because of it.
7. **Cost**: section 7.

## 1. G1: routes tried once each

| Route | Result | Status |
|---|---|---|
| R1 NCBI nucleotide, names `pSpliceExpress`, `Exontrap`, `pET01`, two title queries | 0, 0, 83 (bacterial genome contigs, unrelated), 0, no list | NOT REACHED |
| R2 Vector paper open text (PMC2821805; PMID 18930792) through the PubMed connector (Europe PMC XML: HTTP 500, not retried) | no sequence in the text; Table 1 and Figures 1 to 4 not in the text returned | NOT REACHED for the sequence |
| R3 Addgene public sequences page | HTTP 200; "Please log in to download or copy sequence data"; route stopped, "Analyze Sequence" links not followed | LOGIN-GATED |
| R4 Parent vector, manufacturer page and distributor datasheet | page: HTTP 522 (not retried); datasheet: product description only | NOT REACHED |
| R5 Open user papers stating the empty-vector band | 2 found (K1, K2 in `raw_extracts/G1_ADDENDUM_LINES.md`) | sizes stated, primers not named |
| R6 Open patent text of the original exon-trap vector family (US5252475A) | precursor construct, partial exon 2, complete exon 3, primers 179 nt before the donor and 71 nt after the acceptor | consistency only |

Per number requested:

| Item | Result | Line of the source |
|---|---|---|
| V = 222 (pair V1, rat Ins2 cDNA 139-158 and 342-360) | **NOT REACHED**; arithmetic reproduced from the Ensembl record (exon lengths 43, 201, 202; junction 244|245); empty-vector bands of about 200 and 235 bp (gel estimates, 35 nt apart, primers unnamed) lie within about 30 nt of the native lengths | K1, K2, K4 of `G1_ADDENDUM_LINES.md` |
| V = 109 (pair V2, cDNA 192-215 and 279-300) | **NOT REACHED**; arithmetic reproduced; **caution** at the 3' end of the reverse primer (two mismatches in the printed exon-3 primer of the open papers against the reference, at cDNA 279-280) | K3, K4 |
| Cloning-site flanks (four G, attB1 forward and attB2 reverse tails, 18 to 25 nt of insert sequence) | agree with the paper's text ("Typically ... at least 18-25 bp"); the attB sequences and Table 1 were not seen; the orientation of the insert (read from vector exon 2 into exon 3) is **not stated** in the text read | G1 file, section 3.3 and 3.1 lines |
| Vector exons are rat insulin; vector made by ccdB/CmR cassette at the XhoI/XbaI sites of the MoBiTec Exontrap vector | stated | G1 file, section 3.2 line |

Reading limits that the blind reader raised and that stand: the patent's 250 is a 3'-end-to-3'-end distance and the brief's V is 5'-end-to-5'-end (V counts both primers), so the patent line is a qualitative consistency, not a check of 222; the patent's own sum (250 + 340 is given as 600) is approximate.

## 2. Predictions against what came out

| Prediction | Result |
|---|---|
| G1-1 no open GenBank record by name (75 percent) | **Hit** |
| G1-2 paper text has no sequence (80 percent) | **Partly**: no sequence in the text; the figures were not read |
| G1-3 Addgene gated (80 percent) | **Hit** |
| G1-4 at least one open user paper states the empty-vector size or exon content (35 percent) | **Hit**: two (about 200 bp; 235 bp), primers unnamed |
| G1-5 sequence not reached (75 percent) | **Hit** |
| G1-6 if reached, 222 and 109 confirmed (75 percent) | **Not decidable** (not reached); a caution on V2 emerged |
| G1-7 flanks confirmed at paper-text level only (70 percent) | **Hit** |
| G2-1 at least 6 sources in open abstracts (85 percent) | **Hit** (A1 to A6, plus the lower rung) |
| G2-2 no exon-trap two-exon vector in SH-SY5Y or Neuro-2a (70 percent) | **Missed**: pSPL3 in SH-SY5Y twice (F2, F6) |
| G2-3 most sources give no transfection efficiency (70 percent) | **Hit**: none gives a number in 12 full texts; one monitors it (F12) |
| G2-4 at least one host difference, mostly for regulated exons (60 percent) | **Hit** (F5, F3 construct C4, F1 third line, B1) |
| G2-5 no head-to-head first-exonic-base variant (85 percent) | **Missed**: F1 (AKR1A1 c.753G>A, first base of exon 8; HEK293, SH-SY5Y, 1321N1) |
| G2-6 verdict LEAVES UNTESTED 60 / WEAKENS 25 / SUPPORTS 15 | **Partly**: concept SUPPORTED, vector LEFT UNTESTED, Neuro-2a fallback MIXED; none of the three single labels fits |

Explanation test. **E1** (the second host is a realistic gate) **holds** for minigene reporters in a human neural line: at least 3 sources show the wild-type reporter behaving as expected in SH-SY5Y (F1: no skipping of the G allele in any cell type; F3: exons retained in the vast majority of wild-type transcripts in both lines; F6: a faithful isoform ratio in pSPL3). Counterexample sought (a failed wild-type reporter in a neural host): none in the rows read, a statement about 12 rows. **E2** (the second host adds little for a constitutive exon and is a lineage claim) **holds in part**: no row tests a constitutive exon against a differentiated neuronal state (A3, A5, F9 show programme dependence on differentiation and tissue); but two papers chose SH-SY5Y because of a different trans-acting environment (F2, F3), and F1 shows that a variant effect seen in HEK293 and SH-SY5Y can be absent in another human line, which is the counterexample to "two hosts is enough to call a variant normal". Counterexample to E2 (a constitutive-exon variant effect that differs between HEK and the neural line): F3 construct C4 is a quantitative difference in an NF1 exon; not a flip of the call.

## 3. G2 table (source, host, vector class, outcome, depth, locator)

Keys point to `raw_extracts/G2_FULLTEXT_LINES.md` (F), `G2_ABSTRACT_LINES.md` (A, B) and `G1_ADDENDUM_LINES.md` (K). Species beside each host. Replicate unit is stated only where a source states it.

| Key | Source | Host (species) | Vector class | Outcome | Depth | Locator |
|---|---|---|---|---|---|---|
| F1 | Iino 2021, AKR1A1 c.753G>A, first base of exon 8; PMID 34938315 | HEK293, SH-SY5Y, 1321N1 (human) | expression plasmid, exons 7 to 9 with internal introns | A allele: exon 8 skipping in all three; "considerable" in HEK293 and SH-SY5Y; G allele no skipping "in any cell type"; later sentence: no skipping with the variant in 1321N1 | FULLTEXT_OPEN | Results, section on the first position of the exon |
| F2 | Martínez-Pizarro 2022, PTS; PMID 35833796 | Hep3B, SH-SY5Y (human) | pSPL3 (two-exon exon-trap) and pCR3.1 | c.243+3A>G: exon 4 skipping (Hep3B); "a similar splicing pattern" in SH-SY5Y (ambiguous between variants and hosts) | FULLTEXT_OPEN | Results |
| F3 | Wimmer 2020, NF1 intron 15; PMID 32126153 | HEK293, SH-SY5Y (human) | three-exon minigene, insert between exon 2 and last exon | main variant: skipping in both lines; wild type retained in most transcripts; double mutant: cryptic 3' splice site more in SH-SY5Y, skipping more in HEK293 | FULLTEXT_OPEN | Results |
| F4 | Zhou 2026, DOC2A rs3935873; PMID 41544168 | Neuro-2a (mouse), HEK293T, SH-SY5Y (human) | minigene, intron 5 to exon 8 | allele effect on one isoform consistent in all three | FULLTEXT_OPEN | Results |
| F5 | Mosca 2017, NDE1; PMID 28266585 | SK-N-SH, HEK-293, HeLa (human); mouse fibroblast, Neuro2a (mouse) | not stated | exon 8T exclusion for the human minigene 40, 37, 39 percent in human lines, 79 and 65 percent in the two mouse lines (one value per line; replicate unit not stated) | FULLTEXT_OPEN | Results |
| F6 | Rahman 2013, CHRNA1 exon P3A; PMID 24121633 | COS, SH-SY5Y, HEK293, HeLa | pSPL3 | isoform ratio 1:1 in SH-SY5Y "as in human skeletal muscle"; the other lines "data not shown" | FULLTEXT_OPEN | Results |
| F7 | Franz 2023, CAMK2B; PMID 36543542 | N2A (mouse); HEK, HeLa, SH-SY5Y (human) | exons cloned between two constitutive exons (vector not named in the lines) | pattern "independent of the cell line and species" | FULLTEXT_OPEN | Results |
| F8 | Akita 2018, CAMK2A c.817-1G>A; PMID 29560374 | Neuro-2a (mouse) | gene fragment exons 10 to 12 | exon 11 skipping plus two minor products; no HEK comparator | FULLTEXT_OPEN | Methods and Results |
| F9 | Nakano 2012, Srrm4; PMID 23055939 | HEK293 (minigenes); Neuro2A (earlier study) | exon-trap pET-01 (parent of pSpliceExpress) | 12 minigenes worked in HEK293; a Neuro2A Srrm4 target was spliced normally in mutant mouse tissue | FULLTEXT_OPEN | Methods, Results |
| F10 | Payer 2019; PMID 30418605 | 293T (human) | pSpliceExpress | near-constitutive 143-nt exon: 20 percent skipping without the Alu, 45.2 percent with it | FULLTEXT_OPEN | Results |
| F11, F12 | Donadon 2018 (ELP1); Seo 2013 (PCLO) | SH-SY5Y | minigenes | SH-SY5Y as minigene host; F12 monitored efficiency by counting GFP cells, no value | FULLTEXT_OPEN | Methods |
| A1 | Wu 2018, SMN1 c.835-5T>G; PMID 29799103 | HEK293, Neuro-2a, SH-SY5Y | pCI minigenes | skipping of exon 7; no per-host result in the abstract | ABSTRACT | abstract |
| A2 | Zou 2008, LDLR rs688; PMID 18065781 | SH-SY5Y; HepG2 in earlier work | minigene | T allele reduces exon 12 inclusion in SH-SY5Y (cross-paper to HepG2) | ABSTRACT | abstract |
| A3 to A7, B1 to B4 | see `G2_ABSTRACT_LINES.md` | SH-SY5Y, Neuro-2a, PC-12 | various | B1: an effector acted in opposite directions in PC-12 and HEK-293T | ABSTRACT | abstract |
| not read | 43-record pSpliceExpress user list: most not fetched; 283 open full-text hits for neural host with minigene: first 100 listed, 16 fetched | | | | NOT_READ | `own_checks/` |

Negative statements, with strings, corpus and date. (1) "No record read uses pSpliceExpress or pET-01 in SH-SY5Y or Neuro-2a": after the Europe PMC full-text searches of 2026-12-03 (`"pSpliceExpress" OR "pSpliceExpress vector"`, 43 records, 14 downloaded and not scanned by topic beyond the size scan; the neural-host and exon-trap queries, 33 and 52 records, 16 fetched), a statement about those records, not about the literature. (2) "No numeric transfection efficiency": phrases `transfection efficienc*`, `efficiency of transfection`, `transfection rate`, `GFP-positive`, `transfected cells were`, `proportion of cells` over the 12 full texts of rows F1 to F12 (`own_checks/c15_transfection_efficiency_search.txt`), 2026-12-03, one monitoring sentence (F12) and no value; the abstracts A1 to A7 and B1 to B4 give none.

## 4. The blind reader

One delegate (`legend-delegate`, dispatch `sonnet`, effort `medium`), given only the extract files and the claims C1 to C18 (`delegate_input/`); report as delivered: `delegate_output/BLIND_READER_REPORT.md`. A follow-up message to the same delegate gave it the four addendum claims D1 to D5 (`delegate_output/BLIND_READER_REPORT_ADDENDUM.md`). Predictions and my verdict logic were not in its folder.

What it changed:
- **C5, C8** (flanks): "confirmed" narrowed to "agrees with the paper's text"; the insert orientation is not in the lines.
- **C13**: "no row reports a failed wild-type reporter" kept as a statement about the 12 rows; F5's 65 percent in Neuro2a is a host difference, not a failure.
- **C14(d)**: dropped as a host difference; "data not shown" is missing data.
- **C15**: my "eight texts" search was not in any file; redone over all 12 texts and saved; the last sentence narrowed to "none in the extracted sentences or the searched texts".
- **C16**: A3's differentiation sentence was in the abstract but not in my extract; added (`delegate_input/G2_ABSTRACT_LINES_v2_with_A3_sentence.md`).
- **C18(iii)**: "WEAKENED" to MIXED: F5 shows the shift in a non-neural mouse line too (79 percent), so it tracks species more than neural lineage; F4 and F7 include Neuro-2a and are concordant.
- **C18(i)**: "exon-level variants" narrowed: only F1 is a first-base variant; F3 variants are intronic; F7 has no variants.
- **C18(iv)**: kept, with the authors' own reasons for choosing SH-SY5Y (different trans-acting environment) added.
- **C18(v)**: "the evidence favours a per-host rule" is a design inference; stated as such.
- **C11**: "the only row found" narrowed to the only row whose text states the variant is at the first base of an exon.
- **C7**: the 3'-end versus 5'-end convention difference noted (section 1).

Addendum (D1 to D5, G1 own checks; `delegate_output/BLIND_READER_REPORT_ADDENDUM.md`): 3 SUPPORTED (D1 the two empty-vector bands and their unnamed primers; D3 the arithmetic 222 and 109; D4 the two mismatches of the printed exon-3 primer, which fall on the last two 3' bases of V2 reverse), 2 PARTLY. D2 was narrowed: "consistent with vector exons close to native in length" is not supported, because the two bands differ by 35 nt and their primers are unknown; the supported statement is that both lie within about 30 nt of the native lengths. D5 was narrowed: reading (b), that the printed primer works with two mismatches and the vector is native, is as consistent with the lines as reading (a), and the printed primer matches neither Ins2 nor Ins1 exactly, so it is not a clean check of the reference. The caution on V2 stands as a caution, not a finding. The delegate also noted that the offsets in the context paragraph count the reverse primer from its 3' end position (97 and 34), which would be 98 and 35 under the convention used for the forward primers; V is unchanged (it is from the 5' ends).

## 5. The dated foot line applied to the brief (section 12, history kept)

See the brief's section 12, line "2026-12-03 (ADV-402 ...)". Body text unchanged.

## 6. What I did not do, and limits

- I did not read the vector sequence (login), did not open the "Analyze Sequence" tools of Addgene, did not retry the HTTP 500 and 522 answers, and contacted no one. G1 stays open until the laboratory sequences the plasmid on arrival (15.3 step 1).
- I did not read Figure 2A (the map) or Table 1 of the vector paper: the connector returned text only.
- The mapping of printed primers on Ensembl Ins2 uses a reference from one strain; a difference at cDNA 279-280 could be a strain or allele difference of the vector's source, or a primer-text difference; not resolved.
- The G2 sources are a priority subset of titles (16 full texts), found by a full-text search that matches a word anywhere in the paper; many hits do not describe a host comparison. A reading of the other records could change a count, not the existence of the rows above.
- No row gives a replicate count in the sentences read for the quantitative values (F5, F10); F5's values are one number per line as printed, not an interval.
- The two large sentence-scan outputs of the priority fetch were not kept (they carry reagent and plasmid amounts of the source papers); they regenerate with `own_checks/epmc_fetch_scan.py` from the saved hit lists and the Europe PMC downloads, which stay in the job temporary folder, not in git.
- PubMed term-pair searches under-retrieve for this question (7 records, one of the 12 full-text rows among them); a "not held" from a PubMed abstract search alone would have been wrong here.

## 7. Cost

`session_model_census.py --json`, read at writing, 2026-12-03 (the census reads back the model and effort of every turn).

| Part | Model, effort (read back) | Turns | Peak context | Cache read | Output |
|---|---|---|---|---|---|
| Delegate (one; first package and one follow-up message) | claude-sonnet-5-5, medium (7 of 7 turns) | 7 | 74,202 | 291,692 | 40,409 |
| This window to the point of writing (main transcript) | claude-sonnet-5-5, high (122 of 122 turns; no mid-run change) | 122 | 308,285 | 19,796,713 | 123,348 |

The main window ran past 250,000 tokens of context because the full-text scans and the PubMed metadata returns were large; a last census with the final messages is in the cross-session message to ADV. No spend, no paid service, no login.
