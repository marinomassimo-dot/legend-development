import math, statistics
rows = {}
for i, l in enumerate(open('/home/desktop/.claude/jobs/9fc6c190/tmp/geo/GSE126075_TPMexpression_all_genes_all_samples_merged.txt')):
    p = l.rstrip('\n').split('\t')
    if i == 0:
        hdr = p
        continue
    rows[p[0]] = [float(x) for x in p[1:]]
print(hdr)
for g in ("SIGMAR1", "WWOX", "NTRK2", "KIF5A", "BDNF", "MCU", "ITPR1", "ITPR2", "ITPR3"):
    print(g, rows.get(g))

def lr(a, b, thr=1.0):
    out = []
    for g, v in rows.items():
        if v[a] >= thr and v[b] >= thr:
            out.append(math.log2(v[b] / v[a]))
    return out

for name, (a, b) in {"progenitor ctrl->del": (0, 2), "neuron ctrl->del": (1, 3)}.items():
    for thr in (0.0001, 1.0, 5.0):
        x = lr(a, b, thr)
        print(name, "thr", thr, "genes", len(x), "median log2", round(statistics.median(x), 3), "mean", round(statistics.mean(x), 3))
for g in ("SIGMAR1", "WWOX", "NTRK2", "KIF5A"):
    v = rows[g]
    print(g, "log2 prog del/ctrl", round(math.log2(v[2] / v[0]), 3), "neuron del/ctrl", round(math.log2(v[3] / v[1]), 3))
