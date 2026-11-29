"""Replay assay-specific CA partition, exposure and reported response contrasts."""

import csv
from pathlib import Path


def fraction(concentration, constant):
    return concentration / (concentration + constant)


def main():
    with Path(__file__).with_name("source_values.tsv").open(encoding="utf-8", newline="") as file:
        values = {row["key"]: float(row["value"]) for row in csv.DictReader(file, delimiter="\t")}

    def report(comparison, value, unit):
        print(f"{comparison}\t{value:.8g}\t{unit}")

    print("comparison\tvalue\tunit")
    old_dcp_ratio = values["old_dcp_ca14"] / values["old_dcp_ca2"]
    old_aza_ratio = values["old_aza_ca14"] / values["old_aza_ca2"]
    ftsa_dcp_ratio = values["ftsa_dcp_ca14"] / values["ftsa_dcp_ca2"]
    report("old_dcp_ca14_to_ca2", old_dcp_ratio, "ratio")
    report("old_aza_ca14_to_ca2", old_aza_ratio, "ratio")
    report("ftsa_dcp_ca14_to_ca2", ftsa_dcp_ratio, "ratio")
    report("dcp_ratio_fold_difference_between_assays", old_dcp_ratio / ftsa_dcp_ratio, "ratio")
    report("legacy_equal_ca14_cutoff_dcp_over_aza_external_intracellular_ratio",
           old_dcp_ratio / old_aza_ratio, "ratio")
    for family, units in (("old_dcp", "modeled_inhibition_percent"), ("old_aza", "modeled_inhibition_percent"),
                          ("ftsa_dcp", "modeled_binding_percent")):
        for target in ("ca14", "ca4", "ca7", "bovine_ca4"):
            key = f"{family}_{target}"
            if key in values:
                report(f"{family}_{target}_at_common_80pct_ca2", 100 * fraction(4 * values[f"{family}_ca2"], values[key]), units)
    unbound = {}
    for sample in ("peak", "trough"):
        total = 1000 * values[f"adult_total_{sample}"] / values["molecular_weight"]
        unbound[sample] = total * (1 - values["adult_plasma_binding"])
        report(f"adult_estimated_unbound_plasma_{sample}", unbound[sample], "nM")
    for family in ("old_dcp", "ftsa_dcp"):
        report(f"{family}_required_local_free_to_plasma_ratio_for_half_ca14_at_trough",
               values[f"{family}_ca14"] / unbound["trough"], "ratio")
    report("shah_double_ko_over_wt_macro_ph_peak", values["shah_double_ko_ph"] / values["shah_wt_ph"], "ratio")
    report("svichar_alkalosis_recovery_rate_bz_over_vehicle_percent_change",
           100 * (values["svichar_alkalosis_bz"] / values["svichar_alkalosis_vehicle"] - 1), "percent")
    for endpoint in ("positive", "over_year", "stop_intolerance"):
        report(f"historical_epilepsy_{endpoint}_over_reported_series",
               100 * values[f"historical_epilepsy_{endpoint}"] / values["historical_epilepsy_cases"], "descriptive_percent")


if __name__ == "__main__":
    main()
