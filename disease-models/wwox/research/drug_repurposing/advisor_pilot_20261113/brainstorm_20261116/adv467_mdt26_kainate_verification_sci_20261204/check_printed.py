"""Compare the report's printed abundance table (typed here as numbers only) with out/group_means_and_ratios.tsv.
usage: python3 -I check_printed.py OUTDIR
"""
import csv
import sys

printed = {  # (series, tissue, group): (GluK5, GluK4, GluK3, GluK2, GluK1), KO / mutant arm
    ("GSE158682", "cortex P17", "Syn_cKO"): (182.4, 8.4, 11.1, 5.8, 4.6),
    ("GSE158681", "hippocampus P17", "Syn_cKO"): (145.2, 17.4, 3.5, 8.1, 4.4),
    ("GSE158681", "hippocampus P17", "Nestin_cKO"): (161.9, 19.5, 3.2, 9.0, 4.0),
    ("GSE158681", "hippocampus P17", "germline_KO"): (80.9, 10.0, 3.3, 10.8, 5.8),
    ("GSE156243", "organoid 15wk", "KO"): (214.0, 11.6, 45.8, 7.9, 1.5),
    ("GSE215425", "PFC adult", "P47T"): (400.8, 34.6, 93.3, 31.5, 12.3),
    ("GSE215425", "CTX adult", "P47T"): (375.2, 25.2, 94.2, 39.5, 14.5),
    ("GSE215425", "HPC adult", "P47T"): (323.4, 66.3, 31.3, 50.7, 15.9),
}
rows = {(r["series"], r["tissue"], r["group"]): r
        for r in csv.DictReader(open(sys.argv[1] + "/group_means_and_ratios.tsv"), delimiter="\t")}
ok = bad = 0
for k, v in printed.items():
    r = rows[k]
    mine = [float(r[g]) for g in ("Grik5", "Grik4", "Grik3", "Grik2", "Grik1")]
    for name, p, m in zip(("GluK5", "GluK4", "GluK3", "GluK2", "GluK1"), v, mine):
        if abs(round(m, 1) - p) <= 0.1 + 1e-9:
            ok += 1
        else:
            bad += 1
            print("DIFF", k, name, p, m)
print("printed values matching my recompute at one decimal (+-0.1):", ok, "of", ok + bad)
