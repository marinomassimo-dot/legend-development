import json, gzip, sys
from collections import Counter
runs = {"SRR12453540": "WT1", "SRR12453541": "WT2", "SRR12453542": "KO1", "SRR12453543": "KO2", "SRR12453544": "KO3", "SRR12453545": "KO4"}
spots = {l.split(",")[0]: int(l.split(",")[3]) for l in open("../ena/runinfo.csv").read().split("\n")[1:] if l.startswith("SRR")}
res = []
for f in sys.argv[1:]:
    res += json.load(open(f))
res.sort(key=lambda r: list(runs).index(r["run"]))
names = [runs[r["run"]] for r in res]
print("lib", names)
M = [spots[r["run"]] / 1e6 for r in res]
print("Mreads", [round(x, 2) for x in M])
for i in range(9):
    print("exon", i + 1, "depth/Mreads", [round(r["exons"][i]["depth_unmasked"] / m, 3) for r, m in zip(res, M)])
def pooled(r, idx):
    return sum(r["exons"][i]["bases_unmasked"] for i in idx) / sum(r["exons"][i]["unmasked"] for i in idx)
for lab, idx in (("E1", [0]), ("E2-9", range(1, 9)), ("E2-8", range(1, 8))):
    v = [pooled(r, idx) / m for r, m in zip(res, M)]
    wt = [x for x, n in zip(v, names) if n.startswith("WT")]
    ko = [x for x, n in zip(v, names) if n.startswith("KO")]
    print(lab, [round(x, 3) for x in v], "KO/WT", round((sum(ko) / len(ko)) / (sum(wt) / len(wt)), 2), "WT fold", round(max(wt) / min(wt), 2))
for key in ("junctions", "donor_side", "acceptor_side"):
    print("==", key)
    for k in sorted({k for r in res for k in r[key]}):
        print(k, [r[key].get(k, 0) for r in res])
print("== introns reads/Mreads", )
for i in range(8):
    print("I", i + 1, [r["introns"][i]["reads"] for r in res], res[0]["introns"][i]["unmasked"])
# intronic after removing pile-up bins (> 10 reads pooled over libraries)
pool = Counter()
for r in res:
    for i, b, c in r["intron_bins"]:
        pool[(i, b)] += c
hot = {k for k, c in pool.items() if c > 10}
print("hot bins", len(hot), "reads in them", sum(pool[k] for k in hot), "of", sum(pool.values()))
diff = [sum(c for i, b, c in r["intron_bins"] if (i, b) not in hot) for r in res]
print("diffuse intronic", diff, "per Mread", [round(x / m, 2) for x, m in zip(diff, M)])
print("== joins")
allj = Counter()
for r in res:
    for row in r["novel"]:
        allj[tuple(row[:6])] += row[6]
for k, c in allj.most_common(25):
    print(k, [sum(x[6] for x in r["novel"] if tuple(x[:6]) == k) for r in res])
print("== classes")
for k in sorted({k for r in res for k in r["classes"]}):
    print(k, [r["classes"].get(k, 0) for r in res])
print("== cut site, reference", res[0]["cut_site"]["reference"])
for r, n in zip(res, names):
    print(n, r["cut_site"]["total"], r["cut_site"]["top"])
