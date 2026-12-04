# RESULT ADV-446 (SCI, 2026-12-04): public-record map of laboratories for the seven briefs

Non-canonical. Hypothesis level; not medical advice; no individual-level detail; no dose, regimen, concentration or exposure figure. No outside contact, no spend, no mandate bound or touched, ADV-407 not read, SCI_CODEX not contacted, RP-045 and ADV-174/175 untouched. Order: `assignments/ADV-446.md` (main d3da3ed02). Method was mine. Predictions fixed before any search: `PREDICTIONS_ADV446_FIXED_BEFORE_ANY_SEARCH.md`. Main product: `MAP_LABORATORY_LEADS_BY_BRIEF_ADV446_20261204.md` (every row a lead on the public record, not a recommendation or an availability statement).

## Decision first

1. **Duplicate check by content:** no brief-by-brief laboratory map was held (grep of `RESULT*.md`; ADV-359 is a partner-protein table; partner index v3.1/v3.2 and joint plan name no laboratory). The mouse-line catalogue side was held (ADV-393) and was reused, not repeated. The research-group knowledge base is "not published" and was not read.
2. **The Wwox-specific capability is concentrated in a few originating groups; the generic capability is not mapped.** The Aqeilan group (Jerusalem) appears among the Wwox-specific leads of B2, B3, B4 (Wwox side), B5 and B6; the Aldaz group (Smithville) in B3 and B6; the Hsu and Chang NS groups in B3 and B6. B1 (RNA readout) has no Wwox-specific splicing paper from any group (absence A1); B4's AMPAR-oligodendrocyte leads are generic groups (Macklin; Kukley) with no Wwox paper. The generic-capability half of E2 could not be tested with strict PubMed queries (A5).
3. **No live Wwox strain was found outside the one repository-listed floxed allele.** JAX 028057 is cryorecovery (ADV-393); MGI pages for the platform allele, three further alleles (P47T knock-in, two Hsu nulls) say "0 strains available"; IMSR gene level shows 25 rows, all ES cells or sperm. This is the page's words on its date, not stock.
4. **Conflicts the record shows:** the group that authored each brief's reference claim is also the nearest lead for B2 to B5 (Aqeilan); the P47T and floxed-line group (Aldaz) and the Hsu group (GSK-3beta seizure claim) hold competing causal claims on B3; the Chang NS group holds the only published dominant-negative construct (B6).
5. **What is offered to the operator (section 7 of the map):** for decision 3, two types (a human-genetics or RNA-processing laboratory for B1; a protein-biochemistry laboratory for B6) with the facts the record shows about each; for decision 4, three sources (repository-listed floxed allele with a bridging arm, plus the catalogue route to a null by a germline Cre cross; originating-group colony; commercial sperm or ES-cell stocks). The map does not say which to approach first; it states the facts that differ.

## Predictions against the read (failures first; table in the map section 5)

Missed: P9 (no challenge page; two pages returned client-rendered shells, recorded and not retried), P2 (B6 maps to six groups, not at most five), P7 partly (Addgene holds two WWOX WW-domain bacterial plasmids, no full-length, mini-gene or vector construct). Met: P1 (5 of 6 briefs, 4 of 6 if only single closest leads), P3 for the queries run, P4, P5, P6 partly, P10; P8 consistent, not re-tested at the allele page.

## Blind reading and what was done with it

One delegate (`legend-delegate`, asked sonnet / medium; read-back in the census below), given only the map as first written and its cited lines (`delegate_blind/input/MAP_AS_READ_FIRST_VERSION.md` is the first version; `MAP.md` there is the same text). Report unedited: `delegate_blind/output/BLIND_READER_REPORT.md`; 16 findings (1 BLOCKING, 11 REPAIR, 4 WORDING). Disposition: F5 (blocking: section 7 not decidable) repaired by defining decisions 3 and 4, covering B2 to B5 in the line-source offer, adding the catalogue null-line route and stating that the order within a type is not decidable from the map; F1, F2, F9, F3 (untraceable rows) repaired by adding receipts with the abstract sentences and repository words (`receipts/abstract_quotes_20261204.md`, `page_words_20261204.md`, `pubmed_records_batch2_20261204.tsv`, `pubmed_queries_batch5_20261204.tsv`, which confirm the query counts 6, 136, 30, 10, 2, 74); F4 (weight and glucose attribution), F8 (Q230P label: the abstract prints Gln230 only; the brief's source row labels it Q230P), F10, F11, F12 (prediction text corrected: P2 changed to MISSED), F6, F7, F15 (present-capacity and ranking wording removed) and F13, F14, F16 (wording, glossary added) repaired in the map (`receipts/apply_blind_repairs.py`). The repaired map was **not** re-read by a second reader (one delegate allowed): the repairs are unverified by a blind reader.

## Limits

Abstract depth for every record not held; methods sections were opened for none today. PubMed strict-AND queries are narrow; absence sentences carry query, corpus and date (A1 to A8). Infrafrontier and RGD returned shells without record text. "Group" means last author and printed affiliation of a cited record, not present membership. The seven-brief list follows the assignment; B7 is carried inside B3 (ADV-422).

## Proposed dated lines (not landed; owners decide)

RP-040, RP-041, RP-015 (portfolio rows, ADV owns the edit): "ADV-446 2026-12-04: public-record laboratory map for the seven briefs: Wwox-specific capability concentrated in the originating groups (Aqeilan; Aldaz; Hsu and Chang NS), generic AMPAR-oligodendrocyte and RNA-processing capability dispersed and unmapped; one repository-listed floxed allele (JAX 028057, cryorecovery), all other Wwox alleles checked show 0 strains, sperm or ES cells; offer for operator decisions 3 and 4 in section 7 of the map; see `adv446_lab_map_public_record_sci_20261204/`."

## Cost and read-back

Main window (`session_model_census.py --json --dir <own project folder>`, read before landing): 76 turns, claude-sonnet-5-5 x76, effort read back `high` x76, no model change, first-turn context 32,260, peak context 226,550 (below the 250k line), mean 132,604, cache read 9,861,985, cache creation 215,844, output 71,951. Delegate: 103,602 subagent tokens, 11 tool uses, about 208 s; requested sonnet / medium. No paid service.

## Files

`PREDICTIONS_ADV446_FIXED_BEFORE_ANY_SEARCH.md`, `MAP_LABORATORY_LEADS_BY_BRIEF_ADV446_20261204.md`, `RESULT_ADV446_SCI_20261204.md`, `delegate_blind/{input,output}/`, `receipts/` (query and extraction scripts, PubMed record and query tables, MGI and IMSR extracts, page words, abstract quotes, raw-page hashes, fetched URLs).
