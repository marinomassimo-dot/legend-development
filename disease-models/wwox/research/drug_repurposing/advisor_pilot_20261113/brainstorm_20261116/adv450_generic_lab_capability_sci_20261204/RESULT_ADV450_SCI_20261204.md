# RESULT ADV-450 (SCI, 2026-12-04): generic-capability half of the public-record laboratory map

Non-canonical. Hypothesis level; not medical advice; no individual-level detail; no dose, regimen, concentration or exposure figure. No outside contact, no spend, no mandate bound or touched, ADV-407 not read, SCI_CODEX not contacted, RP-045 and ADV-174/175 untouched. Order: `assignments/ADV-450.md` (main 2e427a581). Method was mine. Predictions fixed and committed before any search (1914fc921): `PREDICTIONS_ADV450_FIXED_BEFORE_ANY_SEARCH.md`. Main product: `MAP_GENERIC_CAPABILITY_ADV450_20261204.md` (every row a lead on the public record, not a recommendation or availability statement).

## Decision first

1. **Duplicate check by content:** the generic half was not held as a group-by-capability map. Held and reused, not repeated: ADV-446 (Wwox-specific leads), ADV-383 (18 oligodendrocyte-AMPAR records by direction of effect), ADV-382/ADV-408 (slice precedents; only 4 of 48 coded rows dated 2018 or later), Steinberg 2021 and 2026 organoid papers.
2. **Method finding:** PubMed abstract queries (strict, ADV-446 style) return 0 to 1 records because antagonist names and ages live in the methods. A broad abstract pool followed by a PMC full-text string screen (A 81 bodies, B 49, C 73) made the capability visible; counts are strings, only the sentences quoted were read.
3. **A (immature-cortex slice with an AMPAR arm):** slice recording is common, but only **3 groups** apply an AMPAR antagonist to cortical network activity in immature rodent slices (Geijo-Barrientos, Lis1 mouse, P14 to P16, evoked not spontaneous; Tzingounis, Kcnq2 knockout, P4 to P7, combined block; Meredith, wild type P0 to P15, combined block). **No group matches all three needs of the brief** (P13 to P17 neocortex, spontaneous bursts, AMPAR-only arm) among 81 bodies screened.
4. **B (oligodendrocyte-lineage AMPAR):** 8 groups at string level (6 read), mostly slice or culture receptor physiology or genetic manipulation. The brief's preparation (systemic block in healthy P8 pups with stage counts) was **not found after the stated strings** (0 of 49 bodies; limits in the map section 3).
5. **C (patient-variant human neural models):** the design is common across genes (7 groups read; 48 papers match four string classes). **Correction of ADV-446:** a WWOX patient-derived organoid model with neuronal recordings is published (Steinberg 2021, held, cell-attached recordings; 2026 abstract: hyperexcitability), with Haifa and Toronto co-authors; ADV-446 cited only the 2026 abstract.
6. **Offer for operator decision 3:** unchanged two types (RNA-processing laboratory for B1; protein-biochemistry laboratory for B6) plus one **optional third type**: a human neural variant-model laboratory (iPSC neurons or organoids, missense versus isogenic control or null, MEA or patch). Generic capability does not change the line sources of decision 4 and does not supply a group for the exact slice or pup preparation. Not decidable from the map: order; the choice is the operator's.

## Predictions against the read (failures first; table in the map section 5)

Missed: P7 (WWOX patient organoid electrophysiology exists), P9 (no challenge page; efetch returned an empty or abstract-only body for 15 of 96 (A), 4 of 53 (B), 16 of 89 (C) records), P8 partly (a third type is offered). Not scored: P6 first clause ("at least 15 groups": 48 papers, groups not counted), P10 (abstract age wording not coded). Met: P1 as worded (but the meaningful count is 3), P2, P3, P4 (narrowly), P5.

## Blind reading and disposition

One delegate (`legend-delegate`, sonnet, effort medium as dispatched), given only the new tables (sections 1 to 4 and 8, `delegate_blind/input/NEW_TABLES_AS_READ_FIRST_VERSION.md`) and the cited lines. Report unedited: `delegate_blind/output/BLIND_READER_REPORT.md`: 24 findings (1 BLOCKING, 10 REPAIR, 13 WORDING). Disposition (`receipts/apply_blind_repairs.py`, 27 of 27 replacements applied): the BLOCKING finding (Rauch gap "not isogenic", contradicted by the line) corrected; REPAIR findings corrected: Aicardi wording, Kettenmann body strings, Sec 4 counts (7 groups, 8 papers; 48 papers; prediction 6 not scored), the "0 of 49" regex and overreach (now "not found after these strings"), denominators (81 bodies), WWOX absence query stated, COI-column meaning stated, Káradóttir age, DeSilva row split; WORDING findings applied (Hou, Heinzen, van Bokhoven, Teunissen, Shigunov, Sahin, Steinberg rows, Meredith sex, "Fit" column renamed, "tamoxifen at P3" reworded, "only preparation" tied to ADV-446 queries). Cells the reader could not check (journals, PMIDs, COI, held rows) stay as stated and are not independently verified. **The repaired map was not re-read by a second reader** (one delegate allowed): the repairs are unverified by a blind reader.

## Limits

Method-string depth, not whole methods sections; open-access bodies only; the 2026 organoid readout is unknown at abstract depth; closed-access groups invisible; "group" means last author. Absence sentences carry query, corpus and date in the map (sections 1 to 4).

## Proposed dated lines (not landed; owners decide)

RP-040, RP-041, RP-017 (ADV owns the edit): "ADV-450 2026-12-04: generic capability half mapped from PubMed and PMC: slice with AMPAR arm 3 groups apply an antagonist to immature cortical network activity, none matches the brief's preparation; oligodendrocyte-lineage AMPAR work is receptor physiology or genetics, no systemic-block pup study found after stated strings; patient-variant human neural models are common across genes and exist for WWOX (Steinberg 2021 recordings); offer for decision 3 = two ADV-446 types plus an optional human neural variant-model type; see `adv450_generic_lab_capability_sci_20261204/`."

## Cost and read-back

Main window (`session_model_census.py --json --dir <own project folder>`, read before landing): 63 turns, claude-sonnet-5-5 x63, effort read back `high` x63, no model change, first-turn context 32,254, peak context 209,791 (below 250k), mean 120,002, cache read 7,360,950, cache creation 199,085, output 74,938. Delegate: 79,738 subagent tokens, 3 tool uses, about 215 s; requested sonnet / medium. No paid service.

## Files

`PREDICTIONS_ADV450_FIXED_BEFORE_ANY_SEARCH.md`, `MAP_GENERIC_CAPABILITY_ADV450_20261204.md`, `RESULT_ADV450_SCI_20261204.md`, `delegate_blind/{input,output}/`, `receipts/` (query, pool, screen and scan scripts and outputs).


Dated ruling (ADV host, 2026-12-04, from ADV-454; the text above is kept): the offer for decision 3 (the two ADV-446 laboratory types plus the optional human neural variant-model type) stands AFTER the repairs D1 to D9 of adv454_generic_map_second_read_sci_20261204 (section 5). Read the headline items with these corrections: the oligodendrocyte systemic-block negative holds only for systemic, uninjured pups of about P8 with stage counts, in a 2018-2026 window; injury-model neonatal systemic AMPA/kainate block with oligodendrocyte readouts exists (Follett 2000, 2004; Cai 2004; Sfaello 2005; Dohare 2016) and two near misses (Follett 2004 abstract, unverifiable; Chung 2013, PMID 23492777); "seven groups" is six independent of the WWOX organoid co-author lab; the WWOX recorded patient lines are a splice-site family with parental controls, with no WWOX missense electrophysiology found; Haifa and Toronto are the 2021 authors, Haifa and Milan 2026; COI "none shown" means not searched. The map is not offered to the operator until the owner applies D1-D9 or the ADV host folds them into the operator page.
