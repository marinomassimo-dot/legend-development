import csv, sys, collections
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
d = collections.defaultdict(lambda: collections.defaultdict(list))
for r in rows:
    d[(r["series"], r["tissue"], r["group"])][r["gene"]].append(float(r["value"]))
for k in sorted(d):
    g = d[k]
    if "Grik5" in g and "Grik1" in g:
        m5 = sum(g["Grik5"]) / len(g["Grik5"]); m1 = sum(g["Grik1"]) / len(g["Grik1"])
        print(k, "n5", len(g["Grik5"]), "n1", len(g["Grik1"]), "Grik5 %.2f Grik1 %.3f ratio %.2f" % (m5, m1, m5 / m1))
