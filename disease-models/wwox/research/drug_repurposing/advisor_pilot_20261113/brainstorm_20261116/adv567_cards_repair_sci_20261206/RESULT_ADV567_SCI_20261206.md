# RESULT ADV-567 (SCI window of 2026-12-06): three card repairs from the Atlas-pilot results

Research use only. Reference genotype class only. Nothing here is medical advice. No dose, regimen, concentration or exposure figure of any drug was added to any file. No delegate, no outside contact beyond public PubMed and PMC reads, no mandate bound, SCI_CODEX not contacted. No classifier or safeguard refusal and no 403 or challenge page occurred in this window (one worktree-guard refusal of a compound shell command was split and rerun).

## Answer first

1. **Item 1 (Pvalb sentence): done, KIND A.** The sentence "Pvalb in the inhibitory pool was 30 to 10 UMI" now names the rule (A2: at least 500 UMI, class of highest scaled marker score, floor 0.2), the pool count (one per genotype, nuclei are not replicates), the set sizes (246 and 293), the positive-nucleus counts (18 and 9), that no test was run, and that no direction is established as a Wwox datum; it carries the strict-rule counterpart (46 and 58 nuclei, 1 against 2 positive) and the ladder tally (41 readable rule variants: knockout fraction lower in 33, higher in 7, tied in 1). No figure was deleted: each can be stated with its rule.
2. **Item 2 (sodium-blocker premise): done.** One dated, sourced line was added to each of the six cards (phenytoin, rufinamide, lacosamide, lamotrigine, relutrigine, sultiame) stating what the two published matched recordings show (Kang 2020, phenytoin; Pothmann 2014, carbamazepine), that both are in animals older than the P13 to P17 Wwox preparations, that none was found for the card's own blocker, and that the card cites no matched fast-spiking-versus-pyramidal recording. No decision sentence changed.
3. **Item 3 (Breton interneurons): done.** "interneurons of unstated class, not PV-identified" was added at the five card sites that cite the Breton 2021 interneuron data (two rows of the compound register, three dossier files). Two of the five are rendered on the public Compound Analyses section (felbamate, lacosamide); the other edits are in dossiers linked from it.
4. **Public section: new expected live-section hash `d1ebf4014be967cd039024e7a1d24fe6598252ddb5ad384b454f32e0bd31a6a2` (485,736 bytes, 242 cards)**, from `repurposing_view.py package --pages-out` on this branch, against the base `e877c76b9175e836badccc553bdd0df97405cc87e16e7d4f7b7a905c6690c7f2` (485,661 bytes, 242 cards) built from main 5bee43847 with the same command. Changed cards: felbamate and lacosamide only (+75 bytes). The hash is final only if main carries no other change to the register or the section code at deploy time (see the landing line at the end).

## 1. Edits (file, old, new, source, check)

Rule definition checked in code, not only in the result files: `ganaxolone_20261123/analyze.py` `assigned_nuclei` (library at least 500; class by `argmax` of 99th-percentile-scaled mean log2 marker score; floor 0.2; inhibitory markers Gad1, Gad2, Slc32a1). Counts checked in `ketamine/cell_types.tsv` (inh, Pvalb: 246 nuclei, 30 UMI, 18 positive, control; 293, 10, 9, knockout) and in `adv563.../out/ladder_results.tsv` (row S2xX3: 46 and 58 nuclei, 1 and 2 positive) and `ladder_summary.json` (60 cells, 41 evaluable, 33 lower, 7 higher, 1 tie).

| # | File and place | Change | Source checked |
|---|---|---|---|
| 1a | `continuous_compounds/ketamine/README.md`, "WWOX transcript check" paragraph | "Pvalb in the inhibitory pool was 30 to 10 UMI." replaced by the sentence with rule, pools, 246 and 293 nuclei, 18 and 9 positive, no test, no direction, strict 1 against 2, ladder tally, dated 2026-12-06 | code, `cell_types.tsv`, ADV-563 out files |
| 1b | `continuous_compounds/baclofen/chiral_window_and_disposition_20261126.md`, WWOX paragraph | "In WWOX mouse hippocampal inhibitory pools there are 30→10 PVALB UMIs, with 246→293 assigned inhibitory nuclei." replaced by the same statement | same |
| 1c | `continuous_compounds/mefloquine/README.md`, paragraph linking `cell_types.tsv` | added: the class rows follow the A2 rule; the table also carries a Pvalb row this card does not use; no direction is established | same |
| 1d | `ketamine/cell_types.tsv`, `mefloquine/cell_types.tsv` (and `minocycline/matrix_nuclei.tsv`, which carries the same A2 row, not named in the assignment) | **not edited.** The files are replay outputs written by shared code (`thiamine/cell_types.py` through `cannabidivarin/replay_trp_expression.py`) with no rule column; a column would need a change to code shared by many cards, outside this assignment. The rows are correct A2 cells; the rule is stated in the README that links each table (1a, 1c). A rule column in the shared writer is an open item for ADV to assign. | file headers, code |
| 2a to 2f | dated paragraph "Dated line, 2026-12-06 (ADV-567; ...)" appended to `phenytoin/README.md`, `rufinamide/README.md`, `lacosamide/timing.md`, `lamotrigine/README.md`, `relutrigine/pretest_20261127.md`, `sultiame/sodium_current_checkpoint_20261126.md` (the file where the premise sentence of `cards_29_classified.tsv` sits; relutrigine has no README) | see section 2 | primary texts re-read 2026-12-06 |
| 3a | `continuous_compounds/README.md`, felbamate row | "interneurons (6 cells from 5 animals against ...)" to "interneurons of unstated class, not PV-identified (...)" | ADV-564 section 6 item 1; Breton text searched again (below) |
| 3b | same file, lacosamide row | "interneurons were not significantly different" to "interneurons of unstated class, not PV-identified, were not significantly different" | same |
| 3c | `lacosamide/timing.md`, "voltage contrast" paragraph | "Interneurons had means of" to "Interneurons of unstated class, not PV-identified, had means of" | same |
| 3d | `rufinamide/transfer.md`, two sentences | interneuron amplitude and the passive-current-proxy interneuron comparison now carry the same wording | same |
| 3e | `phenytoin/native_comparison_20261127.md`, line 8 | "For untyped interneurons" to "For interneurons of unstated class, not PV-identified (untyped)" | same |

Breton re-check on the held text (`files/fulltext/PMID34634460_PMC8609180_efetch_2026-12-01.xml`, searched 2026-12-06 for parvalbumin, PV, Pvalb, GAD, fast-spiking, basket, reporter, tdTomato, GFP, YFP, Lhx6, somatostatin): the only identification rule in Methods is for pyramidal cells; "fast-spiking" occurs once, in a Discussion sentence about oligodendrocyte progenitors. This is a negative on one held text (a poster, a preprint or an author communication could differ), as in ADV-564.

## 2. What the dated sodium-blocker lines say, and how each statement was checked

Comparator and units are stated in the lines; each number below was read in the primary text on 2026-12-06 (Kang from the NCBI PMC XML, Pothmann from the PMC article page):

* **Kang et al. 2020, Neuropharmacology, PMID 31550457, PMC6952064** (mouse CA1 slices, 4 to 8 weeks, both sexes; PV-Cre x Ai9 tdTomato-positive basket cells with axonal morphology against pyramidal cells identified by position and morphology; slices pre-incubated with drug or vehicle; synaptic blockers present; 1 s current steps). Largest step: basket cells 149.0 ± 17.8 Hz (6 cells) against 5.1 ± 3.9 Hz (6); pyramidal 37.0 ± 1.8 Hz (6) against 15.7 ± 1.3 Hz (9). Holding voltage −60 mV (basket) and −65 mV (pyramidal). Unit: cell; animal numbers not stated in the passages read.
* **Pothmann et al. 2014, J Neurosci, PMID 25031410, PMC6608323** (rat CA1, male, 13.1 ± 0.2 weeks; interneurons identified by infrared-DIC, then characterised by biocytin morphology; carbamazepine). Maximal firing in 1 s injections reduced by 20.1 ± 2.3% (pyramidal, 9 cells) and 23.6 ± 7.6% (basket, 7 cells); synaptically driven firing: basket cells fired 3.4 ± 0.5 spikes per 50 Hz train. The text gives this as the reason use-dependent block cannot develop.
* Per-blocker negatives (corpus PubMed, 2026-12-06): rufinamide, lacosamide, lamotrigine from the ADV-565 query record (not re-run, counts quoted from it); relutrigine (relutrigine OR PRAX-562 AND interneuron OR fast-spiking OR parvalbumin OR pyramidal: 1 hit, PMID 35037706, abstract read: CA1 pyramidal excitability, no interneuron arm) and sultiame (sultiame OR sulthiame AND the same terms or sodium current: 1 hit, PMID 11325350, abstract read: isolated guinea pig hippocampal neurons, no interneuron comparison) run in this window. All are PubMed recall limits and abstract-level for these two; none is "never".
* Card-side statements ("this card cites no matched recording") rest on `cards_29_classified.tsv` and on a repository search for PMIDs 31550457 and 25031410 and PMC ids (2026-12-06): Kang is cited by no card; Pothmann only in `lamotrigine/circuit.md` and `integration.md`, for the lamotrigine arm and as a retrieval lead.

Length: each line is about 280 to 310 words, of which the shared two-paper summary is about 150. If ADV wants it shorter, the summary can move to one dossier note and each card can point to it; I kept it inline so that each card stands alone.

**Landing line (added after the push).** Landed on `development/main` as merge `df5b34e3d` (gate PASS; my commits `da6aac04b`, `a5d3ab3b0`). Main moved by another window's commit during the landing queue, so the live section on `df5b34e3d` is **`7d136d273dc7f18c60c8ff48f774f9007e862810b3cce9de976bf0e076780e4f`** (486,197 bytes, 242 cards), built with the same `package --pages-out` command; it differs from my branch-only hash `d1ebf401...` by other cards' changes (acadesine, acetoacetate, amantadine, baclofen, carbamazepine and others, not mine). Compare the live page with `7d136d27...` if the deploy is exactly `df5b34e3d`; otherwise rebuild. The full `test_repurposing_view.py` suite ran 241 tests with 27 failures and errors; the same 27 fail on the untouched base `5bee43847` (re-run by class on a clean detached worktree: Italian-section, matching-direction, curated, browser and brief tests), so none comes from this repair. Not fixed here.

## 3. Not done, and why

* ADV-564 section 6 items 2 to 4 (dossier addendum of 2026-10-19, ADV-085 first-pass line, ADV-561 row M5) concern registers and other assignments' files, not cards; not edited here.
* ADV-563's correction "one rule yields no readable direction" for the ADV-562 section 4 and the RP-019 addendum update is in files of other assignments; not edited. (ADV-563 section 6 routes it to ADV.)
* Decision sentences of the six sodium-blocker cards, `research_portfolio.tsv`, RP-019, RP-024 and RP-038 rows: unchanged.
* The Codex dossier on phenytoin (`files/coordination/adv-codex-loop/...`) was not read or edited.

## 4. Duplicate check by content (2026-12-06)

Strings "unstated class", "31550457", "30 to 10 UMI" and "30→10" across `advisor_pilot_20261113/**/*.md`: hits only in ADV-562 to ADV-565 results, the RP-019 addendum of 2026-11-20 and a meeting note; none of the ADV-549 to ADV-559 results edits these three items. Old wordings of the Breton interneuron sentences were searched across `disease-models`, `framework` and `governance`: the only copies are the five card sites edited and review-log files (ADV-528, ADV-533, ADV-539, ADV-555, ADV-559 compare logs), which are records of earlier states and were not edited.

## 5. Checks run

`repurposing_view.py check`: current (full, shareable; English), before and after; `titles`: 174 referenced PMIDs, none without title; `test_repurposing_compound_analyses.py`: 14 tests OK; `test_session_self_eval.py`: 26 tests OK; `copied_card_sentences.py --base development/main`: 0 card files, 0 surfaces (the script keys on packet cards, not dossiers); `test_repurposing_view.py` full suite: see the landing line below. The public section was built twice with the same command (base and branch) and compared with `ADV-527/section_check.py`: only felbamate and lacosamide changed.

## 6. Cost and path

(a) First useful finding: the public-section comparison showed that only two cards render the changed sentences; the premise itself lives in dossiers, so the dated lines belong there. (b) Route: held files, PubMed tools, NCBI PMC XML and PMC article page (both HTTP 200); no refusal. (c) Lateral link: the same "state the rule beside the count" repair applies to `minocycline/matrix_nuclei.tsv`, and a rule column in the shared nuclear-class writer would settle all three tables at once. (d) Comparable earlier work: ADV-549 to ADV-559 repair series (method). Own cost (`session_model_census.py --json --dir` own project folder, measured before the final landing steps): 127 turns, model claude-sonnet-5-5 throughout, effort high, no delegate; birth context 32,805, peak context 213,543, output 57,232 tokens, cache read 18,995,878, cache creation 202,837.

## 7. Validation rule

* **Decision named:** whether the public Compound Analyses text and the cards carry an unqualified Pvalb direction or an unmatched interneuron-sparing premise.
* **Minimum useful result:** the three repairs with source checks; met.
* **GO action:** deploy main at or after the landing commit; compare the live section hash with `d1ebf401...6a2` (rebuild if main moved).
* **NO-GO consequence:** the sentence "Pvalb 30 to 10 UMI" would stay in two dossiers without its rule, and the Breton interneurons would stay unlabelled on two public cards.
* **Inconclusive use:** the sodium-blocker lines rest on two papers (cells as units, adult animals, different drugs); they label a gap, they do not settle the premise.
