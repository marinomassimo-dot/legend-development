# ADV-492 result: second repair round of the perampanel, ganaxolone, tideglusib and lithium cards

SCI window, 2026-12-05. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in any file of this increment (sources contain some; they are not copied). No delegate, no mandate bound, no outside contact beyond the PubMed tool, the bioRxiv and Europe PMC public APIs, SCI_CODEX not contacted, ADV-407 not read, no classifier or safeguard refusal occurred, no challenge page met.
Cost (`session_model_census.py --json --dir` own project folder, before this line): 88 turns, one window, claude-sonnet-5-5 only, effort high, birth context 32,419, peak context 231,105, cache read 12.67 M, output 69,926 tokens. No delegate.
Files: `ADV-492/PREDICTIONS_before_edit.md` (fixed before any primary source was re-opened), `ADV-492/card_text.py`, `check_no_dosing.py`, `numbers_audit.py`, logs `LOG_section_check_base_vs_new.txt`, `LOG_no_dosing_check.txt`, `LOG_dose_scan_new.txt`, `LOG_numbers_audit.txt`. Edited: four cells and two follow-up paragraphs of `continuous_compounds/README.md` and the four `reviewed_delta_20261204.md` notes (perampanel sections 6 and 7; dated sections in the other three).

## Headline

Of the 27 ADV-488 items, **the six first-rank items are repaired against their primary sources** (P1, P2, T1, L1, P3, and P5 at register level), 17 more are applied or settled, 4 are applied in part (P6, P10, G5, L5), and **two sentences stay unrepaired because they sit outside the assignment's perimeter**: the card's collapsed evidence block still reads "Highest priority for testing two potentially opposing hippocampal effects" and "The juvenile Grik1c-like insert estimate rose 17.0 percentage points …" (P6 and the unqualified form of P5). Both come from the perampanel row of `cycle_20261123/README.md`, a file the assignment forbids touching; the card now carries the full-limit statement of the 17.0 points in the register cell directly above them. **The perampanel card is 3,548 characters (6,283 before). Nothing is live.**

## Predictions against outcome

| Prediction | Outcome |
|---|---|
| 1. 23 to 26 of 27 settle from open or held sources; expected NOT SETTLED: preprint beyond abstract (P3), T7 strings, P6 ranking | **Settled or applied: 23 of 27 in full, 4 in part (P6, P10, G5, L5); 27 of 27 were checkable against a held or open source except the two cycle-row sentences, which were readable but not editable.** P3 settled at abstract level (bioRxiv API, the abstract does give tissue source); T7 settled from the held ADV-214 preregistration. Not repaired: P6 (ranking sentence outside perimeter, ranking file not opened) and the unqualified P5 sentence (outside perimeter). Also unresolved and not a numbered item: the ILAE p. 179 book, and the L2 four-asterisk observation (figure image not re-read) |
| 2. P1 and P2 are explanation (a): the delta kept the stronger limit, the card dropped it | **Confirmed for both.** Delta section 6 row 1 has "at the highest level tested"; row 5 has "low … or … weak". PubMed abstracts (PMID 22433907; PMID 41866772) agree with the delta, not the first-round card. Counterexample not found. |
| 3. Shortening changes no printed number that stays | **Confirmed.** 24 numbers left the card; all 24 appear as strings in the delta or the kainate README (`LOG_numbers_audit.txt`); numbers new on the card are the repaired ones and were each re-read against a primary or held record |
| 4. 241 cards, only the four cards change, 0 unreviewed dosing hits, no dosing string added | **Confirmed** (below). The first build is 241 because ADV-490's diranersen row had not landed on `d50d2b02e`; after the merge of `7479eda5b` the count is 242 and the section hash differs (second table) |

## Measured

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: landed `main` `d50d2b02e` (carries ADV-488's record; hash equals ADV-488's `fbce4aea…`) | 241 | `fbce4aea457dfa2988018e03cea7800a2ff71fc8e230bb73635b28752ed96735` | 454,018 |
| New: that tip with this increment | 241 | `8e826555eedca7371ec243c39886048a6ccf48dde632c562811dda8a7a639638` | 453,202 |

**Re-measured after merging the landed `main` `7479eda5b` (ADV-490's diranersen row and ADV-491 had landed first, so the card count is now 242):**

| Build | Cards | Section SHA-256 | Bytes |
|---|---:|---|---:|
| Base: landed `main` `7479eda5b` (built from `git archive`) | 242 | `c5a5e70e1ee5580cc60db8850603f7e25f9cb8948d9756b3ad5299c8af6318a2` | 456,497 |
| New: that tip plus this increment (merge `a75ad196e`) | 242 | `6e533eede496364bcbfa4cc6dc6049cbdeaf35db9e33dc5fa914578aa1be1647` | 455,681 |

Changed against that base: `ganaxolone`, `lithium`, `perampanel`, `tideglusib` and no other card, none added, none removed (`LOG_section_check_landed_7479eda5b_vs_new.txt`). **The hash to expect after a deploy of this landing is therefore `6e533eed…1647` (242 cards); `8e826555…9638` is the 241-card build before ADV-490 landed and applies only if the diranersen row is absent.**

Changed against the earlier 241-card base: `ganaxolone`, `lithium`, `perampanel`, `tideglusib` and no other card; added none, removed none (`ADV-464`-method script, `LOG_section_check_base_vs_new.txt`). (241-card figures above: superseded by the 242-card build below.) Visible text of the cards, characters, before then after: perampanel 6,283 to 3,548; ganaxolone 2,517 to 3,115; tideglusib 5,090 to 6,039; lithium 2,299 to 2,665 (the three other cards grow because their qualifiers and glosses are added).
Automated checks: `dose_scan.py` (ADV-476) on the new build with its reviewed list: 0 unreviewed dosing hits, 5 reviewed non-dosing hits, 42 files (same as base). `ADV-492/check_no_dosing.py`: no match for mg, mg/kg, µM, nM, mM, IC50, dose, dosing, concentration, exposure, titration, ppm, µg, ng/mL, body weight, i.p. in the **added card text** of any of the four cards (the only unit-bearing numbers added are the measured source values 12 mV, 17.0 points, 38.0%, 55.1%, 29-amino-acid); matches in the files are the words of the "no dose, concentration or exposure figure" disclaimers and pre-existing "free exposure not measured" wording on lines that were rewritten as a whole, none with an amount. Local: `repurposing_view.py check` exit 0, `repurposing_shareable_package.py --check` "package is current", `test_repurposing_compound_analyses.py` OK, `scripts/public_release_gate.py` exit 0.

## Per item (27; origin and fix in ADV-488's result)

| Items | Result |
|---|---|
| **P1, P2** | SETTLED. Restored to the sources' wording in delta section 6 (PubMed abstracts re-read today); the claims left the card |
| **P3** | SETTLED at abstract level. The abstract names healthy-mouse and epilepsy-surgery cortical slices and LY3130481; **it corrects the earlier delta cell**, which had said the tissue source was not in the abstract. Full text not read |
| **P4** | SETTLED against PMC8609180: +6 ± 11.6, −31 ± 9.5 (30 bursts, 5 animals) and −36 ± 9.8 mV, layer II/III pyramidal neurons, mouse; on the card |
| **P5** | SETTLED at register level (held isoform table): 38.0% to 55.1%, +17.0 points, 2 against 3 libraries, leave-one-out +12.6 to +22.1, least favourable assignment on top −1.3, one of ten relabelings. **ADV-488 gave "−1.3 to +27.9" as one range; they are two different perturbations (+1.5 to +27.9 alone; −1.3 to +32.6 combined with leave-one-out).** The evidence-block sentence is untouched (perimeter) |
| **P6** | PARTLY: "research comparator only; no use is proposed" added to the card's limit cell; the "Highest priority" sentence is in `cycle_20261123/README.md` |
| P7, P10 | P7 applied; P10 partly (glosses, one paragraph of 2,300 characters instead of 5,000; the missing colon before "Research question" is generator output) |
| P8, P9 | Left the card with the list; repaired in delta section 6: the Banumurthy paper's text was read (PMC13693703): **mouse cerebellar molecular layer interneuron synapses**, CF climbing fibre, PF parallel fibre, legend values equal the sheet; the Mahadevan row carries the GluK1/GluK2-null result |
| **T1** | SETTLED against the held Engel PDF text and Fig. 4 legends: the finding holds for tideglusib and for a second inhibitor, each given separately, n = 10 per group |
| T2 to T6 | APPLIED (bare codes removed; pSer9 and total each printed to β-actin, the ratio derived; "dose-dependent" now "falling as the amount of WWOX protein rises"; GSK3α and GSK3β; PTZ glossed) |
| T7 | SETTLED from `PREREG_ADV214_SCI_20261124.md` and `sweep_adv214.py`: corpus, string families and date are now on the card; not re-run |
| **L1** | SETTLED against the Zhong 2026 full text: the treatment was lithium chloride; 0.43 to 0.55 (post hoc p = 0.017), 10 to 12 cells from 3 to 4 mice per group, first pulse unchanged; 5xFAD 0.44 to 0.47 (p = 0.9) |
| L2 to L4 | APPLIED. **L3 attribution error in ADV-488:** PMID 14690523 is Cho and Johnson 2004 (J Neurochem), not "Li et al." |
| L5 | PARTLY: P301S and 5xFAD glossed; the empty evidence panel stays (ADV-481 reason) |
| G1 to G4 | APPLIED (Table 1 note re-read: "* indicates p < 0.05 … Unpaired t-test"; G3 and G4 re-worded from the linked steroid note) |
| G5 | PARTLY: one label renamed; the other two labels belong to the cycle register |

**Not settled here:** the ILAE 2026 congress abstract (p. 179); L2's "four asterisks against three" (figure image, not re-read; the legend as held defines only "*** P < 0.001"); every item whose sentence is in `cycle_20261123/README.md`. Whether a one-line edit of that perampanel row may be made by a later assignment is ADV's decision; the proposed repair is in delta section 7 (P5 and P6 rows).

## Validation rule

- **Decision named:** whether the four cards ship with the first-round meaning-level losses repaired and the perampanel card at readable length; the expected live section hash (`6e533eed…1647`, 242 cards).
- **Minimum useful result:** reached for the six first-rank items, the shortening (3,548 characters, every removed number held in the delta) and the build checks.
- **GO action:** deploy `main` after this lands and compare the live section hash with `6e533eed…1647` (242 cards); then assign the final blind reading of the perampanel card only. If ADV wants the evidence-block sentences repaired, a one-row edit of `cycle_20261123/README.md` is the only remaining change.
- **NO-GO consequence:** if the cycle-row sentences are judged a blocker, perampanel deploys with an unqualified "rose 17.0 percentage points" in its collapsed evidence block, directly under a card whose limit cell gives the full range.
- **Inconclusive use:** the unread ILAE book and the unread figure marks decide nothing above.
