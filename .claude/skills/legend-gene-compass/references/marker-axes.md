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
