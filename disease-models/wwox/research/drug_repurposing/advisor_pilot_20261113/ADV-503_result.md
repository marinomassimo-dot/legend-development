# ADV-503 result — repair round on the perampanel card after ADV-501 (campaign advisor_pilot_20261113)

Recipient: ADV. Author: SCI window (no mandate bound, no delegate, no outside contact, no spend; PubMed tool reads of PMID 35654603 and
22433907 only). Research use only; not medical advice. No dose, concentration or exposure figure of any drug was added anywhere.
No Write was refused by the classifier; no challenge page met.

Cost (session_model_census.py --json, own project folder): 63 turns, model claude-sonnet-5-5 only, effort high, birth context 32,398,
peak context 152,843, cache read 6,224,417, cache creation 142,137, output 38,774 tokens; no delegate dispatched.

## Build and measurement

- Base: landed main `a16dad997` built locally (`repurposing_view.py package --pages-out`), before any edit. Section `compound-analyses`
  (ADV-464 `section_check.py` rule): **242 cards**, sha256 `66f566d065607691e6bc564610053ca121bdd8d003cb65be3c6d252e6138ecf5`, 470,396 bytes.
  This is not ADV-501's `7f081f7d…f677` because main moved after `f5e5916f3`; the base here is the landed main named above.
- After the repair (same command, own worktree): **242 cards, sha256 `ff9f63d81035e8aef70b93e09ce841526a9d34ca3e052d2b77ea9ca9f108c958`,
  473,242 bytes** (+2,846). `section_check.py` base against new: added none, removed none, **changed only `perampanel`**.
- Whole package: only `index.html`, `manifest.json` and `NOTICE.md` differ; the last two differ by derived metadata (hash of index.html,
  and the identifier census PMID 179 → 180, because PMID 35654603 is now named on the card).
- `dose_scan.py` on the 42 files: **0 unreviewed dosing hits**, 5 reviewed non-dosing hits (same as base). `repurposing_view.py check`: current (full, it; shareable, en).
  `legend_lint.py`: no new FAIL line in the tail read.
- Perampanel card: 5,656 → 8,502 bytes of HTML. Tag still "Targeted comparison" ("Prioritize " is the first word of the cycle row).
- Expected live section hash if this lands and the Pages package is deployed with no other card change after it: `ff9f63d8…c958`
  (valid only for a build whose other 241 cards equal the base above; other windows' card repairs will change it).
- Card before and after: `ADV-503/card_before.html`, `ADV-503/card_after.html`; predictions: `ADV-503/PREDICTIONS_before_edit.md`.

## Predictions against results

| Prediction (fixed before editing) | Result |
|---|---|
| Card grows by +1.5 to +2.8 KB (to about 7,200 to 8,500 bytes) | +2,846 bytes (8,502): at the top edge, two bytes over the stated ceiling |
| 10 of 12 settled, R7 partly, R8 not settled | 10 settled, R7 partly, R8 not settled: as predicted |
| R10 works only through a later label (dated addition after line 60) | Confirmed: the new label shows on the rebuilt card ("Myelin-stage comparison (page in Italian)") |
| ADV-501's R6 "equals 55.0% and 59.6%" fails for 59.6 | Confirmed (4.5-point gap); card says "lies within the range of the control means of the two other hippocampal series" |
| Only the perampanel card changes; dose scan 0 | Confirmed |

## Per-item state (each re-checked against its source before editing)

| # | State | What was done and against what |
|---|---|---|
| R1 | **settled** | Bretón sentence now says "neocortical slices from Wwox neuron-specific knockout (S-KO) mice at P13 to P17" (held full text, Results 2.2, Fig. 3 legend; XML read from the root checkout `files/fulltext/PMID34634460_PMC8609180_efetch_2026-12-01.xml`). Closing sentence rewritten: "What these records are: …; What this does not change: none of these records shows a perampanel effect, or a separated kainate-receptor current, in Wwox-deficient tissue." The old sentence ("tests Wwox loss") was written in the delta for the eleven section-6 records only. |
| R2 | **settled** | Panel now says: the observed labeling is itself one of the ten possible splits of 2 versus 3 libraries, descriptive not a test, "no result below 1 in 10 is possible" (kainate README: one split gives an equal or larger positive difference, two by absolute size; `isoform_summary.tsv`). |
| R3 | **settled** by deletion | The clause "the planned comparisons keep their stated order" is removed: the card states no order, and the delta's order (perampanel, then radiprodil) would introduce a second compound and read as a ranking beside "No ranking … is supported". The delta keeps its order; delta section 8 says so. |
| R4 | **settled** | "A contrast between myelin-stage and precursor-stage oligodendroglial marker genes in Wwox hippocampus had the same sign as after acquired injury in a kainate model (RNA scores; different ages and units), so it does not show a Wwox-specific imbalance (linked note, in Italian)". Source: `perampanel_20261122/README.md` addendum of 2026-11-23 (myelin-minus-COP contrast; "not evidence of a Wwox-specific imbalance"). |
| R5 | **settled** | "Prioritize " kept as first word; mechanism clause: "possible suppression of postsynaptic kainate currents (reported for GluK5-containing receptors in one study; a field-potential study found no kainate effect at the highest level tested; neither in Wwox tissue)"; "prioritize here orders experiments within this strand and ranks no drug"; Grik5 sentence: "the ratio is shown because, in one study of recombinant and mouse receptors (PMID 35654603), perampanel's inhibition of kainate receptors needed GluK5 as a subunit". Sources: PubMed abstracts of PMID 35654603 (Taniguchi 2022: recombinant and mouse neuronal receptors; GluK5 required) and PMID 22433907 (Ceolin 2012: rat hippocampal slices, field potentials, no effect on the kainate-isolated response at the top of the range tested; the level is not copied). |
| R6 | **settled, with a correction to ADV-501** | Other three P17 contrasts with values and library counts: −5.4 cortex (4 v 3), −4.4 neural-lineage hippocampus (2 v 2), +3.0 global hippocampus (3 v 2) (`isoform_summary.tsv`, README table). Alternative reading: the 55.1% "lies within the range of the control means of the two other hippocampal series, 55.0% and 59.6%". ADV-501's "equals" is wrong for 59.6. |
| R7 | **partly settled** | Defined at first use: Grik1 to Grik5, P17, P47T (mutant Wwox allele; claim registry names P47T among Wwox alleles), library (RNA-sequencing sample of one animal), GluK1c-like form (developmental form carrying the 29-amino-acid insert, README Decision), net firing, junction counts, CA3 output, what perampanel is (non-competitive AMPA-receptor antagonist, approved antiseizure drug; PMID 22433907 and 35654603 abstracts; no use proposed). **Partly:** "burst suppression", "early recruitment", "inhibitory recruitment", "AMPA reference" and "CA3 output … such as CA1" have no defining sentence in any source; the glosses are plain readings of how the card uses them, not quoted definitions. A blind check should read those five clauses. |
| R8 | **not settled (reported)** | "Related investigation" is generated for every card (`repurposing_compound_analyses.py` line 156) and points to INV-05 (NMDA-receptor antagonism) from the register's fourth column. A relabel or re-map is a generator or mapping change, outside this perimeter. **Proposal for ADV:** either a generator label that names the target ("Related investigation: <title of INV>") or confirm INV-05 and accept the label; alternatively check whether an AMPA/kainate investigation exists to re-map to. Recorded in delta section 8 and the cycle README dated note. |
| R9 | **settled** | One clause in the Bretón sentence: the paper calls its neocortical changes postsynaptic (larger miniature-current amplitude), but "amplitude up, frequency unchanged" does not show a purely postsynaptic origin (Bretón section 2.3 title read in the held XML; delta section 1, mEPSC row). |
| R10 | **settled** | A dated paragraph at the end of `cycle_20261123/README.md` carries `[Myelin-stage comparison (page in Italian)](../perampanel_20261122/README.md)`; the generator keeps the last label per path, so the public label changes (confirmed on the rebuild). Existing text of the cycle README line 35 is not edited. No link removed (five links remain). |
| R11 | **settled** | "+17.0 points, computed on the unrounded means" (panel and details); `isoform_summary.tsv`: 0.38041 → 0.55063, delta 0.17021. |
| R12 | **settled** | "ratio of group means; P17 in transcripts per million, P47T in counts per million" (delta section 5a table, ADV-467 derived tables). |

## The two ADV-492 open items

1. **ILAE 2026 abstract book p. 179: NOT SETTLED.** Wording carried as proposed by ADV-501, marked NOT SETTLED, in delta section 8 (dated addition; section 6 row 5 not edited). This window did not search again: ADV-501's single search stands as the only attempt.
2. **L2 four-asterisk mark: settled** on the held Fig. 7d PNG, reopened in this window: four asterisks on all three genotype panels for PTZ against PTZ + LiCl (group sizes on the panel 12 v 8, 12 v 12, 6 v 7); Fig. 7b carries three asterisks and "n.s."; the held legend (PMC XML, read) defines only "n.s." and "*** P < 0.001". One dated paragraph added at the end of `continuous_compounds/lithium/reviewed_delta_20261204.md`; the L2 row is not edited and no card changed (confirmed by section_check).

## Files changed (all in this branch)

- `continuous_compounds/README.md`: perampanel row (register facts panel and "What would move it forward").
- `cycle_20261123/README.md`: perampanel row (details and research question) and one dated correction paragraph at the end.
- `continuous_compounds/perampanel/reviewed_delta_20261204.md`: section 8 (dated addition).
- `continuous_compounds/lithium/reviewed_delta_20261204.md`: one dated paragraph (L2).
- `advisor_pilot_20261113/ADV-503/` (predictions, card before and after) and this file.

## Validation rule (for ADV)

- **Decision named:** whether the perampanel card goes to the deploy after a short blind check of the changed sentences, and the expected live section hash.
- **Minimum useful result:** R1 to R5 applied and R6, R9 to R12 applied; the card changed alone against the base build; no dosing hit; hash `ff9f63d8…c958` for the build named above.
- **GO action:** blind-read only the changed sentences (R1, R2, R4, R5, R6 and the five R7 glosses); if they pass, deploy and compare the live section hash with the hash of a fresh build of the landed main at that time (it moves when other windows land card changes).
- **NO-GO consequence:** if the blind read finds the R7 glosses wrong, only those clauses change; the card does not need another full round. R8 is independent: deploy does not wait for it, but the label "Related investigation" stays non-specific until a generator or mapping decision.
- **Inconclusive use:** the ILAE statement stays NOT SETTLED and off the card; the lithium four-asterisk mark is documented in the lithium delta only.

## Cautions for the reader

- The card is longer (8,502 bytes; the facts panel now holds the definitions, the alternative reading and the record labels). If the blind read finds it too long, the first candidates to move into the collapsed details are the Neto sentence and the glossary line, not the limits.
- "Approved antiseizure drug" is a descriptive statement from the PubMed abstract of PMID 35654603, not a statement about any use here; the sentence beside it says no use is proposed.
