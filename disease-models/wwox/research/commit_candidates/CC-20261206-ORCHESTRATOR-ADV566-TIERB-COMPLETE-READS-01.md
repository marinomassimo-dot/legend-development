# COMMIT CANDIDATE — CC-20261206-ORCHESTRATOR-ADV566-TIERB-COMPLETE-READS-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-06 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (one new PAPER record, one PAPER record amended, two CORPUS placeholder lines closed, one dated claim note; no claim status, grade or WM block changed). Hypothesis level; nothing here is medical advice.
**Origin:** ADV triage 2026-12-06 of the 22 CORPUS rows with only partial receipts: complete reads of the two Tier B open-access papers, P318 and P372, with receipt and PAPER record, closing the two rows.

## 1 · What was read (two delegates, one at a time; producer, sonnet, medium requested; SOURCE_FIRST)

| | P318 | P372 |
|---|---|---|
| Paper | Tsuruwaka 2015, PeerJ, zebrafish wwox knockdown, edema and Ca2+ (PMID 25649963) | Lin 2022, Int J Mol Sci, Zfra and the TRAPPC6A-delta pathway (PMID 36498839) |
| New receipt | `FTR-20261206-25649963-01`, `complete_fulltext_read`, `inadequate_prior_coverage`, prior `FTR-20261029-25649963-01` | `FTR-20261206-36498839-01`, `complete_fulltext_read`, `inadequate_prior_coverage`, prior `FTR-20261003-36498839-02` |
| Figures inspected as images | 4 of 4 | 7 of 7 main figures plus 15 of 15 pages of the supplementary PDF (S1 to S5) |
| Verbatim locators | 30 (24 body, 6 figure) | 51 (31 body, 20 figure or supplement page) |
| Tables / limitations section | none in the deposit | none in the deposit |
| Supplementary | not_present | read (earlier receipts did not cover it) |
| Strict manifest validator (`--verify-artifacts --require-current-schema`) | PASS, 0 gaps | PASS, 0 gaps |
| `staged_receipt_check.py` | OK | OK |
| Manifest | `deepdive_manifests/PMID25649963.json` replaced (earlier 7-locator manifest recoverable from git) | `deepdive_manifests/PMID36498839.json` replaced likewise |
| Reading notes | `advisor_pilot_20261113/brainstorm_20261116/it_adv566_20261206/complete_read_p318_20261206/READING_NOTES_P318.md` | `.../complete_read_p372_20261206/READING_NOTES_P372.md` |
| Registry | **new `PAPER 572`** (no PAPER record existed; the identifier was only `CORPUS P318`) | existing **`PAPER 138`** amended (evidence depth line, Role line); `CORPUS P372` points to it |

Delegate read-back (`session_model_census.py`, delegation_budget section 6): P318 producer asked sonnet/medium, read back medium x39 turns, output 40,953 tokens, cache read 3,881,742; P372 producer asked sonnet/medium, read back medium x63 turns, output 71,805 tokens, cache read 9,031,100.
SOURCE_FIRST caveat (P318): the permitted `fulltext_receipts.py status` call printed earlier receipts' evidence text before the XML was opened; disclosed in the notes. The P372 brief forbade that call before the first pass.
Receipt precision: `analysis_time_precision: date_only` for both. Figure values are read by eye from 750-pixel images and are approximate.

## 2 · Edits (record-scoped, exact-once)

* `paper_registry_current`: `append` PAPER 572; `replace-within` on `CORPUS P318` and `CORPUS P372` (Status line and Promoted-to line); three `replace-within` on `PAPER 138` (Evidence depth; the Figure 3 legend sentence in Role, corrected; the sentence on the supplement, now stating what S1 to S5 show).
* `claim_registry_current`: one dated sentence appended to the CLAIM 032 paragraph of 2026-10-03: the Figure 5 panel marks (novel-object short-term no mark, long-term one asterisk over the 10-month wild-type bar with the comparison undefined in the legend, probe test two asterisks) mean the statement that heterozygotes perform significantly worse on novel-object recognition rests on the long-term arm at most. **Status and trigger unchanged.**
* `growth_anchors.py record --batch BATCH_20261206_003 --papers +1`.

## 3 · What the two papers change for the open premises and the cards (ADV asked for this per paper)

* **P318: nothing.** The delegate grepped `open_questions_map.tsv` (237 data rows) by content (zebrafish, morpholino, ADH, SDR, truncation, edema, calcium, cameleon, rescue, full-length) and read the neighbours WO-01, WO-03, RS-R6, RS-NP3B1, WO-24: none names this paper or asks a domain-sufficiency, truncated-rescue or zebrafish-Ca2+ question. Of 62 card files only `C02_splice_aso` cites it, as a morpholino knockdown that is not a splice-switching arm (correct as it stands). Two held records the delegate could have edited were left alone: `recovery_contrasts_it13_p3b.tsv` row RC5 ("construct identity unresolved": what stays open is the fragment's start codon or tag and the lack of a protein check) and DL-MECH-021 (Fig 2E carries no reagent label and Fig 2A shows green in an uninjected wild-type embryo; belief stays low). Both are offered to ADV, not done.
* **P372: nothing for any card or open_questions_map row.** 62 card files, 0 hits for Zfra, TRAPPC6A, TPC6A, TIAF1, SH3GLB2 or the PMID; the map has no row on Zfra, TRAPPC6A or peptide intervention in neurodegeneration (WO-22, IT59-Q03, RS-R6, WO-14, IT56-Q02 read in full; none changes). Zfra4-10 was tested only in 3xTg-AD mice with intact Wwox and on behaviour only. CLAIM 043 holds and no revival trigger is met; one clause could be added (the pT12-WWOX antiserum needs the same reagent control): not edited. The Discussion's "may lead to acceleration of the degradation of WWOX" is the authors' untested hypothesis and points the wrong way for a rescue lever in a residual-WWOX genotype class.
* **Registry corrections found by the read** (made above): PAPER 138's Role line said the Figure 3 legend has no Zfra group; the legend's parenthetical names "Zfra injection group: Zfra4-10, n = 10" (verified by me in the XML); the Methods n = 5 against the legend n = 10 disagreement stands. CLAIM 032: see section 2.
* **Possible new open row, not created:** "Has Zfra4-10 or Zfra1-31 been given to any Wwox-deficient model?" One PubMed string at abstract level returned this paper and a 2018 review (PMID 29310447); not proof of absence. Offered to ADV.

## 4 · Other findings kept in the notes (not carried into the registry)

P318: Fig 2E carries no reagent label; rescue is quantified by morphometry only (no rescue edema rate); Fig 4 is one still image per condition with an unnumbered colour bar. P372: Fig 7C plaque p<0.001 not reproducible from the plotted dots (about p 0.17, approximation; Fig S4C prints p<0.002); Fig S1 total TPC6A-delta not dose-dependent; Fig S5 pT12-WWOX antibody has no knockout, phosphatase or blocking control.

## 5 · Limits

Dependency screen for P372 failed closed in the delegate's scratch workspace (no `retractionwatch_20261021.csv` in the worktree); the earlier manifest's `retraction_check.dependencies` block (screened 2026-10-02) was carried and the manifest says so. The group-assessment counts are carried, not re-measured. `manifest_receipt_provenance.py --check` reports no defect for either manifest.

## BATCH DISPOSITION — `BATCH_20261206_003` (2026-12-06, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only
**Status:** PROPAGATED (paper registry: one append, five record-scoped ops; claim registry: one record-scoped op; exact-once). MINOR.
