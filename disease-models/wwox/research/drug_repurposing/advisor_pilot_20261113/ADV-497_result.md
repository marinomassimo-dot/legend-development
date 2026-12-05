# ADV-497 result: perampanel row of the cycle register, 17.0 points and "Highest priority" closed

SCI window, 2026-12-05. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in any file of this increment. No delegate, no mandate bound, no outside contact, SCI_CODEX not contacted, ADV-407 not read, no classifier or safeguard refusal occurred (no Write was refused), no challenge page met. Nothing is live.
Cost (`session_model_census.py --json --dir` own project folder, before this line): 61 turns, one window, claude-sonnet-5-5 only, effort high, birth context 32,534, peak context 124,397, cache read 5.10 M, output 32,555 tokens. No delegate.
Files (folder `advisor_pilot_20261113/ADV-497/`): `PREDICTIONS_before_edit.md` (fixed before the isoform tables were opened), `rederive_ranges.py` and `LOG_rederive_ranges.txt`, `check_added_text.py` and `LOG_no_dosing_and_numbers_check.txt`, `LOG_section_check_landed_c202fe812_vs_new.txt`, `LOG_dose_scan_new.txt`. Edited: only the Perampanel row of `cycle_20261123/README.md`, plus one dated correction paragraph under the table of the same file.

## Headline

**The perampanel row now carries the n and the three ranges of the 17.0 points and no longer says "Highest priority". Against the build of landed main `c202fe812` (242 cards) only the perampanel card changed (3,548 to 4,279 characters), the card keeps its tag "Targeted comparison", and the new section hash is `7f081f7d8e531c066f1558dc8a011fb64272c30c007f290e5a21013a26f9f677` on landed main `59805bae0` (base `1c9e4299…0945`; on `c202fe812` alone it was `d947fb87…18de3`, from `6e533eed…1647`).** The expected live hash after a deploy of this landing replaces whatever earlier hash was recorded.

## Predictions against outcome

| Prediction (file `PREDICTIONS_before_edit.md`) | Outcome |
|---|---|
| 1. All three ranges reproduce to one decimal from the per-library table | **Confirmed.** Recomputed from `isoforms.tsv`, model neuronal_hippocampus, replicate unit = library (2 control, 3 knockout; mouse, P17 bulk hippocampus, neuronal deletion): primary 38.04% to 55.06%, +17.02 points; leave-one-out +12.56 to +22.09 (five runs); all unclassified transcript abundance assigned against or for the contrast, all libraries kept, **+1.53 to +27.87**; both together **−1.31 to +32.62**. The stored row of `isoform_summary.tsv` gives the same four pairs. One of the ten relabelings gives an equal or larger positive difference and two an equal or larger absolute difference. |
| 2. ADV-488's "−1.3 to +27.9" came from joining the combined lower end to the single upper end (explanation a), not from a stored range (b) | **Confirmed (a).** The recomputation gives exactly that mixed pair (−1.31 to +27.87) as "lower end of combined, upper end of single"; no stored row holds it; the string +32.6 is absent from the kainate README (0 matches), it exists only in the summary table. Counterexample not found. |
| 3. No file ranks perampanel against the other three compounds with a stated criterion | **Confirmed, with one nuance.** Search of 2026-12-05 on commit `c202fe812`: file names beginning "ranking" and the earlier phrase by content (it occurs only in this row and in later review notes). The one compound ranking found, `ranking_it8_p9_20261029/ranking.json` (as of 2026-12-03), groups interventions by the quality of their WWOX-system readouts, says its groups are not an efficacy order, and names perampanel only as an untested sibling inside one class row. The only stated basis for the order is the kainate analysis's own decision line ("Prioritize the juvenile hippocampal release prediction for a circuit-specific test"). So the row cannot support a ranking of the drug; it supports an order of experiments. |
| 4. A wording that starts with neither "Highest priority " nor "Prioritize " moves the card to another section | **Confirmed by accident, then repaired.** My first draft began "Prioritize," (comma); the generator tests `startswith("Prioritize ")` with a space, the card fell to "Assessment available" and the section hash changed beyond the card. Rewritten to start "Prioritize a juvenile test…"; rebuild: tag "Targeted comparison", only the card changed. |
| 5. Card +100 to +450 characters; only the named numbers new; other cards byte-identical; 0 unreviewed dosing hits | **Partly wrong.** Card +731 characters (3,548 to 4,279; the first draft was +1,015 and was tightened). Numbers new on the card are exactly 2 versus 3 libraries, +1.5, +27.9, −1.3, +32.6 (and 17.0, 38.0, 55.1 moved), all held. Other cards: none differ. Dose scan: 0 unreviewed hits, 5 reviewed non-dosing hits, 42 files, same as the base build. |
| 6. No script or test pins the cycle README; a dated qualifier is allowed | **Confirmed.** `cycle_20261123/README.md` is named only by the page generator and by a test fixture; no hash pin, no freeze list. It is an archived register ("effective 17:05 UTC"), and its own convention for later change is a sentence added in the text with a pointer. |

## What changed in the row, and how history was kept

New first block of the row (replaces two sentences): "Prioritize a juvenile test of two potentially opposing hippocampal effects, as a research order only: suppression of postsynaptic kainate currents and a possible change in presynaptic glutamate release. The basis is the decision of the linked kainate analysis, not a score: a fall in net firing under perampanel would leave the presynaptic question open. No ranking of perampanel against the other compounds of this register is supported, and no use is proposed. In juvenile (P17) neuronal-deletion mouse hippocampus the estimated share of Grik1 transcripts with the GluK1c-like insert was 38.0% in controls and 55.1% in knockouts (+17.0 percentage points): a descriptive contrast of 2 control versus 3 knockout libraries, not a test. Leaving one library out gives +12.6 to +22.1, reassigning all unclassified transcripts against or for the contrast gives +1.5 to +27.9, and both together give −1.3 to +32.6." The next two sentences of the row (adult P47T, myelin signature), the "next comparison" cell and the links are unchanged.

**History.** The file has no freeze rule, but the page reads the row verbatim, so the repair had to be in the row. The earlier wording is kept, quoted, in a "Dated correction, 5 December 2026 (ADV-497)" paragraph directly under the table (no link in it, so no card's link list changes), together with the reasons, the file the ranges were recomputed from and the −1.3 to +27.9 mix-up. Git holds the previous text. No other row, card or file was edited.

## Measured

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: this worktree at the landed main `c202fe812` (hash equals ADV-492's recorded `6e533eed…1647`) | 242 | `6e533eede496364bcbfa4cc6dc6049cbdeaf35db9e33dc5fa914578aa1be1647` | 455,681 |
| New: that tip with this increment | 242 | `d947fb87500004daf8335162e779f86536e24d8133504a55648c4b0b6abe09fc` | 456,414 |

**Re-measured after merging the landed `main` `59805bae0` (ADV-493 and ADV-495 had landed first; the card count stays 242):**

| Build | Cards | Section SHA-256 | Bytes |
|---|---:|---|---:|
| Base: landed `main` `59805bae0` (built from `git archive`) | 242 | `1c9e4299f3b86d0068b1eac4731cebaccf8fcc60c4b71d1f0df10729579a0945` | 464,732 |
| New: that tip plus this increment | 242 | `7f081f7d8e531c066f1558dc8a011fb64272c30c007f290e5a21013a26f9f677` | 465,465 |

Changed against that base: `perampanel` only (`LOG_section_check_landed_59805bae0_vs_new.txt`; no-dosing, numbers and dose-scan logs with the suffix `_after_merge`: 0 unreviewed hits, no dosing pattern, no number outside the held sources). **The hash to expect after a deploy of this landing, if nothing else lands first, is therefore `7f081f7d…f677`; the earlier pair (`6e533eed…1647` to `d947fb87…18de3`) is the build on `c202fe812` before ADV-493 and ADV-495 landed. Any further landing changes the section hash again; compare card ids first.**

Built with `repurposing_shareable_package.py --pages-out <empty dir>` (the script ADV-464 used) and compared with the ADV-464 method (`ADV-492/card_text.py --compare`). Changed: `perampanel` only; added none, removed none. Local checks: `repurposing_view.py check` exit 0, `repurposing_shareable_package.py --check` exit 0 ("package is current"), `test_repurposing_compound_analyses.py` OK. Automated no-dosing check (`check_added_text.py`): no match for mg, mg/kg, µM, nM, mM, IC50, dose, dosing, concentration, exposure, titration, ppm, µg, ng/mL, body weight, per kg, i.p. in the added card text, the whole new card, the whole row or the dated paragraph. Dose scan with its reviewed list (ADV-476): 0 unreviewed, 5 reviewed non-dosing.

## For ADV (observations outside the perimeter, nothing edited)

- The **ethosuximide row** of the same register carries "Highest priority for direct Wwox seizure evidence"; its basis is stated (direct Wwox mouse evidence, six mice per arm), so it is not the same problem, but the generator treats "Highest priority " and "Prioritize " alike, and no file holds a cross-compound order.
- `continuous_compounds/perampanel/reviewed_delta_20261204.md` section 7 (rows P5 and P6) still says the two sentences are "NOT changed". That is now stale; a one-line dated pointer to this result is the only edit needed, and it was not made because the assignment names one row of one file.
- The card's evidence block still shows "Research question At juvenile CA3 …" without a colon (generator output, P10 of ADV-488).

## Validation rule

- **Decision named:** whether the perampanel card is clean for the final blind reading; the live section hash to expect (`7f081f7d…f677` on `59805bae0`, 242 cards).
- **Minimum useful result:** reached: the 17.0 points carries n, replicate unit, species, both ranges and "descriptive, not a test", the ranges re-derived from the per-library table; "Highest priority" replaced by what is ordered against what and on which basis.
- **GO action:** deploy `main` after this lands and compare the live section hash with `7f081f7d…f677` (or recompute the base if more landed); then assign the final blind reading of the perampanel card only.
- **NO-GO consequence:** if the row wording is rejected, the perampanel card keeps an unqualified "rose 17.0 percentage points" and "Highest priority" with no stated basis in its collapsed evidence block.
- **Inconclusive use:** the unread ILAE book and the figure marks left open by ADV-492 decide nothing here.
