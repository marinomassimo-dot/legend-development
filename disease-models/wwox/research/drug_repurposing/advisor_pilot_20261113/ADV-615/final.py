import json, numpy as np
import analyse as A
A.init('.')
res = json.load(open('out/result.json'))
res = {r["run"]: r for r in res}
order = ["SRR12453542","SRR12453543","SRR12453544","SRR12453545","SRR12453540","SRR12453541"]  # cko1-4, cwt1-2
L = [l.rstrip("\n").split("\t") for l in open("table.tsv")]
X = np.array([[float(v) for v in r[1:]] for r in L[1:]]); w = [r[0] for r in L[1:]].index("WWOX")
tot = X.sum(0); pos = (X > 0).all(1); lg = np.log(X[pos]); sf = np.exp(np.median(lg - lg.mean(1, keepdims=True), axis=0))
spots = {"SRR12453542":44698561,"SRR12453543":47200367,"SRR12453544":44324506,"SRR12453545":39086079,"SRR12453540":43224881,"SRR12453541":34397207}
def pooled(r, idx): return sum(r["exons"][i]["bases_unmasked"] for i in idx)/sum(r["exons"][i]["unmasked"] for i in idx)
for name, d in (("raw reads", np.array([spots[o]/1e6 for o in order])), ("table total", tot/1e6), ("size factor", sf)):
    for lab, idx in (("E1",[0]),("E2-9",range(1,9))):
        v = np.array([pooled(res[o], idx) for o in order]) / d
        print(name, lab, np.round(v,3), "KO/WT", round(v[:4].mean()/v[4:].mean(),2))
    for i in range(9):
        v = np.array([res[o]["exons"][i]["depth_unmasked"] for o in order]) / d
        print("   exon", i+1, round(v[:4].mean()/v[4:].mean(),2), end=";")
    print()
mine = [sum(res[o]["classes"].get(k,0) for k in ("exonic","spliced","split_indel","unspliced_boundary","split_join")) for o in order]
print("my WWOX exonic reads", mine, "table", list(X[w]), "ratio", np.round(np.array(mine)/X[w],2), "pearson", round(np.corrcoef(mine,X[w])[0,1],3))
med = {o: float(np.median([res[o]["junctions"].get(f"E{i}-E{i+1}",0) for i in range(1,9)])) for o in order}
print("median canonical junction", med)
# premature stop created by the +T
cdna = A.CDNA.s; atg = cdna.find("GCCATGGCAGCGCTG")+3
mut = cdna.replace("GCTGCGCTACGC","GCTGCGCTTACGC",1)
for name, s in (("ref", cdna), ("edited", mut)):
    for i in range(atg, len(s)-2, 3):
        if s[i:i+3] in ("TAA","TAG","TGA"):
            print(name, "stop at codon", (i-atg)//3+1, "cDNA nt from ATG", i-atg+1, "exon", next(k for k in range(1,10) if i < A.CUM[k])); break
print("exon1 coding nt", A.CUM[1]-atg)
