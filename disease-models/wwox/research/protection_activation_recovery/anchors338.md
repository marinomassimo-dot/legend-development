# Cycle 338 · Is there a consistent molecular argument for a dual intervention?

**Estimator.** Compare all six [shared settings](matched337.md) in the same [P17 hippocampal pools](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684). Within each setting use the same selected nuclei and support weights, changing only whether normalization to depth precedes or follows aggregation. In the two-marker gate, Slc12a5 in excitatory nuclei changes from 0.984–0.990 to 1.035–1.039. Joint decreases with inhibitory Kcnc1 fall from three of three to zero, with Kcnc2 from two to zero. A diagnosis of dual loss based on these RNA signs fails.

**Support.** Inhibitory Kcnc1 is below one under both estimators across all three depth partitions of the two-marker gate, with overlap weights of 39–51. The three-marker gate retains weights 8–12 and has one reversal under each estimator. Excitatory Slc12a5 is already above one in every three-marker comparison. These estimates are paired reanalyses of a single source, not six experiments.

**Receptor alternative.** Across both estimators and gates, excitatory Gabra2 is below one (0.796–0.871) and Gabra1 is above (1.215–1.388). In the same comparisons Nptn and Gabrg2 stay above one. The triple decrease of Kcnc1, Slc12a5 and Gabra2 appears only for means of individual normalized profiles at the permissive gate. [Inputs](matched305.tsv), [checks](anchors338.py), [values](anchors338.tsv), [conjunctions](conjunction338.tsv). No stoichiometry, synaptic surface content or Np65-specific direction follows. Fewer suitable α2 receptors could even limit a positive modulator.

**Experimental decision.** Test subunit-resolved surface availability and late response to equal GABA alongside native chloride recovery. A connected Wwox circuit with independent recruitment failure and prolonged chloride recovery would supersede the weak RNA argument. Absence of the latter after matching release would remove the rationale for OV350 as a complement in that circuit. Neither a favorable response to a single agent nor suggestive RNA supports pairing by itself.

## Next four

1. Does the α1 to α2 contrast survive outside matched hippocampal nuclei?
2. Which contrasts survive omission of individual libraries and alternative expression denominators?
3. Is the direction in human models measurable, missing from the prior extraction or genuinely absent?
4. Which functional comparison can distinguish subunit composition from receptor availability before proposing a modulator?
