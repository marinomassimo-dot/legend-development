# Is the whole cell lineage moving?

A bulk signal mixes gene regulation, cell proportions, anatomical sampling and maturation. In development the shift of a whole lineage can be part of the mechanism. Always show the raw response and its relationship to each independent marker set. This check neither estimates cellular fractions nor awards a rescue.

1. Before looking at treated values, choose an endpoint and two disjoint marker sets in the same tissue. Use one broadly expressed in the lineage, the other in its relevant state or developmental stage. Document the source of each choice and the closest rival. Avoid the endpoint, the other marker set and known direct drug targets in those sets. Document post-selection use explicitly.
2. Use eligible genes from the same preprocessing, unit and log scale in all arms. Use [the same unit and design format](stability.md). Supply one design per call. Collapse technical repeats. For separate datasets, compare the untreated lesion and the drug preparation separately. Align coverage, keep isoform and species limits and do not subtract a vehicle from a different study.
3. For each unit compute the median across target genes. Subtract the median across lineage markers or state markers in that unit, then contrast arms. Both comparisons use the same raw target. The order of operations differs from taking a median of separate gene effects. Report both statistics if the discovery screen used the latter.
4. Retain all targets and at least half the specified markers of each axis. Record missing genes and leave unsupported comparisons open. Check each single-unit omission, including paired units across arms. A singleton cannot establish robustness.

## Run

Illustrative mouse oligodendroglial stress test with deliberately separate panels. The sets are study choices and may change under perturbation. Verify in independent cell-resolved data before generalizing.

    python3 -B .claude/skills/legend-gene-compass/scripts/marker_axes.py \
      --mode baseline --units untreated.tsv --design comparison.tsv \
      --target MBP PLP1 MAG MYRF CNP \
      --lineage SOX10 OLIG1 OLIG2 --state KLK6 ERMN OPALIN MAL FA2H

- `baseline` uses `reference_vehicle` and `mutant_vehicle`. It returns the untreated gap.
- `reference` uses `reference_vehicle` and `reference_drug`. It returns a shift in the reference preparation.
- `four` adds both mutant arms to the reference arms. Check the initial gap, movement toward untreated reference, drift in treated reference and interaction separately. Specify whose mutation is represented.
- `lo` and `hi` are omission extrema. They are descriptive and have no nominal confidence level.

## Decision

If the lesion remains after accounting for lineage while the drug shift nearly vanishes, first test sampling and abundance in the treated tissue. A signal relative to lineage but shared with state markers is compatible with a maturation change. Absent residuals relative to state can also reflect correction of the whole desired process. Check independently identified cells, cell number, stage and a functional outcome. A stable residual against both axes merits verification within the same cell state. A marker shift by itself does not establish a causal rescue, harm or lack of drug action. Preserve the [matched-gene test](matching.md) and protective guards separately.

## When the state itself could be the outcome

A gene that moves with a maturation program may lose its apparent specificity when expressed relative to that program. Test the program separately if the biology warrants it. Add `--coordinated` to the same command. Keep the primary target panel reserved for the original check, separate from both marker sets. Freeze the state and lineage panels, each with at least two genes. Label post-selection use and retain the original result.

The secondary outcome is the **mean of log expressions** across state markers per unit, alongside that mean minus the lineage mean. Equal log weights let broadly coordinated changes be seen even if absolute marker abundance differs. This version requires every relevant marker. It crosses every single independent-unit omission with dropping up to one state gene and up to one lineage gene. Each range includes the full data point. The configurations overlap and cannot be counted as replicates. A table with an incomplete design, missing markers or uncertain composition needs qualification. Do not select the best omission or substitute this for missing matched controls.

For four arms check starting deficit, residual distance to the untreated reference, movement in treated reference and interaction. Look for an independent readout of cell number, differentiation and preserved function. A shared shift cannot separate a change per cell from altered survival, sampling or composition. See [the worked calibration](../../../../disease-models/wwox/research/drug_repurposing/gene_compass_discovery_20261216/coordinated.py).
