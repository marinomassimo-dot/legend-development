# ADV-436 result: per-molecule WWOX function readouts, paired with three variant classes (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, concentration or amount of any drug, vector or plasmid.

**Header.** Order `assignments/ADV-436.md` (main 0c45b4d25). No mandate bound; no outside contact; no spend; no Codex dossier opened; the held ADV-407 worktree not read. Predictions: `PREDICTIONS_ADV436_FIXED_BEFORE_THE_SEARCH.md` (written after reading the first sections of three held census files, as that file states). Measured cost (`session_model_census.py --json --dir` on this window's project folder, before the last edits): 67 turns, claude-sonnet-5-5, effort read back high, peak context about 195k, output about 47.6k tokens, cache read about 6.9M tokens; plus one delegate (legend-delegate, sonnet, effort asked medium, no readback; harness-reported 57.1k tokens, 4 tool uses, 112 s). Depth: PubMed abstracts and metadata, plus held-file quotations; **no full text opened in this window**.

## Deliverables

| File | What |
|---|---|
| `MAP_FUNCTION_READOUTS_ADV436_SCI_20261204.md` | the map: 12 readouts with system, species, unit, range, depressor, controls, failures, depth, locator; the three-class pairing; search record; absence sentences; validation rule (section 8) |
| `PREDICTIONS_ADV436_FIXED_BEFORE_THE_SEARCH.md` | predictions |
| `delegate_blind_input/`, `delegate_blind_output/BLIND_READ_REPORT.md` | the blind reader's input (map minus its predictions table, plus cited held lines) and report, verbatim |

## Answer first

1. **Duplicate check by content: the ADV host's premise is superseded.** A survey of WWOX function readouts exists in six held files (2026-09-20 to 22). It was not found by RESULT-header grep. The map therefore adds the pairing with the three classes and the in-trans comparator, one new row (PMID 32185845, a quantitative WW1 phospho-Tyr33 affinity study held only as a pointer), a window re-census and the validation rule, and does not rebuild the inventory.
2. **No readout was found that meets the in-trans, per-molecule comparator** (absence sentence with strings in map section 5). The nearest: dn-WOX1/Y33R (a depressor candidate, not quantified, Fig 4B does not isolate the endogenous pool), the GSK3-beta/Tau kinase-inhibition assay with a binding-dead control (recombinant, in cis, never on a disease allele), WW1 partner binding (never in trans).
3. **The dominant-negative brief can return GO, but only on an engagement readout** (WW1 partner engagement of the tagged wild-type copy per total tag A; E2, the SDR-region partner or kinase readout, is not qualifiable today), only for P47T and the WW1-access question of G372R, and only after qualification (reduction series, dead control, depressor V3b). Q230P: Tier 1 only. Until qualification passes the brief stays NO-GO-capable only. The brief should say "equivalence of partner engagement", never "function intact".
4. **New literature since 2026-09-22:** 9 PubMed records entered in the window; none reports a function readout of a patient-class missense.

## Predictions scored

Seven of seven held in kind (table in the map, section 2); prediction 6 was sharpened (GO scope limited to engagement), prediction 4 refined (dn-WOX1 is the trans candidate, Y33R is in cis), prediction 7 held (the reader found more than three problems).

## Blind reader adjudication

Verdict: accept with changes. Each point, adjudicated:

| Reader point | Label | Action |
|---|---|---|
| dn-WOX1 "in trans on the endogenous pool" rests on a background sentence; Fig 4B is a co-transfection with a tagged WW fragment | CONFIRMED | wording corrected in answer 1(i), 4 and row R3 |
| "about 100 cells per panel" not in the legend | CONFIRMED | quoted as the legend words; "5" not an n |
| R4 "graded", 1.00 to 0.07 duplicated in the competitor row; normalisation of 1.00 unknown | CONFIRMED | reworded as ratio readout; panel and normalisation stated as not located |
| Y293F "SDR-dead" has no catalytic assay behind it | CONFIRMED | "designed catalysis-abolishing substitution; no assay" |
| GST-SDR non-binding is expected by construction | CONFIRMED | stated |
| P282A "SDR span" is arithmetic | CONFIRMED | stated in R5 and the build list |
| R8 absences are facts about the abstract | CONFIRMED | reworded |
| R9 "none run on a disease allele" wider than the line | CONFIRMED | scoped |
| denominator is total tag A, not folded monomer | CONFIRMED | stated in answer 2 and the rule |
| answer 1 states the absence as fact | CONFIRMED | hedged; absence sentence kept |
| validation rule can GO without discriminating; M undefined; ratios; E2 unbuilt; class-specific; cross-gel | PARTLY | the brief already holds the equivalence rule (GO needs an interval above M), the four ratios, the margin, the reduction series and V3b; the map now cites them, makes GO class-specific, states E2 unqualifiable and keeps a declared limit (a depressor shows sensitivity, not mechanism). The cross-gel point is covered by the brief's within-gel rule |
| section numbering gap | NOT A DEFECT in the file (the blind copy omitted section 2 on purpose) | none |
| "replacement-reach" misread as therapeutic | WORDING, kept (the brief's own term); the map states it is a research claim | none |
| rows R1, R2, R10, R12 not checkable | accepted: they are labelled ABS or held pointer | none |

The corrected map was **not** re-read by a second reader (one delegate allowed).

## Limits

Abstract depth only; dynamic ranges almost all unreported; R4 ratios repository-held; PubMed only (preprints, theses and supplements not searched); two invalid queries recorded as invalid, not as negatives; every reagent's obtainability UNCONFIRMED.
