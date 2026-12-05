# Ganaxolone and native chloride: reviewed corrections of 2026-12-04 (external report MDT_32)

Research use only. Not medical advice. No dose, concentration or exposure figure appears here, and nothing here is guidance for any individual.

**Basis.** An external exploratory report on ganaxolone, native chloride and Kv3-dependent recruitment of inhibitory neurons was checked by Strategy Lead against its sources on 2026-12-04. This note records only the checked corrections. It reads no primary full text of its own and carries no read receipt. The full report stays private. Existing material: [native conductance and chloride recovery](../../ganaxolone_chloride_recovery_20261123/README.md), [neurosteroid replacement and disposition](neurosteroid_replacement_and_disposition_20261127.md).

## Corrections

| # | Item (source, figure or table) | What the check found | Limit |
|---|---|---|---|
| 1 | Bretón 2021 (PMID 34634460), Methods, Table 1, Fig. 4H: recording solution and resting potential | The solution for spontaneous IPSCs is high chloride (140 mM KCl). A whole-cell recording in it does not measure the endogenous gradient, its recovery or its effect on spiking. The IPSC frequency and amplitude deficit has several compatible causes, besides the limits of tests on nested events; it does not alone identify release probability or receptor conductance. Mean KO resting potential is −73.62 mV (WT −79.25 mV, putative pyramidal cells, mouse), while −60 mV is the leak reversal the model chose. Leak reversal and effective resting potential can differ. | The model must be shown to reproduce the observed resting potential. Effective volume, PV firing rate, KCC2 and the ganaxolone and Kv3 gains are also choices. Jedlicka is a modelling precedent for load, not a WWOX calibration. |
| 2 | The shunt control (F2) | With E_GABA following V_m instant by instant, g_GABA × (V_m − E_GABA) is always zero, so a control implemented as described cannot measure shunting. Shunting appears only with E_GABA fixed at the reference rest and V_m free to respond to concurrent excitation. Arithmetic counterexample, not a WWOX estimate: a leak of 7 nS plus 5 nS lowers incremental resistance from 142.9 to 83.3 MΩ (−41.7%) even with zero initial GABA current. | The 36/38 classification and the optimised cut-point keep the simulator's own scenarios inside the evaluation and do not validate a biological 4–5 mV threshold. Spike suppression or facilitation needs concurrent excitation of comparable size. |
| 3 | Time scale (LEGEND re-analysis of Bretón Fig. 1D, already independently verified) | 110 of 119 events fall in bins fully under 2 s, median duration 0.66 s. A continuous 10 s train tests a high-load condition and is not the typical burst. The late window must also be judged between events and on the next burst. Magloire 2019 Fig. 5f (adult control mouse, focal seizures, late PV activation): +45.77% (mean of individual ratios) lengthening, and increased KCC2 reduces the difference (−0.62%). | Those are PV interventions in another model, without ganaxolone, selecting seizures still running at the long delay. They challenge the generalisation "perisomatic output is protected". |
| 4 | The Kv3 comparison | Informative only if the probe is shown to raise late PV recruitment and synaptic delivery in the preparation. Rosato-Siri, Feng and Boddum study other contexts and modulators, so a 1.8× firing gain in WWOX is not fixed and more spikes do not imply proportionally more late release. The F6 interaction of about −24 points is a departure from the chosen rule inside the model, and the stated p compares the combination with vehicle, not the interaction contrast. The report's own scenario gives the baseline set point only +0.5 points of late effect, so its separate prediction that changing that set point removes the antagonism is not shown. | Simulations give no basis for any regimen. |

## What this does to the decision, and what it does not change

- **Does:** keeps the ganaxolone/Kv3 inversion as a conditional prediction and the current order. The in-silico delta is to test whether the two compounds change order when the model keeps the shunt and moves from the continuous train to a short burst, interval and new event, with initial load and recruitment explicit, using the distributions LEGEND already extracted, and with late discharge and pre-event recovery compared separately. If the inversion appears only with the continuous train, it is restricted to that regime. If it survives in WWOX-compatible regimes, the prediction on spiking and recovery is fixed before the next check. The first challenge stays a verified Kv3 improvement in inhibitory recruitment.
- **Does not change:** the order of compounds, the ranking, any clinical priority, any reason to send a test to the Founder. No duplicate assignment to SCI_CODEX: the burst window and the Magloire precedent are already in the verified dossier.
- **Not claimed:** that ganaxolone helps or harms; any exposure, regimen or transfer to a patient.

## Qualifier repairs applied to the public card, 2026-12-04 (ADV-481, from the blind read ADV-477)

Research use only. Not medical advice. No dose, concentration or exposure figure of any drug appears in this section.

| Card sentence changed | What it says now, and its source | Label |
|---|---|---|
| "the model's leak reversal (−60 mV) differs from the observed knockout resting potential (−73.62 mV)" | The −60 mV is named as the leak reversal an external exploratory simulation chose (not published here, not a measurement). The −73.62 mV is the mean resting potential of layer II/III pyramidal neurons in neuron-specific (Synapsin-Cre) Wwox-knockout mouse neocortical slices, 40 cells from 15 mice, ages P13 to P17; wild type −79.25 mV, 13 cells from 5 mice (Bretón 2021, PMID 34634460, Table 1, row "Resting membrane potential", columns "PY – S-WT" and "PY – S-KO"; the table does not name the error type, so none is printed). A leak reversal and a resting potential are different quantities. | Printed numbers unchanged |
| "published inhibitory-current recordings" | Names the paper: Bretón 2021, mouse neocortical slices; the high-chloride solution is its own Methods choice for spontaneous inhibitory currents (ADV-477 read). | which paper |
| "before ranking ganaxolone against a Kv3 probe" | "Which of ganaxolone and a Kv3 probe ... changes the simulated outcome more under each pattern is the open comparison." The word "ranking" read as a preference list. | wording only |
| glosses | tonic current, Kv3, shunt control and C19 each carry one clause. | wording only |
| collapsed text, "Retain as a symptomatic antiseizure research comparator" | "Stays a research comparator; the term 'antiseizure' names its drug class, and no seizure effect of ganaxolone is shown in the WWOX evidence held here." The first words are chosen so that the page generator keeps the card in the same group as before (the group is derived from the text; a build showed no card moved). | recommendation reading replaced |

The corrections table above is unchanged. Not claimed: that the simulation is wrong; only that the card cannot present its −60 mV as an observation.

## Second repair round, 2026-12-05 (ADV-492, from the second blind reading ADV-488)

Research use only. Not medical advice. No dose, concentration or exposure figure of any drug appears in this section.

| Item (ADV-488) | Status | What the card says now, and its source |
|---|---|---|
| G1 | APPLIED, re-read | Bretón 2021 (PMID 34634460, PMC8609180) Table 1, row "Resting membrane potential", columns PY – S-WT (−79.25 ± 1.99) and PY – S-KO (−73.62 ± 1.36, marked "*"), last row "N's (# cells/# animals)" 13/5 and 40/15; the table's note: "* indicates p < 0.05 as compared to S-WT controls. Unpaired t-test"; the table does not name the type of the ±. The card adds the p < 0.05 mark and the unnamed error type. |
| G2 | APPLIED | "or who may respond" removed from the first sentence of the limit cell. |
| G3 | APPLIED | The reopen condition is worded from `neurosteroid_replacement_and_disposition_20261127.md` (one comparison and reopen condition): a matrix-matched mixture deficit that closes after selective restoration of the measured physiological composition in a common receptor preparation. |
| G4 | APPLIED | Re-worded from the same note, section on the substrate and product comparison and the regional study: in a mouse study without Wwox manipulation (germ-free against conventional, Diviccaro et al.) one steroid fell in plasma and rose in hippocampus; in adult wild-type dentate granule cells (Carver and Reddy, each ligand tested separately; point estimates) the product-minus-precursor difference changes sign with the level tested. Levels and p values are not copied; they are in the note. |
| G5 | PARTLY APPLIED | The link label "Disposition and replay" now reads "Neurosteroid replacement and disposition note". The labels "Details and conventions" and "PAQR and progenitor fate" belong to the cycle register of 2026-11-23 (outside this assignment). |
