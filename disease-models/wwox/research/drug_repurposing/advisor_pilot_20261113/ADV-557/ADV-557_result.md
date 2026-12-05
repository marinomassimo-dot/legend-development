# ADV-557 result (SCI window, 2026-12-05): mass-per-volume and mass-per-mass unit scan of the built Compound Analyses section

Recipient: ADV. Method: SCI. No delegate, no mandate bound, no outside contact, SCI_CODEX not contacted, no card edited. Cost (model census, own project folder): 54 turns, all claude-sonnet-5-5 (no model change), effort high; peak context 135k, cache read 4.39M tokens, cache creation 125k, output 47.8k (measured before this line was written; no delegate). Predictions fixed before the first build: [`ADV-557_predictions.md`](ADV-557_predictions.md).

## Headline

**Zero hits in the Compound Analyses section (242 cards) and zero in the two card-text sources the generator reads. The page is still free of dosing statements, now also for mass-per-volume and mass-per-mass units.** No card is edited; the section hash is unchanged (`59f1433bfaca…faefa361`, 485,404 bytes, 242 cards; base and a rebuild of this branch are identical: [`LOG_section_check_base_vs_rebuilt.txt`](LOG_section_check_base_vs_rebuilt.txt)). The expected-hash question of the assignment therefore has the answer "no change".

Outside the section, in the rest of the publication package (42 files, including 29 report PDFs), the scan finds **one in-vitro bath concentration in mass-per-volume units spelled out in words** (class 2, LISTED, not removed, operator decision open) and one assay-normalisation phrase (per milligram of lysate, no drug amount). No dosing hit anywhere in the package.

## What was scanned (read-only; every printed context masks digits as `#`)

| Layer | What | Result |
|---|---|---|
| Built section | `index.html` section `compound-analyses`, 242 cards, text and embedded script data inside the section; built from main 8fd0b7a12 with `repurposing_view.py package --pages-out` into an empty directory (ADV-555 included; ADV-556 had not landed when this window merged and rebuilt, see Residual) | 0 sentences with a unit |
| Rest of the package | the other 41 files and `index.html` outside the section, PDFs through `pdftotext` | 2 sentences (both in-vitro/assay, below) |
| Card-text sources | `continuous_compounds/README.md` and `cycle_20261123/README.md` (the only files `repurposing_compound_analyses.py` reads for card text; per-compound READMEs only supply the "Full dossier" link) | 0 |
| Linked dossiers (read only, Codex-owned) | 186 per-compound `README.md` | 168 sentences with a unit; none reaches a card |
| Whole `continuous_compounds/` tree (informational) | 2,240 text files | 682 sentences with a unit |

Independent check of the scanner (it found nothing in the section, so a blind scanner had to be ruled out): a loose grep over the section text and script data for `mg`, `µg`, `μg`, `ng`, `pg`, `mcg`, `ug`, `kg`, `mL`, `gram*`, `ppm`, `ppb`, `/mL`, `/L`, `per gram`, `per milli*` returned only "programme" (4 times) before the section's own text; over the whole package, with style and script removed, it returned "per million" (counts per million), "gramicidin" and one PET unit in a report PDF (micromoles per grams per minute, a molar rate, already reviewed in ADV-476). The scanner passes 15 synthetic positive strings and 6 negative ones ([`test_mass_unit_patterns.py`](test_mass_unit_patterns.py), [`LOG_test.txt`](LOG_test.txt)); the same test run against the pre-ADV-557 `dose_scan.py` fails ("find_mass_unit_hits is missing"), and the older `find_hits` is blind to a bare ng/mL, µg/mL and mg/L string (the gap this closes: its `amount_any` excludes anything followed by /L, /mL or /dL by design and does not list ng, pg or fg at all; a figure in µg/g or mg/g would already have been reported by it, so the true gap is the per-volume family and the ng, pg and fg units).

## The two package hits outside the section (class 2 and an assay phrase)

| # | Where | Kind | Class | Source |
|---|---|---|---|---|
| 1 | lead card E02 (stiripentol, LDH inhibition), embedded card data in `index.html` outside the section | "lower oxalate output in HepG2 cells at [low] to [high] micrograms per millilitre" inside a sentence that already lists other in-vitro figures in molar units (cell-level readings of cited papers, used there to say they do not establish LDH engagement) | **class 2, in-vitro bath concentration** (cultured cells, replicate unit not stated in the sentence); LISTED, not removed; operator decision open | `cards/E02_ldh_inhibition.card.json`, `cards/E02_ldh_inhibition.packet.json`, `join/cards.json`; delivery script `brainstorm_20261116/it25_queue_20261125/edits_it25.py` |
| 2 | lead-card prose, "Activity is per milligram of lysate or a live-cell probe, not per molecule" | assay normalisation, no number, no drug amount | not an amount; reviewed non-dosing | embedded card data |

Hit 1 is the same kind as the 42 class 2 figures counted by ADV-550, but in a unit family the molar scans could not see; it brings the in-vitro figure count to at least 43 on the page. It carries no source identifier inside its own clause (the paper behind the HepG2 figure is not named there); that is reported, not repaired in this round, as the assignment says for measured-level hits, and it is a bath figure, not a measured level in a subject.

## Classification totals required by the assignment

| Class | Section | Rest of package | Card-text sources |
|---|---|---|---|
| Measured level in a subject (allowed, identifier needed in the sentence) | 0 (so none without an identifier) | 0 | 0 |
| In-vitro bath or medium concentration (class 2; list) | 0 | 1 (hit 1) | 0 |
| Amount given, administered or fed (dosing; forbidden) | **0** | **0** | **0** |

Zero dosing hits: **no card source edited, no KIND B applied, no dated note written.**

## Dossier layer (read only; reported for ADV, not touched)

The per-compound dossiers that cards link to as "Full dossier" are Codex-owned and were read, not edited, and nothing in them reaches a card (the section scan is the proof). Of their 168 mass-unit sentences, a hand read (trimmed windows around each unit) of the 32 the scanner flagged DOSING (administration words such as oral, dose, IV in the sentence) and of the 53 UNCLEAR or weak ones found these:

- **Measured levels in people or animals, the large majority** (plasma, serum, CSF, whole blood, brain homogenate, tissue): about 80 of the 168 sentences. This is the allowed class on a page; 128 of the 156 numeric dossier sentences carry no identifier inside the sentence itself (it is usually in a table row or link beside it, which a sentence-level check does not see), so a dossier-level pass would have to read the neighbouring cell, not the sentence alone.
- **Dose-like (six sentences in five dossiers; the older `amount_any` pattern already reports the ones with a number before mg, µg or g):** (a) oxaloacetate, an amount per ### g given IV in a "dose comparison" (a mass-per-mass dose in disguise); (b) oxaloacetate, a "### mg group" label beside a pre-dose ng/mL level (a dose group named by its amount); (c) calcitriol, capsule strengths in µg and an oral solution strength in µg/mL (product strength); (d) darigabat and roflumilast, amounts per kg in animal assays (reported by `amount_any`), and nalfurafine, a tested subcutaneous range per kg in mice (reported by the strict `per_body_weight` pattern).
- **Label reference interval** (phenytoin, a serum reference range from the oral label) and **assay bath or reagent concentrations** (acetylcysteine in a cell medium, d-biotin and ursolic acid in culture, a selenite supplier concentrate): in-vitro or reference figures, not amounts given.

The dossier layer is outside this assignment's repair rule (card sources) and outside the Codex read-only rule; the list is here so ADV can decide whether a dossier-level pass belongs to a window that owns them. The masked sentence list is in [`LOG_scan_dossiers_readonly.txt`](LOG_scan_dossiers_readonly.txt).

## Predictions scored

| # | Prediction | Result |
|---|---|---|
| 1 | 3 to 15 section hits | **miss**: 0 (the page is cleaner than predicted) |
| 2 | 0 dosing hits in the section (about 70%) | **hit** |
| 3 | at least one measured-level hit without an identifier | **miss**: no measured level in mass units on the page at all |
| 4 | 1 to 6 bath hits | hit, but outside the section: 1 (plus 1 assay phrase), in embedded lead-card data |
| 5 | tens to hundreds in sources and dossiers | hit: 168 dossier sentences, 682 in the whole tree; 0 in the two card-text sources |

E1 (measured levels only) was favoured and is confirmed in a stronger form: after ADV-550 removed the molar measured levels and ADV-476 removed the per-kg amounts, the card text carries no mass-per-volume or mass-per-mass unit at all. E2 (dose in disguise) found no instance on the page; its counterexample (every hit has a sample or bath word and no administration verb) holds for all three package-level hits. The one place the prediction was wrong in kind is where the hit sat: not in a card of the section but in embedded lead-card data outside it, which the section-only scan would have missed.

## What changed (files)

- New scanner [`mass_unit_scan.py`](mass_unit_scan.py) (modes `section`, `outside`, `sources`, `dossiers`, `tree`; masked output; reads the unit patterns from `dose_scan.py`, one definition).
- [`../ADV-476/dose_scan.py`](../ADV-476/dose_scan.py): a clearly separate `MASS_UNIT_PATTERNS` and `find_mass_unit_hits()`, and an opt-in `--mass-units` flag with its own totals; `find_hits()` and the dosing totals are unchanged (a run on the rebuilt package still prints 0 unreviewed dosing hits, 5 reviewed).
- [`../ADV-476/reviewed_nondosing.txt`](../ADV-476/reviewed_nondosing.txt): two reviewed contexts appended (items 6 and 7: the HepG2 bath clause and the lysate phrase), so the mass-unit pass reports 0 unreviewed.
- Logs (masked): `LOG_scan_section.txt`, `LOG_scan_outside_section.txt`, `LOG_scan_card_sources.txt`, `LOG_scan_dossiers_readonly.txt`, `LOG_scan_tree_counts_readonly.txt`, `LOG_dose_scan_mass_units.txt`, `LOG_test.txt`, `LOG_section_check_base_vs_rebuilt.txt`.

No dose, regimen, exposure figure or amount of any drug appears in this folder: every context is masked and the prose above names kinds, not values.

## Residual and validation rule

- **Decision named:** whether the page can still be called free of dosing statements. **Answer: yes**, for mass-per-volume and mass-per-mass units as well as for the molar and per-kg patterns, on the section and on the whole package.
- **Minimum useful result:** reached (a scanner with a test, and a measured zero).
- **GO action:** none required on the page. For ADV: run `dose_scan.py <pages> --reviewed reviewed_nondosing.txt --mass-units` in the build check of any future card-text edit; optionally rule on hit 1 (class 2 figure, with the other 42) and on whether the dossier-level dose-like sentences listed above belong to a dossier pass.
- **NO-GO consequence:** none; nothing was edited.
- **Inconclusive use:** not applicable; the zero is backed by a second, independent grep and a passing positive-control test.
- **ADV-556** had not landed on main when this window finished; after it lands, one `dose_scan.py ... --mass-units` run on the new build is enough (the scanner needs no change).
- Not covered: units written only in a language other than English in the translated view pages (the Pages package is English only), and units of activity (IU, units per mL), which are not mass.
