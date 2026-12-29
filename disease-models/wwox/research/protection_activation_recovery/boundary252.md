# Cycle 252 · Potassium clearance can uncover a voltage cost of recovery

**Decision.** Separate available energy from electrical access. A small elevation of local potassium can contribute to the depolarization that makes a weak input effective. Removing it could uncover a pump-associated afterhyperpolarization. Faster clearance can therefore coexist with fewer responses even if cellular energy improves. The sign is conditional. This is a proposed test in WWOX, with no case for maintaining extracellular potassium at a higher level.

## 1. Which effect wins?

**Measured gain.** [Awake mouse and slice study, Figs. 1–4, 6, S5 by main text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6790006/). Switching cortical slice perfusate from 3.5 to 4.5 mM produced about 0.7 mM of local change. Layer 2/3 pyramidal neurons depolarized 4.2 mV (16 cells, five mice) under fast synaptic blockade. Spike threshold itself did not change detectably. In awake stationary mice the local manipulation increased the slope of visual responses (26 recordings from five mice). This separates distance to threshold from threshold. It does not show that excessive K is beneficial, that astrocytes caused the effect, or that interneuron axons respond like pyramidal somata.

**Opposing pump effect.** External potassium also supports pump current. At −80 mV rat pumps expressed in oocytes differed in apparent half-activation, 0.25 mM for alpha-1/beta-1, 0.55 for alpha-3/beta-1 and 3.6 for alpha-2/beta-2 ([Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC4302754/)). The last combination is relevant to a glial comparison and cannot be assigned to neurons here. In [lizard motor axons, abstract point 7](https://pubmed.ncbi.nlm.nih.gov/8294960/), adding K after K-free exposure produced a pump-sensitive hyperpolarization. The direction can reverse in that extreme setting.

**Boundary calculation.** At fixed intracellular sodium, potassium and total conductance, define f as the potassium conductance fraction, P as the outward saturating pump current divided by total conductance (mV), and s(K) = K/(K + Khalf). Over a short quasi-static comparison,

ΔV(high minus low) = f × RT/F × ln(Khigh/Klow) − P × [s(Khigh) − s(Klow)].

This simplified current balance isolates signs. It omits HCN, voltage-dependent pump kinetics, sodium availability changes, spatial coupling, transient charge storage and moving thresholds. The [finite differences](boundary252.tsv) and [local boundaries](threshold252.tsv) are sensitivity scenarios. At 37 °C, 3.5 to 4.2 mM, f = 0.5, P = 20 mV and the alpha-3/beta-1 affinity, the two terms are +2.44 and −0.40 mV. Clearing the extra K would remove 2.04 mV of net depolarization. That is sufficient to uncover an illustrative 1.5 mV outward offset. At f = 0.1 and P = 50 mV the net shift becomes −0.51 mV. These parameters were deliberately varied and were not fitted to WWOX. The observed 4.2 mV above already includes the net effects of the preparation. Adding it to the modeled shift would double-count the contribution. Match intracellular sodium, resting potential, spike number and external volume before inferring the cause of an altered second response.

## 2. The location of pH measurement can reverse the inference

**Terminal comparison.** A fresh independent physiology reader identified [mouse motor nerve, Figs. 1D–F and 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3021129/). A 50 Hz, 20 s train produced early cytosolic acidification followed by alkalinization, mean proton changes +12.7 and −30.7 nM in 18 terminals from 11 mice. Alkalinization decayed with a fitted 73 s time constant in an averaged trace. The adjacent preterminal axon showed no detectable acid phase in the spatial example. [Cultured hippocampal boutons, Figs. 2H–I and results referencing S3B–C](https://www.sciencedirect.com/science/article/pii/S2211124717310069) likewise showed a biphasic response with an active-zone reporter while soluble YFP detected acidification without an alkaline rebound. These compartments cannot stand in for one another. A long somatic Ih shift, bath pH change or astrocyte pH trace alone cannot explain axonal delay.

**Reporter consequence.** In [presynaptic ATP recordings, Fig. 3A–B and text on S3D](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955179/), cytosolic pH accounted for the apparent acute luminescence decrease. Corrected mean ATP decrement during a minute of firing was 0.012 ± 0.070 mM (n = 30), with a 0.15 ± 0.02 mM decrement averaged over six minutes afterward. Neither measure resolves every local pulse. For an HCN explanation, compare voltage-matched, near-threshold and saturating tail responses after equal delivered work while resolving local pH, sodium and the pump component. Preserved HCN gating during a delay would favor a pump or conduction effect. A pH-sensitive shift confined to the release zone would instead prioritize release probability.

## 3. Coupling changes initial and sustained responses differently

**Load boundary.** [Matched hippocampal activation, Fig. 4D–E](https://pmc.ncbi.nlm.nih.gov/articles/PMC6675300/). Double connexin loss raised normalized K accumulation at maximal trains (0.65 vs 0.47 mM/mV, nine vs eight animals), without a detected difference at 25–75% stimulation. Distinct [Fig. 6B–E](https://pmc.ncbi.nlm.nih.gov/articles/PMC3100942/) shows larger extracellular marker changes (37.2 vs 18 μM, nine vs eight) and a longer return with loss of coupling. Volume and spatial distribution matter. The marker was TMA, not K. Neither comparison establishes that a gain above normal selectively suppresses weak recruitment. Earlier [gain controls](state242.md) separate Cx30 from Cx43.

**Pharmacological confound.** [Bojovic et al., §§2.5, 2.8, Figs. 2 and 5, discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC12676906/). In mouse cortex after one hour, the first presynaptic volley fold under meclofenamic acid was 0.8 vs 1.1 in vehicle, whereas the first field response fold was 2.4 vs 1.7 (p = 0.4). The volley half-change time fold was 0.5 vs 1.0, and the postsynaptic field half-change time fold 0.3 vs 0.7. Medians in 13 vs 15 mice. These are normalized to the change within each train, not a time until half the synapses fail. The partial genetic comparison instead raised first volley fold to 1.7 vs 1.1, with no detected change in its time fold (0.9 vs 1.0, 16 slices from ten vs 15 from 15 mice). Control group sizes recur. Do not count as independent replication. [Peretz et al., abstract](https://pubmed.ncbi.nlm.nih.gov/15598972/) demonstrated Kv7.2/3 opening with meclofenamate (heterologous EC50 25 μM) and reduced cortical firing. Nominal 100 μM in the coupling study makes cross-action credible without proving target occupancy. The authors acknowledge this for sustained suppression. The primary evidence is field recording, not direct K flux. A junction-blocker response alone cannot assign the responsible cell.

## 4. Keep recovery and activation distinct

**Next decision.** At fixed initial work measure ionic clearance, interstitial volume and pump-sensitive voltage concurrently. A larger fiber volley is not equivalent to more reliable sustained synaptic transfer. For creatine plus pyruvate retain the reserve comparison with a pH-corrected endpoint, for NAC plus sulforaphane test oxidation independently of stimulus drive, and keep retigabine plus beta-hydroxybutyrate on hold. Require any response gain to persist under matched stimulus strength without raising unprompted activity. Treat the blockers cited here strictly as mixed assay probes. No new combination exposure evidence or clinical advice.

## Scope and replay

[Initial questions](plan252.md). Targeted primary text, figures, captions, marked abstracts and cross-study model scenarios. From this directory use Python with NumPy and an existing output folder. Two runs returned byte-identical tables. In threshold252 the pure K increment omits pump sensitivity. The local balance is the derivative break-even P, not a fitted pump potential.

```sh
python3 boundary252.py "$OUT"
```

## Next four

1. Recalculate the original PV basket-axon measurements of delay, first vs late propagation and failure without counting unobserved spikes as fast ones.
2. Test whether local pump-sensitive hyperpolarization predicts conduction failure in the same recordings or only in separate experiments.
3. Examine the link between local K and noradrenaline with measured temporal resolution and independent anatomical controls.
4. Ask how terminal pH, spike transmission and release fidelity should change the choice of combination or endpoint.
