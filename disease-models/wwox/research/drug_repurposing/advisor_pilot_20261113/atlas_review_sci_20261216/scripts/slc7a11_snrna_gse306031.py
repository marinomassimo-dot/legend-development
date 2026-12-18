# Item 3, GSE306031 (pilocarpine status epilepticus v control, dorsal hippocampus snRNA, 3 and 6 weeks). Frozen rule: Addendum 2.
# Input: filtered triplets (marker + context genes only) streamed from the deposited matrix with awk; metadata; panel.
import gzip, csv, sys, math, collections
import numpy as np
from statistics import mean, variance
from math import sqrt
sys.path.insert(0, sys.argv[3]); from panel import PANEL
J = sys.argv[1]
exec(open(sys.argv[2]).read().split("SM, ANN")[0])   # pval (Welch)
gmap = {int(l.split("\t")[0]): l.strip().split("\t")[1] for l in open(J + "/genes_of_interest.tsv")}
meta = list(csv.DictReader(gzip.open(J + "/GSE306031_cell_metadata.csv.gz", "rt")))
N = len(meta); assert N == 152274
ncount = np.array([float(m["nCount_RNA"]) for m in meta])
sample = np.array([m["sample_ID"] for m in meta]); state = np.array([m["state"] for m in meta]); weeks = np.array([m["weeks"] for m in meta])
X = {g: np.zeros(N) for g in gmap.values()}
with open(J + "/filtered_triplets.tsv") as fh:
    for l in fh:
        a, b, c = l.split("\t"); X[gmap[int(a)]][int(b) - 1] += int(c)
names = list(PANEL); S = np.zeros((N, len(names)))
for k, n in enumerate(names):
    for g in PANEL[n]:
        if g in X: S[:, k] += X[g]
cls = np.array([names[j] for j in S.argmax(1)], dtype=object); cls[S.sum(1) < 3] = "unassigned"
print("nuclei", N, "class counts", dict(collections.Counter(cls)))
animals = sorted(set(sample))
info = {a: (state[sample == a][0], weeks[sample == a][0], a[5:7] if a[5].isdigit() and a[6].isdigit() else a[5:7]) for a in animals}
def cpm(a, c, g):
    sel = (sample == a) & (cls == c); return 1e6 * X[g][sel].sum() / max(1, ncount[sel].sum())
def frac(a, c): return float(((sample == a) & (cls == c)).sum()) / float((sample == a).sum())
def welch_group(vals_e, vals_c):
    return mean(vals_e) - mean(vals_c), pval(vals_e, vals_c)
print("\nSlc7a11, per-animal pseudobulk by class: epilepsy minus control, log2(CPM+1)")
print("class       time     n_e/n_c  CPM_e  CPM_c   D(log2)  Welch p   [mean class fraction e / c]")
out = []
for wk in ("3_weeks", "6_weeks"):
    E = [a for a in animals if info[a][0] == "epilepsy" and info[a][1] == wk]; C = [a for a in animals if info[a][0] == "control" and info[a][1] == wk]
    for c in list(PANEL) + ["ALL"]:
        if c == "ALL":
            ve = [math.log2(1e6 * X["Slc7a11"][sample == a].sum() / ncount[sample == a].sum() + 1) for a in E]; vc = [math.log2(1e6 * X["Slc7a11"][sample == a].sum() / ncount[sample == a].sum() + 1) for a in C]
            me = mean([2 ** v - 1 for v in ve]); mc = mean([2 ** v - 1 for v in vc]); fe = fc = 1
        else:
            ve = [math.log2(cpm(a, c, "Slc7a11") + 1) for a in E]; vc = [math.log2(cpm(a, c, "Slc7a11") + 1) for a in C]
            me = mean([2 ** v - 1 for v in ve]); mc = mean([2 ** v - 1 for v in vc]); fe = mean([frac(a, c) for a in E]); fc = mean([frac(a, c) for a in C])
        d, p = welch_group(ve, vc)
        print(f"{c:11s} {wk:8s} {len(E)}/{len(C)}   {me:7.1f} {mc:7.1f}  {d:+.3f}   {p:.3f}   [{fe:.3f} / {fc:.3f}]")
        out.append((c, wk, d, p))
print("\ncontext genes in Astro and Micro (D log2(CPM+1), p):")
for g in ("Gfap", "Aif1", "Cd68", "Trem2", "Lcn2", "Slc1a2", "Slc3a2", "Hmox1", "Atf4"):
    for c in ("Astro", "Micro"):
        s = []
        for wk in ("3_weeks", "6_weeks"):
            E = [a for a in animals if info[a][0] == "epilepsy" and info[a][1] == wk]; C = [a for a in animals if info[a][0] == "control" and info[a][1] == wk]
            d, p = welch_group([math.log2(cpm(a, c, g) + 1) for a in E], [math.log2(cpm(a, c, g) + 1) for a in C]); s.append(f"{wk[0]}w D={d:+.2f} p={p:.3f}")
        print(f"  {g:8s} {c:6s} " + "; ".join(s))
# batch-paired robustness for Astro Slc7a11: within batch (mouse prefix digits), mean epilepsy minus mean control
print("\nbatch-paired robustness, Astro Slc7a11 log2(CPM+1) difference (epilepsy - control) within each batch/time:")
bt = collections.defaultdict(lambda: {"epilepsy": [], "control": []})
for a in animals:
    batch = ''.join(ch for ch in a[5:] if ch.isdigit())[:2]
    bt[(batch, info[a][1])][info[a][0]].append(math.log2(cpm(a, "Astro", "Slc7a11") + 1))
dd = []
for k, v in sorted(bt.items()):
    if v["epilepsy"] and v["control"]:
        d = mean(v["epilepsy"]) - mean(v["control"]); dd.append((k[1], d)); print("  ", k, "n", len(v["epilepsy"]), len(v["control"]), f"{d:+.3f}")
for wk in ("3_weeks", "6_weeks"):
    xs = [d for w, d in dd if w == wk]; print("  ", wk, "batches", len(xs), "mean paired D", f"{mean(xs):+.3f}", "positive in", sum(1 for x in xs if x > 0), "of", len(xs))
