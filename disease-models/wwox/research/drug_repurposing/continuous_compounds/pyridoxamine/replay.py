"""Replay pyridoxamine exposure scenarios, receptor sign and Wwox chemistry coverage."""

import argparse
import csv
import math
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile


TARGETS = re.compile(
    r"glyoxal|pyruvaldehyde|oxo.?propanal|ethanedial|glycolaldehyde|hydroxyacetaldehyde|"
    r"deoxyglucosone|mg.?h1|hydroimidazolone|argpyrimidine|carboxyethyl.{0,4}lysine|"
    r"pyridoxamine|pyridoxal",
    re.IGNORECASE,
)


def fly_coverage(maf, workbook):
    with maf.open(encoding="utf-8-sig", newline="") as file:
        names = [row["metabolite_identification"] for row in csv.DictReader(file, delimiter="\t")]
    yield "assigned_MAF", len(names), sum(bool(TARGETS.search(name)) for name in names)
    with ZipFile(workbook) as xlsx:
        strings = ["".join(node.itertext()) for node in ET.fromstring(xlsx.read("xl/sharedStrings.xml"))]
        relations = {row.get("Id"): row.get("Target")
                     for row in ET.fromstring(xlsx.read("xl/_rels/workbook.xml.rels"))}
        for sheet in ET.fromstring(xlsx.read("xl/workbook.xml")).findall(".//{*}sheet"):
            label = sheet.attrib["name"].strip()
            if label not in {"Supplementary Table 4", "Supplementary Table 7"}:
                continue
            label = label.replace(" ", "_")
            relationship_id = next(value for key, value in sheet.attrib.items() if key.endswith("}id"))
            xml = ET.fromstring(xlsx.read("xl/" + relations[relationship_id]))
            names = [strings[int(cell.findtext("{*}v"))]
                     for row in xml.findall(".//{*}row") if int(row.attrib["r"]) > 4
                     for cell in row if cell.get("t") == "s" and cell.attrib["r"].rstrip("0123456789") in {"D", "E"}]
            yield label, len(names), sum(bool(TARGETS.search(name)) for name in names)


def receptor_current(gaba, mgo, efficacy):
    return (gaba + efficacy * mgo) / (1 + gaba + mgo)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fly_maf", type=Path)
    parser.add_argument("fly_xlsx", type=Path)
    args = parser.parse_args()
    with Path(__file__).with_name("source_values.tsv").open(encoding="utf-8", newline="") as file:
        values = {row["key"]: float(row["value"]) for row in csv.DictReader(file, delimiter="\t")}

    def report(label, value, units):
        print(f"{label}\t{value:.8g}\t{units}")

    print("contrast\tvalue\tunit")
    peak_molar = values["adult_parent_peak"] * 1e-9
    peak_rectangle = peak_molar * values["adult_parent_near_baseline_time"]
    for analyte in ("go", "mgo", "glycolaldehyde"):
        rate = values[f"pm_{analyte}_kobs"]
        report(f"{analyte}_reaction_in_optimistic_plasma_rectangle", -100 * math.expm1(-rate * peak_rectangle), "percent")
        report(f"{analyte}_half_time_at_constant_adult_total_peak", math.log(2) / (rate * peak_molar), "h")
    report("mgo_assay_rate_for_10_percent_removal_in_plasma_rectangle", -math.log(0.9) / peak_rectangle,
           "M_inverse_h_inverse")
    report("pediatric_csf_ratio_of_pl_to_parent_medians", values["pediatric_csf_pl_median"] / values["pediatric_csf_parent_median"], "ratio")
    report("pediatric_csf_ratio_of_plp_to_parent_medians", values["pediatric_csf_plp_median"] / values["pediatric_csf_parent_median"], "ratio")
    for analyte in ("mgo", "bound_mgh1"):
        report(f"adult_rct_{analyte}_adjusted_difference_over_high_arm_baseline",
               100 * values[f"adult_rct_{analyte}_high_adjusted"] / values[f"adult_rct_{analyte}_high_bl"], "percent")
    high_diff = values["adult_rct_mgo_high_fu"] - values["adult_rct_mgo_high_bl"]
    placebo_diff = values["adult_rct_mgo_placebo_fu"] - values["adult_rct_mgo_placebo_bl"]
    report("adult_rct_mgo_crude_difference_of_changes", high_diff - placebo_diff, "nM")
    mouse_diff = values["mouse_spinal_mgo_pm"] - values["mouse_spinal_mgo_control"]
    mouse_margin = 1.96 * math.hypot(values["mouse_spinal_mgo_control_sem"], values["mouse_spinal_mgo_pm_sem"])
    report("eae_spinal_mgo_difference", mouse_diff, "nM_reported_in_tissue")
    report("eae_spinal_mgo_descriptive_normal_lower", mouse_diff - mouse_margin, "nM_reported_in_tissue")
    report("eae_spinal_mgo_descriptive_normal_upper", mouse_diff + mouse_margin, "nM_reported_in_tissue")
    mouse_material_mg = values["mouse_reported_gavage_solution"] * values["mouse_reported_gavage_volume"] * values["mouse_reported_gavages_day"]
    report("eae_material_mass_protocol", mouse_material_mg, "mg_per_day")
    report("eae_material_molar_if_free_base", 1000 * mouse_material_mg / values["parent_mw_free_base"], "umol_per_day")
    efficacy = values["mgo_relative_efficacy"]
    report("illustrative_agonist_sign_switch_gaba_over_affinity", efficacy / (1 - efficacy), "dimensionless")
    for label, gaba in (("low", 0.1), ("high", 3.0)):
        before = receptor_current(gaba, 1.0, efficacy)
        after = receptor_current(gaba, 0.5, efficacy)
        report(f"illustrative_{label}_gaba_current_change_on_mgo_halving", after - before, "fraction_of_maximum")
    for label, total, matched in fly_coverage(args.fly_maf, args.fly_xlsx):
        report(f"fly_{label}_name_fields_scanned", total, "fields")
        report(f"fly_{label}_target_name_fields", matched, "fields")


if __name__ == "__main__":
    main()
