# ADV-598 result: census of the week's research results, 1 to 8 December 2026 (SCI window, fresh, no mandate bound)

Research use only. Not medical advice. No individual-level detail. No dose, regimen, concentration or exposure figure of any drug is carried (the table was scanned for unit strings: 0 hits). No delegate, no outside contact, no spend, SCI_CODEX not contacted or edited, frozen RP-045 and sealed ADV-174/175 material not touched. Base: main `c4b54de88`. Cost: see the last section.

**Files.** `CENSUS_TABLE.tsv` (one row per result: file, actor, class, subject, question, result sentence verbatim, consumer tiers and an example consumer), `receipts/census.py` and `receipts/classify.py` (rebuild both from git; stdlib only).

## 0. Perimeter, depth and limits (read first)

- **Assigned set A:** 155 files, added to `disease-models/wwox/research/drug_repurposing/` between 2026-12-01 and 2026-12-08 (`git log --diff-filter=A --no-renames`, author date, file name `RESULT*.md`; the assignment said about 155). **Added set B, 91 files:** `ADV-NNN_result.md` and the atlas evaluation result, which the assignment's name filter does not match. Without B the 5 December (66 files, **zero** of them named `RESULT*`) disappears and the pages work looks 17 files instead of 90, so part (c) would be wrong in the flattering direction. Total 246 rows = **233 results + 13 delegate or recompute artefacts** (blind recompute, blind verify, delegate read), which are listed but not counted as results.
- **Not in the perimeter:** SCI_CODEX dossiers under `continuous_compounds/` carry no `RESULT*` name and are not counted as rows (they enter only through their reviews, ADV-469 to ADV-522, and through part (e)); results outside `drug_repurposing/`; the private recaps. Producing actors: SCI 229 rows, IT 12, ADV 4, HE 1, SCI_CODEX 0 by this name rule (actor read from file header, path and commit subject; a heuristic, checked on the 8 ambiguous rows).
- **Depth: the headline of each file** (title, the first bold sentence after the headline heading, and where it did not print, the title only: 52 of 246 rows have no auto-picked sentence and say so in the table). The sentence column is verbatim, but "the one sentence that states the result" is the file's own first bold claim, not my choice of the best one. Whole bodies were read for none; top-ten and part (e) entries rest on the headline plus, for about ten files, the first 1,000 characters of the decision section.
- **Classes and subjects are my judgement from the headline, one reader, no second reader** (no delegate was allowed). Treat counts as ±5 per cent. Classes: POS positive finding, NEG negative finding, COR correction (of a held premise, of a card or of an external report's central element), MET method, tool, verification or document, NOA no answer. Subjects: **D** the disease or a compound's evidence; **DP** disease-directed preparation (collaborator briefs, plans, cold reads, maps: they produce no datum); **P** our own pages, cards, generator, privacy scan, translation.
- **Consumed means cited, not decisive.** A result is STATE if some file outside its own folder that is a portfolio row, registry or ledger, or a compound card or card delta cites its id; FOLLOW if only later results or assignments cite it; NONE if nothing does (`git grep -F <id>` over `disease-models`, `framework`, `governance`, `roles`, `files`, tree `c4b54de88`, 2026-12-08). Whether the citation changed a premise, a card or an experiment choice is read from the consumer record only for the entries of part (a).

## (b) Counts (233 results, children excluded)

| By outcome class | n | | By subject | n | share |
|---|---|---|---|---|---|
| MET method, tool, verification, document | 142 | | D disease or compound evidence | 82 | 35 % |
| POS positive finding | 43 | | DP preparation for measurements | 61 | 26 % |
| NEG negative finding | 24 | | P own pages, tools, gates, privacy, translation | 90 | 39 % |
| COR correction | 18 | | | | |
| NOA no answer | 6 | | | | |

| By actor (rows) | SCI 229 | IT 12 | ADV 4 | HE 1 | SCI_CODEX 0 |
|---|---|---|---|---|---|

By day (non-child): 1 Dec 5, 2 Dec 14, 3 Dec 32, 4 Dec 73, 5 Dec 66, 6 Dec 23, 7 Dec 20. Set A alone: 155 = 69 D, 69 DP, 17 P.

Cross table (non-child): POS-D 42, NEG-D 22, COR-D 11, NOA-D 5, MET-D 2; MET-DP 57, COR-DP 4; MET-P 83, COR-P 3, NEG-P 2, POS-P 1, NOA-P 1. Of the 42 POS-D, 13 are source-level reviews that card or dossier claims reproduce (ADV-469 to ADV-522 series, a reproduction check, not a new finding), 2 are literature scans, and 1 is a new case read (ADV-560, F237L).

## (c) Disease versus our own machinery, read against the foundation's bar

- Results **about the disease or a compound's evidence: 80 of 233 (34 %)**: 42 POS, 22 NEG, 11 COR, 5 NOA. Results **about our own pages, tools, gates, privacy scan and translation: 90 (39 %)**. Disease-directed **preparation** (briefs, plans, cold reads, maps) **61 (26 %)**. Comparator: all 233 non-child rows; with set A only the P share falls to 11 per cent, which is why set B had to be added.
- **Against the bar** (in-silico analysis of a candidate robust, solid, promising and free of hard-to-manage side effects, so that a laboratory test is justified): volume is irrelevant to it, and the week's disease-level output is weighted toward **narrowing and negatives** (22 NEG + 11 COR against about 28 POS that are not reproduction checks or scans). **No compound was moved up to the bar this week and none is at it** (part (e)). The week's largest *positive* effect on laboratory readiness is not a compound: it is that the measurements a laboratory would run are now written as collaborator briefs (RNA outcome of c.410G>A, P13 to P17 slice panel, pre-seizure pup panel, myelin stage 1, replacement time course, variant-interference test; DP rows) and a counted allele-class gap (ADV-372).
- Answer to "is it enough for a lethal childhood disease": counting findings is the wrong unit. By the bar, the week produced **zero candidates that justify a laboratory test of a compound** and **one externally measurable question that is no compound** (the RNA outcome of c.410G>A, which decides which allele class G137E belongs to and so which lever applies). That is a statement about evidence, not about effort.

## (a) Ten results most likely to matter to a therapy decision (ranked; row numbers refer to the table)

1. **#3 ADV-356** (`RESULT_ADV356_SCI_20261201`): the G137E branch of an external report assumes a folded protein, but c.410G>A is the first base of exon 5 and no RNA has ever been examined, so the allele may be splice-null. Decision: which drug class applies to that allele depends on this one measurement.
2. **#13 ADV-368 with #14/#22/#43/#52 (ADV-369, 376, 394, 402):** two public splice predictors place the change in a weak range, but a calibration on published first-or-last-base variants shows the range does not exclude aberrant RNA; premise P1 stays UNMEASURED; the minigene brief is ready except for the vector sequence (not reached by any open route: a recorded negative).
3. **#18 ADV-372:** outside the null and the neuron-specific mouse almost nothing the strategies rest on was measured in an allele class. Decision: every allele-class-specific lever is conditional.
4. **#82 ADV-429:** the sterol line (RP-054c) narrowed from reach 7 classes to 3 on the only held evidence. The one result that moved a portfolio row **down**.
5. **#10 ADV-364 and #6 ADV-359:** the GSK-3beta normalisation band has no measured basis and the report tested the wrong GSK-3beta element (the held primary paper maps binding elsewhere). Decision: the GSK-3beta strand (tideglusib, lithium, diranersen) loses its quantitative target.
6. **#68 ADV-415 and #70 ADV-417:** class-resolved aggregate counts from published per-patient tables and a replication in independent series; the missense class differs from the nonsense class in both. Observational, small n; it orients which class to test first, nothing about a drug.
7. **#29/#32/#45 ADV-382, 386, 396 (perampanel):** a falsifiable slice-level AMPAR arm now exists with a stated prior (labelled prior, not a finding); the direction of perampanel on the OPC stage ratio is still undecided; ADV-384 (#63): no perampanel-specific WWOX cohort exists in the open literature found. The compound with the sharpest new experiment and the weakest direct support.
8. **#28 ADV-380:** the pre-mortem finds measurement 3 (pre-seizure pup panel) had no design; it was then written (ADV-390, 395, 398, 440, 443). A decisive measurement existed only as an idea until this week.
9. **#131 ADV-572:** of 20 checkable WWOX statements in a 2026 cannabidiol review, 6 supported, 5 partly, 7 unsupported, 2 not checkable; only one cited source is a WWOX data paper. Weakens that card's support.
10. **#125 ADV-563 and #130 ADV-571:** no single Pvalb direction survives every identity rule; held data contain no chloride, E_GABA or GABA-polarity measurement in any Wwox system. Two held premises stay unmeasured and several card guard sentences rest on them (ADV-562, #124).

Not ranked but noted: the 2 December cell-signature negative (#21 ADV-362) and the card errors found by blind readings (#166 ADV-477, two hard wording errors, no number wrong).

## (d) Never consumed

- **NONE (cited by nothing found): 1**, #136 `it_it52q01_chembl_bymolecule_20261206` (by-molecule ChEMBL table for the eIF2B activator class). Not found after: `git grep -F` of its folder name over the five directories above, tree `c4b54de88`, 2026-12-08.
- **FOLLOW only (cited only by later results or assignments; no portfolio, registry or card): 24**: #27 ADV-379 and #144 ADV-590 (literature scans), #35 ADV-388, #134 ADV-579, #138/#139 ADV-596/597 (privacy scan), #141 atlas pack, #142 ADV-588, #143 ADV-589, #146 ADV-593, #147 claim 017/020, #150 portfolio front, #154 IT50-Q08, #155 IT44-Q05, #191 ADV-506, #192 ADV-507, #199 ADV-515, #218 ADV-536, #219 ADV-537, #223 ADV-543, #242 to #245 (translation slices, ADV-576/577/578/584). Note #147, #154, #155 are disease-level reads that reached no record: the first to check.
- All other results are STATE by the definition above (the 246-row totals are in the table: 221 STATE, 24 FOLLOW, 1 NONE, children included). Because a portfolio row cites 189 of 246 rows, **citation is cheap and tells little**: it shows the result was filed, not that a decision changed.

## (e) Compounds that gained or lost evidence this week, against the foundation's bar

General class-level side-effect statements below are pharmacological background, **not re-verified from a source this week and carried at class level only; no dose, concentration or exposure is given.** "Independent" means support from more than one laboratory or dataset, not agent agreement or reuse of one dataset.

| Candidate | (i) in-silico / literature support now | (ii) expected benefit and model | (iii) side effects, manageable? | (iv) single missing piece for the bar | (v) week moved it |
|---|---|---|---|---|---|
| **Perampanel** (AMPAR NAM) | Mechanistic and indirect: Wwox slice bursts depend on NMDAR; AMPAR-block arm never run; OPC direction undecided (ADV-386); no perampanel WWOX cohort (ADV-384). Not independent. | Burst reduction in the P13 to P17 neuron-Wwox-deleted slice prepared as a prior (0.6 reduce or abolish, 0.3 persist, 0.1 rise, labelled prior). | Recognised psychiatric and behavioural class warning for AMPAR block; manageable in adult epilepsy practice, uncertain in children with DEE (class background). | The AMPAR-block slice arm run at a verified block. | Sideways: experiment sharpened, support unchanged. |
| **Radiprodil** (GluN2B NAM) | No WWOX datum (ADV-355); the external model does not reproduce held recordings (ADV-360). | Conditional ex vivo comparator for the NMDAR-dependent bursts. | Not read this week. | A WWOX-slice or genotype-specific GluN2B arm. | Slightly down (external rationale failed its checks). |
| **Soticlestat / CYP46A1** (sterol line RP-054c) | One allele, one laboratory; reach narrowed from 7 to 3 classes on the only held evidence (ADV-429). | Juvenile Wwox cortex, lower local 24S-hydroxycholesterol, then add-back; a site-block arm added (ADV-354). | Not read this week. | The juvenile cortex sterol measurement in a Wwox model. | **Down.** |
| **GSK-3beta strand** (tideglusib, lithium, diranersen as Tau-lowering) | The normalisation band has no measured basis (ADV-364); wrong element tested by an external report (ADV-359); the diranersen round reproduces at source level with a narrowed verdict (ADV-485: 19 of 25 rows reproduce, 0 fail). | In vitro Tau/GSK-3 changes in WWOX-deficient cells; no in vivo benefit held. | Lithium is the operator's named counterexample: a narrow-margin drug whose adverse effects are hard to manage; tideglusib not read this week. | A measured GSK-3 activity table in a WWOX-deficient tissue (held: none). | **Down** (quantitative target lost). |
| **Saracatinib** (Src inhibitor, OPC) | Abstract-only pair of papers assigning two different mechanisms (ADV-591). | Seizure-model OPC differentiation, not WWOX. | Not read this week. | Full texts and a Wwox arm. | Unchanged or down (abstract depth; 403s recorded). |
| **Cannabidiol** | 7 of 20 WWOX statements in a 2026 review unsupported (ADV-572). | Organoid and seizure claims. | Not read this week. | A WWOX-model datum that the review's citations lack. | **Down.** |
| **SCI_CODEX antiseizure comparisons** (fenfluramine, pridopidine, fingolimod, stiripentol, relutrigine, bexicaserin, carisbamate, felbamate, tiagabine, lacosamide, rufinamide, soticlestat) | Source-level reviews: 0 FAIL, mostly REPRODUCE, some parts NOT CHECKABLE (abstract-only or figure-only; ADV-491, 496, 522, 525). These are bridge or general antiseizure signals, not WWOX efficacy. | General seizure suppression; disease specificity unshown. | Class-specific and not read here. | Any WWOX-specific efficacy datum. | Sideways: reproduced, not raised. |

**Closest to the bar: none.** Perampanel has the sharpest new falsifiable arm, but its direct support is thin and its psychiatric class warning is a known issue for children; it is the nearest *experiment*, not a candidate that meets the bar. The foundation would not be asked to contact a laboratory on this week's record, on any compound.

## Decision changed by this result (assignment field)

The week's next effort should go to **one externally measurable request, the RNA outcome of c.410G>A (a measurement, not a compound), plus a change in how work is chosen**: 90 of 233 results (39 %) were about our own machinery, and card-wording rounds produced 83 MET-P rows against 1 new case read about the disease. No further analysis batch on a compound is justified by this week's evidence. Show the operator first: #3, #18, #82, then part (e).

## Cost

`session_model_census.py --json --dir <own project folder>`, taken before this line was written: 23 turns, one model (claude-sonnet-5-5, no mid-run change), effort high on all turns, birth context 33,359, peak context 139,295, cache read 1,965,457, cache creation 123,390, output 39,174. No delegate.
