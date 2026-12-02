"""Replay exposure scale comparisons without estimating pediatric brain concentrations."""

import csv
from decimal import Decimal
from pathlib import Path


def main():
    with Path(__file__).with_name("source_values.tsv").open(encoding="utf-8", newline="") as handle:
        values = {
            row["key"]: Decimal(row["value"])
            for row in csv.DictReader(handle, delimiter="\t")
        }

    print("contrast\tvalue\tunit")
    mass = values["salbutamol_base_mass"]
    for formulation in ("pediatric_mdpi", "pediatric_hfa", "adult_mdpi"):
        # 1 pg/mL equals 1 ng/L, so dividing by g/mol gives nmol/L.
        peak = values[f"{formulation}_cmax"] / mass
        print(f"{formulation}_geometric_mean_total_cmax\t{peak:.4f}\tnM")

    peak = values["pediatric_mdpi_cmax"] / mass
    airway_ec50 = Decimal(10) ** (9 - values["airway_camp_pec50"])
    print(f"human_bronchial_smooth_muscle_camp_ec50\t{airway_ec50:.2f}\tnM")
    print(f"airway_ec50_over_pediatric_mdpi_total_cmax\t{airway_ec50 / peak:.2f}\tfold")
    for assay in ("cortical_slice_salbutamol", "rat_midbrain_lowest_significant_sample"):
        print(f"{assay}_over_pediatric_mdpi_total_cmax\t{values[assay] / peak:.2f}\tfold")

    # A numerical sensitivity scenario only. Rat Kp,total is neither human nor unbound Kp,uu.
    proxy = peak * values["rat_iv_brain_to_plasma_total"]
    print(f"illustrative_total_scale_using_rat_ratio\t{proxy:.4f}\tnM_equivalent")
    print(f"rat_midbrain_sample_over_illustrative_total_scale\t"
          f"{values['rat_midbrain_lowest_significant_sample'] / proxy:.2f}\tfold")


if __name__ == "__main__":
    main()
