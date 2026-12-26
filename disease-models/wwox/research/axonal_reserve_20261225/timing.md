# NAC and sulforaphane | A sequence is part of the hypothesis

26 December 2026 · WOREE research · Review 9 · [Previous GCL comparison](gclreserve.md) · [Decision history](../resilience_combinations/README.md)

**Decision.** Keep NAC plus sulforaphane (SFN) in the first research tier. Weaken the assumption that concurrent addition will give the same result as prior induction. This distinction changes the first experiment. The NAC topic in the public Atlas led back to one acquired epilepsy report. We inspected the [2019 replacement, PMID 31145451](https://pmc.ncbi.nlm.nih.gov/articles/PMC6598637/) and checked the [editorial notice](https://academic.oup.com/brain/article/142/7/e38/5506574). The withdrawn predecessor contributes no second observation. The biomarker at issue in the notice is outside this assessment.

## What the actual comparisons resolve

**Rat comparison.** Five rats per group in the hippocampal HPLC comparison. The combination involved a week of staggered exposure to both compounds and then a week of SFN alone. SFN followed the first NAC administration by one hour in the combination protocol. SFN alone ran for two weeks. NAC alone ran for one week. The Methods say that sampling occurred at the end of each treatment. That leaves a material uncertainty about alignment of the NAC-only endpoint with the others. We could not independently retrieve Supplementary Fig. 1A. Redox markers themselves changed with time in Fig. 1A. The most useful contrast is the joint schedule versus the full SFN schedule, with a remaining difference in initial SFN timing. A new experiment needs common sampling times and matched partner timing.

**Scale check.** Our approximate visual readings of Fig. 2A in the replacement article, in nmol per mg protein for the first two rows, are below. The plotted ratio is a separate read-off. Raw values, covariance and individual trajectories are unavailable here.

| Measure | Sham | Injury plus vehicle | NAC | SFN | Joint schedule |
|---|---|---|---|---|---|
| GSH | 28 | 8.2 | 21.5 | 18.1 | 27.4 |
| GSSG | 0.08 | 0.28 | 0.19 | 0.23 | 0.15 |
| GSSG/GSH | 0.0025 | 0.035 | 0.009 | 0.013 | 0.0057 |

The authors report the joint schedule improved these measurements more than either single. The joint GSH bar is about 5.9 above NAC and 9.3 above SFN. Assuming aligned times only to illustrate sensitivity, summing the absolute single gains predicts 31.4. Independently closing fractions of the gap to sham predicts 24.75. The observed bar lies between them. For GSSG/GSH, simple addition predicts an impossible negative ratio. Thus neither a favourable comparison with singles nor proximity to sham establishes synergy. A higher GSH pool cannot identify faster synthesis.

**Neural comparison.** Fig. 2B used SFN pre-exposure for 24 hours and acute NAC in cortical cultures challenged by low magnesium. Hyperpolarization was greater with both at 25 and 30 minutes. At 30 minutes the plotted rhodamine signal was roughly −14% with both, −5% with NAC and +10% in the unchallenged comparison. The combined value moved farther beyond baseline. No paired ATP, useful output or matched electrophysiological work establishes that the larger deflection was beneficial. The authors report no in vitro antiseizure effect, with data not shown. There was no randomized comparison of the two orders.

**Longer outcomes.** Fig. 3B–E compared the joint schedule with vehicle, nine per group. First spontaneous seizures occurred at 11.7 versus 8.6 days on average. All animals in both challenged groups eventually seized. No significant frequency difference was detected during treatment or at two months. About 70% fewer seizures were reported at five months, with unchanged mean event duration. Correct alternation was 68.4% versus 40.5%, sham 66.8%. The singles are missing from these endpoints. The model followed an acquired insult and cannot answer the developmental WOREE question.

## Why sequence can matter even before cellular biology

**Entry.** In a non-neural line, large-excess NAC pretreatment reduced total cellular uptake of SFN-derived radiolabel about eightfold. Protein-associated label fell more than 28-fold ([PMID 20541518](https://pmc.ncbi.nlm.nih.gov/articles/PMC2992988/), Fig. 2A right, Results citing Table S2). The direct medium conjugation experiment in Fig. 3 used a different isothiocyanate. Radioactivity cannot resolve intact SFN. No exposure threshold can be transported to neural cultures.

**Competing explanation.** NAC pretreatment blocked SFN-associated ERK and LC3-II responses in neuronal cells. The reported pathway was NRF2-independent ([PMID 24952354](https://pubmed.ncbi.nlm.nih.gov/24952354/), abstract). In a bronchial cell line NAC attenuated SFN-induced NRF2 and HO-1 ([PMID 22065904](https://pubmed.ncbi.nlm.nih.gov/22065904/), abstract). Either altered delivery or redox signalling could contribute. These are separate readouts in different cells.

**Reversibility.** SFN appeared after incubation of the isolated SFN–NAC conjugate in human and rat plasma. Apparent permeability of the isolated conjugate was much lower than SFN in intestinal monolayers ([PMID 34202008](https://pmc.ncbi.nlm.nih.gov/articles/PMC8309207/), Figs. 5 and 7). The conjugate can act as a source of parent compound. Its presence does not establish coadministration, neuronal entry or permanent loss.

**Measurement trap.** In serum the recovery of spiked SFN fell from about 90% at 15 minutes to about 30% at two hours. Releasing thiol-bound material during analysis gave about sixfold higher average SFN in an 11-sample human plasma comparison ([PMID 37584212](https://pmc.ncbi.nlm.nih.gov/articles/PMC10472501/), Figs. 2 and 4). Total recoverable material and free parent at the moment of collection answer different questions.

## What would change the ranking?

**Timing test.** Retain matched vehicle and both singles at every endpoint. Compare SFN conditioning followed by NAC, concurrent addition, and the reverse order. Include the same medium and timing without cells. Compare accessible parent, recoverable total, intracellular exposure and target response. If differences vanish at equal intracellular exposure, prioritize delivery chemistry. If the order still matters, examine induction of assembled GCL, xCT activity and neuronal versus glial incorporation into new glutathione. If vehicle-adjusted singles reach the same performance, drop the extra partner. Require improved next inhibition over the better single at comparable work, no larger extracellular glutamate burden, and no loss of maturation. These comparisons concern experimental design only.

**Replay.** [Approximate plot inputs and formulas](timing.py) · [Scale sensitivity](timing_scales.tsv). Run `python3 -B timing.py OUT` with an existing output directory. With sham R, vehicle V and singles A and B the two illustrations use A + B − V and R + (A − R)(B − R)/(V − R). Both are counterfactual baselines. They are not interaction tests. Targeted results, captions, plotted panels and abstract checks only. The missing supplement and any shared sampling times need resolution before a stronger claim.
