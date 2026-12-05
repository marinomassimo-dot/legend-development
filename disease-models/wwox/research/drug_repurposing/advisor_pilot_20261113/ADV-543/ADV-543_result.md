# ADV-543 result (SCI window, 2026-12-05; own worktree `worktree-sci-adv543`; no delegate, no outside contact, no mandate bound; cost line at the end)

Predictions fixed first: [`PREDICTIONS_before_change.md`](PREDICTIONS_before_change.md). Baseline = landed main `a219a1502` (ADV-540 merged); my Pages build of it has **242 cards and section hash `0bd121f54fb18d969a827bfc9c0ea60e830e16ca88be4be197ff9c5d04cab8f1`**, the value ADV-540 gave for its landing.

## Headline
1. **Done as ordered: the glossary sentence prints once, in the existing method paragraph at the head of "All compound analyses".** New section hash **`e5637cb14960b9074ee777e0efc27e0a223af7d13aae879118d3feecdf36fbce`, identical to ADV-540's test-build value.**
2. **One character-level choice, stated:** the page's text carries no straight double quotes (the base section has 8 typographic quotes in text and none straight), and ADV-540's hash is reproduced only with typographic quotes around parked. The sentence therefore prints with typographic quotes (`“parked”`), same words, same order as the order text. With straight quotes my build gives `d6fc4f66d7c64c45b535f1d6be7f9a7391a8f982d0c474fc96a9dcc878abe2fd`. (I tried 16 variants of position and quote glyph on the base section; only "after *alphabetical.*, typographic quotes" gives `e5637cb1`.)
3. **Translation: no other language carries or translates the sentence, because none translates the paragraph.** The hosted and downloadable page is English only (`PUBLIC_LANGS = ("en",)` in `repurposing_view.py`). Building the shareable page with `compound_analyses=True` in en, it, fr, es and de gives the same English section in all five (the whole Compound Analyses section is English in every language; sentence count 1 in each). There is no translation table for method sentences (the string "Groups reflect the individual dossier records" occurs only in the generator, searched in tracked files outside the advisor_pilot folders), so, as fixed in advance, nothing was added.

## Hash after merging the newest main (read this one for the deploy)
Before landing I merged `development/main` at `ebd0def01` (ADV-542's repair of four cards). Rebuild of the merged tree: 242 cards; against my build on `a219a1502` added none, removed none, **changed `citicoline`, `levocarnitine`, `riboflavin`, `tocopheryl_acetate`** (ADV-542's cards, not this window); the method paragraph is the same. **Expected live section hash on the landed result: `e0cf51b7c6c3b5fb99be182ffcf7fbdea3b680eb2b01bf8e7389967052feb670`** (484,743 bytes), valid only if nothing else changes the section before the deploy. The hash `e5637cb1…bce` above is the value on `a219a1502` (ADV-540's base) and shows that the sentence alone moves `0bd121f5…8f1` to it.

## The change
- `framework/scripts/repurposing_compound_analyses.py`: constant `PARKED_MEANING` (the ADV sentence, typographic quotes) and one insertion in `render()`: the method paragraph now reads "Groups reflect the individual dossier records. Names within each group are alphabetical. *[sentence]* Research use only. Not medical advice." The sentence is escaped with `html.escape(quote=False)`, so the page carries the glyph, not an entity.
- `framework/scripts/test_repurposing_compound_analyses.py`: `test_the_method_paragraph_says_once_what_parked_means` (constant equals the ordered wording; the rendered section contains it exactly once; it sits inside `<p class="ca-method">`; the paragraph still ends "Not medical advice."). **Fails on the generator before the change** (`AttributeError: ... no attribute 'PARKED_MEANING'`), passes after.
- No card, register, link or data edit; no dose.

## Rebuild (Pages publication, `repurposing_shareable_package.py --pages-out`, base vs new)
| Check | Result |
|---|---|
| Cards | 242 in base and new; added none, removed none, **changed none** (`ADV-527/section_check.py`: every `<article class="ca-card">` byte-identical) |
| Only the method paragraph differs | `base` with the sentence inserted after "alphabetical. " equals `new` byte for byte (True); sentence occurs 1 time in new, 0 in base |
| Published files | 42 in both; only `index.html` and `manifest.json` differ; in the manifest only the `index.html` entry changed, no other key |
| Section size | 482,639 bytes (base) to 482,812 (new) = +173 bytes (168 characters, plus 4 extra bytes for the two typographic quotes in UTF-8, plus one space) |
| Dose scan (`ADV-476/dose_scan.py <dir> --reviewed ADV-476/reviewed_nondosing.txt`) | base and new: **0 unreviewed**, 5 reviewed non-dosing, 42 files. Note for ADV: without `--reviewed` the scanner prints 5 contexts, identical on base and new (a cell concentration, an animal body-mass range, the words "no dose, no score", two tissue levels), none of them a drug amount; the new sentence adds no number |
| Whole-section comparison of ADV-540's figure | the 0 in ADV-540's result was stated as the baseline's; I ran the scan and reproduce it only with the reviewed list |

## Tests (final line of each)
- `test_repurposing_compound_analyses.py`: `Ran 9 tests ... OK` (8 before, plus this one)
- `repurposing_view.py check`: `view is current (full, it)` and `view is current (shareable, en)`
- `repurposing_shareable_package.py --check`: `package is current`
- `test_repurposing_view.py` (complete): `Ran 241 tests in 908.113s` then `OK`

## Not asserted
- That a reader now understands "parked" the way the register means it: the sentence is ADV's wording ("means" is ADV's choice, recorded in the assignment) and no reader was tested.
- The hash applies to `main` with nothing else changing the section by deploy time; other windows land card edits in parallel (recompute with `ADV-527/section_check.py` against the previous build and compare card by card).

## Validation rule
- **Decision named:** whether the glossary sentence ships, and the expected live section hash of the next deploy.
- **Minimum useful result:** the sentence in the generator with a failing-before test, 242 cards, 0 cards changed, only the method paragraph differing, hash `e5637cb1…bce` reproduced.
- **GO action:** land this branch; after the Pages deploy compare the live section hash with `e5637cb14960…bce` (or recompute if `main` has moved) and read the method paragraph at the head of "All compound analyses".
- **NO-GO consequence:** the word "parked" keeps two readings on the 64 cards that print the Decision box; the expected hash stays `0bd121f5…8f1`.
- **Inconclusive use:** none for the build; the language statement holds for this generator and date (2026-12-05) and fails if a translation table for method sentences is later added.

Cost (`session_model_census.py --json --dir` on this window's project folder, taken before landing): 64 turns, claude-sonnet-5-5 all turns, effort high, birth context 32,465, peak context 91,148, cache read 4,194,615, cache creation 80,442, output 23,227 tokens; no delegate, no spend.
