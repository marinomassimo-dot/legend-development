"""Recompute retinal endpoint, exposure and screening-coverage contrasts."""

import argparse
import csv
from math import hypot
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def screen_coverage(workbook):
    with ZipFile(workbook) as xlsx:
        strings = ["".join(node.itertext()) for node in ET.fromstring(xlsx.read("xl/sharedStrings.xml"))]
        sheet = ET.fromstring(xlsx.read("xl/worksheets/sheet1.xml"))
    genes = [strings[int(cell.findtext("{*}v"))].strip().casefold()
             for cell in sheet.findall(".//{*}c")
             if cell.get("t") == "s" and cell.attrib["r"].rstrip("0123456789") == "C"]
    assert genes[0] == "gene symbol" and len(genes) == 531, "Unexpected S1 workbook layout"
    return len(genes) - 1, genes[1:].count("wwox")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("screen_xlsx", type=Path, help="Wotton et al. S1 Table from PLOS")
    args = parser.parse_args()
    with Path(__file__).with_name("source_values.tsv").open(encoding="utf-8", newline="") as file:
        values = {row["key"]: float(row["value"]) for row in csv.DictReader(file, delimiter="\t")}

    def report(contrast, value, unit):
        print(f"{contrast}\t{value:.7g}\t{unit}")

    print("contrast\tvalue\tunit")
    for arm in ("cf", "sf"):
        report(f"rubin_{arm}_rod_a_wave_share_of_analysis_arm",
               100 * values[f"rubin_{arm}_rod_n"] / values[f"rubin_{arm}_itt"], "percent")
    n_rod = values["rubin_cf_rod_n"] + values["rubin_sf_rod_n"]
    report("rubin_rod_a_wave_share_of_randomized", 100 * n_rod / values["rubin_randomized"], "percent")
    crude_diff = values["rubin_sf_rod_s"] - values["rubin_cf_rod_s"]
    report("rubin_unadjusted_rod_s_difference", crude_diff, "isomerizations_inverse_second_squared")
    crude_normal_margin = 1.96 * hypot(values["rubin_cf_rod_sem"], values["rubin_sf_rod_sem"])
    for bound, point in (("lower", crude_diff - crude_normal_margin), ("upper", crude_diff + crude_normal_margin)):
        report(f"rubin_unadjusted_rod_s_independent_normal_{bound}", point, "isomerizations_inverse_second_squared")
    report("rubin_reported_adjusted_rop_excluded_rod_s_difference",
           values["rubin_sf_rod_adj"] - values["rubin_cf_rod_adj"], "isomerizations_inverse_second_squared")
    for stage in ("baseline", "40w"):
        report(f"rubin_sf_over_cf_total_plasma_{stage}",
               values[f"rubin_sf_plasma_{stage}"] / values[f"rubin_cf_plasma_{stage}"], "ratio_of_group_means")
    report("macaque_formulated_lutein_sf_over_cf", values["macaque_formula_lutein_sf"] / values["macaque_formula_lutein_cf"], "ratio")
    report("macaque_peripheral_lutein_sf_over_cf", values["macaque_peripheral_lutein_sf"] / values["macaque_peripheral_lutein_cf"], "ratio_of_group_means")
    report("li_bco2_null_retina_over_rpe_choroid", values["li_bco2_null_retina"] / values["li_bco2_null_rpe_choroid"], "ratio_of_group_means")
    report("aleman_foveal_optical_density_change", values["aleman_mp_followup"] - values["aleman_mp_baseline"], "optical_density")
    report("aleman_foveal_sensitivity_change", values["aleman_sensitivity_followup"] - values["aleman_sensitivity_baseline"], "dB")
    n_strains, n_wwox = screen_coverage(args.screen_xlsx)
    report("wotton_s1_strains", n_strains, "strains")
    report("wotton_s1_wwox", n_wwox, "strains")


if __name__ == "__main__":
    main()
