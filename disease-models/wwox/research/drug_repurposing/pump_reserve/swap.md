# P5 · What if α1 took over every missing unit of turnover?

## Checks on the proposed substitution

[Rodent astrocyte study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710756/), Results paragraph citing Supplementary Fig. 2a,d,e,g,h. In a separate astrocyte-selective Atp1a2 conditional knockout, cortical α2 protein fell to 17.7 ± 4.27% of control at P24, then 4.37 ± 1.69% at P78. The authors report little or no change in cortical α1 or α3. This argues against assuming automatic replacement. Whole cortex can hide local astrocyte compensation. These are targeted checks of primary results text, without independent quantification of supplementary blots. The genetic lesion, region and ages differ from those in the Wwox study.

[Primary rat astrocytes](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0098469), Results Figs. 2A–E, 3A–C. Surface signal was detected with either α1 or α2 overexpression. GLAST staining did not differ significantly and resting somatic sodium was 8 ± 1 and 12 ± 2 mM, respectively, statistically unresolved. During continuous glutamate challenge for 10 minutes the plateaus were approximately 39 mM with predominant α1 and 24 mM with predominant α2. The residual sodium elevation 10 minutes after withdrawal was also greater in the α1 group. The legend reports 18 cells and P < 0.05 by one-way ANOVA for the endpoints. Cell number does not establish independent donor number. Surface detection cannot guarantee matched pump capacity, isoform stoichiometry, glutamate flux or local ATP. In the same study, selective α2 inhibition reduced D-aspartate uptake by 23 ± 4% for a somatic sodium rise of only 2 ± 0.1 mM (Fig. 1C,D). Lower sodium influx through uptake can mask defective handling. These are transfer tests, not WWOX outcomes.

## Replay

After [P3](kinetics.md) run in the same software environment and use the same scratch directory. The RNA analysis uses the existing public input root as in [methods](methods.md).

```bash
python3 -B reserve.py "$F"
bash swap.sh "$D"
python3 -B swap_compare.py "$D"
```

[Alpha1 table](alpha1.tsv) records control then loss. The two broad exclusion sets are the existing excitatory/inhibitory indicators and then Atp1a3. The neural exclusion further removes any detection of Rbfox3, Snap25, Syt1 or Dcx. The local "new-" specifications rematch within retained profiles using fixed original maturity cuts. Undetected genes do not exclude low-level contamination, while an expressed marker can exclude genuine astrocytes. The reweighting is a sensitivity added after observing small counts. A missing denominator returns NA.

## Functional comparisons

The first 256 Sobol points per block in [the common-input design](fixed.md) are shared with the intact reference arrays. Restore all missing maximum α2 turnover by adding one of four pairs. No change in membrane area, access, β availability or turnover per molecule is imposed. The α1β1 notation refers to the replacement fraction alone. Untouched α2 keeps its original partner mixture. When α1 takes all the deficit, required α1 capacity relative to original α1 is 1 + u(1 − s)/(1 − u), with u the original α2 fraction and s the residual α2 fraction. This intentionally favorable comparison does not imply a way to implement replacement. [Parameter sources](kinetics.md).

The sign of the resting flux correction is free in the replacement analysis. Higher pump activity can depress resting Na or K. The common-input baseline is solved again before any pulse, requiring positive ATP and ions, derivative checks and the previous numerical and workload bounds. The native reference has full α2 with its original β mixture at identical supply and support. Its equilibrium is the original resting concentration by construction. The comparison discards a design from a given cell of the table if any of the four replacements or that reference fails validity. This common-support rule selects feasible scenarios. Reporting the counts per arm helps identify such selection.

[Per-pair estimates](swap.tsv) use the last eight seconds of the ten-bout train. Absolute burden integrates the magnitude of the deviation from native rest. Positive integrates only excess above native rest. Own integrates excess above that arm's equilibrium. Signed equals twice the positive integral minus the absolute integral. These are mM s and can differ in sign as well as size between scenarios. Signed burden permits cancellation and has no relative threshold. The main burden floor is 0.1 mM s on both reference ions, with an additional positive reference floor for relative positive increments. The 5/10/20% cutoffs are upper bounds for each burden relative to native, with ATP nadir no lower by more than 0.05 of reference starting ATP. [Pair comparisons](swap_diff.tsv) give first minus second within each design and counts of blocks with negative median. [Baseline check](swap_rest.tsv) compares success under the two reference choices on the same eligible set. Block counts quantify numerical consistency across the same design assumptions, not independent biological replication.

## Adverse transfer check

The distinct sustained challenge in the rat astrocyte study can falsify an overly simple extrapolation. Suppose both groups have equal total influx at the challenge plateau, equal ATP dependence and availability, and the pump is the only clearance route. The required maximum activity ratio α1/α2 is then the modeled fractional turnover of α2 at 24 mM divided by that of α1 at 39 mM. At 3 mM extracellular K the range is **0.374–0.873** across four β assignments and three K slopes. At 6 mM it is 0.591–0.899. None of those equal-input fits has equal maxima. For identical *increments* of influx relative to each group's own rest, use differences of the two fractional turnovers from rest. The range is then 0.105–0.825 at 3 mM K with the numerical resting values in Fig. 2, or 0.180–1.504 if both start at 10 mM. The observed resting difference was statistically unresolved. Altered delivery, separate Na sinks, gradients and voltage could all change this answer. These computations use approximate plateaus as an adversarial check, **not estimates of actual surface capacity**. This simplified kinetic transfer cannot by itself account for the study under the equal-total assumptions.

[Plateau table](plateau.tsv) and [solver checks](swap_qa.tsv) are produced by `python3 -B swap_validate.py`. The latter repeats 64 designs with a tighter DOP853 solver and fourfold finer time sampling. Largest changes in late absolute Na and K burden were 0.00158 and 0.0168 mM s and in normalized minimum ATP 0.0000071. Maximum zero-load drift over 85 seconds was below 0.0000014 mM. Borderline classifications remain precision-sensitive.

## When more ATP masks a capacity problem

[Exploratory contrast](bridge.tsv), generated with `python3 -B bridge.py "$D"` after P4. Use the complete P4 design again, both faults present at baseline. Hold the original input and compare four distinct changes against the same starting lesion. These comprise a loaded buffer plus improved supply, exact restoration of the original maximum α2 alone, the union of those changes and the intact reference. This comparison idealizes full replacement while energy gains remain finite. It cannot rank real interventions.

For each load we require all five trajectories to be feasible and pass workload checks, and both reference and baseline absolute burdens to be ≥0.1 mM s for each ion. The first outcome counts both late absolute burdens at least 10% lower than the unsupported mixed lesion without imposing the P4 minimum ATP rule. The second requires both burdens at most 10% above the intact reference. ATP adequacy separately requires a nadir no lower than the intact nadir minus 0.05 of reference starting ATP. A high ATP minimum has no upper cutoff. The 70% capacity split is descriptive and distinct from the clamped threshold in P3. A system can improve yet stay far outside the reference range. A system already close may have less than 10% room for improvement.

| Na-rich mixed lesion, common 3,254 designs | Both ion burdens improve ≥10% | Both near reference or lower | ATP floor met | Both ions and ATP pass reference checks |
|---|---:|---:|---:|---:|
| Larger reserve and faster supply | 151 | 13 | 2,886 | 13 |
| Restore native maximum only | 1,785 | 706 | 107 | 103 |
| Both changes | 2,760 | 2,122 | 1,313 | 1,299 |

Under K-rich loads the respective counts passing both reference checks are 92, 171 and 1,322 of 3,577. Absolute burden integrates both over- and undershoot. The reference check is one-sided and lower burden can also indicate reduced delivered work outside this design. Neither an isolated energy change nor replacing all missing capacity guarantees joint recovery. A stronger pump can reveal a hidden refill defect by consuming more ATP. Pressure on passive sinks and on energy demand is built into the equations. No conclusion about a combined intervention in vivo follows.
