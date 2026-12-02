"""Replay PET, compartment, and reported clinical contrasts for roflumilast."""

import csv
import math
from pathlib import Path
from statistics import correlation, linear_regression


def source_rows(name):
    with Path(__file__).with_name(name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def column(rows, key):
    return [float(row[key]) for row in rows]


def report(label, value, unit):
    print(f"{label}\t{value:.4f}\t{unit}")


def main():
    values = {row["key"]: float(row["value"]) for row in source_rows("source_values.tsv")}
    scans = source_rows("pet_scans.tsv")
    regions = source_rows("pet_regions.tsv")
    print("contrast\tvalue\tunit")
    for outcome in ("vt", "vt_fp"):
        baseline = column(regions, f"baseline_{outcome}")
        treated = column(regions, f"blocked_{outcome}")
        difference = [a - b for a, b in zip(baseline, treated)]
        slope, intercept = linear_regression(baseline, difference)
        report(f"rounded_table_1_{outcome}_lassen_slope", 100 * slope, "percent")
        report(f"rounded_table_1_{outcome}_lassen_intercept_x", -intercept / slope, "volume_scale")

    parent = column(scans, "parent_ng_per_mL")
    oxide = column(scans, "n_oxide_ng_per_mL")
    report("table_2_parent_n_oxide_descriptive_correlation", correlation(parent, oxide), "r")
    for animal in sorted({row["monkey"] for row in scans}):
        remaining = [row for row in scans if row["monkey"] != animal]
        r = correlation(column(remaining, "parent_ng_per_mL"), column(remaining, "n_oxide_ng_per_mL"))
        report(f"omit_monkey_{animal}_descriptive_correlation", r, "r")
    for row in scans:
        shift = float(row["occupancy_vt_fp_pct"]) - float(row["occupancy_vt_pct"])
        report(f"vt_fp_minus_vt_scan_{row['iv_ug_per_kg']}", shift, "percentage_points")

    reference = values["human_parent_reference"]
    for outcome in ("vt", "vt_fp"):
        for model in ("fixed", "fitted"):
            maximum = 100 if model == "fixed" else values[f"{outcome}_fitted_max"]
            estimate = maximum * reference / (values[f"{outcome}_{model}_k"] + reference)
            report(f"macaque_{outcome}_{model}_curve_at_parent_reference", estimate, "percent")

    brain_free = values["mouse_parent_brain_total"] * values["mouse_parent_brain_fu"] / 100
    plasma_free = values["mouse_parent_plasma_total"] * values["mouse_parent_plasma_fu"] / 100
    report("mouse_brain_free_parent_from_means", brain_free, "ng_per_g")
    report("mouse_plasma_free_parent_from_means", plasma_free, "ng_per_mL")
    report("mouse_parent_kp_uu_from_means", brain_free / plasma_free, "mL_per_g")
    report("mouse_free_parent_brain_mass_to_molar_scale", 1000 * brain_free / values["parent_mw"], "pmol_per_g")
    report("reported_mouse_brain_n_oxide_relative_to_assay_lloq",
           values["mouse_high_n_oxide_brain_report"] / values["mouse_brain_tissue_lloq"], "ratio")

    p_normal = math.erfc(abs(values["gating_normal_z"]) / math.sqrt(2))
    report("gating_rounded_z_two_sided_normal_approximation", p_normal, "p")
    report("gating_three_dose_bonferroni_sensitivity", min(1, 3 * p_normal), "p")
    for arm in ("low", "middle", "high"):
        total = values[f"gating_{arm}_parent_plasma"]
        report(f"gating_{arm}_total_parent_plasma", 1000 * total / values["parent_mw"], "nM")
    for arm in ("low", "high"):
        effect = values[f"gilleen_hvlt_{arm}_change"] - values["gilleen_hvlt_placebo_change"]
        report(f"eight_day_hvlt_{arm}_difference_of_reported_ls_changes", effect, "points")
    report("topical_child_n_oxide_to_parent_mean_mass_auc",
           values["topical_child_n_oxide_auc"] / values["topical_child_parent_auc"], "ratio")


if __name__ == "__main__":
    main()
