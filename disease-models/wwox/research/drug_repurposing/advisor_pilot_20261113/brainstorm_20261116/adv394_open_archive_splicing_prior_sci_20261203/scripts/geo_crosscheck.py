#!/usr/bin/env python3
"""ADV-394: do the GEO GSE113163 per-replicate PSI tables reproduce mean_PSI_K / mean_PSI_H of the deposit
table for the S1 variants? Usage: python3 -I geo_crosscheck.py <dir with extracted GEO tables> <deposit dir> <S1 rows tsv>"""
import csv, gzip, sys, os, statistics

G, D, S1F = sys.argv[1:4]
s1 = [r["variant"] for r in csv.DictReader(open(S1F), delimiter="\t")]
dep = {r["variant"]: r for r in csv.DictReader(open(os.path.join(D, "processed_files_delta_PSI_values.tsv")), delimiter="\t")}
reps = {"K": ["GSM3098249_K562_rep1_PSI.tsv.gz", "GSM3098250_K562_rep2_PSI.tsv.gz", "GSM3098251_K562_rep3_PSI.tsv.gz"],
        "H": ["GSM3098252_HepG2_rep1_PSI.tsv.gz", "GSM3098253_HepG2_rep2_PSI.tsv.gz", "GSM3098254_HepG2_rep3_PSI.tsv.gz"]}
vals = {k: [] for k in reps}
for k, fs in reps.items():
    for f in fs:
        t = {}
        for r in csv.DictReader(gzip.open(os.path.join(G, f), "rt"), delimiter="\t"):
            t[r["variant"]] = (float(r["PSI"]), int(r["inclusion_reads"]) + int(r["exclusion_reads"]))
        vals[k].append(t)
print("variant\tGEO_mean_K\tdeposit_mean_PSI_K\tGEO_mean_H\tdeposit_mean_PSI_H\tinc+exc reads per replicate (K;H)")
for v in s1:
    out = [v]
    reads = []
    for k in ("K", "H"):
        ps = [t[v][0] for t in vals[k] if v in t]
        rd = [t[v][1] for t in vals[k] if v in t]
        out += ["%.2f" % statistics.mean(ps) if ps else "NA", "%.2f" % float(dep[v]["mean_PSI_" + k])]
        reads.append(",".join(map(str, rd)))
    out.append(";".join(reads))
    print("\t".join(out))
