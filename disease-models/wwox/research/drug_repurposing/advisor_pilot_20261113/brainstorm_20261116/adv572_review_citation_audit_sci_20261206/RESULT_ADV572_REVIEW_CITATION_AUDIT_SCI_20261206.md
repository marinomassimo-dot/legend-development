# ADV-572 result: the WWOX statements of a 2026 cannabidiol review, traced to the papers they cite (SCI, 2026-12-06; main-session turns, no delegate; public sources and held files only; no outside contact beyond open Europe PMC, PubMed E-utilities and one publisher page read; no dose or amount of any drug; reference genotype class only; not medical advice)

Header (external-report recipe): source = PMID 41898755 = PMC13026608 = doi 10.3390/ijms27062899 (Int J Mol Sci 2026, narrative review, "not conducted as a systematic review"). Held XML sha256 042089b060635b3377ebc31f544eaaeab0b14ec1c454da3f3f2a953586134bfd (same as the 2026-10-21 hash; kept in `files/fulltext/`, outside git). Review supplement (Tables S1, S2) and Figures 3 and 4 opened; Figures 1 and 2 captions only. Outcome: CONFIRMED and WIDENED the ADV-571 finding. Cost: `session_model_census.py` on this window before landing, 58 turns, model claude-sonnet-5-5, peak context 233,572, cache read 8.04 M, output 59,656.
context_policy: QUESTION_DRIVEN. Pre-registration: `PREREGISTRATION_ADV572_20261206.md` (written before the review was opened).

## Answer first

1. **The review makes 20 checkable WWOX/WOREE statements** (all 9 lines of its text that name WWOX or WOREE; its Abstract, Supplementary Tables S1 and S2 and Figures 3 and 4 have none; no reference title names WWOX). Classes: **6 supported, 5 partly supported, 7 unsupported, 2 not checkable** (table: `UNIT_TABLE_ADV572.tsv`, with locator, species, preparation and replicate unit per row).
2. **Only one of its 11 cited sources is a WWOX data paper**: Steinberg 2021 (PMID 34268881, ref 72). Of the other ten, nine contain no WWOX string in the body (refs 52, 53, 71, 74, 75, 80, 85, 86, 87); the tenth, ref 73, is a review that names WWOX only to describe Steinberg and a second organoid paper. Six of the eleven are reviews or a commentary (52, 53, 71, 73, 74, 86).
3. **The cannabidiol-in-WOREE sentence is unsupported, and so is the NKCC1/KCC2 sentence after it, on more than the missing WWOX.** Santos 2023 (ref 75, wild-type H9 organoids) shows cannabidiol lowering an oxygen-glucose-deprivation rise in spectral power; its NKCC1/KCC2 data are untreated RT-qPCR at 4 and 7 months with no cannabidiol-treated transcript comparison. "Transcriptomic profiling suggests CBD may promote GABAergic maturation by modulating NKCC1 and KCC2" therefore has no support in its cited source even for a wild-type organoid. Correction to the ADV-571 wording: the sentence about the Dravet/WWOX organoid carries **no citation marker**; [75] closes the third sentence of the paragraph, so the attribution is by position.
4. **The WWOX organoid-biology block is mostly traceable to Steinberg 2021, with three distortions:** "excessive progenitor proliferation" is the opposite of the paper's measurement (U06); "impaired neuronal migration" is not an organoid result (U07); "hypersynchronous discharges" and "profound E/I imbalance" are the review's words, not measurements (U12, U13). The clinical statements (early seizure control in WWOX, U01 and U02) trace to two general DEE sources that never mention WWOX.
5. **No repository file carries any of the unsupported sentences as evidence.** The only consumers are cautions about the cannabidiol sentence (section 5). One owed question on the cannabidiol card is now answered by this audit (section 5).
6. **Review-sourced sentences are not a recurring unflagged weak source in this sample** (section 6): 31 of 922 PMID-bearing lines rest only on review-typed papers, and of the 30 I read, about half are explicit cautions or pointers, about 4 are plain claims.

## 1. Fixed before reading (pre-registration, outcome)

Two explanations: E1 isolated mislink (predicted: another listed reference holds the cannabidiol-WWOX result; other WWOX sentences match); E2 grafting (predicted: further WWOX sentences carry an element absent from their primary; no reference holds the result). Outcome: **E1 refuted for the cannabidiol sentence** (held-corpus search below, no reference holds it); **E2 holds in a restricted form**: grafting in 12 of 20 units (7 unsupported, 5 partly), but 6 units match their primary, so the review is not wrong everywhere. The pre-registered counterexample (a WWOX sentence matching preparation, readout and direction) occurs six times. Classification rule and comparator (the cited primary only; support found elsewhere never upgrades) were fixed first and applied as written.

## 2. Duplicate check by content

The 2026-10-21 Scientist-B note (`repurposing_10h_scientist-b_20261021.md` section 13 and commit candidate `CC-20261021-SCIENTIST-B-R2-DLMECH170-01` point 3) flagged the cannabidiol sentence from the cited paper's record only (body not read); ADV-571 read Santos 2023 today. Neither audited the other 19 statements. `registry_records.py get --pmid` for 41898755 and 37566028: NO RECORD MATCHED over seven surfaces (commit 830336ade772); Steinberg 2021 has records (CLAIM 002, 005, 030, 033, DL-MECH-007). So the assignment was not narrowed.

## 3. Depth of reading (labelled, no receipt claimed)

| Source | Depth | Note |
|---|---|---|
| Review 41898755 | whole body text, tables 1 to 3, captions, supplement tables as text, figures 3 and 4 as images | figures 1, 2 not viewed |
| Steinberg 2021 (72), PMC8350905 | Results, Discussion, figure and table legends; Methods and Expanded View tables not read | species: human; hES-cell CRISPR KO cerebral organoids and iPSC organoids from two families (one WOREE, one SCAR12) |
| Santos 2023 (75), PMC10416870 | Results 3.2 to 3.6, Discussion and Methods qPCR portion by targeted windows | wild-type H9 organoids |
| 52, 71, 73, 74, 80, 85, 86, 87 | full text rendered and string-counted (WWOX, cannabidiol and topic strings), WWOX contexts opened for 73; 71 opened at BK and Wnt | counts are strings, not readings |
| Scheffer 2024 (53) | publisher page body, 2026-12-06, no PMC copy; main text searched, tables and figure images not checked | page sha256 36c724fc... (outside git) |

No `FULLTEXT_READ_RECEIPT` is claimed for any of these; none is `complete_fulltext_read`. All downloads and the rendering script stayed in the job scratch folder (outside git), each archive in its own empty directory; the supplementary archive was opened only with `python3 -I`.

## 4. Per statement

See `UNIT_TABLE_ADV572.tsv` (20 rows). Condensed, by class:

- **Supported (6):** lamination (U05), GAD1 and the GABAergic marker rise (U08), epileptiform LFP (U10), low-frequency power (U11), rescue of hyperexcitability by WWOX re-expression (U14), WOREE exists as an organoid model (U16). Each carries a caveat in the table (SCAR12 organoids differ; the paper reports a partial rescue; the high-frequency power fall is omitted).
- **Partly (5):** the neonatal organoid-stage window for WWOX (U04: the WWOX electrophysiology is at about day 49 and a decline by about day 105, outside the review's days 120 to 200), generic "impaired differentiation" (U09), 4-AP "hypersynchronous discharges" (U12), "profound" E/I imbalance (U13), rescue of "differentiation defects" (U15).
- **Unsupported (7):** early-window consistency including WWOX (U01) and delayed treatment and outcome in WWOX (U02), both resting on two sources with no WWOX in their text; excessive progenitor proliferation (U06, opposite: Ki67+ fraction lower in the knockout, 9.5% vs 4.9% WT vs KO, week 10, human ES-cell organoids, WT n=6, KO n=4 organoids; Fig EV2D); impaired migration (U07, not measured); the three cannabidiol statements (U17 to U19).
- **Not checkable (2):** the Table 2 WWOX row (no citation; it also places WWOX in early childhood and adolescence while Table 3 places it at neonatal/perinatal; the primary says onset as early as 1.5 months) and the "genotype-specific CBD responsiveness" sentence (no citation).

Out of the WWOX count, noticed and not audited: the BK-channel and Wnt sentences in section 8.4 are "related models" statements; ref 71 holds the BK finding (Angelman) and reports that Wnt *activation*, not inhibition, rescued the division switch in Miller-Dieker organoids; Table 3's prenatal row cites a pregnancy-registry paper (ref 70); ref 80 is a mouse cannabidiol/THC vapour transcriptome paper cited for organoid statements.

## 5. Consumers (listed, not edited)

Search by wording and by identifier (`consumer_search_adv572.py`, 20,923 tracked text files, minus the two large registries, which were read by record through `registry_records.py`; raw hits `consumer_hits_raw.tsv`). Patterns: the review's identifiers and title; Santos identifiers; the wording of U01 to U20 (cannabidiol with WWOX and organoid, restored interneuron or inhibitory tone, NKCC1/KCC2 with cannabidiol, excessive progenitor proliferation, impaired neuronal migration, hypersynchronous with 4-AP, early or delayed seizure control, stage windows, profound E/I imbalance, rescue of differentiation).

- **No file asserts an unsupported or partly supported review statement as evidence.** Zero hits for the proliferation, 4-AP hypersynchrony and profound-imbalance wordings. The neuronal-migration wording occurs in `claim_registry_current.md` lines 321 and 338, `working_model_current.md` line 114, `therapeutic_translation_second_pass.md` line 485 and the pathograph export; each rests on the fetal-histology and rat papers (Iacomino) or Wwox mouse data, not on this review.
- **Consumers of the existing caution about the cannabidiol sentence** (they say it is "not supported by its own citation as far as the cited record shows"; their wording can now be dated and sharpened by their owner):
  - `cards_early/EB-CBD-AX-01.card.json` lines 29 and 68, `EB-CBD-AX-01.packet.json` line 32, `cards_early_it13_p22_20261031/regenerated/EB-CBD-AX-01.card.json` lines 29 and 68, `cards_early/README.md` line 42, under `disease-models/wwox/research/drug_repurposing/`; the derived view pages are regenerated from these.
  - `commit_candidates/CC-20261021-SCIENTIST-B-R2-DLMECH170-01.md` line 21 and `research/repurposing_10h_scientist-b_20261021.md` line 265 (the original notes; body of the cited paper "not read" there).
  - `research_portfolio.tsv` line 20 (RP-019): "unsupported by its cited primary (ADV-572 audits that review)".
- **An owed question on that card is answered:** `EB-CBD-AX-01.card.json` lines 79 and 93 (`novelty_for_woree`, `next_measure`: "Did any WWOX organoid or animal paper test cannabidiol? One registry query answers it", the Steinberg 2021 check "not run"). Not found after: Steinberg 2021 has 0 strings of cannabidiol or CBD; held corpus `files/fulltext` recursive, 2026-12-06, 4,092 files, 682 with a WWOX string, window 500 characters, strings cannabidiol, CBD, Epidiolex, Epidyolex: exactly one file with a window, the review itself (`LOG_corpus_cbd_wwox.txt`). This is a held-corpus negative, not "never tested"; the 2026-10-21 PubMed and Europe PMC queries are not repeated here.
- Suggested owner action (decision named in the order): add a dated line to the card limit stating that the review sentence is unsupported by its cited primary at body level (Santos 2023 read in full, no WWOX, no cannabidiol-treated transcript comparison) and that Steinberg 2021 and the held WWOX corpus contain no cannabidiol test. Registry: no record exists for the review or for Santos 2023; none is proposed because neither is evidence.

## 6. Is a review sentence a recurring weak source here?

Sample (fixed before counting, `PREREGISTRATION_ADV572_20261206.md`; one amendment made before any count: the paper registry and tracking log are excluded because they catalogue papers rather than assert, and they are never grepped): tracked lines carrying a PMID in (A) claim registry, working model, discovery and dismissal ledgers; (B) `continuous_compounds/**/*.md`; (C) every `open_questions_map.tsv`. 922 lines, 573 PMIDs, publication types from NCBI efetch (identifiers only sent; all 573 returned; 34 review-typed). Review-typed = Review or Systematic Review.

| Corpus | Lines with PMID | Only review-typed PMIDs | Any review-typed PMID |
|---|---|---|---|
| A assertion registries | 552 | 30 (5.4%) | 59 (10.7%) |
| B compound cards | 340 | 1 (0.3%) | 2 (0.6%) |
| C open questions | 30 | 0 | 0 |

I read all 30 of the 31 review-only lines in the pool (the sample was capped at 30, `sample_review_only.tsv`, seed 572). My labels, a reading and not a measurement: **about 11 are pointer or source-citation lines with no checkable claim; about 15 are cautions or flags about the review itself** (for example "treat the review as a map of sources, not new proof", "DO_NOT_CITE", "WWOX absent", "unpublished in the review"); **about 4 are plain WWOX statements whose only source is a review-typed record**, and several of those are WWOX-specific reviews or case aggregations that PubMed types as Review (Aldaz 2014, Banne 2021, Battaglia 2023), which are the normal source for case counts. Answer: in this sample the repository mostly handles reviews as flagged secondary sources; the instance in this audit is a review that is **not** itself a registry source, found through a dossier note. The weak spot that remains is the 59 any-review lines of corpus A (not read), where a review can sit beside a primary. Blind spots: author-year or DOI-only citations, reviews that PubMed does not type as Review, and whether a line's primary was read.

## 7. Decision rule (validation)

- Decision changed: which repository sentences need a dated correction. Result: only the cannabidiol-card caution lines (section 5) need one; no other repository sentence carries an unsupported review-derived WWOX statement.
- Minimum useful result: met (20 units classified; consumers listed).
- GO action: the card owner adds the dated line of section 5 and stops treating the Steinberg-for-cannabidiol check as owed. Anyone quoting this review for WWOX takes the organoid-biology rows only through Steinberg 2021 and uses the U06, U07, U12, U13 corrections.
- NO-GO consequence: the card keeps an "owed" question that is already answered; no scientific decision changes.
- Inconclusive use: the six supported rows remain usable only through Steinberg 2021 itself.

## 8. Limits and events

Reading depth is partial for Steinberg 2021 (Methods and Expanded View tables unread) and for Scheffer 2024 (publisher page, tables and images unchecked). Class labels follow a pre-fixed rule on the cited primary only. Not audited: the review's non-WWOX statements (the cannabidiol mechanism and clinical text). One response of this window was stopped by a safety classifier during a mistaken directory read; recorded in `SAFEGUARD_EVENT_20261206.md`, not retried. No mandate bound or touched; SCI_CODEX not contacted; no card, registry or `continuous_compounds` file edited.

## 9. Files

Folder `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv572_review_citation_audit_sci_20261206/`: this file; `PREREGISTRATION_ADV572_20261206.md`; `UNIT_TABLE_ADV572.tsv`; `consumer_search_adv572.py`, `consumer_hits_raw.tsv`; `corpus_cbd_wwox_adv572.py`, `LOG_corpus_cbd_wwox.txt`; `review_reliance_census_adv572.py`, `census_lines.tsv`, `census_summary.txt`, `pmid_pubtypes.tsv`, `sample_review_only.tsv`; `SAFEGUARD_EVENT_20261206.md`.
