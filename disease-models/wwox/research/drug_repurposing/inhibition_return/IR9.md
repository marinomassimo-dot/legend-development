# IR9 · When added anion load removes a useful gain

[Prior question](IR8.md) · [analysis plan](reserve_design.md) · [affine reconstruction](reserve.cpp) · [aggregation](reserve_summary.py) · [sensitivity grid](reserve_grid.tsv) · [position-specific](reserve_threshold.tsv) · [paired](reserve_paired.tsv)

## 1. The same 60 profiles

The first returning response was usually more fragile within the same profiles. Start with the 288 synthetic profiles of IR8. At a 3 ms inhibitory lead, 138 meet both reference requirements. Sixty of these show a useful gain at **both** positions when decay is prolonged with unchanged peak and no additional ion load. As the imposed starting chloride rises from 10.2 mM, 54 lose this advantage first at the first probe, two tie and four lose it first at the fourth probe. Restricting to those with a prior deficit at both positions leaves 50, two and four out of 56. This selection favors profiles that respond at both positions. The two endpoints share inputs, assumed weights, noise model and reference conditions.

| Profiles with starting gain | Starting count | Median added chloride at first loss, mM | 10th to 90th percentile, mM |
|---|---:|---:|---:|
| First, independently eligible | 71 of 180 | 0.13 | 0.03–0.34 |
| Fourth, independently eligible | 182 of 239 | 0.84 | 0.28–1.41 |
| First, gained at both | 60 | 0.14 | 0.03–0.36 |
| Fourth, gained at both | 60 | 0.66 | 0.23–1.16 |

These are empirical order statistics on a grid in 0.01 mM steps with one extra point at 1.28215 mM, holding pH fixed. None of the initially positive profiles in the first two rows retained benefit through 2 mM or regained it after loss. Counts describe synthetic inputs and crossing a chosen margin. They estimate neither a cellular tolerance nor a prevalence in disease.

## 2. Try to erase the comparison

At simultaneous onset the first gain disappears entirely, while 140 of 238 eligible fourth responses show gain. At a ten-point margin with a 3 ms lead there are zero first and 138 fourth gains on separate denominators. In both cases the intersection needed for the paired comparison vanishes. The conditional ordering in section 1 is therefore a weaker inference than the need to examine early and late function separately.

**Numerical check.** For a fixed inhibitory waveform and initial voltage, subthreshold voltage at each instant is affine in the assumed reversal. Counting first threshold crossings over common noise paths gives the two endpoints independently of the direct voltage integration in [IR8](duration.cpp). The code checks the crossing and premature-response counts for each drive, position and timing at zero and the added-load endpoint. This is a coding cross-check of the same model. Crossing the reference and preserving timely transmission are stricter requirements than raising inhibitory gain.

**Completed sensitivity checks.** [Individual changes of classification](duration_validation.tsv) use the first 96 profiles at a −3 ms lag with position-specific eligibility. A half time step and another random seed together changed the classification of three first and one fourth response for longer decay at fixed reversal. Switching the assumed voltage profile to the ordinary fit instead changed 14 first and **45 fourth** classifications. Fourth-response gains went from 61 to 36 of the 96 original inputs. Eligibility itself changed in 37 profiles, and even among those eligible under both fits, 29 classifications changed. With added load, gains in this subset fell from ten to zero. The observed waveforms dominate the numerical uncertainty in this comparison.

The paired comparison also changes membership. With a half step and new seed, 18 of 22 initially dual-positive profiles lose gain first at the initial position. With the ordinary fit, 18 of 19 do. This conditional pattern is more stable than the identities of the responding profiles. Both simulations pass the independent affine reconstruction at both endpoints. These are repeated calculations on existing inputs.

## 3. How much of the conditioning charge would need to change?

[Finite-force check](finite_drive.py) · [sweep](finite_drive.tsv) · [equivalent shifts](finite_equivalence.tsv)

Take 8 mM resting chloride, a 2.2 mM excess after the original conditioning load and the phasic area ratio 1.583 from [IR8](IR8.md). At constant driving force, the two matched medians require 11% and 51% of the original excess to scale with this response. The unknown fraction could be zero. Counting every inhibitory event as equally affected overstates the case for extra loading.

At a fixed voltage, allow influx to decline as intracellular chloride approaches equilibrium. With extracellular chloride at 130 mM, set the gap to equilibrium to 130 exp(V F / RT) − 8. Choose total relative permeability so the original load fills 2.2 mM of this gap. Multiply permeability by 1 + f (r − 1), where f is the affected fraction and r the relative area per conditioning period. Remaining distance then falls exponentially. This tests one feedback under constant voltage with no active extrusion.

At −45 mV, full dependence on the longer waveform adds 1.141 mM versus 1.282 mM with fixed driving force. Including the group frequency ratio 5.6/6.4 in [Modgil et al., Table 2, ganaxolone columns](https://pmc.ncbi.nlm.nih.gov/articles/PMC5148695/) gives 0.765 mM. Including the amplitude ratio as well gives 0.809 mM. The frequency change was statistically unresolved. Products of group means do not estimate individual charge. The unmeasured fraction, voltage during conditioning, compensatory extrusion and actual event rate could each overturn the calculation.

The same shifts in mixed reversal as 0.14 and 0.66 mM chloride are +0.284 and +1.315 mV. With other ions and CO₂ fixed they could also be produced by intracellular alkalinization of 0.021 or 0.089 pH units in the model. At fixed pH the corresponding CO₂ changes are about +4.9% and +22.9%. This is equivalence of reversal shifts only. Fluxes differ. A chloride-only interpretation needs a pH measurement and a bicarbonate constraint.

## 4. Rival explanations and decision

Two independent readings of **the same recorded programme** narrow interpretation. Strategy Lead's interval analysis (local commit 7ccb402e5, interval296, Beyond pulse nine) retained 25 connections supported in both orders. The extra early change under strict matching spanned +0.0455 to +0.0576 mV across slice omissions and crossed zero with time matching alone (−0.0202 to +0.0294). In same297 at f690c6f45, 17/25 improved in both phases in aggregate but only four did in each order separately. This contrasts different gap lengths. IR3 contrasts recovery with the pre-gap response. Neither analysis establishes single-connection reliability or an independent biological replication.

Kepler's separate K6 assessment (local commit db72647b4, sections 1–2) distinguishes pH at the terminal from pH in the target and extracellular space. A changed axonal response could alter the apparent cost of release before postsynaptic ion handling becomes relevant. Test the same arrival and local response before assigning an anion mechanism. A fresh reader likewise challenged the conversion of a voltage ratio into a conductance ratio, citing changing driving force and temporal summation. Prior context was visible. An apparently restored late response could arise through a different route.

**Decision.** Demand effective veto and timely useful transfer at each position at the same input. A stable reversal with loss of synaptic conductance points back to output per terminal arrival and local receptor availability. A moving reversal with a stable conductance prioritizes native gradient recovery. An improved first response cannot license adding a second modulator. Current combination and individual orders stand.

## Conclusion and next questions

The strongest objection is that the same voltage attenuation might already include an ion shift. Applying a second penalty while treating the entire attenuation as weaker conductance could count the same change twice.

1. Does the public sample provide a second voltage widely separated within the same connection at the same gap?
2. Can a common fractional conductance change or pure reversal shift explain all returning positions at the measured scale?
3. Which residual-current or reference choice most changes this test?
4. Which contrast would discriminate these mechanisms without mistaking a generic reduction of activity for recovery?
