# ADV-514 result — short repair round on the perampanel card after ADV-508 (campaign advisor_pilot_20261113)

Recipient: ADV. Author: SCI window (no mandate bound, no delegate, no outside contact, no spend; PubMed tool reads only; own worktree `sci-adv514`, base = main `b660043b7`). Research use only; not medical advice. No dose, concentration or exposure figure of any drug was added to any file; potency values in the kainate README were deliberately not copied. No Write was refused by the classifier; no challenge page met. Nothing is claimed live.

Cost (session_model_census.py --json, own project folder, read before writing this record): 63 turns, model claude-sonnet-5-5 only, effort high, birth context 32,470, peak context 115,189, cache read 4,969,330, cache creation 104,483, output 26,937 tokens; no delegate dispatched.

## Headline

All 13 ADV-508 items re-checked against their sources; **12 applied** (R1 to R5, R6a, R7 to R12), **R13 and the three other link labels (R6b to R6e) not applied**. No number changed. **Only the `perampanel` card changed** against a build of the landed main. 242 cards. New section hash **`6d50a66bbd1df20a61c98bf54d13b6189b60c970453bf4fb4ea42dbbb3c1ea68`** (488,206 bytes) for a build of `b660043b7` plus this change; the build of `b660043b7` alone gives `86a708df48fc4f48b848df782e51b449c084729addc4164d5746e56bc3563e3e` (486,824 bytes). Perampanel card 8,502 to 9,872 bytes of HTML. Dose scan (ADV-476 `dose_scan.py`, `--reviewed reviewed_nondosing.txt`) on the 42 files: 0 unreviewed dosing hits, 5 reviewed non-dosing hits, same as base. `repurposing_view.py check`: current (full, it; shareable, en). Whole-package diff base against new: only `index.html` and `manifest.json` differ. The hash moves when another window lands a card change; compare with a fresh build of the main at deploy time.

## Predictions (ADV-514/PREDICTIONS_before_edit.md, written before any source was opened) against results

| Prediction | Result |
|---|---|
| 12 of 13 items re-check as correct; 0 or 1 fix changed | **All 13 re-check as correct findings; 2 fixes changed** (R2: the paper's own phrase is "consistent with a postsynaptic mechanistic change", so the card now says "reads ... as consistent with" instead of "calls"; R11: "the same ten animals" is five mutant animals for a mutant-arm ratio). Slight miss on the count of changed fixes. |
| 8 applied, up to 12; R13 not applied | Confirmed: 12 applied, R13 not applied |
| R6a label is register text, not generated | Confirmed: the label sits in the perampanel row of `cycle_20261123/README.md`; no generator touched |
| Card grows +0.4 to +1.2 KB | **Missed**: +1,370 bytes |
| Only the perampanel card changes; 242 cards; dose scan 0 | Confirmed |

## Per-item state (each re-checked against its source before editing)

| # | State | Check and change |
|---|---|---|
| R1 | **settled** | "burst suppression" removed from the card (open block "What would move it forward", collapsed block) and from the teaser (register row 728 of `continuous_compounds/README.md`; the page text is generated from that row): now "a comparable reduction of spontaneous bursting in the slice" / "Hold the reduction of spontaneous slice bursting comparable" / "at a similar reduction of slice bursting". Rebuilt page: 0 occurrences in the card; the new teaser text appears once. Other cards using the term in the slice sense were not touched. |
| R2 | **settled** | Held XML of PMID 34634460 (Bretón 2021, mouse neocortical slices, layer II/III, P13 to P17), Results: no "amplitude up, frequency unchanged"; "increased amplitude of the mEPSCs in the S-KOs as compared to the S-WTs and S-HTs"; "no change to the frequency of the mEPSCs as compared to S-HTs"; "consistent with a postsynaptic mechanistic change". Card: quotation marks removed, comparator carried (heterozygotes; against wild type the frequency differs in the same test, per delta section 1). |
| R3 | **settled** | Kainate README ("Quantitative substrate tests"): two transcripts with the insert, two skipping, seven unclassified; "processed estimates ... do not provide actual junction counts"; `kainate_transfer.py` maps the neuronal hippocampus contrast to GSE158681 (`S_Ctrl_`, `S_KO_`); held TPM table sha256 in `results/inputs.tsv`. Both card blocks now say: estimated from transcript-abundance values (TPM), public series GSE158681, 4 of 11 mouse Grik1 transcripts classified, not junction counts (the open block also says 7 unclassified). Replicate unit: library = one animal; mouse P17. |
| R6a | **settled** | Target note is "Perampanel and GRIA2 flip/flop splicing in WWOX loss": mouse decision first, human 5 junction reads in six libraries, 20-read minimum failed in all six. The label is register text (cycle row), not generated; now "AMPA-receptor (GRIA2) flip/flop splicing: mouse result, human coverage failed" (confirmed on the rebuild). Only one label for that path exists in the cycle README. |
| R4 | **settled** | README: 55.1% "close to" 55.0% and 59.6%; "The separate control backgrounds are not interchangeable"; `results/class_mixture_bound.tsv` 0.0942 (class-constant splice fractions, pooled nuclear molecule weights, one pool per arm). Card: "is close to", "the control backgrounds differ and are not interchangeable", "a change in the mix of cell classes alone could account for up to 9.4 of the 17.0 points, a bound from one pooled nuclear sample per arm". |
| R5 | **settled at abstract level; one primary paper not opened** | PMID 35654603 abstract (PubMed, 2026-12-05): "hippocampal mossy fiber-CA3 pyramidal neuron synapses". PMID 28680963 (Orav 2017, PMC5494894) abstract: "presynaptic GluK1 KAR activity that tonically inhibits glutamate release at immature CA3-CA1 synapses". The second primary named in the README (PMC3298885) was not opened; the card's CA3-to-CA1 clause rests on the first plus the README. The collapsed block now names both synapses and says they differ. |
| R7 | **settled** | Addendum 2026-11-23 of `perampanel_20261122/README.md`: Wwox hippocampus 3 knockout versus 2 control; kainate model 6 versus 6. Lead-in, the animal numbers and "between late and precursor markers" added. |
| R8 | **settled** | Delta section 8: ILAE 2026 p. 179 NOT SETTLED. Card: "five readings not entered for lack of access plus one congress abstract that could not be re-opened". |
| R9 | **settled** | Delta section 5: human UniProt sequences (ADV-467 scan, accessions P39086, Q13002, Q13003, Q16099, Q16478, Q8TDF5, Q8NC67; PPHY at 390 and 395). Card says human. PubMed negative re-run in this window: 2026-12-05, `WWOX AND (NETO1 OR NETO2)` (PubMed tool, translated to all-field terms), 0 records. STRING and IntAct stay the 2026-11-19 check, now described as earlier, queries not recorded. |
| R10 | **settled** | README: of ten splits, one gives an equal or larger positive difference, two an equal or larger absolute difference: "smallest possible relabeling p-value is 0.1 one-sided (0.2 two-sided)". |
| R11 | **settled, fix changed** | Recomputed from the ADV-467 long table (group means, ratio of means): P17 mutant arm 40.56 (neural-lineage hippocampus), 32.85 (neuronal-deletion hippocampus), 13.84 (germline knockout hippocampus), 39.94 (neuronal-deletion cortex); P47T 25.86 (cortex), 20.39 (hippocampus), 32.55 (prefrontal), same five mutant animals in all three; cerebellum (3.55) is outside the forebrain range. Card: about 14 to 41 across four P17 comparisons, about 20 to 33 across three P47T forebrain regions (same five mutant animals). |
| R12 | **settled** | Card now says the legend gives no n for the other two Bretón panels (ADV-508 checked the legend; not re-opened here). |
| R6b to R6e | **not applied** | The "Reviewed corrections" and "Stage-resolved comparison" labels and the generated "Related investigation" label are optional (tier 3); the last is a generator decision. |
| R13 | **not settled** | Restructuring the open block is not a plain wording fix; ADV-503/508 name the two candidates to move (glossary line, Neto sentence). |

Also still true: the five glosses are plain readings and the card does not label them as such (ADV-508 section 7).

## Files changed

`continuous_compounds/README.md` (perampanel register row and teaser row), `cycle_20261123/README.md` (perampanel row), `continuous_compounds/perampanel/reviewed_delta_20261204.md` (dated section 9, nothing earlier edited), this record and `ADV-514/` (predictions, card before and after, section-check log). Other cards, the generator, mandate files and the ADV-174/175 and RP-045 material were not touched.

## Validation rule (for ADV)

- **Decision named:** whether the perampanel card goes to the deploy after a final check of exactly the changed sentences, and the expected live section hash.
- **Minimum useful result:** R1, R2, R3, R6a applied and every plain-wording Tier 2 item applied; the card is the only change against a build of `b660043b7`; 242 cards; 0 unreviewed dosing hits; section hash `6d50a66b…ea68` for `b660043b7` plus this commit.
- **GO action:** read only the changed sentences (the burst-reduction clause, the Bretón mEPSC sentence, the Grik1 estimation clause, the alternative-readings clause, the two-synapse clause, the link label) in `ADV-514/card_after_b660043b7.html` against `card_before_b660043b7.html`; if they pass, deploy from a build of the landed main and compare the live section hash with a fresh build then.
- **NO-GO consequence:** a reader who finds a wording fault changes that clause only; no number depends on it. The card stays as ADV-508 judged it (safe on claims) until then.
- **Inconclusive use:** R5's CA3-to-CA1 clause rests on an abstract plus the README (one of the two primary papers not opened); STRING and IntAct carried from 2026-11-19; the cassette map of Grik1 transcripts taken from the README, not re-derived (as in ADV-508); the hash is valid only while no other card changes.
