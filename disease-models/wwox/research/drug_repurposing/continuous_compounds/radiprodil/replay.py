"""Replay the reported mean curves and absolute inhibition thresholds."""
import csv
import sys
from pathlib import Path


def inhibition(concentration, midpoint, ceiling, slope):
    return ceiling / (1 + (midpoint / concentration) ** slope)


def concentration_for(target, midpoint, ceiling, slope):
    if target >= ceiling:
        return "unreachable_at_fitted_ceiling"
    concentration = midpoint * (target / (ceiling - target)) ** (1 / slope)
    return f"{concentration:.2f}"


def main():
    inputs = Path(__file__).with_name("inputs.tsv")
    output = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    output.writerow((
        "source", "construct", "hill", "hill_basis", "block_30nM_pct",
        "block_100nM_pct", "block_300nM_pct", "nM_for_abs_20pct",
        "nM_for_abs_40pct", "nM_for_abs_50pct",
    ))
    with inputs.open(newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            midpoint = float(row["ic50_nM"])
            ceiling = float(row["max_inhibition_pct"])
            fitted_hill = row["hill"]
            slopes = (float(fitted_hill),) if fitted_hill else (0.7, 1.0, 1.3)
            hill_basis = "reported_mean" if fitted_hill else "scenario"
            for slope in slopes:
                output.writerow((
                    row["source"], row["construct"], f"{slope:.1f}", hill_basis,
                    *(f"{inhibition(c, midpoint, ceiling, slope):.2f}"
                      for c in (30, 100, 300)),
                    *(concentration_for(t, midpoint, ceiling, slope)
                      for t in (20, 40, 50)),
                ))


if __name__ == "__main__":
    main()
