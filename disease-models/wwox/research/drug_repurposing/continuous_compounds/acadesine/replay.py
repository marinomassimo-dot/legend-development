"""Reproduce source contrasts with plasma and whole blood kept separate."""
import csv
from pathlib import Path
import sys


def main():
    inputs = Path(__file__).with_name("inputs.tsv")
    with inputs.open(newline="") as handle:
        series = {
            row["contrast"]: row for row in csv.DictReader(handle, delimiter="\t")
        }

    def value(key):
        return float(series[key]["comparison"])

    def change(key):
        return value(key) - float(series[key]["baseline"])

    output = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    output.writerow(("quantity", "value", "unit"))

    def report(label, number, unit):
        output.writerow((label, f"{number:.3f}", unit))

    for buffer in ("HEPES", "bicarbonate"):
        report(f"pHi_change_{buffer}", change(f"neural_pH_in_{buffer}"), "pH units")

    bath = value("neural_acadesine_bath")
    for label, suffix in (("median", ""), ("min", "_min"), ("max", "_max")):
        plasma = value("parent_total_plasma_Cmax" + suffix) / value(
            "acadesine_molecular_weight"
        )
        report(f"total_parent_plasma_{label}", plasma, "uM")
        report(f"nominal_bath_over_total_plasma_{label}", bath / plasma, "fold")

    blood = value("metabolite_whole_blood_Cmax") / value("ZMP_molecular_weight")
    report("whole_blood_ZMP_median", blood, "uM")
    key = "colocalized_synaptic_puncta_48h"
    report("synaptic_puncta_change_at_48h", 100 * change(key) / float(
        series[key]["baseline"]
    ), "%")


if __name__ == "__main__":
    main()
