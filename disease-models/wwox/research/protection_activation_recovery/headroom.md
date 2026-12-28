# Cycle 125 · Can antioxidant support also change the relay current?

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Separate vitamin deficiency, intracellular redox reserve and the effect of an extracellular concentration change on a channel. Keep the two ascorbate combinations as conditional comparisons. Require the extracellular increment above the existing baseline and measure both channel function and performance. A low baseline and a normal baseline might give different answers.

## 1 · Does the transporter comparison show a selective deficit?

**Transport.** [Analysis choices](asc_plan.md), [results](asc.tsv), same [mosaic experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. Guide versus mean control Slc23a2 in thalamic excitatory nuclei was 1.016, fixed-weight litter omissions 0.987–1.034. In thalamic inhibitory nuclei it was 0.890 (24 guide profiles). Cortical excitatory 0.964, PV 1.013, SST 1.067. Only six guide profiles for the cortical non-neuronal comparison. No general transporter deficiency established. Restricting the thalamic excitatory match across three arms and two Cacna1h detection states yielded only 12 effective profiles per arm in 11 strata. Treat [that apparent difference](asc_joint.tsv) as unresolved.

**Reserve.** In thalamic glutamatergic profiles Slc2a1 and Slc2a3 were 0.948 and 1.047. Gsr, Gclc, Gclm, Gss and Gpx1 were 0.955, 0.931, 1.150, 1.164 and 1.007. Different substrate routes and mixed direction. RNA does not quantify extracellular vitamin, uptake or regeneration of reduced ascorbate.

## 2 · Baseline and incremental exposure

**Margin.** [PMID 18003836](https://pmc.ncbi.nlm.nih.gov/articles/PMC6673317/) Figures 1B and 2, published central Hill fits. [Our interpolation](headroom.tsv) from 100 to 500 µM adds 6.82 percentage points of inhibition in rat sensory neurons and 0.169 for the recombinant human channel. Starting at 400 and ending at 500 µM instead gives 0.686 and 0.015 points. No parameter uncertainty propagated. A local thalamic curve is missing. In the reticular nucleus the paper separately reports 4.6 to 2.4 spikes per low-threshold response, five cells. Comparing from wash solution can exaggerate the modifiable range in tissue.

**Exposure.** [PMID 8982976](https://pubmed.ncbi.nlm.nih.gov/8982976/), abstract, zero-net-flux extracellular estimate 416 ± 66 µM, six rats. [PMID 8818636](https://pubmed.ncbi.nlm.nih.gov/8818636/), abstract, five healthy adults in an ascorbate and ubiquinone study had a reported 28% CSF ascorbate increase. These measurements refer to different compartments and species. The illustrative 400 to 500 comparison is not derived by combining them. No pediatric WOREE interstitial increment established.

## 3 · Redox control can have either sign

**Opposition.** In [PMID 26931411](https://pmc.ncbi.nlm.nih.gov/articles/PMC4929317/), Figure 3, 300 µM ascorbate inhibited sensory currents more in wild type than the H191Q mutant. With added zinc, free L-cysteine brought wild-type current to 122.4% of baseline versus 97.9% in mutant cells. Chelation, local metals and redox state matter. L-cysteine is a different exposure from NAC. A direct interaction between NAC and ascorbate remains untested here.

**Overshoot.** [PMID 35079122](https://pmc.ncbi.nlm.nih.gov/articles/PMC9126813/) Figure 3. Developmental oxidative stress in Gclm-null mice with an additional challenge affected reticular PV and perineuronal-net markers. NAC increased T-current at resting potential above the wild-type comparison, with no detected change in the tested tonic-to-burst transition thresholds. Increased staining does not count new neurons. A larger current cannot by itself justify a functional prediction. This offers an explicit test of divergent recovery times in the same class of cell.

## 4 · Correcting deficiency and preserving function

**Deficiency.** [PMID 30172223](https://pmc.ncbi.nlm.nih.gov/articles/PMC6162152/), Figures 2–3. Lowering ascorbate in Gulo-deficient mice increased susceptibility to a kainate challenge. Pilocarpine and PTZ endpoints did not show a corresponding effect. Event timing is sensitive to nonresponders. The challenge comparison supports measuring glutamate handling alongside channel behavior. It cannot establish CaV3.2 mediation or benefit from increasing an adequate pool.

**Test.** For the two pairs keep each constituent and a reference. Separate baseline status, extracellular reduced vitamin change, neuronal GSH recycling, native low-threshold current and correctly timed relay output under comparable initial activity. A biochemical gain with lost cue discrimination fails. A current change that precedes a redox pool change and depends on extracellular metals would shift attention toward the channel. If baseline vitamin is already sufficient, retain the simplest explanation of low additional channel sensitivity.

**Replay.** Run [asc.py](asc.py) using CACHE and OUTPUT per cycle 120 with [additional verified columns](asc.sha256). Run [headroom.py](headroom.py) with OUTPUT for the two published fit calculations. These are sensitivity calculations without a therapeutic dose conversion.

**Next four questions.** Do other reticular currents compensate an overshoot? Is the marker change due to PV detectability rather than loss? Is a metal-dependent effect plausible in the same cellular compartment? Do the pair comparisons have joint delivery and independent functional evidence?
