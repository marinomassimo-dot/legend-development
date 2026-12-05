import csv, gzip, sys
cmap = {r["transcript"]: r["cassette"] for r in csv.DictReader(open(sys.argv[1]), delimiter="\t")}
print("classes", {c: list(cmap.values()).count(c) for c in set(cmap.values())}, "n transcripts", len(cmap))
f = gzip.open(sys.argv[2], "rt")
hdr = f.readline().rstrip("\n").split("\t")
acc = {}
for line in f:
    p = line.rstrip("\n").split("\t")
    if p[0] in cmap:
        acc[p[0]] = p
cols = [c for c in hdr if c.startswith("S_")]
res = {}
for c in cols:
    i = hdr.index(c)
    ins = sum(float(acc[t][i]) for t in acc if cmap[t] == "insert")
    sk = sum(float(acc[t][i]) for t in acc if cmap[t] == "skip")
    oth = sum(float(acc[t][i]) for t in acc if cmap[t] == "other")
    res[c] = ins / (ins + sk)
    print(c, "ins %.4f skip %.4f other %.4f frac %.4f" % (ins, sk, oth, res[c]))
ctrl = [v for k, v in res.items() if "Ctrl" in k]; ko = [v for k, v in res.items() if "KO" in k]
print("ctrl %.4f ko %.4f delta %+.4f" % (sum(ctrl) / len(ctrl), sum(ko) / len(ko), sum(ko) / len(ko) - sum(ctrl) / len(ctrl)))
print("found transcripts", len(acc), "of", len(cmap))
