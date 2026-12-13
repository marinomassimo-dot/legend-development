import gzip, re, sys, random, json, math
job = sys.argv[1]
def mane():
    out = {}; name = None
    for l in gzip.open(job + "/ref/mane.fna.gz", "rt"):
        if l.startswith(">"):
            name = l[1:].split()[0]
            g = re.findall(r"\(([^()\s]+)\)", l)
            sym = g[-1] if g else None
            out[name] = [sym, []]
        else:
            out[name][1].append(l.strip().upper())
    return {a: (s, "".join(q)) for a, (s, q) in out.items()}
M = mane()
bysym = {}
for a, (s, q) in M.items(): bysym.setdefault(s, (a, q))
acc, wseq = bysym["WWOX"]
gb = open(job + "/ref/NM_016373.4.gb").read()
gbseq = "".join(re.findall(r"[acgt]+", gb.split("ORIGIN")[1])).upper()
assert acc == "NM_016373.4" and wseq == gbseq, (acc, len(wseq), len(gbseq))
exons = [(int(a) - 1, int(b)) for a, b in re.findall(r"^     exon\s+(\d+)\.\.(\d+)", gb, re.M)]
assert len(exons) == 9 and exons[-1][1] == len(wseq)
# expression-matched genes: chosen on wild-type mean only
rows = [l.rstrip("\n").split("\t") for l in gzip.open(job + "/geo/GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz", "rt")]
head = rows[0]
tab = {r[0]: {h: float(v) for h, v in zip(head[1:], r[1:])} for r in rows[1:]}
wt = lambda g: (tab[g]["cwt1"] + tab[g]["cwt2"]) / 2
w = wt("WWOX")
pool = sorted(g for g in tab if g != "WWOX" and g in bysym and 0.8 * w <= wt(g) <= 1.25 * w)
genes = random.Random(621).sample(pool, min(400, len(pool)))
T = {g: bysym[g][1] for g in ["WWOX"] + genes}
json.dump({"genes": T, "exons": exons, "pool": len(pool)}, open(job + "/ref/targets.json", "w"))
print("WWOX WT mean", w, "pool", len(pool), "sampled", len(genes), "bp", sum(map(len, T.values())), "head", head)
