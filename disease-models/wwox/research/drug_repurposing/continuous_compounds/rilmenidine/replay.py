"""Reproduce the reported-mean and scale checks for rilmenidine."""

import csv
from decimal import Decimal
from pathlib import Path


def main():
    with Path(__file__).with_name("inputs.tsv").open(encoding="utf-8", newline="") as file:
        values = {
            row["key"]: Decimal(row["value"])
            for row in csv.DictReader(file, delimiter="\t")
        }

    print("contrast\tvalue\tunit")
    for model in ("hd", "tdp", "sod"):
        control = values[f"{model}_vehicle_age"]
        drug = values[f"{model}_rilmenidine_age"]
        print(f"{model}_age_difference\t{drug - control:.2f}\tdays")
        print(f"{model}_relative_age_difference\t{100 * (drug / control - 1):.2f}\tpercent")

    for model in ("tdp", "sod"):
        # Scenario only. The source marker is not calibrated to viable mitochondrial mass.
        retained_fraction = 1 - values[f"{model}_tomm20_drop"] / 100
        print(f"{model}_mass_specific_capacity_if_marker_equals_mass\t"
              f"{1 / retained_fraction:.2f}\tfold_of_vehicle")

    for formulation in ("reference", "test"):
        cmax = values[f"adult_{formulation}_cmax"] / values["rilmenidine_mw"]
        print(f"adult_{formulation}_total_cmax\t{cmax * 1000:.2f}\tnmol_per_L")
        print(f"nominal_cortical_bath_to_adult_{formulation}_total_cmax\t"
              f"{values['rose_cortical_nominal'] / cmax:.2f}\tfold")

    exposed = values["hd_recruited"] - values["hd_pre_exposure_exit"]
    print(f"hd_exposed_from_flow\t{exposed:.0f}\tparticipants")
    for denominator, count in (("recruited", values["hd_recruited"]), ("exposed", exposed),
                               ("trial_population", values["hd_trial_population"])):
        completed = 100 * values["hd_completers"] / count
        print(f"hd_completion_of_{denominator}\t{completed:.2f}\tpercent")


if __name__ == "__main__":
    main()
