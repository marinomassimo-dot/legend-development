#!/usr/bin/env python3
"""ADV-359: AlphaMissense per-substitution scores for Q9NZC7 (AlphaFold DB file, plain request) against the report's stated values.
Usage: python3 -I am_adv359.py <am_csv>
"""
import csv
import json
import statistics
import sys

rows = list(csv.DictReader(open(sys.argv[1])))
key = [k for k in rows[0] if "variant" in k.lower()][0]
sc = [k for k in rows[0] if "pathogenicity" in k.lower() or "score" in k.lower()][0]
d = {r[key]: float(r[sc]) for r in rows}
allv = sorted(d.values())


def pct(x):
    return round(100 * sum(1 for y in allv if y < x) / len(allv), 1)


out = {"columns": [key, sc], "n_substitutions": len(d), "G137E": d.get("G137E"), "pct_G137E": pct(d["G137E"]), "Q230P": d.get("Q230P"), "pct_Q230P": pct(d["Q230P"])}
g137 = {k: v for k, v in d.items() if k[1:-1] == "137"}
q230 = {k: v for k, v in d.items() if k[1:-1] == "230"}
out["pos137_n"] = len(g137)
out["pos137_min"] = round(min(g137.values()), 3)
out["pos137_mean"] = round(statistics.mean(g137.values()), 3)
out["pos230_min"] = min(q230.items(), key=lambda t: t[1])
out["pos230_max"] = max(q230.items(), key=lambda t: t[1])
out["pos230_mean"] = round(statistics.mean(q230.values()), 3)
out["pos230_selected"] = {k: q230.get(k) for k in ("Q230A", "Q230G", "Q230E", "Q230S", "Q230W", "Q230Y", "Q230F", "Q230D", "Q230P")}
perpos = {}
for k, v in d.items():
    perpos.setdefault(int(k[1:-1]), []).append(v)
means = {p: statistics.mean(v) for p, v in perpos.items()}
ms = sorted(means.values())
out["pos137_mean_percentile"] = round(100 * sum(1 for m in ms if m < means[137]) / len(ms), 1)
out["pos230_mean_percentile"] = round(100 * sum(1 for m in ms if m < means[230]) / len(ms), 1)
out["Q230P_rank_among_19_at_230"] = sorted(q230.values(), reverse=True).index(q230["Q230P"]) + 1
# the mapped docking segment: mean per-position score, for orientation only (a predictor, not a measurement)
out["mean_AM_388_407"] = round(statistics.mean(means[p] for p in range(388, 408)), 3)
out["mean_AM_SDR_110_414"] = round(statistics.mean(means[p] for p in range(110, 415)), 3)
out["AM_L404A"] = d.get("L404A")
out["AM_L311A"] = d.get("L311A")
print(json.dumps(out, indent=1))
