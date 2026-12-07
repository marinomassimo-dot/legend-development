# ADV-589 result: generator inputs behind reader_table-027 (SCI window, 2026-12-07; figure-free by design)

```
assignment        ADV-589 (assignments/ADV-589.md on main 92c00a44b)
mandate           none bound by this window
external report   none
delegate          one legend-delegate, sonnet, effort medium (as dispatched): 7 tool uses, 59,607 tokens, under 1 minute
cost (census)     reported in the message to ADV (measured after this file is committed)
```

No removed figure is quoted here. Nothing is medical advice.

## Headline
The inputs are repaired: a regeneration now reproduces the figure-free wording, and the public row rebuilt from the
regenerated output is identical to `reader_view.tsv` in all nine columns. The blind reader also found that the ADV-588
sentence itself overstated one clause; it is corrected in the inputs **and** on the public page.

## What was edited (inputs, not output)
| File | Change |
|---|---|
| `potassium_conductances_sci43_20261110/output/hypotheses.tsv` (KH1 premise, KH4 relation) | figure replaced by the qualitative form; IT49 limit (1) and the KH4 sentence reworded |
| `potassium_conductances_sci43_20261110/build_tables.py` | the same two sentences in the script that writes the table |
| `sci43_reopen_it48_20261112/apply_it48_sci43.py` | figure removed from the dated clause |
| `generation_it49_20261112/apply_it49_kh1.py` | IT49 limit (1) replaced |
| `generation_it47_20261112/build_reader_rows.py` | premise cut-off raised for KH1 only: the figure-free premise is longer and would have lost its last words |
| `generation_it40_20261109/reader_view.tsv` | IT49 limit (1) only (the reader's finding) |

Generator output and views were rebuilt with the repository's tools, never edited by hand.

## Checks
- Chain, in a scratch copy: `build_tables.py`, then the IT48 applier, then the IT49 applier, reproduces the committed
  `hypotheses.tsv` byte for byte.
- `conditional_proposals_packages_it47.tsv`: no occurrence of the old figure form or of the "alike" sentence.
- Suites that read these packages (IT40, IT46, IT47, IT49, IT50, hypothesis package, legend_commit): all passed before
  the reader's rewordings; the landing suites rerun at the push.

## Blind source-first reader (four sentences)
| Sentence | Verdict | Action |
|---|---|---|
| S1, IT49 limit (1) | NEEDS REWORDING: "K2P-type channels respond only at higher concentrations" is not carried (the rows tested only higher levels, and a quoted, not re-read human TWIK-1 value lies near the working level); "a bath response can include" glia overstates a direct effect | reworded: no K2P-type channel was measured at that level, so a K2P share is not excluded; mouse hippocampal astrocytes, indirect contribution not excluded |
| S2, premise "neuron-autonomous" | SUPPORTED as an unresolved premise | none |
| S3, IT48 clause | last clause NEEDS REWORDING ("different cells" is inferred) | **not taken**: two paired experiments with different baseline means and cell numbers cannot be one set of cells |
| S4, KH4 | NEEDS REWORDING: the record does not show EPSPs recorded during Ba2+ | reworded: no synaptic blocker stated; EPSPs reported in current clamp |

Replicate units and species (reader): preprint, wild-type mouse auditory cortex, 26 neurons from 8 mice in current
clamp and 8 from 4 in voltage clamp; it44 rows, rat clones (TWIK-1, TREK-1), murine TASK-1 in oocytes, mouse
sympathetic neurons; PMID 19515915, mouse, abstract only. Not reached: the preprint (one request, HTTP 403, not
retried), so S3 and S4 rest on the IT48 verifier record. The final S1 and S4 wordings follow the reader's proposals
and were not read a second time.

## Other inputs still holding a figure (list only, not hunted further)
- **Not generator inputs of the conditional file, same potassium package** (internal records): `shares.tsv`,
  `decisive.tsv`, `experiment_ladder.tsv`, `outcome_matrix.tsv`, `answers.md`, `figure_notes.tsv`,
  `implied_reversal*`, the package `README.md` (including the dated IT48 note), and the ladder and matrix rows of
  `build_tables.py`.
- **Inside the regenerated conditional file, other package** (`inhibitory_defect_sci47_20261112`): drug or tool-drug
  concentrations in rows L1 and L4 (NMDA-receptor tool blocker), L2 (benzodiazepine potency shift) and L6 (gap-junction
  blocker). Same file, `ph_k2p_sci45_20261111` KP1, KP3, KP5 and L1 to L3: solution compositions, not drug figures.
- Public pages: no "figure plus Ba2+" form in any built language page (pattern search, 2026-12-07). The three SCI47 figure
  strings (tool blocker, potency shift, gap-junction blocker) are not in `index.en.html`, `index_shareable.html` or the
  package page (string search, same date).

## Decision for ADV
Whether the SCI47 package cells (L1, L2, L4, L6) get the same ADV-568 treatment. My recommendation: only if any of
those rows is ever shown on the page; that search found none of them there.
