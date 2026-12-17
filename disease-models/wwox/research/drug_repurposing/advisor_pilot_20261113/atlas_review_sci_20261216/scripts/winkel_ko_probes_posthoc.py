# POST-HOC (not in the frozen rule): KO probes at p<0.05 and the Zfp192 alias (Zkscan8). Reuses the t machinery of winkel_gse71695.py.
import gzip, sys
from statistics import mean, variance
from math import sqrt
import math
SM, ANN, MAIN = sys.argv[1], sys.argv[2], sys.argv[3]
exec(open(MAIN).read().split("SM, ANN")[0])
rows = {}; titles = None; inm = False; hdr = None
for line in gzip.open(SM, "rt"):
    if line.startswith("!Sample_title"): titles = [t.strip('"') for t in line.rstrip("\n").split("\t")[1:]]
    elif line.startswith("!series_matrix_table_begin"): inm = True; hdr = None
    elif line.startswith("!series_matrix_table_end"): inm = False
    elif inm:
        p = line.rstrip("\n").split("\t")
        if hdr is None: hdr = p; continue
        rows[p[0].strip('"')] = [float(x) for x in p[1:]]
grp = {}
for i, t in enumerate(titles): grp.setdefault(t.rsplit("_Replicate", 1)[0], []).append(i)
ann = {}; on = False; first = True
for l in gzip.open(ANN, "rt", errors="replace"):
    if l.startswith("!platform_table_begin"): on = True; continue
    if l.startswith("!platform_table_end"): break
    if on:
        if first: first = False; continue
        p = l.rstrip("\n").split("\t")
        if len(p) > 2: ann[p[0]] = p[2]
def con(a, b, k):
    x = [rows[k][i] for i in grp[a]]; y = [rows[k][i] for i in grp[b]]; return mean(x) - mean(y), pval(x, y)
print("KO RA839 vs KO DMSO, probes |log2FC|>1 and p<0.05 (Welch, 4 v 4):")
for k in rows:
    l, p = con("BMDM_Nrf2-/-_RA839", "BMDM_Nrf2-/-_DMSO", k)
    if abs(l) > 1 and p < 0.05:
        lw, pw = con("BMDM_Nrf2+/+_RA839", "BMDM_Nrf2+/+_DMSO", k)
        print(" ", k, ann.get(k), "KO log2FC %.2f p %.4f | WT log2FC %.2f p %.4f" % (l, p, lw, pw))
print("Zkscan8 (= Zfp192) probes:", [k for k, v in ann.items() if v == "Zkscan8"])
