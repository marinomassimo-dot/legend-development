# ADV-387 predictions, fixed 2026-12-03 BEFORE opening the correction (43077319) or the paper's body

State of knowledge at fixing time: only the ADV-379 scan row (abstract level, PMID 40200555 with correction notice 43077319; companion 40277233). No body, no correction text.

## Two explanations of "interneuron-only expression suffices" (decided before reading)

- **E1 (cell-autonomous interneuron drive):** the variant in interneurons changes interneuron excitability or output in a way that disinhibits or desynchronises the network; the phenotype is carried by the interneuron population itself.
- **E2 (artefact of line or timing):** the "interneuron-only" result is carried by recombination that is not confined to interneurons (leak into other cells, early or ectopic Cre activity) or by a dose effect of the knock-in allele, so "sufficiency" is weaker than the abstract states.

## Predicted observables

| # | Prediction (before reading) | Favours | Counterexample that would break it |
|---|---|---|---|
| 1 | The correction concerns a figure, a legend, an n or a statistics label, not the main sufficiency claim | E1 stays | The correction changes which Cre line or which cell class the sufficiency claim rests on |
| 2 | Interneuron-selective expression is shown with one Cre line (a GABAergic pan-interneuron driver) and the forebrain-excitatory comparison with a second line; no PV-only or SST-only separation | E1 | A PV- or SST-restricted arm exists in the paper |
| 3 | Readout hierarchy: seizure and EEG at animal level (n = animals), cell-level patch data at cell level with n = cells from few animals | n/a | Cell-level n reported per animal |
| 4 | The phenotype in the interneuron-restricted arm is milder or later than the global arm (partial sufficiency), though the abstract says "severe" | E2 or E1-partial | Equal severity and onset |
| 5 | Onset of convulsive seizures in the global line is about P17 (abstract), i.e. at or just after the Wwox P13 to P17 slice window, so the mouse age and the Wwox slice age overlap only at the edge | n/a | Onset earlier than P14 |
| 6 | No pyramidal-versus-interneuron recording from the same genotype at P13 to P17 in this paper (kinetics reported for CA1 pyramidal cells only) | n/a | A P13-P17 interneuron patch dataset exists |
| 7 | The paper does not speak to Wwox directly: GluN2D gain of function is not a loss of a Wwox target; transfer to P3/P7 is by analogy of class only | n/a | The paper links GluN2D to WWOX or to GluN2B/GluN2A bursts |

## Predicted slice-panel outcomes (signed; revised only by a dated line after the read)

For the cell-type-selective arm of the ADV-373/377 slice panel (Wwox-deleted layer II/III, P13 to P17; d-APV-sensitive bursts as the readout):

- **O-PYR (pyramidal cells carry the NMDAR component of the burst):** the native GluN2B-NAM-sensitive fraction and the d-APV-sensitive fraction are large in pyramidal cells; PV and SST cells show a small or different fraction.
- **O-INT (interneurons carry it):** the pyramidal fraction is small and PV or SST cells show the large fraction; an interneuron-selective manipulation shortens or abolishes bursts.
- **O-MIX:** both classes show a measurable fraction.

Prior before reading (an estimate, UNCONFIRMED): O-PYR 0.45, O-MIX 0.40, O-INT 0.15. The paper can move the prior only through class-level analogy and does not measure Wwox; the move will be stated after the read.
