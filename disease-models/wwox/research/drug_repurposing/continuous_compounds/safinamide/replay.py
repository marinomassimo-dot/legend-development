"""Replay safinamide exposure, sodium-protocol contrasts and the held WWOX RNA screen."""

import argparse
from pathlib import Path
import sys

COMPOUNDS = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(COMPOUNDS / name) for name in ("sodium_benzoate", "jbpos0101")]
from coagonist_screen import bulk_panel, nuclei_panel, tsv
from replay_exposure_and_receptors import verified_expression

PANEL = ("Maob", "Maoa", "Best1", "Aldh1a1", "Slc6a1", "Slc6a11", "Slc6a13", "Scn2a", "Scn8a")
BRAIN_FREE_FRACTION = 0.0327

# Morari 2018 Table 1. Free whole-brain estimates, mean and SD. Three animals per group.
BRAIN_ESTIMATES = {
    5: ((0.70, 0.01), (0.44, 0.06), (0.31, 0.05)),
    15: ((1.89, 0.76), (1.70, 0.73), (1.37, 1.14)),
    30: ((4.77, 2.52), (3.04, 0.86), (2.71, 0.37)),
}


def exposure_rows():
    for group, values in BRAIN_ESTIMATES.items():
        for minutes, (estimate, sd) in zip((40, 60, 80), values, strict=True):
            window = "veratridine-window" if minutes in (40, 60) else "follow-up"
            yield group, minutes, window, 3, estimate, sd, BRAIN_FREE_FRACTION, f"{estimate / BRAIN_FREE_FRACTION:.3f}"


def scenario_rows():
    # A sensitivity illustration using the assay logistic equation at assumed slopes.
    # No in vivo block estimate, confidence interval or fitted slope follows from it.
    exposure_cases = (
        ("rat whole-brain estimated at 60 min", 1.70),
        ("rat whole-brain estimated at 40 min", 1.89),
        ("adult human model median", 1.02),
    )
    for reference, concentration in exposure_cases:
        for hold, ic50 in ((-110, 262), (-53, 8)):
            for slope in (0.7, 1.0, 1.3):
                block_fraction = 1 / (1 + (ic50 / concentration) ** slope)
                yield reference, concentration, hold, ic50, slope, f"{100 * block_fraction:.3f}"


def contrast_rows():
    for study, endpoint, control, active, unit in (
        ("Morari Fig. 6", "peak current pulse 15/1 at 1 Hz", 0.97, 0.90, "ratio"),
        ("Morari Fig. 6", "peak current pulse 15/1 at 10 Hz", 0.89, 0.67, "ratio"),
        ("Hung Fig. 6", "peak-train decay 3 uM", 65, 107, "ms"),
        ("Hung Fig. 6", "peak-train decay 10 uM", 65, 124, "ms"),
        ("Hung Fig. 8", "ascending persistent current 3 uM", 175, 194, "pA"),
        ("Hung Fig. 8", "descending persistent current 3 uM", 288, 348, "pA"),
        ("Hung Fig. 8", "ascending persistent current 10 uM", 175, 219, "pA"),
        ("Hung Fig. 8", "descending persistent current 10 uM", 288, 389, "pA"),
    ):
        yield study, endpoint, control, active, unit, f"{100 * (active / control - 1):.2f}"


def epilepsy_rows():
    for metric, numerator, denominator in (
        ("treatment completion", 38, 43),
        ("prospective baseline response among evaluable", 16, 39),
        ("prospective baseline response if all unevaluable were nonresponders", 16, 43),
        ("prospective baseline response if all unevaluable were responders", 20, 43),
    ):
        yield metric, numerator, denominator, f"{100 * numerator / denominator:.2f}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, help="Directory containing pinned GEO input files")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name, header, rows in (
        ("rat_time_alignment.tsv", "rat_study_dose_mg_kg time_after_parent_min alignment n free_mean_uM free_SD_uM fu inferred_total_uM", exposure_rows()),
        ("tonic_block_scenarios.tsv", "exposure_scenario uM holding_mV IC50_uM assumed_slope illustrative_percent_block", scenario_rows()),
        ("current_contrasts.tsv", "primary readout control safinamide unit percent_change", contrast_rows()),
        ("adult_epilepsy.tsv", "readout numerator denominator percent", epilepsy_rows()),
    ):
        tsv(args.output / name, header.split(), rows)
    verified_expression(args.files)
    tsv(args.output / "wwox_maob_bulk.tsv",
        "model accession gene ctrl_n ko_n ctrl_positive ko_positive ctrl_mean ko_mean log2_delta omit_min omit_max mapping".split(),
        bulk_panel(args.files, PANEL))
    tsv(args.output / "wwox_maob_nuclei.tsv", "pool cell_class gene nuclei all_UMI gene_UMI CPM".split(),
        nuclei_panel(args.files, PANEL))


if __name__ == "__main__":
    main()
