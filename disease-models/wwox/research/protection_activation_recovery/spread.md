# Cycle 118 · Shared activation can give way to local recovery

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** A distant cortical site can show a response with the same sign during a local perturbation, yet show different recovery after it ends. This motivates simultaneous recording at both sites. It cannot identify propagation without a pathway test. Reassessing the creatine counterexample leaves the direction of the glutamine interaction unresolved at plausible exposure.

## 1 · Reverse the manipulation

**Activation.** [Analysis note](spread_plan.md), [Zucca et al., Fig. 3](https://elifesciences.org/articles/26177), PMID 28509666. Same study family as [cycle 117](two_clock.md). In non-anesthetized animals, local PV or SST activation during an Up state reduced the recorded potential by 13.89 or 14.92 mV respectively, with all six observations negative in each panel. During a Down state, the corresponding changes were −0.55 and −0.65 mV. Less room for further hyperpolarization offers a simple explanation. The two directions of intervention used different time windows. [Calculated means and deletions](spread_voltage.tsv).

## 2 · Two sites and two times

**Restricted.** [Figure 6 supplements 1 and 2](https://elifesciences.org/articles/26177#fig6), PMID 28509666. During anesthetized recordings, local activation reduced multi-unit firing at both sites in 10/10 PV and 9/9 SST observations in supplement 1. Restricting illumination to a 200 µm spot in supplement 2 left the sign concordant in 6/6 and 7/7 respectively. In the restricted PV panels the mean within-animal percentage changes were −98% and −86%, but absolute mean changes were −67.4 and −6.82 Hz. Baselines differed sharply (68.92 vs 8.70 Hz). Use the six PV rows present in the two numeric panels. The averaged histogram legend lists seven. Do not equate equal signs with equal magnitudes or claim independent replication across panels.

**Release.** In supplement 5, local PV suppression during light increased multi-unit firing at both sites in 12/12 animals. After the light, only 7/12 had the same sign of change from baseline. Corresponding same-sign counts under SST suppression were 12/13 then 8/13. The after window is only 100 ms against a 500 ms light window. A return toward zero makes signs sensitive to noise. The observation cannot by itself establish active decoupling. [Raw scale, fractional changes and sign counts](spread_spikes.tsv). Match time windows and control for the shared cue before testing persistence.

**Independent check.** In [awake sleep-deprived rats, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3085007/), PMID 21525926, 76.9% of frontal and 82.8% of parietal OFF periods were local in the two-site comparison. [Callosal study, Figs. 7–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC7363462/), PMID 32541070, supports a role for anatomical connections in the spatial spread of sleep slow waves. [Wwox S-KO, Fig. 2D–E](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/), PMID 34634460, gives a different warning. Layer II/III led V by a median 33 ms at 4–6 Hz whereas layer V led by 9.5 ms at 100–400 Hz in bursts. No single origin follows from one frequency band. Test if selectively interrupting the local connection removes the distant response at matched initial event and shared thalamic activity.

## 3 · Reopen the creatine interpretation

**Boundary.** The [5 mM rat bath result](two_clock.md) directly challenges compatibility in that assay. [Rat systemic exposure, abstract](https://pubmed.ncbi.nlm.nih.gov/12742622/), PMID 12742622, found limited brain accumulation in tissue. Neither total brain creatine nor a labelled dose gives free interstitial concentration. No match to the adverse bath exposure has been established here.

**Counterweight.** [Rat brain injury, abstract](https://pubmed.ncbi.nlm.nih.gov/30742861/), PMID 30742861, found that chronic creatine preserved hippocampal GAD67, GAD activity and PV cells. Survival could preserve tissue enzyme activity. [Striatal cultures, abstract](https://pubmed.ncbi.nlm.nih.gov/16045451/), PMID 16045451, found more GABA-immunoreactive neurons under chronic creatine. Neither experiment measures formation of new GABA per surviving terminal under the proposed pairing. Retain the high-exposure warning. Withdraw its extension to an assumed ordinary exposure penalty. Galeno retains the hold. Switching from an acute bath to a verified loaded state is central to this comparison.

## 4 · Can a smaller recycling pool identify energy failure?

**Filling.** [Hippocampal GABAergic transmission, abstract](https://pubmed.ncbi.nlm.nih.gov/24094108/), PMID 24094108. Depletion of cytosolic transmitter reversibly reduced the recycling pool. [Mixed brainstem synapses, Fig. 7B–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC3639006/), PMID 23486948, showed an increase to 204% or 211% of baseline inhibitory current after presynaptic glutamate uncaging with or without intervening activity. A smaller pool can thus reflect transmitter availability. Neither study fixed bouton ATP.

**Energy.** [Presynaptic ATP depletion, Fig. 6F–H](https://pmc.ncbi.nlm.nih.gov/articles/PMC5924824/), PMID 29430661, slowed replenishment in an excitatory terminal. Sample the recovery curve, not just its endpoint. Compare local ATP, quantal size, cycling and successful release. Recovery of quantal size with precursor before any ATP change would favor supply, whereas restored replenishment at fixed content would favor energy. Measure absolute late inhibition at matched delivered spikes.

**Replay.** Run `python3 spread.py CACHE OUTPUT` beside [two_clock.py](two_clock.py). The [parser](spread.py) validates [seven source hashes](spread.sha256) for Fig. 3 and Fig. 6 supplements 1, 2 and 5, verifying matching animal labels within each site pair. Fractions average individual changes relative to baseline. Signs exclude exact ties. These summaries reference one intervention study.

**Next four questions.** Do Wwox-guide PV and SST profiles differ in transmitter supply versus reserve machinery? Does loss of precision precede a failure of GABA filling? Which creatine experiment separates loading from extracellular action? Could timed inhibitory recruitment mask a postsynaptic chloride limit?
