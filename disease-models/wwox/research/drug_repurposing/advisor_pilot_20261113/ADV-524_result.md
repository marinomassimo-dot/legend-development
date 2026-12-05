# ADV-524 result — short repair round on the perampanel card after the third blind reading ADV-518 (campaign advisor_pilot_20261113)

Recipient: ADV. Author: SCI window (no mandate bound, no delegate, no outside contact, no spend; PubMed tool not needed; own worktree `sci-adv524`). Research use only; not medical advice. No dose, concentration or exposure figure of any drug is written in this record, in `ADV-524/` or in the edited sentences. No Write was refused by the classifier; no challenge page met. Held ADV-407 material, RP-045 and ADV-174/175 not opened; SCI_CODEX not contacted. The window stopped once at the weekly usage limit and resumed on ADV's message; nothing finished was redone.

Cost (session_model_census.py --json, own project folder, read before writing this record): 82 turns across two windows, model claude-sonnet-5-5 (81 turns; one synthetic turn at the limit), effort high, birth context 32,561, peak context 154,773, cache read 7,596,503, cache creation 271,280, output 44,879 tokens; no delegate.

## Headline

**The card is ready for the deploy after a comparison of the changed sentences only.** Six of the seven principal items are applied and settled (R-A, R-B, R-C, R-D, R-E, R-G), plus optional R-F and R-J; **R-H (length) is only partly settled and went the wrong way** (the open "still uncertain" block is 5,073 characters, up from 4,772 on the base; my prediction of within ±300 was wrong, +301 is just outside it). R-I (link labels) was not applied because the assignment forbids touching any link. No number on the card changed; every added figure is carried from a source named in the sentence.

Build (merged main **dc2ecda90**, which holds ADV-520 and ADV-521; no conflict on the register line): `repurposing_view.py package --pages-out`, **242 cards**. Base section (`<section id="compound-analyses">`) SHA-256 `92fab38e54287cdbf81437b316af9d10098756c8c299822e758f18e9d52b2410` (459,468 bytes); **new section SHA-256 `033bcb86751753b8e96a4d003cbf001cf9c1a6960386c32e3bb14cfa2fc73f94`** (461,479 bytes). `section_check.py`: added [], removed [], **changed ['perampanel'] only**; amlexanox and btx_a51 present in both. Tag unchanged ("Targeted comparison"); group unchanged (the cycle row still starts with "Prioritize ", which the generator keys on, `repurposing_compound_analyses.py` `cycle_cards`). Dose scan (ADV-476 with its reviewed list): **0 unreviewed dosing hits**, 5 reviewed non-dosing hits, 42 files. `repurposing_view.py package --check`: package is current. The hash is valid only while no other card changes: compare with a fresh build of the main at deploy time. Not live: nothing was deployed.

## Predictions against results (file `ADV-524/PREDICTIONS_before_edit.md`)

| Prediction | Result |
|---|---|
| 7 of 7 principal items re-check with the fix as stated; R-G cannot be applied as written | **Yes for 7 of 7 sources**; R-G applied with "Prioritize " kept first, as predicted. One refinement from the source: for R-A the fix text "NETO2 checked in both lists, NETO1 only in STRING" is right, but a second sentence elsewhere in the repository (reviewed corrections, line 84) said "NETO1 or NETO2" for both databases; now flagged by a dated addition |
| Open block within ±300 characters of 4,774 | **Wrong**: 5,073 (+301 against the base 4,772). Moving the Neto sentence and the per-series Grik5-to-Grik1 detail to the collapsed block saved roughly 700 characters (estimate from the two sentences before and after), but R-A to R-F added roughly 1,000 |
| R-I not applied | Yes |
| 242 cards, only perampanel changed, 0 unreviewed hits | Yes |
| Conflict with ADV-520 possible | **None** (auto-merge); ADV-520 landed as section 92fab38e, which equals my base |

Explanation test: (1) omitted-limit items: confirmed, R-B, R-C, R-D each had its fix in the source legend or README, no new source needed. (2) structure: confirmed, the register cell is one `<dd>` (`render_card`, `escape(value)`), no paragraph split is possible, and every limit added to it lengthens it.

## Items, with the source re-checked first

| Item | Source check | State |
|---|---|---|
| R-A STRING/IntAct negative | `brainstorm_20261116/b_ww1_ppxy_first_pass_sci_20261119/B_WW1_PPXY_FIRST_PASS_SCI_20261119.md` lines 26 to 28: STRING human WWOX 60 top partners, NETO1 and NETO2 absent; IntAct 155 partners, **NETO2 absent** (NETO1 not named); BioGRID and preprint servers not queried; line 6 closes the pharmacological comparison. Content grep (three-check clause 5) found no other NETO1/IntAct primary line. Now stated exactly, in the collapsed block | **Settled** |
| R-B Bretón sentence | Held XML (PMC8609180 efetch, 2026-12-01), Fig. 4C legend: frequency, WT v HT 0.0018, WT v KO 2.4054e-04, HT v KO 0.5963 (KS test; 10 cells per genotype; 4, 5, 5 animals); "consistent with a postsynaptic mechanistic change to pyramidal neurons" follows the mEPSC results only; Methods: amplitude depends on "the amount of glutamate released". Reader's fix holds; I wrote "cumulative distributions of events" (the legend's wording) instead of "pooled events" | **Settled** |
| R-C 9.4-point bound | Kainate README line 20: nine broad classes plus an unassigned group, constant insert fraction, subtype mixtures, anatomical sampling, nuclear against bulk, abundance estimation and no independent nuclear pools limit it. Applied, with "not a ceiling on composition effects" | **Settled** (abundance estimation and the missing independent pools are not repeated; they are in the README) |
| R-D adult P47T | Kainate README lines 28 and 37: required 75 informative fragments per genotype (38 and 74) and 12 in every animal (four of five controls below); "failed both coverage criteria. It cannot establish replication"; cohorts differ in age, allele, assay. Applied | **Settled** |
| R-E glosses | ADV-508 section 7 (0 of 5 defined verbatim by a source). One clause after the glossary, naming the five glossed terms | **Settled** |
| R-G "Prioritize" sentence | "Prioritize " kept first; the disclaimer moved into the first sentence ("it orders experiments and ranks no drug; no use is proposed"); the basis now gives the reason (README line 3 and 47: the postsynaptic kainate inhibition is directly shown at mossy-fibre to CA3 synapses, PMID 35654603) and the pointer to the linked analysis comes second. The reader's own fix began "Research order…", which would break the generator key | **Settled** (with the assignment's constraint) |
| R-H structure | No paragraph split possible (see above). Moved to the collapsed block: the Neto sentence (with R-A) and the per-series ratio ranges; the open block keeps a pointer and the limit ("a baseline of these tissues, an mRNA hierarchy is not a receptor hierarchy"). Length **grew** to 5,073 | **Partly**; not shortened |
| R-F optional | Repudi 2021 (PMID 33914858) Fig. 3A legend (held text): hippocampus total n = 5, S-Control 2, S-KO 3 at P17. The two other hippocampal series named from `isoform_summary.tsv` and the raw-TPM log: neural-lineage control mean 0.5499 (2 libraries), global 0.5962 (3 libraries); group labels are carried from the held scripts (no GEO sample sheet held), said in the sentence | **Settled** |
| R-J optional | 10 relabelings, 1 equal or larger positive, 2 absolute: floor 0.1 and 0.2; the new wording says no relabeling can give lower | **Settled** |
| R-I optional | Link labels: the assignment says do not touch any link | **Not applied** |

## Report only (not edited)

- **"Related investigation" label** lands on `#INV-05` (NMDAR antagonism) by the register's fourth column; it is a generator label (68 occurrences on the page). Unchanged.
- **436 links on the page use the development-repo blob base**: whether that repository is publicly readable was not tested (no outside contact). Unchanged.

## Where the edits live

- `continuous_compounds/README.md`: the perampanel comparison row (the open block, one cell).
- `cycle_20261123/README.md`: the perampanel row (collapsed block) and a dated correction paragraph with the earlier wording of the two replaced sentences.
- `continuous_compounds/perampanel/reviewed_delta_20261204.md`: new section 10 (dated; sections 1 to 9 untouched), including the correction that the STRING/IntAct support for NETO1 exists for STRING only.
- `advisor_pilot_20261113/ADV-524/`: predictions, build and dose-scan logs, card before (main dc2ecda90) and after, as rendered HTML.

## Validation rule (for ADV)

- **Decision named:** whether the perampanel card goes to the deploy after a final comparison of the changed sentences only, and the expected live section hash.
- **Minimum useful result:** 242 cards, only the perampanel card changed, 0 unreviewed dosing hits, tag and group unchanged, per-item states with sources: delivered.
- **GO action:** deploy; compare the live section hash with **`033bcb86…3f94`** if main is still dc2ecda90 plus this commit, otherwise with a fresh build; compare only the changed sentences (the 54-line sentence diff of `card_before_main_dc2ecda90.html` against `card_after.html`).
- **NO-GO consequence:** a clause that reads wrongly is edited alone; the card was safe on claims before this round and no number changed.
- **Inconclusive use:** R-H is the one item that got worse (length); if ADV wants it shortened, the only moves that do not delete a limit are moving the glossary or the "eleven further items" pointer into the collapsed block, each of which has a cost named above. NETO1 in IntAct still has no primary line. The CA3-to-CA1 clause still rests on an abstract. The UniProt scan and the rat cassette reference were not re-fetched. Public readability of the linked repository untested.
