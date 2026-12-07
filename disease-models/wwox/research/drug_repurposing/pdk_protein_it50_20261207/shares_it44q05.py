#!/usr/bin/env python3
"""PDK isoform shares of iBAQ signal per sample (rule 5). Usage: shares_it44q05.py <package_dir>."""
import csv
import os
import re
import statistics
import sys

ISO = ["Pdk1", "Pdk2", "Pdk3", "Pdk4"]
KEEP = {
    "cultured_fractionated": ["Microglia", "adult microglia", "Astrocytes", "young Oligodendrocytes",
                              "intermediate Oligodendrocytes", "mature Oligodendrocytes",
                              "cortical neurons div05", "cortical neurons div10", "cortical neurons div15"],
    "single_run": ["Brain Microglia", "Brain Astrocytes", "Brain Oligodendrocytes", "Brain Neurons",
                   "MotorCortex", "Prefrontal Cortex", "Ventral Hippocampus", "Corpus Callosum",
                   # the same cultured preparations, searched a second time in this output
                   "young Microglia", "adult Microglia", "Astrocytes", "Oligodendrocytes div01",
                   "Oligodendrocytes div2.5", "Oligodendrocytes div04", "Neurons div05", "Neurons div10",
                   "Neurons div15", "CGNeurons"],
}


def main(package):
    ibaq = {}
    with open(os.path.join(package, "values_per_sample.tsv")) as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["gene"] in ISO:
                key = (row["search"], row["sample"])
                ibaq.setdefault(key, dict.fromkeys(ISO, 0.0))[row["gene"]] += float(row["ibaq"])
    out = ["search\tgroup\treplicates\t" + "\t".join(f"median_share_{i}" for i in ISO) + "\tlargest_per_replicate\tmedian_share_Pdk1_plus_Pdk3\tmin_PDK1plus3\tmax_PDK1plus3"]
    for search, groups in KEEP.items():
        for group in groups:
            reps = sorted(s for (se, s) in ibaq if se == search and re.sub(r" \d+$", "", s) == group)
            shares, winners = [], []
            for rep in reps:
                values = ibaq[(search, rep)]
                total = sum(values.values())
                if total:
                    shares.append({i: values[i] / total for i in ISO})
                    winners.append(max(values, key=values.get))
            out.append(f"{search}\t{group}\t{len(reps)}\t" +
                       "\t".join(f"{statistics.median(s[i] for s in shares):.2f}" for i in ISO) +
                       "\t" + ",".join(winners) +
                       "\t{:.2f}\t{:.2f}\t{:.2f}".format(*(f(s["Pdk1"] + s["Pdk3"] for s in shares)
                                                      for f in (statistics.median, min, max))))
    with open(os.path.join(package, "pdk_ibaq_shares.tsv"), "w") as handle:
        handle.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1])
