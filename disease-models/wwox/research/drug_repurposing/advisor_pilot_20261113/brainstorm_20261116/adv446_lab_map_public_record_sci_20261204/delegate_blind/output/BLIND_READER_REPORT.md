# Blind reader report: MAP.md (ADV-446 public-record laboratory map)

Scope: read only the 12 files in `delegate_blind/input/` (MAP.md, 6 PubMed tables, MGI and IMSR extracts, 4 CITED files). Nothing else opened. "File:line" below means the line number in the input file. Many MAP rows cite records that are not in the folder (see F1); these are marked NOT FOUND IN INPUT, which is a statement about the folder, not about the world.

Count check done first: IMSR file has 25 data rows (lines 3-27): MMRRC 12 (10 SIGTR gene-trap + 2 KOMP), TIGM 9, SMOC 2, GPT 2 = 25. All ES cell or sperm. MAP's "25 rows" and "12+9+2+2" are SUPPORTED.

## Task 1. TRACE

### 1a. Section 2 rows

| Row | Verdict | What the input shows / lacks |
|---|---|---|
| B1 Davids 2019, Hum Mutat, 30362252, last author Malicdan | PARTLY | batch2 Q3 rows: 2019, Hum Mutat, Davids M, Malicdan MCV. Title says "homozygous microdeletion involving WWOX ... uniparental disomy". "Exon-6 deletion", "fibroblasts", "junction-specific qPCR", "NIH-affiliated", "BODY via note of 2026-09-22": NOT FOUND IN INPUT |
| B1 Johannsen 2018, Neurogenetics, 29808465 | PARTLY | batch4 Q4: 2018, Neurogenetics, Johannsen J, Santer R; title "novel missense variant in the SDR domain ... complete loss of WWOX protein". "Transcripts normal by qPCR", "Kortuem", "Hamburg", "MeSH includes HEK293 and RNA stability": NOT FOUND IN INPUT. "Q230P class": see F8 (batch2 Q5 for P47T/G372R/Q230P returned only 2 records, neither Johannsen) |
| B1 Smith 2023, PLoS One, 36893203, last author Nguyen | NOT FOUND IN INPUT | PMID in no table; "ADD A9" is not in CITED_brief_lines.md (only ADD A7 line 96-98) |
| B1 Contet 2007, Genesis, 17216605, Kieffer | SUPPORTED | batch3 Q5 row: 2007, Genesis, Contet C, Kieffer BL, "Knock-in mice reveal NMD in the brain" |
| B1 Addgene: 3 / 2 / 0 results, plasmid ids 104235/104236, depositors Sidhu, Sudol | NOT FOUND IN INPUT | no Addgene file in folder (raw_page_sha256 not supplied) |
| B1 "index row 1: file needs a login, never read" | SUPPORTED | CITED_partner_index_v3_1.md line 11 ("sequence file needs a login and has not been read") |
| B2 Breton 2021, Neurobiol Dis, 34634460, Carlen | PARTLY | batch1 line 9: 2021 Dec, Breton VL, Carlen PL. Title "in vitro Wwox knockout mouse model of epileptic encephalopathy". Toronto, Syn1-Cre, whole-cell/field, 36/42 detail: Syn1-Cre and "36/42" only via CITED_ADV393 lines 8, 38, 77. "Aqeilan co-authors", "bursts NMDAR and gap-junction dependent", "layer II/III": NOT FOUND IN INPUT |
| B2 tm2Ria "0 strains available, 0 lines available" | SUPPORTED | CITED_ADV393 line 34 (2026-12-03). MAP says "not re-fetched today": consistent |
| B2 IMSR 25 rows no Aqeilan strain | SUPPORTED | imsr file, no tm2Ria/tm1Ria row |
| B2 Syn1-Cre JAX 003966 "Available" | SUPPORTED | ADV393 line 39 |
| B2 Hussain 2019, Neurobiol Dis, 30290271 (Aldaz, Smithville) | NOT FOUND IN INPUT | PMID in no table; content (PV/NPY, 2 weeks) not anywhere |
| B2 "Wwox AND (slice OR patch-clamp)" returned 0 | SUPPORTED | batch2 Q7 count=0 |
| B3 Repudi 2021, Brain, 33914858, Aqeilan | SUPPORTED | batch1 line 10 (title "epilepsy and myelin defects"); Nestin/Syn1/Olig2/GFAP and mixed C57BL6/J;129sv at ADV393 lines 38, 42. "Oligodendrocyte-maturation defects in the neuron-targeted lines": not in a title (ADV393 line 42 gives "N-KO and S-KO severe epilepsy"; "O-KO and G-KO no phenotype") so PARTLY for that phrase |
| B3 Cheng 2020, 32000863, last author Hsu LJ | PARTLY | batch1 line 15 supports year, journal, authors, "GSK-3beta" in title, "null mouse"-type title. "Seizures after P12, spike-wave P14-P21", "knockout frequency", "PQ1 of the sheet": NOT FOUND IN INPUT |
| B3 MGI tm1.1Lhsu / tm2.1Lhsu "0 strains available, 0 lines available" | PARTLY | allele symbols and ids exist (mgi file lines 10, 14, type Null/knockout). The strain-count text is NOT FOUND IN INPUT (the MGI file has no counts; ADV393 does not mention Lhsu) |
| B3 Hussain 2023, Prog Neurobiol, 36828035 | SUPPORTED | batch1 line 5. em1Mald = MGI:7541100 (mgi line 4, "Humanized sequence"). "0 strains", "FVB/N", the name "Wwox P47T": NOT FOUND IN INPUT |
| B3 Ludes-Meyers 2009, 19936220, Aldaz | SUPPORTED | batch1 line 58; JAX 028057 cryorecovery, sperm, "1 strain available": ADV393 line 33 |
| B3 Tochigi 2019, 31340538, last author Suzuki | SUPPORTED | batch1 line 16 (title "hypomyelination ... rat"). RGD/Infrafrontier "not read": no evidence in folder either way |
| B7 "weight and glucose already in Repudi 2021 (EMBO Mol Med 34747138)" | NOT FOUND IN INPUT, possibly CONTRADICTED in spirit | the only source of "already collected" in the folder is the pup brief (ADV422 lines 10, 27-28, "P18", "P1"), not Repudi 2021. The "brief's source list" is not in the folder |
| B7 "no optic-nerve counts in Wwox mouse in titles and abstracts read" | SUPPORTED as a statement about titles; all queries relevant to it are absent from the tables | none of the 6 PubMed tables has an optic-nerve query |
| B4 Allen 2026, Glia, 42334020, last author Macklin | PARTLY | batch3 Q1 line 1: 2026, Glia, Allen TE, Macklin WB, title "Early Developmental Neuronal Activity Impacts Oligodendrocyte Differentiation Through AMPA Receptors". "University of Colorado", PMC13288302, olfactory/somatosensory/callosum, chemogenetics, "ex vivo cortical slice culture": NOT FOUND IN INPUT |
| B4 Chen 2018, Cell Rep, 30355492, Kukley | PARTLY | batch3 Q1: Chen TJ, Kukley M, title as stated. "Tuebingen": NOT FOUND IN INPUT |
| B4 Hamilton 2017, Glia, 27796063, Attwell | SUPPORTED | batch3 Q2 and Q3 rows; "hit of the NBQX query" = Q3 |
| B4 perampanel query: 5 records, none on OL stages | SUPPORTED | batch2 Q1 count=5; the five titles do not concern oligodendrocyte stages. (Dohare 2016 rabbit AMPA-kainate inhibition is the only developing-brain item; MAP does not mention it) |
| B4 antibodies "named in ADV-422 quote M4" | PARTLY / mis-cited | the list BCAS1, Enpp6, Pdgfra, Olig2, CC3, EdU, NeuN is in ADV422 line 22 (candidate C1 row), not in quote M4 (line 61: layer 4 and callosum only) |
| B5 Repudi 2021, EMBO Mol Med, 34747138 | SUPPORTED | batch1 line 8; held P30 values: ADV addendum text (CITED_brief_lines line 89, n=3 lanes). "Two vector classes" appears in the partner index line 14 as a brief design, not as a finding of the paper: PARTLY for "what was published" |
| B5 Obeid 2026, Mol Ther Adv, 42422765, Aqeilan | SUPPORTED | batch1 line 2 (title "dose-dependent, durable rescue"). "Full text read" is a programme claim, not checkable here |
| B5 Steinberg 2026, Brain, 42397075, last author Aqeilan | PARTLY / CONTRADICTED in content | batch2 Q6: Steinberg DJ, Aqeilan RI, 2026, Brain, title "Disrupted WWOX-MYC interplay impairs neurogenesis in human brain organoids". MAP says "gene therapy restored neuronal hyperexcitability and maturation" and (B6) "patient-derived organoids milder than knockout". Neither is in the title; the title points to a different result. "Human Technopole Milan, Haifa", wild-type/isogenic KO/patient iPSC: NOT FOUND IN INPUT. See F9 |
| B6 Mallaret 2014, Brain, 24369382 (Koenig, Mandel; Aldaz, Bedford) | NOT FOUND IN INPUT | PMID, authors and content appear in no table. Also batch2 Q5 `WWOX AND (P47T OR G372R OR Q230P)` returned only 2 records and Mallaret is not one of them |
| B6 Chang 2005 JBC 16219768; Hong 2009 19484134; Lo 2008 Eur J Neurosci 18371080 | SUPPORTED for years, journals, authors | batch2 Q4 rows (Chang NS first / Hong Q last; Hong Q first / Chang NS last; Lo CP / Chen ST). Lo 2008 title: "MPP+-induced neuronal death in rats ... tyrosine 33 phosphorylation of WOX1": SUPPORTED. "Y33R dominant-negative blocked cell death": NOT FOUND IN INPUT (the "INT section 3" is not in CITED_brief_lines; none of the three titles says dominant negative; they were retrieved by the query term only) |
| B6 Addgene "3 results, two WW-domain bacterial constructs" | NOT FOUND IN INPUT | no Addgene file |

### 1b. Section 3 rows

| Row | Verdict | Quote |
|---|---|---|
| tm1Mald JAX 028057 cryorecovery sperm | SUPPORTED | ADV393 line 33 |
| tm2Ria 0 and 0 | SUPPORTED | ADV393 line 34 |
| tm1Ria null no IMSR strain | SUPPORTED | ADV393 line 37 |
| em1Mald MGI:7541100 "0 strains, 0 lines" | PARTLY | id and type in mgi file line 4; count text NOT FOUND IN INPUT |
| tm1.1Lhsu / tm2.1Lhsu "same words, 0 and 0" | PARTLY | symbols present (mgi lines 10, 14); counts NOT FOUND IN INPUT |
| em2Gpt floxed GPT:T026095 and em1Gpt null GPT:T035455, sperm | SUPPORTED with an omitted caveat | imsr lines 26-27 list both as sperm, but ADV393 line 35 says the MGI-to-IMSR link for the floxed one is "by synonym only" (em1Cflox vs em2Gpt), "nomenclature mismatch, not resolved", and MGI shows "0 strains" for that allele. MAP's row states the link without the caveat. The IMSR file's names are `em1Cflox` and `em1Cd`, not em2Gpt / em1Gpt |
| em1Smoc / em2Smoc NM-KO-202150 / 231792 sperm | SUPPORTED | imsr lines 24-25 |
| KOMP and gene-trap: 12 MMRRC, 9 TIGM, 25 in all | SUPPORTED | imsr lines 3-23; the "25 in all" includes the 4 sperm rows, so the row's wording "25 distinct rows" is for the whole table, not for ES-cell rows (12+9=21). Minor wording |
| "60 strains or lines available" (MGI page text) | NOT FOUND IN INPUT | no file contains "60" |
| Addgene 3, 2, 0 | NOT FOUND IN INPUT | |
| Infrafrontier, RGD shells | NOT FOUND IN INPUT | |
| Section 0 "seven PMIDs in registry, new use per brief below" | PARTLY | all 7 PMIDs are in batch1 (lines 2-5, 14, 16, 35, 3), but 32581702, 39868255, 42909904 and 42128308 are used in no row of sections 2-3, so "their use per brief below is the new content" is not delivered for them |

### 1c. Section 4 absence sentences

| Id | Verdict | Note |
|---|---|---|
| A1 | PARTLY | "(5 records)" for `WWOX AND (nonsense OR NMD)`: SUPPORTED (batch2 Q3 count=5; none of the 5 titles concerns a splicing reporter). "136 records, first 20 titles read" for `WWOX[Title] AND (splicing ...)` and "6,368 records" for the MCP query: NOT FOUND IN INPUT. batch3 Q6 (`minigene AND capillary electrophoresis AND splicing AND neuronal cell line`, 0) and batch4 Q3 (4) are in the tables but not cited |
| A2 | NOT FOUND IN INPUT | no table has `Wwox knockout mice epilepsy` (6) or the 30-record query. 24369382, 30290271, 27551439 appear nowhere |
| A3 | NOT FOUND IN INPUT | Addgene only |
| A4 | SUPPORTED for the three counts (5, 0, 2: batch2 Q1, Q2; batch3 Q3). Not cited: batch3 Q1 (10 records) and Q2 (7 records, "AMPA receptor antagonist AND oligodendrocyte AND developing brain AND mice"), which are the broader queries and do return pharmacological-antagonist titles (e.g. Sfaello 2005, Follett 2004). The sentence is true for stage-count studies by title, but silent on these |
| A5 | SUPPORTED | batch3 Q4 = 0; batch4 Q1 = 1 (11683898); batch2 Q7 = 0 |
| A6 | NOT FOUND IN INPUT | refers to ADV-393's negative; ADV393 line 42 does hold it (PubMed "Wwox Cre" 8 PMIDs, "Wwox conditional knockout" 6 PMIDs) so SUPPORTED |
| A7 | PARTLY | `WWOX AND "dominant negative"` count=10: SUPPORTED (batch2 Q4), but only 8 titles are in the table; "all Chang-group or other-gene": Gourley 2005 (ovarian, WWOX mRNA) and Vasmatzis 2012 fit "other"; Tsai 2013 is Hsu LJ, a Chang-related group: acceptable. Count 2 for `P47T OR G372R OR Q230P` (39868255, 36828035): SUPPORTED (batch2 Q5) |
| A8 | SUPPORTED as a limits statement | |

Query counts: batch tables confirm 5, 0, 5, 10, 2, 6, 0, 3 (batch2), 10, 7, 2, 0, 1, 0 (batch3), 1, 0, 4, 34 (batch4). MAP cites 5, 5, 10, 2, 0, 0, 2, 1, 0 correctly. The `WWOX AND organoid` (6) and `WWOX AND AAV` (3) are not cited by MAP; "wwox AAV: 0 results" in B1 is the Addgene string, not PubMed's 3, a possible reader confusion.

## Task 2. OVERSTATEMENT

No dose, regimen, concentration or amount of any compound or vector appears (the word "dose-dependent" is in a quoted title; "two vector classes" is a count). No contact detail appears. The sentences below nevertheless read as recommendation, availability, capacity or ranking.

| # | Sentence (section) | Type | Sev |
|---|---|---|---|
| O1 | "the group that holds the allele and colonies also published ..." (B2 COI); "the group also holds the only catalogued floxed allele" (B3 Hussain 2023); "holds a competing line" (B3 Ludes-Meyers); "holds the allele and the abundance claim" (B6) | capacity / availability: present-tense "holds" from 2009-2023 records; section 6 says the map does not infer current work from old records | REPAIR |
| O2 | "the only published Wwox neocortical-slice burst platform, exactly the brief's preparation" (B2) | strong "only" resting on queries the map itself calls unreliable (A2, A5; Q7 = 0 although Breton exists) | WORDING |
| O3 | "fit: the nearest published test of whether NMD blockade carries from a cell line to brain" (B1, Smith 2023) | superlative; the underlying record is not in the folder | WORDING |
| O4 | Summary table header "closest Wwox-specific lead" and "Group ... Briefs where it is the closest lead" | a ranking, against section 6 "does not rank laboratories" | REPAIR |
| O5 | "Lead type for B1: human-genetics or RNA-processing laboratories with cell-line splicing or NMD assays on any gene" | recommendation of a laboratory type, for a type no lead in the map belongs to (none found that did it on any gene; the map lists no such lab) | REPAIR |
| O6 | Section 7 offer: "(b) a protein-biochemistry laboratory with WWOX variant-protein work ... the closest leads are the Aldaz-linked and Koenig-linked records"; "(c) commercial sperm or ES-cell sources (GemPharmatech, SMOC, MMRRC/KOMP: listed ...)" | recommendation plus availability by naming vendors as "sources to approach"; sperm and ES cells are not mice (imsr lines 3-27) | BLOCKING for the header's own promise (see F5) |
| O7 | "GO action: adopt the offered types and sources as the shortlist" | recommendation, in a map that says "every row is a lead, not a recommendation" | REPAIR |
| O8 | "a bridging arm is required" (B3); "the order sheet's constructs would be built, not obtained" (B6) | prescription and a forecast of what a lab would do | WORDING |
| O9 | Table 3 "listed", "Status" column words (e.g. Syn1-Cre "Available", "listed as sperm only") | availability words, although the title says "not availability"; Syn1-Cre "Available" is a quoted page tagline | WORDING |
| O10 | Section 7 "Minimum useful result: the operator can say ... which type or source he approaches first without asking what to look for" | promises a first choice that the map's own section 6 forbids (see F5) | REPAIR |

## Task 3. PREDICTIONS (recomputed from MAP's own rows)

Group-by-brief counts from sections 2 and "Summary of who recurs":

| Brief | Aqeilan lead? | Aldaz lead? | Other Wwox-specific groups listed |
|---|---|---|---|
| B1 | no | no | Malicdan, Santer (2) |
| B2 | co-author only (Breton) | partly (Hussain 2019) | Carlen (3 incl. Aqeilan, Aldaz) |
| B3 | yes (Repudi 2021) | yes (floxed, P47T) | Hsu, Suzuki (4) |
| B4 | yes, "Wwox side" per summary table (Repudi 2021) | no | Suzuki (2 Wwox groups; plus generic Macklin, Kukley) |
| B5 | yes (3 papers) | no | (1) |
| B6 | yes (Steinberg) | yes | Koenig, Santer, Chang NS, Chen ST, Aqeilan, Aldaz (6) |

| Pred | MAP outcome | Recomputed | Follows? |
|---|---|---|---|
| 1 (>=4 briefs) | "B2, B3, B5, B6 (4 of 6), absent in B1 and B4" | Summary table lists Aqeilan for B2, B3, B4, B5, B6 = 5 of 6; B4 text names Repudi 2021 and Tochigi as "Wwox-specific myelin leads". Strict "closest" (excluding B2, where Carlen group is the lead, co-authorship only) is 4 of 6: B3, B4, B5, B6. So "at least four" is MET in any reading, but the stated "absent in B4" contradicts the map's own B4 text and summary table | outcome (MET) follows; the reasoning line does not (REPAIR, F10) |
| 2 (no brief >5 Wwox groups) | "MET (most is four)" | B6 row alone names Koenig/Mandel (Strasbourg), Santer, Aldaz, Chang NS, Chen ST and Aqeilan: 6 groups; B3 has 4 | CONTRADICTED by B6 unless Chang/Chen/Santer are excluded as not "Wwox-specific"; MAP does not state that rule (REPAIR, F11) |
| 3 (exactly one slice platform) | MET | consistent with A2/A5, with the unreliable-query limit stated | follows, limited |
| 4 (no lab with Wwox + AMPAR-myelin paper) | MET | no Wwox-AMPAR-OL paper in tables | follows (titles only) |
| 5 (splicing assay for <=1 lab) | MET trivially: zero found | consistent with batch3 Q6 = 0; but "trivially met" for a prediction written as "at most one" is not an informative test | follows; wording |
| 6 (HEK/neuronal variant assay >=2 labs, 0.75) | PARTLY MET: Koenig/Bedford (in vitro WW1 peptide) and Santer (fibroblasts; "MeSH-HEK293") | neither is a HEK or neuronal assay in anything the folder holds (Mallaret absent; Johannsen MeSH absent); Steinberg organoids are neuronal but not a variant assay by title | PARTLY MET is generous; reads as MISSED on folder evidence (F12) |
| 7 (Addgene lists a WWOX plasmid, none a mini-gene) | PARTLY MISSED: two WW-domain bacterial plasmids | the prediction says "at least one WWOX expression plasmid"; two bacterial expression plasmids of WW domains arguably meet it. Not checkable here | wording |
| 9 (a page returns challenge or failure, 0.35) | MISSED as stated | two pages returned shells with no record text: a route that gave nothing is an access failure in plain terms | arguably MET (WORDING) |
| 8, 10 | consistent / MET | 10: Aqeilan "B2 to B5" counts B2 on co-authorship | follows |
| "failures first" | order 9, 7, 5, 6, 1 ... | 5 ("MET trivially") sits before 6 and 1 | ordering claim not kept (WORDING) |

Section 5 E1 versus E2: "Both counterexamples named for E1 ... were not found": the first (a live strain outside the founders) rests on IMSR/ADV-393; the second (a variant paper in neurons with no founder co-author) cannot be tested because Mallaret (founder co-authors) and Johannsen are the only variant papers and neither is shown to be in neurons. Follows only weakly.

## Task 4. DECISION USE

Reading section 7 as the person who must pick what to approach first for decisions 3 and 4: **not decidable from the map alone.**

- The two decisions are not defined in the folder ("decision 3" and "decision 4" appear only in section 7; the joint plan is not supplied).
- Decision 3 offers two types (B1 generic RNA lab; B6 protein-biochemistry lab) and no order. It omits the mouse-line briefs B2-B5 (four of six), where the map found the founding groups. If decision 3 is "which kind of laboratory first", the offered pair is not a ranking; section 6 forbids ranking, section 7 minimum result demands it.
- The B1 type has no named lead (no lab found with the assay on any gene, per the map's own wording). An operator cannot "approach" a type without a name or a search rule.
- The B6 type is characterised by Aldaz- and Koenig-linked records, and the map's own COI column shows Aldaz also holds B3 claims; the Mallaret record carrying Koenig is not in the folder.
- Decision 4 offers three sources (a JAX 028057 floxed allele, a founder colony, commercial sperm/ES) with no order, and mixes a repository allele with a laboratory colony and vendors. Missing from the offer: (i) the null-line source is not answered (decision 4 is "floxed line and one null line"): ADV-393 line 20 says JAX describes producing the null by crossing 028057 to EIIA-Cre, which the map omits; (ii) the time cost (ADV-393: 28-32 weeks from ordering) and the bridging arm are only partly carried; (iii) sperm and ES cells need rederivation, and the map says only "uncharacterized"; (iv) no willingness, capacity, or line-sharing information (correctly absent, but then the decision cannot be made on it).
- What is missing in plain words: a stated criterion for "first" (cost, time, risk, number of briefs served), the definition of decisions 3 and 4, a named or searchable example per type, the null-line route, and the caveat that nothing here shows any group will share material.

## Task 5. UNCLEAR TERMS

| Term | Problem |
|---|---|
| B1-B7 | defined once in section 1; B7 is a pseudo-brief "carried inside B3"; the six-versus-seven count shifts (predictions use six) |
| ADD | used for the RNA decay addendum ("ADD A7") and for the slice AMPAR addendum (partner index "ADD:55") and "ADD A9" (not defined anywhere in folder) |
| PUP, SLICE, RNA, MYE, REP, INT | short brief codes, not glossed in MAP; INT never defined as "variant interference" except in the B6 title |
| A1..A8 | two meanings: absence sentences A1-A8 in section 4 and the brief's A1..A6 antibody controls / ADD A7; "A7" is both |
| E1/E2 | "concentrated vs dispersed" here; "catalogue lookup vs lab transfer" in ADV-393; "trophic loss / activity restrains" and E1-E4 in ADV-422: three unrelated uses of the same label |
| PQ1, M4, "P1/P2" | PQ1 undefined; M4 refers to ADV-422 quote index |
| P6, P8, P13-P17 | postnatal days; defined only in the partner index "Terms" |
| COI | "conflict of interest" column, but the entries are scientific competing claims, not financial |
| BODY / ABSTRACT / CATALOGUE / METADATA | METADATA is used (Ludes-Meyers) but missing from the Keys |
| Held, registry, `paper_registry_current.md`, `receipts/...`, `PREDICTIONS_ADV446_...` | programme internals not in the folder |
| RP-040, RP-041, RP-015, ADV-393/407/422/359, SCI | programme identifiers |
| Platform / platform allele | the Breton line; "the platform's floxed allele" (tm2Ria) |
| Bridging arm, null Stage 2, sentinel, order sheet | design terms from the briefs, undefined here |
| cryorecovery, IMSR state "sperm", ES cell, MGI, IMSR, JAX 028057, MMRRC, TIGM, SMOC, GPT, KOMP | repository vocabulary; "state sperm" vs "mice available" is the crux and is not explained |
| Allele symbols (tm2Ria, em1Mald, em2Gpt vs IMSR em1Cflox) | nomenclature mismatch not explained |
| AMPAR, NMDAR, NMD, ICV, WOREE, SCAR12, WW1 | unexplained abbreviations |
| "Wwox side" (summary table B4) | undefined |

## Findings

| Id | Sev | Finding |
|---|---|---|
| F1 | REPAIR | Rows not traceable in the folder: Mallaret 2014 (24369382), Hussain 2019 (30290271), Smith 2023 (36893203), 27551439 (affiliation of Chang NS), A2's two queries, A1's 136 and 6,368 counts, all Addgene counts and ids, Infrafrontier/RGD, "60 strains", Lhsu and em1Mald strain-count text, Kortuem/Bedford authorship. The map's own rule (section 7, inconclusive use) says untraceable rows must be repaired. Supply the missing receipts or mark them |
| F2 | REPAIR | Claims about what a paper found that no title shows: Davids (exon-6, fibroblasts, qPCR), Johannsen (transcripts normal), Cheng (spike-wave P14-P21), Breton details, Allen details, Steinberg (F9) |
| F3 | REPAIR | em2Gpt/em1Gpt rows in section 3 drop ADV-393's caveat (link by synonym only; MGI "0 strains"; names em1Cflox/em1Cd) |
| F4 | REPAIR | B7 "weight and glucose already in Repudi 2021 (EMBO Mol Med)" is not supported by the folder; the folder shows them in the pup brief design only |
| F5 | BLOCKING | Section 7 is not decidable: no order within the offered types and sources; decisions 3 and 4 undefined; offer for decision 3 omits the mouse briefs; the null-line route (JAX 028057 x EIIA-Cre, ADV393 line 20) is missing; the stated minimum result ("which he approaches first") cannot be met without a criterion that section 6 rules out |
| F6 | REPAIR | "Holds the allele / colonies / competing line" (O1) states present capacity from old records |
| F7 | REPAIR | "Closest lead" summary and Section 7 GO/shortlist read as ranking and recommendation, against the header and section 6 (O4, O5, O6, O7, O10) |
| F8 | REPAIR | Johannsen labelled "Q230P class" (B1, B6, prediction 6) but `WWOX AND (P47T OR G372R OR Q230P)` (batch2 Q5, 2 records) does not return it; nothing in the folder ties that paper to Q230P |
| F9 | REPAIR | Steinberg 2026: the table title is "Disrupted WWOX-MYC interplay impairs neurogenesis in human brain organoids"; MAP's "gene therapy restored hyperexcitability and maturation" and "patient-derived organoids milder than knockout" have no support in the folder and do not match the title |
| F10 | REPAIR | Prediction 1 text "absent in B1 and B4" contradicts the summary table (Aqeilan on B4) and B4's own Wwox-specific leads; the outcome (>=4) holds either way |
| F11 | REPAIR | Prediction 2 "most is four" is contradicted by B6, which names six groups; no rule excludes Chang NS, Chen ST, Santer from "Wwox-specific" |
| F12 | REPAIR | Prediction 6 "PARTLY MET" depends on records not in the folder (Mallaret) and on fibroblast work that is neither HEK nor neuronal |
| F13 | WORDING | Section 0 says seven registry PMIDs' "use per brief below" is new content; four of them (32581702, 39868255, 42909904, 42128308) appear in no row |
| F14 | WORDING | M4 mis-cited for the antibody list (ADV422 line 22, not M4); "25 distinct rows" attached to the KOMP/gene-trap row but covers all 25 including sperm; A4 omits batch3 Q1 and Q2 results; "wwox AAV 0 results" (Addgene) versus PubMed `WWOX AND AAV` 3 records; prediction 9 "MISSED" while two pages gave no record text; "failures first" order not kept |
| F15 | WORDING | O2, O3, O8, O9 ("only published", "nearest", "would be built", "Available") |
| F16 | WORDING | Terms (Task 5): ADD, E1/E2, A-ids, B7, COI, METADATA, PQ1 |

Counts: BLOCKING 1 (F5), REPAIR 11 (F1-F4, F6-F12), WORDING 4 (F13-F16).

## Verdict

REPAIR NEEDED, one blocking item. Verified from the folder: the IMSR count (25 rows: 12 MMRRC, 9 TIGM, 2 SMOC, 2 GPT), the repository words for tm1Mald, tm2Ria, tm1Ria and Syn1-Cre (via ADV-393), years, journals and first/last authors for 17 of the 22 cited records that are in the tables, and the PubMed counts for the queries that are in the tables. Not traceable: about a third of the section 2 content (several PMIDs, all Addgene, Infrafrontier/RGD, Lhsu and em1Mald strain counts, "60 strains"). Content mismatches: Steinberg 2026, the "Q230P" tie to Johannsen, B7 weight/glucose in Repudi 2021. Prediction 1's outcome follows but its reasoning does not, and prediction 2 is contradicted by the B6 row. Section 7 does not give an operator a first choice for decisions 3 and 4.
