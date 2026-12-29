# Replay and interpretation

Primary expression input is the public Repudi et al. [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) control and Syn neuronal deletion P17 hippocampal pools. The nuclear study, regional comparisons and preceding LEGEND analyses overlap. All numbers calculated here are secondary analyses. Only targeted primary passages and legends, indexed excerpts or abstracts were used. There is no full-text certification. No matched L-alanine perturbation in WWOX was identified. The screen does not measure activity, protein, drug exposure, EEG or outcomes in WOREE.

Run in this directory with Python, NumPy and SciPy, using the adjacent [original network](../astro_carbon/network.py), [periods](../astro_carbon/repeat.py), [matching](../astro_carbon/feedback.py) and [input guide](../astro_carbon/methods.md) at revision 1060e51c8. F is the root containing geo/GSE158684, with the original gzipped matrix and features files for each arm. The [four input checksums](../astro_carbon/inputs.tsv) are verified by the script. Only the nuclear step needs external data. For calculations start from a disposable copy.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B nuclei.py "${F:?}"
python3 -B challenge.py mpc_low
python3 -B challenge.py mpc_off
python3 -B paired.py
python3 -B rival.py
python3 -B exchange.py
python3 -B twins.py
python3 -B test_alanine.py
```

**Cell support.** We reused stage markers and overlap weighting, adding Glud1, Got2 and additional ammonia, amino acid exchange and synaptic markers. We normalize weighted UMI sums to Ttr-subtracted depth, matrix references or Gpt2. The matrix comparator sums Cs, Mdh2, Aco2, Pdha1 and Idh3a. Omission bounds drop a single nucleus with fixed weights. Co-detection expectations sum the product of the two detection fractions times the number of nuclei in each log2 depth band within each arm and class. Neither calculation provides independent replication. Extreme or zero ratios with few molecules or poor balance should be discarded. UMI detection may include mixed material. We did not assign flux constraints using the expression data.

**Two-bout feasibility.** Reuse the [capacity definition](../astro_carbon/capacity.md) with 11 binary factors and fixed glutamate capture 1, 0.25, 1, 0.25. Active periods require 0.15 extra glutamine output and 0.05 glutamate committed to glutathione each. Quiet work is at least 2 and active work at least 8. There is no final depletion of glutamine or ATP or remaining excess sodium. These are normalized units. The MPC ceilings are 0.25 (partial), zero and 2 (reference). PC capacity is 2/3 throughout. The original glucose ceiling is 1. In the equal-carbon test six times glucose plus three times alanine cannot exceed six per interval. Nitrogen and energetic yield may still differ. The paired test fixes entry and permits free ammonia exchange as in the original network. It controls input composition mathematically, without simulating an exposure.

**Control logic.** Baseline can have endogenous GPT2 flux. An initial assertion that reverse-only GPT2 must retain every original baseline failed. The corrected calculation explicitly tests blocked background. In conditional tables, columns comparing to background use the original permissive baseline. Compare the matched blocked rows directly for attribution. The extra capture and extra drain rows change demand independently. The no-matrix-exit bound assumes exclusively matrix GDH and suppresses the net GPT2 plus GDH contribution. This is intentionally restrictive. The shared glutamate pool omits real carrier directionality. ATP and glutamine synthetase activity, redox capacity, transport, pH, gradients and compartmental exchange may prevent a mathematically allowed solution.

**Alternate routes.** Partial GDH permits oxidative flux up to 0.1 per interval. With oxidative GDH off, the export branch consumes glutamate and oxaloacetate to produce 2-oxoglutarate and a lost aspartate. The return branch permits a purine-cycle-like return of the skeleton through fumarate and malate, producing ammonia and one reducing equivalent for one ATP equivalent charged per transfer. This idealizes compartmental access, nucleotide balance and other costs. Compare ceilings 1 and 0.1. A feasible return is only a counterexample to GDH exclusivity. Gpt2 and Glud1 expression cannot identify the sign of either reaction.

**Extracellular excursion.** Exchange adds a hypothetical cost-free efflux of glutamate in each active interval and increases capture by exactly that amount in each subsequent quiet interval. Uptake pays the existing sodium cost. The exercise deliberately grants escape and complete recapture, without a mechanism or timescale. Fixed L-alanine entry per interval is 0.4 or 0.2. Glucose ceiling is 1 minus half the entry. The coupled linear programs for the 0.4/0.1 partial-carrier contrast impose nine additional equalities across histories, four for glucose, four for work and one for cumulative net GPT2. Work refers to the glial ATP drain. Synaptic firing cannot be calculated from this test. Hidden excursions are compatible with the endpoint, not estimates of actual glutamate release.

**Precision.** The LP solver verifies equality and inequality residuals within 1e-6 for successful points. Counts across settings weight chosen assumptions equally. No p value belongs to a scenario count. Reported p values for the synaptic comparator are from its two-way ANOVA with Tukey adjustment. No animal inference was performed from nuclei.
