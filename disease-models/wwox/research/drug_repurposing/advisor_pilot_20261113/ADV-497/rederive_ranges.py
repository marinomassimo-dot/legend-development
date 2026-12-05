"""ADV-497: re-derive the sensitivity ranges of the +17.0-point Grik1 insert contrast from the library table.

usage: python3 -I rederive_ranges.py PATH_TO_isoforms.tsv PATH_TO_isoform_summary.tsv
Reads only the per-library TPM table (insert, skip, other) for the model neuronal_hippocampus and recomputes, in percentage points:
  primary          mean over libraries of insert/(insert+skip), KO minus control
  leave-one-out    drop each single library (5), recompute the primary
  adversarial      every unclassified (other) TPM assigned against the contrast (control to insert, KO to skip) or for it; all libraries kept
  combined         both perturbations together (drop one library, then adversarial assignment)
Then compares each number with the stored row of isoform_summary.tsv (no value is taken from that file for the derivation).
The unit of replication is the library (2 control, 3 KO; mouse, P17 bulk hippocampus, neuronal deletion)."""
import csv
import sys

rows = [r for r in csv.DictReader(open(sys.argv[1]), delimiter="\t") if r["model"] == "neuronal_hippocampus"]
for r in rows:
    for k in ("insert_TPM", "skip_TPM", "other_TPM"):
        r[k] = float(r[k])


def mean(xs):
    return sum(xs) / len(xs)


def frac(r):
    return r["insert_TPM"] / (r["insert_TPM"] + r["skip_TPM"])


def lo(r):  # unclassified counted as skip
    return r["insert_TPM"] / (r["insert_TPM"] + r["skip_TPM"] + r["other_TPM"])


def hi(r):  # unclassified counted as insert
    return (r["insert_TPM"] + r["other_TPM"]) / (r["insert_TPM"] + r["skip_TPM"] + r["other_TPM"])


def contrast(rs, f_ko, f_ctrl):
    ko = [f_ko(r) for r in rs if r["arm"] == "KO"]
    ct = [f_ctrl(r) for r in rs if r["arm"] == "control"]
    return 100 * (mean(ko) - mean(ct)), 100 * mean(ko), 100 * mean(ct), len(ko), len(ct)


prim = contrast(rows, frac, frac)
print("libraries: %d control, %d KO" % (prim[4], prim[3]))
print("primary: control %.2f%%  KO %.2f%%  difference %+.2f points" % (prim[2], prim[1], prim[0]))
loo = [contrast([x for x in rows if x is not r], frac, frac)[0] for r in rows]
print("leave-one-out (5 runs): min %+.2f  max %+.2f   all: %s" % (min(loo), max(loo), ", ".join("%+.2f" % v for v in loo)))
adv_min = contrast(rows, lo, hi)[0]
adv_max = contrast(rows, hi, lo)[0]
print("adversarial unclassified, all libraries kept: %+.2f to %+.2f" % (adv_min, adv_max))
comb = [(contrast([x for x in rows if x is not r], lo, hi)[0], contrast([x for x in rows if x is not r], hi, lo)[0]) for r in rows]
print("combined (drop one library, then adversarial): %+.2f to %+.2f" % (min(c[0] for c in comb), max(c[1] for c in comb)))
# the two perturbations the earlier text mixed
print("MIXED range the earlier text printed (lower end of combined, upper end of single): %+.2f to %+.2f"
      % (min(c[0] for c in comb), adv_max))
# relabeling check
import itertools
ids = list(range(len(rows)))
obs = prim[0]
vals = []
for ctrl in itertools.combinations(ids, 2):
    rs = []
    for i, r in enumerate(rows):
        q = dict(r)
        q["arm"] = "control" if i in ctrl else "KO"
        rs.append(q)
    vals.append(contrast(rs, frac, frac)[0])
print("relabelings: %d; equal or larger positive: %d; equal or larger absolute: %d" % (
    len(vals), sum(v >= obs - 1e-9 for v in vals), sum(abs(v) >= abs(obs) - 1e-9 for v in vals)))
# compare with the stored row
st = [r for r in csv.DictReader(open(sys.argv[2]), delimiter="\t") if r["model"] == "neuronal_hippocampus"][0]
print("stored row (points): delta %+.2f  LOO %+.2f to %+.2f  all_TPM %+.2f to %+.2f  combined %+.2f to %+.2f" % tuple(
    100 * float(st[k]) for k in ("delta", "LOO_min", "LOO_max", "all_TPM_min", "all_TPM_max", "all_TPM_and_LOO_min", "all_TPM_and_LOO_max")))
