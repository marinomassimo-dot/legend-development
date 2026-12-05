# ADV-490 result · limited, conditional diranersen card (Tau/GSK-3 strand)

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv490`, 2026-12-05. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug appears in this file, the dossier, the register row or the card; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; the held ADV-407 worktree was not read; no outside contact.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 55 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,542, peak context 135,042, cache read 5,241,332, output 34,794. No delegate was used.

## Headline

The card exists in the repository and renders in a local Pages build: **242 cards** (241 + `diranersen`), group **"Assessment available"** (not "Targeted comparison"), no other card changed, no dosing or concentration figure introduced. Nothing is live: the live page changes only after the content is on `main` and the deploy (ADV-464 Part B) is re-run.

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`, UTF-8 bytes) | Bytes |
|---|---:|---|---:|
| Landed `main` 7db1c9466, built here from a `git archive` copy | 241 | `fbce4aea457dfa2988018e03cea7800a2ff71fc8e230bb73635b28752ed96735` | 454,018 |
| This branch (one dossier, one register row) | 242 | `c5a5e70e1ee5580cc60db8850603f7e25f9cb8948d9756b3ad5299c8af6318a2` | 456,497 |

Added card id: `diranersen`. Removed: none. Changed card bodies among the 241: none (`ADV-490/LOG_section_check_base_vs_new.txt`, script `ADV-464/section_check.py`). The 241-card hash differs from the `1531c6e7…` recorded in ADV-464 because `main` has moved since that build; the comparison that matters here is base of the landed `main` against this branch, both built the same way. Expected live hash after landing and deploy: the second row, provided `main` has not changed the compound register since 7db1c9466.

## Predictions against what was observed (file `ADV-490/PREDICTIONS_before_build.md`, fixed before any build)

| Prediction | Observed |
|---|---|
| E1: a folder README plus ONE comparison row gives group "Assessment available", 242 cards, +1, nothing else changed | **Confirmed**, all four |
| E2: only a checkpoint sentence that matches the generator's `RETAINED_COMPARISON` regex would give "Targeted comparison" | Confirmed by regex check, no edit (`LOG_group_regex_check.txt`): any clause that begins "Retain ..." or "Keep ..." and "Stays a ... comparator" give "Targeted comparison"; "Stays a ... control" and a plain "Limited, conditional ... control" do not |
| None of the four narrowings is forced by the generator | **Confirmed**: the generator copies the row's cells; the four narrowings are carried by cell wording (below) |
| No neighbour row conflicts; near-conflict with the lithium row ("a signal in WWOX-null cortical neurons ... not shown") | **Confirmed, no conflict**: card says hemisphere sections, no neuron resolution, and points to the lithium card; same Wang panels (Fig. 1d, Fig. 4b) as lithium; no neighbour row states that Tau reduction was tested in a WWOX model |
| Dose scan: 0 unreviewed dosing hits | **Confirmed** (below) |
| `repurposing_view.py check` passes without regenerating the view trio | **Confirmed**, exit 0 |

**Group, stated plainly (clause c).** With the one register row authorised, the generator assigns **"Assessment available"**. ADV-485 expected the "GSK3–Tau comparison group"; that would need a checkpoint entry (a second edit, not authorised here) with a clause that begins "Retain" or "Keep", or "Stays a ... comparator". "Assessment available" fits a limited, conditional card better: it carries no comparison endorsement. If ADV prefers the other group, the one-sentence change is a checkpoint entry, not a rewrite of the row.

## The four narrowings, where each sits (rendered card text: `ADV-490/RENDERED_CARD_diranersen.txt`)

1. iPSC depletion: row cell "What is still uncertain": "marked, dose-dependent by MAPT allele number, and not complete" (the added gloss prevents a reader taking "dose" as a drug amount). Dossier: Ng row with the non-canonical Tau band (Exon 4 panel) and the faint 0N3R band (Exon 1 clone 1).
2. Dravet comparator: "against a non-targeting ASO" in the row; the dossier row names it in bold and notes that the cohort denominators are in an unread supplement.
3. CSF figures: row and dossier say change from baseline in open-label extension subgroups, not placebo-adjusted, CSF not tissue.
4. Clinical-programme sentence: left out of the card's "why"; in the row only as "Later-phase programme status is unverified at source"; in the dossier as "unverified at source here: two sponsor pages returned HTTP 403 on 2026-12-05, no primary page was read". No secondary-source dating is carried.

One narrowing beyond the four, found by reading the primary records: **the Tau-reduction results are not results for diranersen.** Shao, DeVos, Moseley and Ng use a mouse Mapt-targeting ASO, a Tau ASO, a constitutive knockout and a human iPSC knockout; only Mummery is the compound. The row and the dossier decision say so.

## What entered, what did not (rule b)

- **Entered (19 REPRODUCES rows, as primary-record observations):** Chang Fig. 5D text and caption; Wang Fig. 1d–e and Fig. 4a–c; Shao P10 cohort and genetic arm; DeVos Figs. 6–7 with the exclusion rule; Moseley Figs. 1A, 2A, 2B, 2C, the group-size mismatch and the printed-count arithmetic; Ng Fig. 3A replicate structure and direction; Mummery randomization and the two Fig. 3c CSF changes. The Moseley Fisher p values were recomputed here from the printed counts with a standard-library script (`ADV-490/fisher_printed_counts.py`, log beside it): 3.49e-06, 0.00885, 1.0 and differences −47.08, −31.65, −0.99 points, which agree with the review's values.
- **Entered narrowed (the PARTLY row):** Ng near-complete → marked, dose-dependent, not complete.
- **Not entered, listed in the dossier as open with the missing access (5 rows):** Chang Fig. 5D printed p value (image, reCAPTCHA page); Shao fig. S3 denominators (supplement not acquired); Moseley seizure-duration means (image); Ng firing means (image); the sponsor update (HTTP 403 on two sponsor pages). The challenge and 403 pages are recorded as results and were not worked around.
- **Reproduced but deliberately not entered (one):** the MAPT RNA row, arithmetic on a private table whose raw GEO series were not re-derived; rule (a) forbids using the private round, and no primary record is read for it.
- **Not written anywhere:** any figure-read value, any p value printed only in a panel, any dose, schedule or exposure (the trial paper prints dose groups and cumulative amounts: none carried), the November clinical sentence, any efficacy, availability or recommendation wording.

## Checks before writing "not held" or "new" (roadmap clauses 1 to 5, applied)

- Duplicate by content (clause 1): strings `diranersen`, `BIIB080`, `IONIS-MAPTRx`, `MAPTRx`, whole tracked tree at 7db1c9466, 2026-12-05: only the research portfolio, ADV-464 and ADV-485 files and the ADV-486/490 assignments name it; no folder, row or card. PMID, PMC id and DOI of all seven records resolved and written in `PREDICTIONS_before_build.md`. In the dossier the PMID sits beside every DOI.
- Neighbour rows (clause 5, absence sentences): the card says "Tau reduction is not shown in any WWOX model in the records read". Corpus: `continuous_compounds/README.md` rows and checkpoint text for lithium, tideglusib, felodipine, sodium selenate (grep on Tau reduction/lowering/knockdown, 2026-12-05, no hit that states a test in a WWOX model); the seven records. This is an "in the records read" statement, not a census of the literature; a second reader has not been used, and the intervention census (`analysis/downstream_wwox_independent_rescue_census_20260921.md`) was not re-read in this window.
- Dose scan (`ADV-476/dose_scan.py --tree`): base and new package differ only in card count (241 → 242); with the ADV-476 reviewed list, **0 unreviewed dosing hits**, 5 reviewed non-dosing hits, none in the diranersen card (`LOG_dose_scan_new_package.txt`). A manual grep of the dossier and row for mass, volume, molar and "per kg" patterns found only the word "dose" in "dose-dependent" and "last dose", no figure.
- `repurposing_view.py check` exit 0 (full/it and shareable/en current); `test_repurposing_compound_analyses.py` OK; `scripts/public_release_gate.py` exit 0 (REVIEW notices only, in files this change does not touch).
- Auto-mode classifier: no Write was refused in this window. Two Bash calls were refused by the worktree-isolation checker as "too complex to verify" (a compound command and one with a heredoc); each was split into plain commands and re-run, nothing was worked around.

## Files

`continuous_compounds/diranersen/README.md` (new dossier); one new row in `continuous_compounds/README.md` (comparison table, after the btx_a51 row, strand "Developmental signalling", investigation INV-09; no other row, no GSK-3 file edited); `advisor_pilot_20261113/ADV-490/` (`PREDICTIONS_before_build.md`, `LOG_section_check_base_vs_new.txt`, `RENDERED_CARD_diranersen.txt`, `LOG_dose_scan_new_package.txt`, `LOG_group_regex_check.txt`, `group_regex_check.py`, `fisher_printed_counts.py`, `LOG_fisher_printed_counts.txt`, `card_text.py`).

**Coordination with the ADV-364 window:** the new row is a single inserted line at the end of the comparison table; the tideglusib and lithium rows, the checkpoint entries and every GSK-3 file are untouched, so a rebase onto their landing should be mechanical.

## Validation rule

- **Decision named:** whether the founder page gains a diranersen card with its limits now.
- **Minimum useful result:** a rendered card with the four narrowed wordings, group stated, count 242, nothing else changed, no dose figure. **Met.**
- **GO action:** deploy re-run after landing (ADV-464 Part B); then open `#analysis-diranersen` on the live page and compare the section hash with the second row above.
- **NO-GO consequence:** nothing changes; the review stays unpublished and the page keeps 241 cards.
- **Inconclusive use:** the card states what was read, not what is true of Tau reduction in WWOX loss; five rows are open. The 19-of-25 count is not a rate for other rounds.

## Next command

For the ADV host: decide whether the card should sit in "Targeted comparison" (needs one checkpoint sentence, otherwise leave as is), then the Part B deploy after the landing. Rebuild locally: `python3 framework/scripts/repurposing_view.py package --pages-out <empty dir>`, then `python3 -I disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/ADV-464/section_check.py <base build> <new build>`.
