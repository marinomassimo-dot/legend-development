# Cycle 250 · Repeating the selection process changes the meaning of an exceptional pair

**Decision.** Kcnq5 and Gpx1 warrant a linked measurement in cortical inhibitory neurons. No new compound priority follows. A striking combination in an exploratory analysis loses much of its apparent specificity when every other perturbation is allowed the same choice of outcomes.

## 1. Public postnatal mosaic

**Distribution.** Reuse the [UCSC public dataset](https://cells.ucsc.edu/?ds=whole-brain-perturb), [Shi et al. preprint, Fig. 1 and public files](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), following the staged [plan](plan250.md). See the [decomposition](density250.tsv). Restrict to isocortical annotated Pvalb profiles common to all arms within source mouse, batch, subclass and depth fifth. Weight each mouse equally, with weights proportional to the smallest arm within its strata. At 98 targeted profiles in 45 mice and eight litters, Kcnq5 is detectable in 45, a weighted fraction of 0.486 vs 0.393 and 0.368. The normalized abundance ratios 1.416 and 1.457 equal the product of a detection ratio (1.236 and 1.321) and the ratio among detected profiles (1.146 and 1.103). With UMI capped at one per profile before normalization the ratios remain 1.327 and 1.412. Both sex strata retain the direction. Capping does not correct capture differences and conditioning on detection changes the population.

**Population check.** Across the same 45 animals, 316 eligible tagged excitatory profiles give 0.951 and 0.915, unlike the aggregate Pvalb change. Broader inhibitory classes vary. Before matching, only two Wwox-tagged Vip profiles and no Pvalb chandelier profiles are present. No three-arm cortical Vip estimate survives the main depth matching. Removing Vip and rematching changes the other inhibitory fold from 1.146 and 1.165 to 1.067 and 1.068 (78 to 77 targeted profiles). Sensitivity of the comparator to one profile and modified support makes a claim about a VIP-specific mechanism untenable.

**Co-detection.** Of the 98 targeted Pvalb profiles, six show both Kcnq5 and Gpx1, 39 Kcnq5 alone, 13 Gpx1 alone and 40 neither. Expected overlap at fixed within-stratum margins is 6.17, with only nine profiles in strata whose intersection can vary. The pooled expectation is 8.72. [Exact count distributions](overlap250.tsv) show how little is identifiable. Neither a cellular anticorrelation nor a compensatory coupling is established. RNA detection cannot resolve a local peroxide-sensitive channel.

**Reference screen.** All 1,946 other single-target labels have Pvalb overlap after removing multiple, unassigned and the two control labels. Here the depth cut points are frozen on controls. [Joint screen](benchmark250.tsv) and [coverage](ref250.tsv) compare each label to controls on its own matched support. None reaches all four fold thresholds simultaneously, two reach all four additive changes and three reach the fold thresholds without depth bins. Of 1,115 size-matched comparators, 19 reach the Kcnq5 fold increase vs both references, eight reach the Gpx1 decrease, none reaches both. These are counts, not significance probabilities. The reference mixes true biological effects and noise. Controls are shared and readouts were selected after inspection.

**Blind challenge.** A fresh reviewer using the Blind Reviewer method saw a neutral aggregate result and comparison design. Gene names, initial interpretation and decision were hidden. The reader recognized no exact comparison and pointed out that dominance in four dimensions can be rare even for ordinary observations. We applied the suggested test to all 20 cycle 248 readouts excluding the targeted transcript Wwox. For each of 380 ordered up/down pairs, score the weakest directional empirical percentile across the two features and two controls. Compute a maximum within each label. Ties receive only the fraction strictly below that score. Nonpositive or unestimable oriented shifts score zero. This is a retrospective calibration, not blinded replication or a probability of efficacy.

**Selection penalty.** In [the full calculation](search250.tsv), 209/1,946 other perturbations (10.7%) attain an equally strong or stronger pair when allowed to choose their own, 86/1,115 with size matching and 29/382 on tighter support. The all-label count becomes 303 for additive differences, 130 under ten depth bins and 620 without binning. Taking each perturbation's best pair across Pvalb, Lamp5 and Sst raises the number meeting the original Pvalb pair benchmark to 451. Under a worst-litter sensitivity the best Pvalb pair switches to Kcnq5 and Gss. These overlapping contrasts do not calibrate the additional freedom to choose datasets, endpoints or analysis methods in earlier work.

## 2. State-dependent recruitment

**Muscarinic alternative.** [Direct excitation of PV cells, Figs. 6–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC4229343/) reports mouse CA1 PV firing from 8.8 to 17.2 Hz in a loose-patch condition (seven cells). PV-specific M1 deletion removed the increase. In another contrast, AP amplitude decreased to 81.3% under glutamate receptor blockade. The mechanism of M-current inhibition is discussed and was not isolated here. Somatic excitation and output reliability can diverge. In [oxidant-sensitive Kv7 channels, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC1618113/), peroxide increased heterologous Kv7.5 current 2.90-fold (nine observations) and Kv7.2/3 about 1.8-fold. Neither preparation establishes native redox gating in Wwox-deficient PV cells. Compare a receptor-sensitive component and an oxidation-sensitive component with intrinsic current and postsynaptic shunt measured separately.

## 3. Weak input and propagation are separable

**Input.** [Kir, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC13265741/) demonstrates suppression of EPSPs by Kir-like inhibition during hyperpolarization in mouse and human cortical Pvalb cells. Dynamic clamp identifies a conductance effect without assigning a single molecular pore. In [CA1 pyramidal cells, Figs. 2 and 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2674138/), HCN-mediated depolarization can increase the peak voltage of small EPSPs while a stronger input recruits opposing M-current effects. Match both resting voltage and synaptic conductance. Record absolute peak and peak minus baseline. A reduced excursion does not guarantee a lower absolute peak.

**Axonal alternative.** [PV basket axons, Figs. 3–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7206118/) showed distal propagation failures in 7/12 recordings with HCN blockade, absent at baseline. Pump blockade removed the activity-related hyperpolarization in that experiment. [CA1, Figs. 4D, 5C and 7D](https://pmc.ncbi.nlm.nih.gov/articles/PMC11494348/) reports a fall from 626 to 405.8 pA in optically evoked PV inhibition with HCN block (14 recordings), a small residual drug effect in a separate Hcn1-null contrast and diminished axonal bouton calcium. Conversely [prefrontal cortex, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8966777/) reported higher miniature IPSC frequency with HCN blockade. Miniatures, triggered transmission and conduction answer different questions. Do not assign HCN2 from a class effect.

**Pump cost.** [Mouse dentate granules, Figs. 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC3133530/) show activity-dependent KATP opening. A pump inhibitor lowered the stimulus-related increase in only six of 13 individual experiments under one criterion. Peak opening under R-beta-hydroxybutyrate averaged 3.14% vs 1.09% (8 and 35 recordings). Glibenclamide reduced slow afterhyperpolarization magnitude from 8.8 to 5.7 mV in five recordings. This does not demonstrate ATP depletion in PV axons. A pump may influence voltage through electrogenic transport even without a limiting ATP pool. Its local energetic cost may additionally recruit KATP in some cells.

## 4. Implications for pairs

**Pair control.** For NAC plus sulforaphane, distinguish new glutathione synthesis, recycling and actual peroxide clearance in the terminal. For retigabine plus beta-hydroxybutyrate, direct Kv7 and activity-associated KATP effects could compound suppression of weak input. Keep on hold. For AUT00206 plus pyruvate, measure spike arrivals and phase-locked inhibitory charge on the second train at equal command strength. A fuel that supports pumping could improve gradient recovery while transiently reducing excitability if the compensating conductance is insufficient. None of these branches establishes joint brain exposure, benefit or safety in WOREE. Conference evidence does not identify the Baylor compound.

## Replay

From repository root, use the public cache in [248](redox248.md) and local public metadata intermediate in [249](subunit249.md). Python and NumPy suffice after that intermediate is prepared. The additional sex field is fetched when missing and checked by hash. References 1 and 2 mean non-target and safe-target respectively. Site coverage and retrieval here are targeted results, figures, captions and the indicated dataset. Repeated analyses on these profiles count once.

```sh
export OPENBLAS_NUM_THREADS=1
D=disease-models/wwox/research/protection_activation_recovery
python3 "$D/density250.py" "$CACHE" "$AUX" "$OUT"
python3 "$D/specific250.py" "$CACHE" "$OUT"
python3 "$D/search250.py" "$CACHE" "$OUT"
python3 "$D/overlap250.py" "$CACHE" "$OUT"
```

The matched simulation samples 4,096 control sets per label at the smaller arm size in each stratum, without replacement within draws. Each label is compared with its own references. The projection of counts to frequency uses the same profile weights in both factors. All four programs were run twice and all aggregate tables were byte-identical.

## Next four

1. Test the specific Kcnq5 and antioxidant directions in separate Wwox models, preserving both failed transfers and informative subsets.
2. Distinguish an electrical recovery cost of the pump from deficient ATP supply in interneuron axons.
3. Examine whether astrocytic pH, potassium clearance and HCN gating can give simultaneous protection and delayed recruitment.
4. Ask how an energy plus antioxidant comparison could improve repeated output without increasing unprompted activity.
