"""Recompute comparisons of reported nalfurafine concentrations and partitioning."""

import csv
from pathlib import Path


def main():
    with Path(__file__).with_name("source_values.tsv").open(encoding="utf-8", newline="") as file:
        values = {row["key"]: float(row["value"]) for row in csv.DictReader(file, delimiter="\t")}

    def report(comparison, value, unit):
        print(f"{comparison}\t{value:.7g}\t{unit}")

    print("comparison\tvalue\tunit")
    for suffix in ("", "_low", "_high"):
        report(f"mouse_nac_nominal_half_effect{suffix}", 1e9 * 10 ** values[f"nac_log_half{suffix}"], "nM")
    nanofiber = values["nanofiber_added"]
    nac_half = 1e9 * 10 ** values["nac_log_half"]
    report("nanofiber_nominal_over_nac_nominal_half_effect", nanofiber / nac_half, "ratio")
    for dose in ("low", "high"):
        for sex in ("male", "female"):
            kp = values[f"rat_{dose}_{sex}_kp_2h"]
            report(f"rat_{dose}_{sex}_apparent_kp_uu_2h", kp * values["rat_fu_homogenate"] / values["rat_fu_plasma"],
                   "reported_partition_ratio_scale")
    for arm in ("low", "high"):
        total = values[f"hd_repeat_{arm}_cmax"] / values["base_mw"]
        report(f"adult_hd_{arm}_total_parent_peak", total, "nM")
        report(f"nanofiber_nominal_over_adult_hd_{arm}_total_parent_peak", nanofiber / total, "ratio")
        for endpoint in ("low", "high"):
            free = total * (1 - values[f"human_binding_{endpoint}"])
            report(f"adult_hd_{arm}_estimated_free_peak_at_{endpoint}_binding", free, "nM")
            report(f"nanofiber_nominal_over_adult_hd_{arm}_estimated_free_peak_at_{endpoint}_binding",
                   nanofiber / free, "ratio")
    report("nac_nominal_half_effect_over_adult_hd_high_total_parent_peak",
           nac_half * values["base_mw"] / values["hd_repeat_high_cmax"], "ratio")


if __name__ == "__main__":
    main()
