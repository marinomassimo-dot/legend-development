# Sensitivity to reference choice and single units

Use this check alongside [matched controls](matching.md) if individual biological units are available. Choose one preparation, time, dose, normalization and tissue at a time. A gene shift can be exceptional relative to its peers yet depend on one animal or one choice of vehicle.

## Input and command

Use normalized log2 expression values for the target panel **and** the complete eligible background. A wide TSV has a first column named `gene` and one column per unique sample. A second TSV links each sample to an independent unit and an arm. For repeated measurements from a biological unit across arms, reuse the unit label. Aggregate technical repeats first. Pooling cells or libraries without their donor key does not establish independence.

    sample	unit	arm
    A1	u1	reference_vehicle
    A2	u2	reference_vehicle
    B1	u1	reference_drug
    B2	u2	reference_drug

For a two-arm projection give the independent disease baseline in the same format as `--selection` for `direction.py`.

    S=.claude/skills/legend-gene-compass/scripts
    python3 -B "$S/stability.py" --context ctx --model reference \
      --units log.tsv --design primary.tsv --selection disease.tsv \
      --genes ARC EGR1 NPTX2 --pairs-out comparators.tsv

Use `--model transfer` or `--model wwox` with four arms. Add `mutant_vehicle` and `mutant_drug` to the mapping. An independent `--selection` is preferable. Without it, primary untreated means determine matching. To challenge a reference or vehicle choice, append another `--design other.tsv`. Include all drug samples unchanged in every design. Give each sample a consistent identity across designs. The expression header must contain the union of samples. Freeze the same eligible universe and the primary matched genes across all checks. Keep separate normalization runs. Do not mix drug-only changes into a test of vehicle choice.

## Read the result

- Primary fields retain the Gene Compass warnings and both matched control counts. A gene lacking local controls can still be checked for unit dependence. An unresolved anchor cannot be scored for direction. Input availability and adverse function still govern interpretation.
- `reference_*_min/max` spans full designs. `sensitivity_*_min/max` also includes every estimable single-unit omission within each design. The omitted unit is removed from all its arms. These are descriptive ranges. A singleton arm leads to `incomplete_omissions` and its missing cases are listed. Never call this replicated. Shared samples make the contrasts dependent.
- `oriented` means the shift in the reference-only case or the interaction for four arms, multiplied by the opposite of the disease sign. `excess` subtracts its median among fixed bounded peers. `gain_excess` does the same for distance gain. These use the full primary bounded denominator even when evaluation baselines drift. Inspect baseline adequacy and coverage separately. Sparse matches remain sparse.
- A `reference_sensitive_*` alert signals a change of sign or loss of the baseline threshold across full designs. A `unit_sensitive_*` alert compares an omission with its own full design. `no_sign_change` can also mean consistently unfavorable. Check magnitudes, adverse findings, coverage, overshoot, reference drift, activity, viability and compensation. Sign stability alone carries no automatic priority or functional interpretation.
- Never count a second vehicle choice as a biological replication. For independent baseline selection also redo selection on disjoint untreated units and show every split. A fixed-set omission test cannot remove regression to the mean or fix batch-confounded treatment.

## Changes that keep the same sign

When a proposed decision uses a magnitude or a matched-gene cutoff, declare it **before** reading the shifts. For example, append `--shift-threshold 0.25 --peer-fraction 0.10` to test an oriented **drug shift** ≥0.25 log2 and at most 10% of bounded peers at least as opposed. The peer comparison uses the **interaction** for four arms and the shift for two arms. The peer criterion also requires positive opposition. The `*_ge_fraction_*` columns give the actual fractions. Each `*_cut_*` range uses 0 for below criterion and 1 for meeting it. A range spanning both values or a corresponding alert marks a decision that changes without requiring the sign to flip. A sparse denominator, unconfirmed starting deficit, negative distance gain, loss of a putative compensation or failed functional control still limits the result. These are separate diagnostics, never a composite score or evidence of significance.

## Detection within arms

Pass `--detection-floor 1` for one CPM on a log2(1 + CPM) scale. Use a prespecified floor on the actual input scale. Omit the option for residuals or normalized effects without an interpretable detection floor. For each gene the output gives the numerator and denominator for every arm of every design. A vehicle arm with **fewer than half** its units reaching the floor triggers `sparse_vehicle`. Exact equality is included. This is a sensitivity flag. Record any singleton, missing observations and censored counts separately. A sparse baseline can support an induction hypothesis but weakens a quantitative estimate of a reduction. Sparse drug arms can reflect biology or toxicity. Never require detectable RNA after treatment to include the unit, and never replace unmeasured genes with zeros. Anchor and control membership remain frozen.

When the starting gap, the measured cell type or the guarded process differs across systems, list the reason the assay cannot answer a question before counting successes or failures. A positive control for maturation may fail an immediate-response gene test. Require functional corroboration for the process of interest.

## When a potential compensation falls

For genes marked `protect_hypothesis` with a positive anchor, use `--guard-band 0.15` on log2 measurements if that margin was chosen before comparison. The starting excess must also meet `--min-gap` (default 0.25). The command reports the primary pattern, the set across references and omitted units, incomplete comparisons and any concurrent fall in treated reference. Interpret each stratum separately.

| Observation | Interpretation to test |
|---|---|
| No disease comparison, or no clear excess at baseline | A large fall cannot be attributed to reduced need for protection. |
| Large fall, closer to untreated reference, residual ≥ −band | Both relief of the original disturbance and loss of protection remain possible. Check inhibition at the same input and follow activity between events. |
| Excess followed by undershoot beyond the band or failure to get closer | Investigate suppression, population loss and functional failure before advancing. |
| Fall within the margin or increase | No evidence from this rule that compensation works. |

The filter retains every compensation warning, including small declines. It never credits a reversal. The guard band describes an RNA movement and has no clinical calibration. The [external genetic comparator](../../../../disease-models/wwox/research/drug_repurposing/gene_compass_discovery_20261216/README.md) shows why even large falls require context.

## Report the denominator before interpreting a screen

Use `stability.route_capacity(core, supports, rows, missing_guards)` for the LEGEND rule that requires all core markers, one supporting marker, and bounded matches for a strict majority of core and one support marker. Both lists are disjoint. Provide a mapping from each symbol to `direction` (anchored sign), `measured` (boolean observation eligibility), `baseline` (untreated mutant minus reference, or None for a projection), and `match_status` from the matched control. Provide an empty list only when all required guards were observable. The default tests a negative disease direction and minimum gap of 0.25 log2. The function consumes no treated effect sizes. See the [worked aggregation](../../../../disease-models/wwox/research/drug_repurposing/gene_compass_discovery_20261216/rollup.py).

Count missingness, mismatched stage, insufficient comparators and observed contrary responses separately. Capacity is an upper bound on the number of contrasts that could qualify under the chosen rules. Do not infer the frequency of inactive drugs from all rows. Do not change the required controls after seeing the results. Repeated concentrations, time points, controls, regions and reprocessing of the same units count as dependent comparisons.
