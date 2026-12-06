#!/usr/bin/env python3
"""ADV-571: apply the size rule registered in PREREGISTRATION_ADV571_20261206.md to the bulk and single-nucleus rows (post-processing of the three tables).
Rule (registered): a shift 'matters' for the chloride question only if |C| >= 0.5 log2 AND |C| >= the wild-type whole-brain P14-to-P28 step of the gene
AND the sign is opposite to that wild-type maturation step (an immature-like direction; where the wild-type step is under 0.1 in size the direction test is waived)
AND |C| exceeds the largest control-line-versus-control-line background of the gene in the bulk table.
Also, POST HOC (not registered): the bulk shift minus the same contrast's Camk2a shift (an excitatory-neuron content normaliser) and minus Mbp (oligodendrocyte content).
Usage: adv571_matters.py <dir with bulk_wwox_contrasts.tsv, wt_whole_brain_development.tsv, snuc_adv571_genes.tsv>"""
import sys, csv, os
if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
    print(__doc__)
    raise SystemExit(0)
d = sys.argv[1]

def rd(n):
    return list(csv.DictReader(open(os.path.join(d, n)), delimiter="\t"))

bulk = rd("bulk_wwox_contrasts.tsv")
wt = {r["gene"]: float(r["delta_log2_b_over_a"]) for r in rd("wt_whole_brain_development.tsv")
      if r["age_a"] == "P14" and r["age_b"] == "P28" and r["delta_log2_b_over_a"] not in ("unmapped", "")}
bg = {}
cell = {}
for r in bulk:
    if r["status"] != "measured":
        continue
    v = float(r["delta_log2"])
    if r["kind"] == "background":
        bg[r["gene"]] = max(bg.get(r["gene"], 0.0), abs(v))
    else:
        cell[(r["contrast"], r["gene"])] = (v, float(r["pair_range_lo"]), float(r["pair_range_hi"]))
out = [["contrast", "gene", "seen_before", "C", "pair_lo", "pair_hi", "wt_P14_to_P28", "max_background", "size>=0.5", "immature_direction", "mag>=wt_step", "outside_background", "MATTERS", "C_minus_Camk2a_posthoc", "C_minus_Mbp_posthoc"]]
seen = {r["gene"]: r["seen_before"] for r in bulk}
for (con, g), (v, lo, hi) in sorted(cell.items()):
    if g == "Wwox":
        continue
    w = wt.get(g)
    if w is None:
        continue
    s1 = abs(v) >= 0.5
    s2 = (abs(w) < 0.1) or (v * w < 0)
    s3 = abs(v) >= abs(w)
    s4 = abs(v) > bg.get(g, 0.0)
    cam = cell.get((con, "Camk2a"), (0, 0, 0))[0]
    mbp = cell.get((con, "Mbp"), (0, 0, 0))[0]
    out.append([con, g, seen.get(g, ""), "%+.2f" % v, "%+.2f" % lo, "%+.2f" % hi, "%+.2f" % w, "%.2f" % bg.get(g, 0.0), s1, s2, s3, s4,
                "YES" if (s1 and s2 and s3 and s4) else "no", "%+.2f" % (v - cam), "%+.2f" % (v - mbp)])
with open(os.path.join(d, "bulk_matters.tsv"), "w") as f:
    for r in out:
        f.write("\t".join(str(x) for x in r) + "\n")
sn = [["gene", "seen_before", "class", "C", "ci_low", "ci_high", "wt_P14_to_P28", "size>=0.5", "interval_excludes_0", "immature_direction", "mag>=wt_step", "MATTERS (no background term: one pool per arm)"]]
for r in rd("snuc_adv571_genes.tsv"):
    if r["readable(>=30 each)"] != "yes" or r["class"] not in ("excitatory", "inhibitory") or r["gene"] == "Wwox":
        continue
    w = wt.get(r["gene"])
    if w is None:
        continue
    v, lo, hi = float(r["C_log2_KO_over_ctrl"]), float(r["ci_low"]), float(r["ci_high"])
    s1 = abs(v) >= 0.5
    s0 = lo > 0 or hi < 0
    s2 = (abs(w) < 0.1) or (v * w < 0)
    s3 = abs(v) >= abs(w)
    sn.append([r["gene"], r["seen_before"], r["class"], "%+.2f" % v, "%+.2f" % lo, "%+.2f" % hi, "%+.2f" % w, s1, s0, s2, s3, "YES" if (s1 and s0 and s2 and s3) else "no"])
with open(os.path.join(d, "snuc_matters.tsv"), "w") as f:
    for r in sn:
        f.write("\t".join(str(x) for x in r) + "\n")
print("bulk rows", len(out) - 1, "matter:", sum(1 for r in out[1:] if r[12] == "YES"), "| snuc rows", len(sn) - 1, "matter:", sum(1 for r in sn[1:] if r[-1] == "YES"))
