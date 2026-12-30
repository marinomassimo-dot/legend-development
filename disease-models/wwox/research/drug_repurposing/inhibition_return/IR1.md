# IR1 · When does a returning impulse regain control?

**Decision.** Preserve the first returning response as an endpoint alongside the following three. Follow the same weak challenge without inhibition and with it. An apparently restored voltage trace could hide poor control, and a small voltage deflection could accompany effective inhibition. The relevant benefit is the change in target spike probability with correctly timed inhibition at comparable background excitability, without losing useful responses or increasing late pathological firing. Also retain absolute effects at fixed input to expose global suppression.

[Working forecast](IR1-design.md) · [bulk](bulk.tsv) · [nuclei](pools.tsv) · [external functional comparison](synphys.tsv) · [data integrity](synphys_qc.tsv). All molecular ratios are descriptive loss/reference, and all public model comparisons are preclinical.

## 1. Recruitment versus conduction

In the [Nappi programme, AES 2026 abstract 1.019, Results](https://aesnet.org/abstractslisting/cellular-and-circuit-dysfunction-driving-targeted-therapy-in-wwox-epilepsy), loss in inhibitory neurons was sufficient for spontaneous seizures in mice. Altered recruitment and impaired excitability give this route direct support. The abstract does not resolve a PV subtype, identify an intervention here or show that the evoked signal reaches a terminal during recovery.

[Bretón et al., Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) report somatic action potential amplitude 60.78 to 45.03 mV in pooled WT/heterozygote versus knockout interneurons (5 cells/4 mice and 6/5). This 25.9% decrease supports checking bouton invasion. It cannot establish propagation failure, impaired calcium entry, or a specific channel. A spike reaching the soma but failing in a bouton would separate conduction from recruitment. The small mixed sample cannot exclude an intrinsic firing defect in a subtype. A current step and circuit recruitment test different functions.

## 2. Sparse measurements and denominators

The [same paper, Fig. 4G–H, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) gives spontaneous inhibitory current amplitude 57.3 to 27.5 pA and frequency 10.3 to 8.4 Hz in superficial pyramidal neurons (14 cells/7 control animals, 9/5 loss). The control subgroup counts in the caption sum to eight animals and may overlap or contain an error. Retain the reported pooled count. Event distributions do not supply animal-level precision. No recovery interval, presynaptic arrival, GABA per impulse or native chloride can be calculated from these summaries. See the [earlier audit](../inhibitory_defect_sci47_20261112/README.md).

In postnatal synapsin-deletion mouse tissue, Syt2 relative to Syp + Sv2a + Vamp2 + Syn1 is 0.562 in hippocampus and 0.541 in cortex. The broader fast release panel gives 0.725 and 0.625. Both decreases persist with each individual library omitted. Against Rims1 + Rims2 + Bsn + Pclo the Syt2 ratios become 0.949 (range 0.791–1.186) and 1.193 (1.111–1.272). In cortex the reference itself is at 0.556 of control. An isolated Syt2 deficit is a weaker account than a broader disturbance. The sign reversal is a property of the reference.

In week-15 human organoids SYT2 relative to the general presynaptic panel is 3.160, in the opposite direction. Relative to GAD1 + GAD2 + SLC32A1 it is 0.120, but the omission range reaches 1.033. The latter denominator rises about ninefold from a small baseline. No estimate here measures SYT2 within human PV cells. In the P17 mouse hippocampus the permissive inhibitory gate retains 37 reference and 41 loss nuclei with just 1 and 5 Syt2 UMIs, respectively. Requiring Pvalb detection leaves one nucleus in each arm, neither with a Syt2 count. These pools cannot adjudicate selective loss in mature PV cells.

[Mouse CA3, Figs. 7–9](https://pmc.ncbi.nlm.nih.gov/articles/PMC6621818/) shows preserved agonist responses alongside a falling sucrose-evoked signal at ictal onset (Fig. 9B, five non-fast-spiking target cells). That dissociation supports a release-side control, with no assurance about PV terminals or offset. GABA outside the terminal also depends on uptake. Check synchronous and delayed components conditional on bouton invasion, with a direct agonist response and a clearance control.

## 3. Native anions

The Wwox spontaneous recordings used 140 mM KCl in the pipette. Native target inhibition requires another contrast. In a separate [hippocampal preparation, Fig. 3B–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC4228130/), gramicidin recordings show a +28.8 ± 3.1 mV GABA reversal shift (n=8) in a putative afterdischarge interval assessed after the tonic phase or with afterdischarges interrupted. At 60–80 s after offset the difference from baseline was unresolved (p=0.3). The PV stimulation data in Fig. 5D–E are a separate measurement. This cannot set a WWOX recovery time.

[ClopHensorN, Fig. 7A–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC10074576/) detects acidification in pyramidal neurons already in shorter discharges, while a chloride rise is evident for long events. PV cells showed no detectable chloride change in either duration group. A PV reading cannot stand in for a postsynaptic pyramidal compartment. Measure local pH-corrected chloride and reversal with intracellular and extracellular pH, CO₂ and bicarbonate context. A mixed reversal shift by itself cannot identify chloride or KCC2. In [matched nuclear RNA](pools.tsv), the permissive excitatory subtype comparison gives Slc12a5 1.120, despite 0.642 in hippocampal tissue. No direct transport change follows.

## 4. Membrane conductance

The resting pyramidal input resistance in Bretón Table 1 is 102.88, 143.26 and 143.03 MΩ in WT, heterozygote and knockout groups (13/5, 15/6, 40/15 cells/mice). Relative to WT the knockout has 39% higher resistance, yet relative to heterozygotes virtually none of this difference remains. These comparisons weaken a constitutively larger shunt as the sole explanation. They do not address dynamic shunting during recovery. Do not combine these denominators with the pooled control used for spontaneous events.

In a [separate CA3 study, Figs. 3 and 5–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6622092/), exogenous adenosine raised membrane conductance from 4.5 to 9.9 nS (n=23). Neither GABA reversal (−82.7 to −82.2 mV, n=17, p=0.48) nor receptor conductance (14.0 to 14.9 nS, n=9, p=0.23) showed a resolved change. In the seizure comparison the fitted recovery time constants were 34.7 and 31.6 s without and with adenosine receptor blockade respectively (paired n=8, p=0.22, control first). These are separate comparisons. The seizure response was depolarizing when attenuated. Increasing its voltage amplitude cannot be equated to restoring inhibition.

## First return versus train

[Campagnola et al., Figs. 1B and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9970277/) motivate separating the induction train and recovery. Our [reanalysis of Allen SynPhys 2.1](https://registry.opendata.aws/allen-synphys/) uses mouse visual cortex coarse matrix connections with standard K-gluconate, 1.3 mM extracellular calcium and 1 mM magnesium. This is a physiological transfer test. Neither native chloride nor Wwox loss was measured in this comparison.

At 250 ms, the 47 selected PV to excitatory connections (32 slices, 27 specimen prefixes, ages 40–54 days) show median first-return index −0.339 versus −0.134 for the four-pulse measure. The median within-pair difference is −0.230. Giving specimen prefixes equal weight yields a paired difference of −0.180, negative in 23 of 27. These are normalized differences, not percent changes. Excitatory input to PV cells shows +0.017 for the analogous difference across 47 other connections. Neither population is a matched reciprocal circuit. At four seconds the estimate for PV output still depends on which response is read. Selection and baseline pulse depression may explain the discrepancy.

The [released analysis code](https://github.com/AllenInstitute/aisynphys/blob/current-release/aisynphys/dynamics.py#L159-L221) collects each pulse in a list initialized by repeating the same list object. All 296 eligible PV-to-excitatory vectors inspected in the small file repeat the same tuple across all 12 slots. Do not reconstruct a train from these slots. The two recovery metrics use separate calculations. The first requires pulses 1–9 and the other 1–12. They normalize the ninth minus first, or the median of four corresponding differences, by a connection-level signed amplitude percentile. Verify on common sweeps before interpreting this as physiology.

## Decision and next four

No exposure or compound efficacy data were added. Keep both research orders. Distinguish initial inhibitory access, repeated output and delayed restraint in the comparison of creatine plus pyruvate against both singles at fixed glucose and after verified loading. Neither gain in voltage alone nor fewer discharges with weaker physiological recruitment suffices.

1. Can an independent mosaic perturbation reproduce the channel and axon signals in matched cortical PV profiles?
2. Do fast release references and first-versus-train dissociation withstand independent controls and common sweeps?
3. Is the tissue chloride-transporter signal recovered in matched cortical excitatory profiles?
4. Is a shared A1–potassium explanation plausible across cell classes and denominators?
