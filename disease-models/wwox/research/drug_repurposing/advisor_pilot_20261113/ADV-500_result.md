# ADV-500 result · reviewed fingolimod, stiripentol and relutrigine round claims integrated into the three cards

Date 2026-12-05. Window: SCI (fresh, no mandate bound, ACTOR_ID orchestrator by stated assumption), own worktree branch `worktree-sci-adv500`. Recipient: ADV. Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in any file of this increment. No delegate, no outside contact beyond PubMed, PMC, the public trial registry and GEO files already held, SCI_CODEX not contacted, ADV-407 not read, private round reports read only and not quoted. No write was refused by the classifier in this window.

| Header | |
|---|---|
| Outcome | checked: each entered sentence against its primary source (open full text for 15 of 16 sources, abstract for Gu, registry API for two trials); confirmed: every entered row reproduces, none failed; changed: three dated notes, the three register cells, no frozen file; recomputed: own arithmetic (`arithmetic_recheck.py`), own recompute of the three GEO contrasts (`recompute_bulk_contrasts.py`), own pair-count check of a printed correlation (`correlation_unit_check.py`) |
| Build | `repurposing_shareable_package.py --pages-out` on the merged tip 6cdca0289 (contains landed `main` fd534ad01 and the perampanel landing) before and after the edit, 42 files, exit 0 |
| Live | **Nothing is live.** The deploy by the Actions-authorized role is next. |

## Duplicate check by content (corpus tracked `disease-models/`, `framework/`, `analysis/`, `governance/` at 6cdca0289)

By PMID, PMC id and DOI of all papers and by surname and topic words. **No paper was held.** Three claims were **already present as data and were stopped, not re-entered:** the WWOX contrasts of SLC16A7 (in `fenofibrate/native_bulk.tsv` and `acetoacetate/native_bulk.tsv`), ATF4 (`tudca/contrasts.tsv`, `l_lysine/expression.tsv`), LDHA and LDHB (`stiripentol/expression.tsv`), in all three preparations, with the same values to three decimals as my independent recompute. The registry status, results flag, age range and enrolment of both relutrigine trials are in `relutrigine/registry_checkpoint.tsv`; only dates and outcomes were entered. **My first search truncated its file list after four hits and missed the SLC16A7 tables; the full search found them** (a by-content check must list every hit, not the first few).

## Predictions (`ADV-500/PREDICTIONS_before_edit.md`, fixed before any source re-read or edit)

| Prediction | Outcome |
|---|---|
| P1 0 to 2 entered rows already present | **Refuted on count:** three expression rows (one per preparation) of the stiripentol round were already held in other folders; plus the registry fields partly. Stopped, cross-referenced. |
| P2 0 to 2 rows not re-verifiable | **Confirmed at 0 for entered rows**; the three not-checkable rows and the not-tested row of ADV-496 are listed as open (the figure-only time window and the data-availability row for stiripentol, the slide rows for relutrigine; SEC and sponsor hosts HTTP 403, route stopped, no contact sent). |
| P3 rebuilt row counts within 2 of 19 / 9 / 5 | **Differs**: fingolimod 16 rows (some merged), stiripentol 7 (3 expression rows stopped as held), relutrigine 5. Correspondence is by content; the ADV-496 row table was never persisted. |
| P4 each card addition about 1,500 characters, unclipped | **Confirmed**: 1,509, 1,451 and 1,390 characters added; each card prints whole to its last added word (fingolimod was first 1,601 and was trimmed). |
| P5 242 cards, exactly three change | **Confirmed**: added none, removed none, changed `fingolimod`, `stiripentol`, `relutrigine`. |
| P6 no dosing hit | **Confirmed** after one false trigger (figure-panel labels "4G" and "5G" read as grams; relabelled). |
| P7 frozen files byte-identical | **Confirmed**: only `README.md` (3 lines) is modified; no pretest, dossier or `sada_ldh_precedent_p2a_20261026.md` touched. |
| P8 at most two wordings narrowed beyond ADV-496 | **Confirmed at three small ones**: the Kalecky preprint says four weeks in Methods and two months in its figure legend; the Kartalou cohort is treated from 5 to 6 months but cut at 6 to 7; the Descalzi legend lists arm counts without naming the arm of each count. All carried as printed. |

## Corrections and carried limits (from the source re-read)

1. **Stiripentol date relation (as assigned):** the Ashley PubMed record is 2026-04-25 (received 2025-12-22, accepted 2026-04-16), six months before the 2026-10-26 negative. The lactate half is superseded, the LDH-activity half stands. The ADV host appends the dated update line on that file; I did not edit it. Strings for that line: PMID 42035056, PMC13267632, DOI 10.1186/s12974-026-03825-z; corpus `disease-models`, `framework`, `analysis`, `governance`; date 2026-12-05.
2. **Correlation panel:** its printed significance needs at least 39 independent pairs (own exact-null computation) against 5 animals per group; neither the p-value nor r is written in any file.
3. **Two comparators for the Patnaik fractions** (authors: treated mutant against vehicle wild type, "complete"; round: vehicle deficit closed, 85% or 76% for intersections depending on whether the wild-type change is subtracted) and the TrkB-Fc "completely prevented" against a remaining increment of 34% (own arithmetic) are both kept.
4. **The omitted Rett association** (CSF BDNF with all clinical scores, below mass-spectrometry detection, n = 4 complete CSF series) is entered as a limit.
5. **Held-versus-new for the stiripentol expression row:** the only new content of that round row is the LDHA/LDHB ratio arithmetic (positive in organoids and hippocampus, unstable in cortex) and the proposal of a lactate-flux comparison, stated as a fact with its limit, not as a change of the card.

## Measured

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: merged tip 6cdca0289 (equals the landed-main value reported in ADV-497) | 242 | `7f081f7d8e531c066f1558dc8a011fb64272c30c007f290e5a21013a26f9f677` | 465,465 |
| New: that tip plus this edit | 242 | `66f566d065607691e6bc564610053ca121bdd8d003cb65be3c6d252e6138ecf5` | 470,396 |

Added: none. Removed: none. Changed: `fingolimod` (card text 1,196 to 2,705 characters, +1,509), `stiripentol` (604 to 2,055, +1,451), `relutrigine` (891 to 2,281, +1,390), removed 0 in each. Logs: `ADV-500/LOG_section_check_base_vs_new.txt`, `LOG_no_dosing_check.txt` (added card text and the three notes: no digit-plus-unit hit, no dosing word beyond the notes' own disclaimer line; PASS), `LOG_dose_scan_base_build.txt` and `LOG_dose_scan_new_build.txt` (ADV-476 `dose_scan.py`: 5 unreviewed hits in both builds, all outside the three cards, none new), `LOG_arithmetic_recheck.txt`. Local checks: `repurposing_view.py check` exit 0. **If `main` has moved when this lands, recompute with `ADV-464/section_check.py` against a fresh base; the expected live hash holds only if `main` is exactly the commit named in the landing message.**

## Limits

- The pretest-style frozen notes were left alone; the three cards carry a link to the dated note, which sits in the register cell the generator reads.
- Fingolimod and relutrigine cells are the one cell each; stiripentol's cell likewise. No comparison row was touched.
- Gu is at abstract depth; Kartalou's supplementary BDNF panel was not read (main text only); the Ashley figure image was not read.
- Rows carry the depth of this window's re-read; no read receipt was made.

## Cost

`session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv500` before this line: 114 turns, model claude-sonnet-5-5 only, effort high, birth context 32,423, peak context 283,320, cache creation 272,614, cache read 19,029,197, output 75,646. No delegate.

## Validation rule (research decision)

- **Decision named:** whether the fingolimod, stiripentol and relutrigine cards carry the independently reviewed round claims with their limits before the next deploy; which section hash to expect.
- **Minimum useful result:** the reviewed rows entered at their reviewed depth (minus the held expression rows), closed-route rows listed as open, only the three cards changed, no dosing or concentration figure added, a new hash. Met locally.
- **GO action:** deploy `main` after this lands; compare the live section hash with `66f566d0…ecf5` (or the recomputed value if `main` has moved) and open `#analysis-fingolimod`, `#analysis-stiripentol` and `#analysis-relutrigine`; append the dated update line on the stiripentol negative with the strings above.
- **NO-GO consequence:** a live hash equal to the base `7f081f7d…f677` after a deploy of the landed `main` is a publishing failure; a different hash caused by other landed lines does not invalidate the integration.
- **Inconclusive use:** compare the three articles only. Abstract-level rows state what an abstract says, not a verified result.

## Files

`advisor_pilot_20261113/ADV-500_result.md`, `ADV-500/PREDICTIONS_before_edit.md`, `ADV-500/arithmetic_recheck.py`, `ADV-500/recompute_bulk_contrasts.py`, `ADV-500/bulk_contrasts_recomputed.tsv`, `ADV-500/correlation_unit_check.py`, `ADV-500/check_no_dosing.py`, `ADV-500/LOG_*.txt`; `continuous_compounds/fingolimod/reviewed_delta_20261205.md`, `continuous_compounds/stiripentol/reviewed_delta_20261205.md`, `continuous_compounds/relutrigine/reviewed_delta_20261205.md`; one paragraph each of the three register cells in `continuous_compounds/README.md`. GEO input hashes (sha-256): GSE156243 count table `54259fc1…c9`, GSE158682 TPM table `77aecf5c…60`, GSE158681 TPM table `52ff4f07…ff`, printed in full by `recompute_bulk_contrasts.py`.
