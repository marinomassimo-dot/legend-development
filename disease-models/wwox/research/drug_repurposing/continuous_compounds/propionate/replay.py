"""Replay the public PDH mouse figure inputs and the reported human contrasts."""
import argparse
from collections import defaultdict
import csv
import hashlib
from pathlib import Path
from statistics import mean, median
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "framework/scripts"))
from xlsx_to_text import read_workbook

WORKBOOK_SHA256 = "93eedcd239d5718fe8ed7887ac4afddc36766102e593106759f206ff7b9d0919"
WORKBOOK = "Data_Figures_Cell_Metab_Paper_4_18_2024 (1).xlsx"
SHEETS = ("Figure_6B", "Figure_6G", "Figiure_7B", "Figure_7E")
DIETS = ("Chow", "Prop", "KD", "KDP")


def study_sheets(archive):
    with ZipFile(archive) as source:
        name, = (n for n in source.namelist() if Path(n).name == WORKBOOK)
        workbook = source.read(name)
    if hashlib.sha256(workbook).hexdigest() != WORKBOOK_SHA256:
        raise ValueError("The workbook does not match the cited Data S1 release.")
    with TemporaryDirectory(prefix="legend-propionate-replay-") as directory:
        path = Path(directory) / WORKBOOK
        path.write_bytes(workbook)
        text = read_workbook(path)
    selected = defaultdict(list)
    for block in text.split("\n## sheet ")[1:]:
        header, *rows = block.splitlines()
        name = header.split("'")[1]
        if name in SHEETS:
            header, *rows = rows
            headings = header.split("\t")
            selected[name] = list(csv.DictReader(rows, headings, delimiter="\t"))
    assert all(selected[name] for name in SHEETS)
    return selected


def group_by_diet(rows, value):
    groups = defaultdict(list)
    for row in rows:
        if row["Animal"] == "Pdha1":
            groups[row["Diet"]].append(float(row[value]))
    return groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_s1", type=Path)
    args = parser.parse_args()
    data = study_sheets(args.data_s1)
    with Path(__file__).with_name("sources.tsv").open(newline="") as handle:
        scalars = {
            row["key"]: float(row["value"])
            for row in csv.DictReader(handle, delimiter="\t")
        }
    output = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    output.writerow(("quantity", "value", "unit"))

    def report(name, value, unit):
        output.writerow((name, f"{value:.3f}", unit))

    for row in data["Figure_6B"]:
        if row["Ion"] == "3" and row["Compound"] == "Succinate":
            control = float(row["Control"])
            pdh = float(row["Pdha1"])
            key = f'{row["Tissue"].lower()}_succinate_M3'
            report(f"{key}_control", 100 * control, "% isotope signal")
            report(f"{key}_pdh", 100 * pdh, "% isotope signal")
            report(f"{key}_pdh_over_control", pdh / control, "fold")

    for compound in ("Propionyl-CoA", "Methylmalonyl-CoA", "Succinyl-CoA"):
        means = {
            row["Animal"]: float(row["Average_enrich"])
            for row in data["Figure_6G"]
            if row["Ion"] == "3" and row["Metabolite"] == compound
        }
        key = compound.lower().replace("-", "_") + "_M3"
        report(f"{key}_control", means["Control"], "% isotope signal")
        report(f"{key}_pdh", means["Pdha1"], "% isotope signal")
        report(f"{key}_pdh_over_control", means["Pdha1"] / means["Control"], "fold")

    survival = group_by_diet(data["Figiure_7B"], "Survival")
    sway = group_by_diet(data["Figure_7E"], "Sway_Walking_pixels")
    for diet in DIETS:
        days = survival[diet]
        report(f"{diet}_survival_n", len(days), "mice")
        report(f"{diet}_survival_median", median(days), "days")
        report(f"{diet}_observed_day_ge_40", sum(day >= 40 for day in days), "mice")
        report(f"{diet}_observed_day_gt_40", sum(day > 40 for day in days), "mice")
        report(f"{diet}_sway_n", len(sway[diet]), "observations")
        report(f"{diet}_sway_mean", mean(sway[diet]), "pixels")

    report("KDP_minus_KD_sway_mean", mean(sway["KDP"]) - mean(sway["KD"]), "pixels")
    for level in ("low", "mid", "high"):
        for end in ("low", "high"):
            report(f"culture_{level}_over_adult_serum_range_{end}",
                   scalars[f"culture_{level}"] / scalars[f"adult_serum_range_{end}"],
                   "fold")
    propionate = scalars["ffar_ptx_p_control"]
    ptx = scalars["ffar_ptx_p_alone"]
    combined = scalars["ffar_ptx_p_combined"]
    report("neurite_ptx_point_interaction", 100 * (combined - ptx - propionate),
           "percentage points")
    changes = {}
    for group in ("p", "control"):
        start = scalars[f"snfl_{group}_baseline"]
        final = scalars[f"snfl_{group}_follow_up"]
        changes[group] = final - start
        report(f"snfl_{group}_descriptive_change", 100 * (final / start - 1), "%")
    report("snfl_control_minus_p_difference_in_mean_changes",
           changes["control"] - changes["p"], "pg/mL")


if __name__ == "__main__":
    main()
