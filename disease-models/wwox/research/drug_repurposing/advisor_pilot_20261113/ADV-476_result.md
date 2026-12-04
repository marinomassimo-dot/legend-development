# ADV-476 result: dose-figure scan of the public Pages package, and removal (SCI window, 2026-12-04)

Assignment: `assignments/ADV-476.md`. Own folder: `ADV-476/` (predictions, scanners, logs). No delegate, no mandate bound, no outside contact, no spend. No dose, concentration or amount numeral is written in any file this window authored: every printed context is digit-masked (`#`). The only numerals that appear below are counts, hashes and line numbers.

## Headline

The Pages package built from landed main `61ebc3693` carried **three dosing sentences in five rendered places**; all three are removed and a rebuild of the package gives **241 cards, exactly two cards changed (`calcitriol`, `ov329`), section hash `ff60125e0181f59c9466197c41dad4218f87efa1b6d48f81c216c24051d2093f`** (before: `d9e5913cd20549379dc8d901ec20d7736ff69c5622f15bfe93e5f15d3f1eb322`). An automated re-scan of the rebuilt package (the card section, the embedded exploration data, the 29 PDF reports and the other text files, 42 files) shows **0 unreviewed dosing statements** and 5 hits reviewed by hand as not dosing (listed below). The perampanel card has no dosing statement in the landed build and was not edited.

## Predictions (fixed before the first build, `ADV-476/PREDICTIONS_before_scan.md`) and their score

| Prediction | Outcome |
|---|---|
| 3 to 8 dosing sentences of the animal-study kind, in 2 to 5 cards | 3 sentences. In place of "2 to 5 cards": 2 cards plus one place in the embedded exploration data. Low end of the range. |
| 0 to 3 clinical-sentence hits | 0. |
| More hits from reviewed deltas than from the older register (E2 over E1, 60/40) | **Wrong.** None came from the ADV-466/468 reviewed deltas. The two card sentences were written on 2026-11-27 into the continuous-compound checkpoint lines (commits `ff6be819e`, `cec7cf120`); the exploration-data sentence on 2026-11-12 by the SCI48 comparator delta (`e2b0ce416`, `8fe571799`). E1 (older register and older deltas written before the figure rule was applied to public text) fits; E2 does not. |
| After removal: 241 cards, changed cards equal the cards with a removed sentence, re-scan zero | Met. One extra kind I had not predicted (see hit 2). |
| Concentration-type strings in the hundreds, most in-vitro | Met in form (199 distinct sentences, see inventory); the share that is exposure or target-level is far above my "under 10 per cent" guess (about a third by keyword). |

## Step 1: SCAN. Dosing hits in the landed build

Hit definition (fixed before scanning): a figure with a unit stating how much of a drug was given (per body weight, per day or dose, an amount beside an administration verb, "dose of" plus an amount, a named schedule with an amount), plus a broad net on any mass or volume amount; every candidate opened by hand. Scanner: `ADV-476/dose_scan.py`; wider contexts check: `ADV-476/broad_scan.py` (every mention of a mass unit, "dose", "regimen", "daily", routes); logs `LOG_scan_base_landed_61ebc3693.txt`, `LOG_scan_rebuilt_after_removal.txt`.

| # | Card id or place | File and line (source) | Kind | Action |
|---|---|---|---|---|
| 1 | card `ov329`, two places in the same card (the "What the analysis found" summary and the "Evidence and scientific detail" details paragraph; one source sentence) | `continuous_compounds/README.md:476` (Current checkpoint line) | dose given in a cited animal study (a mouse poster: a milligram-per-kilogram figure and the length of the activity series) | removed |
| 2 | card `calcitriol`, details paragraph | `continuous_compounds/README.md:382` | other: an amount of drug (a milligram figure) used as an illustrative juvenile model input in a calculation; not an administered dose but an amount of a drug, so inside the "no dose or amount" rule | removed |
| 3 | embedded exploration data, two copies of one sentence: the compound-view row V19 (the comparator line for the commonest covalent electrophile, sulforaphane) and the comparison row of the SCI48 INV-08 engine | `generation_it41_20261109/compound_view.tsv:20`; `nrf2_comparator_sci48_20261112/engine/comparison.tsv:2` | dose given in a cited animal study (one partial-persistence arm, a milligram-per-kilogram figure) | removed |

Totals before: 5 rendered hits (2 + 1 + 2), 3 distinct sentences, 4 source edits (two lines of the register, two exploration rows). Perampanel: 0 hits. Dosing statements in a clinical sentence: 0. Candidate hits judged not dosing (kept, reasons): an in-vitro concentration of a cited cell experiment (written as "per millilitre"), the body weight of the animals of a cited tissue-level study, a date-adjacent false positive ("no dose, no score"), and two tissue-level figures in the PDF reports (acetoacetate, fenofibrate; a PET metabolic rate and a mouse total brain level). They are listed in `ADV-476/reviewed_nondosing.txt` by masked context, no figures.

**Replacement text** (no numeral): OV329, "The dose used in the mouse poster's activity series is stated in the cited poster."; calcitriol, "at illustrative juvenile inputs (the input amounts are those of the linked dossier calculation)"; the two exploration rows, "one partial persistence (the dose used is stated in the cited study)". Nothing else on any row or card was touched.

**Derived files regenerated by the documented path** (the figure sat in them too): the view pages for both editions in all five languages (`view/index*.html`, `view/index_shareable*.html`), `view/shareable_package/index.html` and `manifest.json`, `view/DEPLOY.md` (file table), `view/i18n/content_source.json` and the four translated passage files (one passage, the old translation of it carried the figure in each of it/de/es/fr; the same sentence replaced in each language, the translation is the assistant's, as in the earlier translated passages). `repurposing_view.py check` says current for both editions.

### Where else the figures still stand (not removed: outside the assignment's perimeter, ADV decides)

1. **Delivery records of the sulforaphane sentence:** `generation_it48_20261112/apply_it48_sci48.py:7` (a one-off apply script holding the sentence as a literal) and `nrf2_comparator_sci48_20261112/consumer_delta.md:8`. Neither feeds the page or the package; both carry the figure.
2. **Linked dossiers.** Each card links to its dossier in the repository ("Full dossier"). A strict-pattern read-only scan of `continuous_compounds/` (2,714 files, md, tsv, json, jsonl and py) finds **62 strict dosing hits in 29 files** (counts per file in `ADV-476/SOURCE_SCAN_continuous_compounds_readonly.txt`, contexts masked); examples of the form: an amount per body weight with an intraperitoneal route, a nominal gram amount before a plasma curve, a tablet strength, repeated-dose tolerability labels. These are Codex dossiers, read only here and not edited; **removing a figure from a card does not remove it from the page it links to.** The broad net (mass, volume and molar amounts, including molar masses, tissue levels and concentrations) gives a further 957 hits that are mostly not dosing.
3. **Route or schedule without an amount**, in the embedded data: one clemastine-in-wild-type clause ("daily from" a postnatal day) and one clause on gavaged dams and pups injected daily from a day. No amount; kept; listed so ADV can rule on timing-only statements.

## Step 2: INVENTORY of concentration-type potency and exposure figures (not removed)

Scanner `ADV-476/conc_inventory.py` (unit of count: a distinct sentence with a concentration-type token; keyword classification, tested in this order). On the rebuilt Pages `index.html`:

| Kind | Sentences | In cards | In embedded exploration data |
|---|---|---|---|
| exposure or target-level (plasma, serum, brain, CSF, tissue, free or unbound level, Cmax, AUC, "exposure") | 63 | 43 | 20 |
| test concentration (nominal, bath, applied, incubated, culture, slices, "at") | 70 | 37 | 33 |
| potency metric (IC50, EC50, Ki, Kd, "potency", "affinity") | 35 | 1 | 34 |
| other | 31 | 3 | 28 |
| **Total** | **199** | **84** | **115** |

- 47 of 241 cards hold at least one such sentence; the most (4 each) are phenytoin, nicotinamide, lamotrigine, idebenone and carbamazepine. Raw token counts reproduce ADV-474's on the base build (occurrence counts of the spelled-out micromolar 72, of the micro-symbol form 55 and of the spelled-out nanomolar 43; the sentence-level counts are lower because one sentence repeats in data and card).
- **In-vitro measured potency of a source paper** (IC50, EC50, Ki, Kd, a stated micromolar or nanomolar test concentration of a cited experiment): the potency class and most of the test-concentration class, 105 sentences by keyword. They are source-reported measurements of a cell or enzyme preparation, with no species-level administration.
- **Exposure or target-level figures** (a plasma, serum, brain or CSF value or a free fraction taken from a cited study): 63 sentences, 43 of them in cards, for example total or free plasma peaks of a cited human or animal study on the cards of salbutamol, etifoxine, nalfurafine and sodium phenylbutyrate, and in the embedded data a free brain level and a total plasma comparison for several compounds. These state a measured level in a body compartment, not an amount given; they are the class ADV most needs to rule on, because a plasma level is a step from an exposure in a patient.
- **One concentration that a cited study calls a "dose"** (embedded, a single in-vitro concentration of a nanomolar kind in a cell experiment): a concentration by kind, labelled with the word dose by the source; flagged only.
- Hand check: 32 sentences sampled (8 per kind, seed 5); 4 were mixed (a sentence holding both a plasma level and a potency) or in the neighbouring class. The count is therefore ordinal, not a measurement.
- The perampanel exploration candidate F01 (a potency range quoted from a source paper, flagged by ADV-474) is of the potency kind; unchanged.

## After the merge with ADV-475 (main moved before landing)

Merged `development/main` at `469d07905` (it carries ADV-475's perampanel edit). Rebuild of the merged tree: 241 cards; changed against the pre-merge base `calcitriol`, `ov329` (this assignment) and `perampanel` (ADV-475); **section hash `e1cfb92d013647087b195179a71ead7fc0e920659b7ee708210e5bf8e8286cee`** is the one to compare after the deploy; re-scan `TOTAL unreviewed dosing hits: 0 | reviewed non-dosing hits: 5 | files scanned: 42`; `repurposing_view.py check` current for both editions. The hash given in the headline (`ff60125e...`) is this assignment's edit alone, before ADV-475.

## Step 4: REBUILD and re-scan

`python3 framework/scripts/repurposing_view.py package --pages-out <empty dir>` built from this tree; `ADV-464/section_check.py <base> <new>`: base 241 cards; new 241 cards; added none; removed none; changed `calcitriol`, `ov329` (exactly the two cards with a removed sentence); `amlexanox` and `btx_a51` present. Re-scan: `ADV-476/dose_scan.py <pages> --reviewed ADV-476/reviewed_nondosing.txt` gives `TOTAL unreviewed dosing hits: 0 | reviewed non-dosing hits: 5 | files scanned: 42`. The same tracked old phrases are gone from `git grep` over the tree except in the two delivery records named above.

Checks run on this tree: `repurposing_view.py check` current (full and shareable); `test_repurposing_compound_analyses.py` OK (3); `test_repurposing_view_i18n.py` OK; `generation_it39_20261109/test_stage_it39.py` OK (7); `generation_it43_20261110/test_comparison_engine.py` OK (33); `build_questions.py --write` produced no change; `test_repurposing_view.py` full: 241 tests OK (1,228 s); `cards/check_cards.py` 30 packets, 0 problems; `scripts/test_documented_commands.py` OK.

## Side findings

- **One pre-deploy step costs seconds.** `ADV-476/dose_scan.py` finds the dosing hits of a rendered package in a few seconds: `python3 -I ADV-476/dose_scan.py <pages-out dir> --reviewed ADV-476/reviewed_nondosing.txt` (exit text names the unreviewed count). The broad pass needs reading; the strict pass does not. Candidates to put in a shared tool are for ADV to decide; no tool was registered here.
- **A card sentence with an amount can be reviewed by the checkpoint lines alone.** All card text comes from `continuous_compounds/README.md` (checkpoint lines, comparison table, cycle README) through `repurposing_compound_analyses.py`; a rule applied at those three sources covers every card.
- **`check_cards.py` already forbids a numeral with nM, uM, mg, mg/kg, vg, mL or kg in packet card text, but it does not read the compound-analysis register or the exploration tsv files**, which is why this figure class reached the package.

## Validation rule (research decision)

- **Decision named:** whether the package can deploy with zero dosing statements; whether quoted in-vitro potency stays; whether the scan becomes a pre-deploy step.
- **Minimum useful result:** a list of every dosing hit with card, file, line and kind, an automated re-scan at zero, a changed-card list equal to the removed sentences. Met.
- **GO action:** the Actions-authorized role may deploy this tree's package: 241 cards, zero unreviewed dosing statements in the card section, the embedded data and the PDF reports. ADV decides the three boundary classes: the exposure-level sentences (63), the single concentration called a dose by its source, and the timing-only statements. In-vitro measured potency (IC50, EC50, Ki, Kd, a stated test concentration of a cited experiment) is, by kind, a source-reported measurement and not an amount given.
- **NO-GO consequence:** if ADV also wants the linked dossiers clean (the Codex files named above), that is a separate bounded increment on files this window may not edit; the package could still deploy first since the page text carries no figure, but each card's "Full dossier" link leads to them.
- **Inconclusive use:** the strict scanner is a pattern net, not proof: it finds an amount only beside a mass or volume unit. A dose written only in words ("twice the standard amount") would be found by the broad pass only if it names a unit, a dose word or a route. Treat zero as "no pattern hit and a hand-read broad pass", and rerun after any later card edit (ADV-475 will change the perampanel section hash again).

## Cost

Measured with `session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv476` before this line was written: 90 turns, model claude-sonnet-5-5 only (no delegate, no change mid-run), effort high; birth context 32,455, peak context 176,535; cache creation 165,829, cache read 10,455,386, output 63,650 tokens. About 20 of the wall minutes were the full view test, run in the background.
