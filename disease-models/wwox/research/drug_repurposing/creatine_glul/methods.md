# Replay and limitations

Public processed data and model outputs only. Targeted legends, indexed passages and abstracts were checked. No full-text certification. No matched WWOX creatine perturbation was found in the material reviewed.

## Reproduce

Use Python 3, NumPy and SciPy in this directory with the adjacent astro_carbon and gsh_entry directories at the same revision. F is the root with the five regional inputs and the four feature and count files in the [original manifest](../astro_carbon/inputs.tsv). Follow the [directory layout](../astro_carbon/methods.md). Use a disposable copy.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B pools.py "${F:?}"
python3 -B bulk.py "${F:?}"
python3 -B redraw.py "${F:?}"
for mode in intact mpc_low
do
  python3 -B buffer.py "$mode"
  python3 -B output.py "$mode"
done
for step in summary capacity interior inside_summary gradients test_buffer
do
  python3 -B "$step.py"
done
```

## Transcript sensitivity

[pools.py](pools.py) uses the [prior selectors](../astro_carbon/feedback.py) and [balancing](../astro_carbon/balance.py). Select at least 3 of 8 astrocyte markers, at most one other lineage flag and one non-Ttr plexus marker, at least 500 UMIs excluding Ttr. Full weighting uses depth, stage, contamination, reactivity and Ttr. Clean excludes all other lineage and plexus flags. Wide requires two markers. Basic omits some adjustments. The test panel is held out of the stage lists. Vascular and oligodendroglial checks require at least two respective markers, at most one astrocyte marker, zero plexus flags and depth adjustment. No cell identity is certain. Efficiencies and fixed-weight single nucleus omissions are diagnostics. Data columns beginning rate are per million for genes and dimensionless for ratios.

[redraw.py](redraw.py) repeats equal-depth molecule thinning with reassignment and calculates ratios within the same technical draw. Compare unweighted means with full state and plexus adjustment after recall. The latter can concentrate weights in sparse cells. This reuses the [genome-wide loader](../astro_carbon/background.py) and the original pools, with new endpoints. A zero denominator gives an undefined result. The redraw counts describe sensitivity to processing only.

[bulk.py](bulk.py) executes the five-file loading section of the [regional analysis](../astro_carbon/analysis.py) with the additional creatine panel and checks those input hashes. Syn and global use mouse release 92 coding proxies excluding incomplete CDS. P47T and organoid values use library scaled gene counts. Human CKMT1 paralogs excluded. Divide each library by its own denominator then compare group means, with single-library omissions. The astro reference is the geometric mean of eight markers. Summing Slc38a3 and Slc38a5 is a descriptive RNA index, with no equivalence of cellular location, transport rates or substrates. Differences between TPM and counts, glial abundance and stage block quantitative pooling.

## Storage and export

Use [network](../astro_carbon/network.py) and [four intervals](../astro_carbon/repeat.py). No added fuel. Carbon entry ceiling is inactive and collapsed. The remaining 10 binary axes define 1,024 settings per MPC assumption. Other inactive constraints may give identical behavior. Outputs weight settings equally for enumeration only. Respiration, coupling, reserve size, workload and rates were not calibrated to RNA, extracellular concentrations or exposure.

[buffer.py](buffer.py) maximizes the lower active workload in two identical active/quiet cycles. Active and quiet uptake are 1 and 0.25 glutamate units, required glutamine export 1.15 and 0.25. Active glutathione synthesis costs 0.05 glutamate and 0.10 ATP. Cytosolic reducing demand is 0.25 and 0.05. Net glutamine output above recapture is 0.30 across the two cycles. Quiet work is at least 2. Compare active work 8 as inherited, other levels as sensitivities. The flat control spreads only the work term equally, retaining the release and uptake schedule. The delayed control shifts 0.10 glutamine into recovery and misses the original deadline. The pump control removes the sodium debt allowance. The model enforces extracellular delivery via a flux demand. No neuronal uptake or firing is simulated.

The pre-existing usable ATP store is one arbitrary unit. A separate PCr debt starts at zero and the change in debt enters ATP balance one-for-one. Debt cannot exceed the additional usable reserve. Full restoration is required by the end of **each** quiet interval, along with glutamine, ATP and sodium. Thus the extra capacity is the minimum of loading, CK throughput and timely refill. No benefit if any is zero. No sustained ATP source is added. The borrow column allows unrepaid PCr debt. The LP makes PCr equivalent to an ideal energy buffer and cannot establish a creatine-specific effect. Transport, initial loading cost, subcellular diffusion, CK kinetics, osmotic effects and drug exposure are unknown. All numbers are conditional on having already loaded the usable pool.

[output.py](output.py) independently maximizes extra active glutamine delivery at fixed work. A negative sentinel means even the minimum delivery is infeasible. [capacity.py](capacity.py) clips the achievable increment at an imposed export ceiling, with explicit direct bound checks in tests. A ceiling below the requested increment is a structural failure, not a discovery. One cannot infer this ceiling from transcript ratios. [interior.py](interior.py) repeats the work test at 1,024 scrambled Sobol points within each parameter box with discrete shunt and sodium coupling and an additional sensitivity varying the pre-existing store from zero to one. The two sets of assumptions do not represent patients or frequencies.

## Sodium counterexample

For the isolated reversible 1 sodium plus glutamine inward, 1 proton outward model, the reaction quotient for uptake is proportional to (Na inside / outside) × (Gln inside / outside) × 10^(pH inside − pH outside). [gradients.py](gradients.py) varies these relative to the starting condition at fixed external sodium. A larger value increases outward thermodynamic drive, without specifying the starting distance from equilibrium. Countercurrents, other substrates, abundance and kinetics are omitted. No transport rate, membrane potential, SNAT5 behavior or concentration in WWOX is inferred.
