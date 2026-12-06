# ADV-573 result: dated lines on the cannabidiol card EB-CBD-AX-01 from the ADV-572 citation audit (SCI, 2026-12-06; main-session turns, no delegate; held files only, one PubMed title refresh by identifier; no outside contact; no dose, concentration or exposure figure; reference genotype class only; not medical advice)

Header: source = the ADV-572 RESULT (main 9a1cbdf05) section 5 and `UNIT_TABLE_ADV572.tsv`; no external report. Outcome: CHECKED and CONFIRMED (the held-corpus negative was re-run by me before writing, same script, same numbers), then APPLIED. Cost: `session_model_census.py` figures are in the message to ADV and in the landing note below. No mandate bound or touched; SCI_CODEX not contacted.

## Answer first

1. **The card no longer lists the WOREE organoid test as an open question.** The owed question ("did any WWOX organoid or animal paper test cannabidiol? One registry query answers it") now carries a dated line stating that it is answered for the held corpus as a negative, and that the 2026-10-21 PubMed and Europe PMC queries were not repeated, so "never tested" is not claimed.
2. **The limit line now reads** (appended to the 2026-10-21 text, which stays as history): the review sentence is unsupported by its cited primary at body level; Santos 2023 (PMID 37566028) was read in full (wild-type organoids, no WWOX, no cannabidiol-treated NKCC1 or KCC2 transcript comparison); Steinberg 2021 (PMID 34268881) has no cannabidiol string; not found after: strings cannabidiol, CBD, Epidiolex, Epidyolex within 500 characters of a WWOX or WOREE string, held full-text folder, 2026-12-06, 4,092 files, 682 with a WWOX string, one file with a window (the review itself).
3. **The three Steinberg distortions are not stated on the card** because no consumer repeats them: a wording search of `disease-models` (excessive progenitor proliferation, hypersynchronous, profound E/I imbalance) found nothing outside the ADV-572 folder and the assignment, apart from two unrelated lines (a dismech crosswalk row on hypersynchronous cortex and a commit candidate on a seizure recording in a knock-in mouse, neither about this review).
4. **The public Compound Analyses section is unchanged**: built with `package --pages-out`, its hash is `7d136d273dc7f18c60c8ff48f774f9007e862810b3cce9de976bf0e076780e4f` (486,197 bytes), identical to the value ADV recorded after ADV-567 and ADV-568. The section is built from `continuous_compounds/`, not from `cards_early/`, so this is the expected result. What did change is the early-benefit cards table of the page (the card text) and the page bytes around it.

## 1. Fixed before editing

- Comparator: the stored text of the card at main 38b8822e4. Rule: KIND A only, a dated sentence appended after the old one; no old wording removed; no number with a unit (the card checker refuses doses and concentrations); no new claim beyond ADV-572 section 5.
- Prediction: the card, the packet and the regenerated copy change in exactly four fields (limit, novelty, sources, next measure) plus the input digest; the ranking changes only where it copies the next-measure sentence and where it counts receipts on cited PMIDs; the Compound Analyses hash does not change. Outcome: all three held (the receipts-on-cited-PMIDs count in `ranking.json` rose from 12 to 35 because the card now names Steinberg 2021 and Santos 2023, which carry receipts; the order digest `ff38fcaa61295a5a` is unchanged).

## 2. What was edited (consumers of ADV-572 section 5)

| File | Line(s) before | Change |
|---|---|---|
| `cards_early/EB-CBD-AX-01.packet.json` (source) | 32, 43, 48, 57 | one dated sentence appended in each of `temporal_or_model_limit`, `novelty_for_woree`, `sources`, `next_measure` |
| `cards_early/EB-CBD-AX-01.card.json` | 29, 68, 79, 84, 93 | rebuilt by the unmodified bridge from the packet (`repurposing_bridge.py`), `input_sha256` moved to the new packet digest |
| `cards_early_it13_p22_20261031/regenerated/EB-CBD-AX-01.card.json` | same | copy of the live card (equal to the bridge output; the suite for that folder passes, 8 tests) |
| `cards_early/README.md` | 42 | one parenthesis with the dated finding in the cannabidiol row |
| `research_portfolio.tsv` RP-019 | outcome cell | one dated segment appended (the earlier caution text is kept) |
| derived: `p5/cells.json`, `p5/tables_early.md`, `tables_deep.md`, `matrix.md` (`build_p5.py`; it copies the next-measure sentence; the same rebuild also picks up two earlier card changes that p5 had not yet absorbed, the ethosuximide and mTOR wordings, 26 lines in all; `p5_check.py`: 203 cells, 0 problems) | | rebuilt |
| derived: `ranking.json`, `unit_inputs.tsv`, `view/` pages (all five languages, both sources), `source_titles.json` (one title added: Santos 2023), `shareable_package/` (3 files), `DEPLOY.md` table | | regenerated in the order of the protocol |

Not edited, by the order: the two 2026-10-21 notes (`research/repurposing_10h_scientist-b_20261021.md` line 265 and `commit_candidates/CC-20261021-SCIENTIST-B-R2-DLMECH170-01.md` line 21) are history and carry the pre-read state; `catalog/` and `p5/` copy no cannabidiol-card limit sentence.

## 3. Order and checks run

`check_cards.py` (cards_early, 9 packets: PASS; cards/, 30 packets: 0 problems) -> bridge rebuild -> regenerated copy -> `ranking_it8.py run` -> `repurposing_view.py titles --refresh` (175 of 175 titled) -> `run --lang all` for full and shareable -> `package` -> `check --lang all` for both sources (all current) -> `i18n --what check` -> `test_documented_commands.py` (4 OK) -> the view suites (see the landing note).

**Not regenerated, on purpose:** `join/` and `coverage/` are already out of date on main before any change of mine (`repurposing_join.py check` reports DRIFT on a clean checkout of 38b8822e4; the last committed join state is from 2026-11-29 and the receipts ledger has moved since). Regenerating them here would put about 2,000 lines of unrelated churn from other windows into this landing, so they are left for the owner of the next join refresh. `coverage_matrix.json` also drifts for the same reason.

## 3b. View suite, honestly

`test_repurposing_view.py` (full, 241 tests, 1,519 s, run before the merge with ADV-570): **3 failures, none about this card**: `CheckAndClip.test_check_uses_the_maintained_edition_unless_a_locale_is_named` (expects the maintained edition to be `it`, the code returns `en`), `Curated.test_no_italian_authored_value_is_visible_on_a_page_of_another_language` (66 Italian-authored values found on the `en` page) and `Italian.test_italian_strings_are_not_english_placeholders` (an English placeholder in the `ctx_facts` string). All three concern the Italian edition, which main had already dropped (`index_shareable.it.html` deleted in the merge I took at the start); I did not run the suite on a clean checkout of 38b8822e4 to prove they fail there too, so "not mine" rests on the failure text, not on a baseline run. `test_repurposing_view_i18n.py` passed. The landing gate ran its own subset (9 suites, 0 not passing) and PASSED. Owner of the Italian edition decision: whoever dropped it.

## 3c. Landing

Landed on `development/main` as `78aa41bd2` (gate PASS, `ls-remote` verified; after two merges of main, ADV-570 and an HE suite change; the views were regenerated after the second merge because a digest the page embeds moved by a few characters). Cost of this window (`session_model_census.py`, own project folder): 125 turns, claude-sonnet-5-5, peak context 161,971, cache read 15.09 M, output 40,934. CI at landing: the manual publish run (#476) completed success; the release-gate run (#3638) was still in progress when I wrote this.

## 4. Limits

- The re-run of the corpus negative reproduces ADV-572; it inherits its limit (held full texts only; no PubMed or Europe PMC query repeated; Steinberg 2021 Methods and Expanded View tables unread in ADV-572, though the string search covered the whole XML of both held copies).
- "Not tested ever" is not claimed anywhere; the card status stays ASTENSIONE with the missing datum "any WWOX-system test of cannabidiol".
- The ranking line `receipts_on_cited_pmids` is a count over the PMIDs the cards name; it moved only because two PMIDs entered the card text. It is not a statement about the cannabidiol evidence.
