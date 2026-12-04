#!/usr/bin/env python3 -I
"""ADV-410: build the resolved table (A with the verdicts of RESOLUTION_LOG applied) and the sensitivity tables.
Usage: build_resolved.py <A_TABLE.tsv> <OUT_DIR>   (stdlib only)
Verdicts are hard-coded here from RESOLUTION_LOG.tsv so that the recount is reproducible."""
import csv, sys, os, copy

A_path, out = sys.argv[1:3]
rows = list(csv.DictReader(open(A_path), delimiter="\t"))
cols = list(rows[0].keys())

def write(name, rs):
    with open(os.path.join(out, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t")
        w.writeheader()
        w.writerows(rs)

by = {r["row"]: r for r in rows}
res = copy.deepcopy(rows)
rb = {r["row"]: r for r in res}

# --- verdicts (see RESOLUTION_LOG.tsv)
rb["R39"]["species"] = "mouse"            # 28473802: abstract says neonatal mouse hippocampal slices -> B right
rb["R14"]["tier"] = "T1"                  # 7909934: abstract states 12- to 17-day-old rats -> B right
rb["R21"]["tier"] = "T1"                  # 9466430: abstract states postnatal days 10-20 -> B right
# 10536239 (R23-R25) tier: abstract does not decide for the block experiment; A's T2 kept
# 8064347 (R15): A right under the literal I2 wording (range partly overlaps); kept, marginal
rb["R22"]["counted"] = "N"                # 9658031: abstract states no recording age except adult sham; undecided -> dropped
rb["R22"]["note"] += " | ADV-410: dropped (I2 undecided at abstract)"
new = [
    {"row": "R49", "pmid": "2575165", "year": "1989", "species": "rat", "age_label": "second postnatal week", "tier": "T1",
     "region": "hippocampus CA3", "stratum": "A-other", "model": "bicuculline interictal discharges", "family": "-",
     "block": "NMDAR", "timing": "E", "outcome": "reduced", "depth": "abstract", "verified": "U", "counted": "Y",
     "note": "ADV-410 addition (second coder): amplitude and duration reduced"},
    {"row": "R50", "pmid": "16029200", "year": "2005", "species": "rat", "age_label": "organotypic, donors P4, cultured over 6 weeks", "tier": "T2",
     "region": "hippocampus", "stratum": "O", "model": "spontaneous recurrent events in culture", "family": "-",
     "block": "NMDAR", "timing": "E", "outcome": "unchanged", "depth": "abstract", "verified": "U", "counted": "Y",
     "note": "ADV-410 addition (second coder): not blocked by the NMDAR antagonist"},
]
for n in new:
    res.append({c: n.get(c, "") for c in cols})
write("RESOLVED_TABLE.tsv", res)

# --- sensitivities on the resolved table (each a separate file)
# S1: also drop every cell whose recording age is not stated in the abstract (shared assumption of both coders)
age_unstated = {"R15", "R22", "R32", "R33"}
s1 = copy.deepcopy(res)
for r in s1:
    if r["row"] in age_unstated:
        r["counted"] = "N"
write("SENS_S1_AGE_UNSTATED_DROPPED.tsv", s1)
# S2: also drop the pooled-sentence cells (outcome of the block not separated from other agents)
pooled = {"R19", "R20"}
s2 = copy.deepcopy(res)
for r in s2:
    if r["row"] in pooled:
        r["counted"] = "N"
write("SENS_S2_POOLED_DROPPED.tsv", s2)
# S3: S1 and S2 together
s3 = copy.deepcopy(res)
for r in s3:
    if r["row"] in age_unstated | pooled:
        r["counted"] = "N"
write("SENS_S3_BOTH_DROPPED.tsv", s3)
# S4: undecided cells kept at B's coding (R22 dropped as B, R15 dropped as B)
s4 = copy.deepcopy(res)
for r in s4:
    if r["row"] in ("R15", "R22"):
        r["counted"] = "N"
write("SENS_S4_UNDECIDED_AS_B.tsv", s4)
# S5: stress test, the three most ambiguous AMPAR stratum A cells (R12 mixed, R20 pooled, R28 concentration-dependent) reversed to persistence
for label, ks in (("S5a_R12", ["R12"]), ("S5b_R20", ["R20"]), ("S5c_R28", ["R28"]), ("S5d_R12_R20_R28", ["R12", "R20", "R28"])):
    t = copy.deepcopy(res)
    for r in t:
        if r["row"] in ks:
            r["outcome"] = "unchanged"
    write(f"SENS_{label}.tsv", t)
print("written")
