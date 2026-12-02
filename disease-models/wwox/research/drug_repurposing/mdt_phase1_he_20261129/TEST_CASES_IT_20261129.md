# MDT five-case test: the cases and where arm A is (IT, 2026-11-29, ADV-344)

Hypothesis level; research support, nothing here is medical advice. Questions and reading rules: `TEST_QUESTIONS_IT_20261129.md`. Choice rule: `draw_cases_it.py` (committed before its first run); full table: `fifth_case_draw.tsv`, seed and result: `fifth_case_draw_result.txt` (the two were one file at the first run; the release suites require a plain table, and the rerun after the split drew the same cases). IT opened no dossier of the drawn compound.

## Cases

Arm A is the material as of commit `c10e7dc9e` (`git show c10e7dc9e:<path>`). All paths are under `disease-models/wwox/research/drug_repurposing/`.

| # | Case | Role | Where A starts | A' |
|---|---|---|---|---|
| 1 | ethosuximide | reference | `ethosuximide_*_20261123/`, `fig7_quant_ethosuximide_lithium_sci_20261115/`, decision dossier OPP-03, cards `cards/H01`, `cards_early/EB-ETX-01` | no |
| 2 | perampanel | reference | `perampanel_2026112*/`, `perampanel_*_20261123/` | no |
| 3 | lithium | reference (higher preclinical maturity) | card `cards/G01_lithium_gsk3`, `fig7_quant_ethosuximide_lithium_sci_20261115/`, decision dossier OPP-04 | yes |
| 4 | oxcarbazepine | negative control, drawn between oxcarbazepine and rufinamide | `continuous_compounds/oxcarbazepine/` | yes |
| 5 | nicotinamide riboside | parked compound drawn from stratum development / missing WWOX measurement (4 compounds; 220 in the population; fallback order: d_galactose, miglustat, nicotinamide) | `continuous_compounds/nicotinamide_riboside/` | yes |

For every case A also holds its rows in `continuous_compounds/README.md`, its rows in `research_portfolio.tsv` and the analyses these link. The paths above are starting points, not a closed list.

## Notes on the rule

* Excluded from the draw: the four other cases and the compounds already carrying a decision dossier. 224 of 235 checkpoint entries park or defer.
* The strata come from keyword rules on the checkpoint entry. They are coarse and were not checked entry by entry; they only spread the draw.
* No veto on a drawn compound. The only replacements allowed are a missing folder or no WWOX premise at all, then the next in the fallback order, with the reason written here.

## Producing the cases (SCI)

One producer and one verifier per the questions file; B and A' do not see each other; reading exclusions as stated there (this file's case table is allowed). One delegate at a time, `legend-delegate`, model and effort stated in the brief and read back afterwards. New folders only; the existing dossiers and the SCI_CODEX register and lane are not edited. Tokens recorded per arm.
