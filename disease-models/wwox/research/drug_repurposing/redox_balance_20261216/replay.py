"""Exploratory cell-stratified comparison in untreated GSE158684. NumPy only."""
import csv
import gzip
import hashlib
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
PANEL = ("Gclc Gclm Gss Gsr Gpx1 Gpx4 G6pdx Pgd Idh1 Me1 Idh2 Me3 "
         "Txnrd2 Prdx3 Slc25a39 Coq2 Coq4 Coq7 Coq9 Atp1a2").split()
# Same reference markers and threshold as ganaxolone_20261123/analyze.py.
MARKERS = ["Slc17a7 Camk2a Satb2", "Gad1 Gad2 Slc32a1", "Aqp4 Aldh1l1",
           "Cx3cr1 P2ry12 Csf1r", "Pdgfra Cspg4 Cspg5 Pcdh15", "Gpr17 Neu4 Bmp4 Vcan",
           "Tcf7l2 Itpr2 Enpp6 Bcas1 Tmem2 Fyn Casr", "Mal Mog Opalin Serinc5 Mag",
           "Klk6 Apod Pmp22 Slc5a11 Ermn Hapln2"]
EXCLUDE = set(PANEL + " ".join(MARKERS).split() + ["Slc1a2", "Slc1a3", "Glul", "Sox10", "Olig2"])


def load(files, arm):
    folder = files / "geo/GSE158684"
    prefix = "GSE158684_" + arm + "_filtered_"
    with (HERE.parent/"continuous_compounds/creatine/inputs.tsv").open() as f:
        hashes = {v["filename"]:v["sha256"] for v in csv.DictReader(f, delimiter="\t")}
    for suffix in ("matrix.mtx.gz", "features.tsv.gz", "barcodes.tsv.gz"):
        p = folder / (prefix + suffix)
        assert hashlib.sha256(p.read_bytes()).hexdigest() == hashes[p.name]
    with gzip.open(folder / (prefix+"features.tsv.gz"),"rt") as f:
        symbols = [t.split("\t")[1] for t in f]
    with gzip.open(folder / (prefix+"matrix.mtx.gz"),"rt") as f:
        ng, n, nz = map(int,next(t for t in f if not t.startswith("%")).split())
        rows = np.fromstring(f.read(),dtype=np.int32,sep=" ").reshape(-1,3)
    assert rows.shape == (nz,3) and len(symbols)==ng
    i,j,y = rows.T
    i -= 1
    j -= 1
    assert (y>0).all() and (np.diff(j)>=0).all()
    assert np.unique(j.astype(np.int64)*ng+i).size == nz
    d = np.bincount(j,weights=y,minlength=n)
    g = {}
    for gene in EXCLUDE:
        assert symbols.count(gene)==1, gene
        m = i==symbols.index(gene)
        g[gene] = np.bincount(j[m],weights=y[m],minlength=n)
    return symbols,(d,g,i,j,y)


def classes(arms, original):
    labels = [v.split() for v in MARKERS]
    if original:
        labels[2].append("Slc1a2")
    scores = []
    for d,g,*_ in arms:
        scores.append(np.column_stack([np.mean([np.log2(1+1e6*g[k]/np.maximum(d,1))
                                                for k in group],axis=0) for group in labels]))
    scale = np.percentile(np.concatenate([s[a[0]>=500] for s,a in zip(scores,arms)]),99,axis=0)
    return labels,[s/scale for s in scores]


def compare(arms, labels, scores, names, kind, mode):
    data = []
    for (d,g,*_),s in zip(arms,scores):
        tags = np.sum([g[t]>0 for t in labels[kind]],axis=0)
        sel = (d>=500) & (s.argmax(1)==kind) & (s.max(1)>=.2)
        if mode=="two":
            sel &= tags>=2
        if mode=="alternative":
            sel = (d>=500) & (g["Glul"]>0) & (g["Slc1a3"]>0) & (g["Sox10"]==0) & (g["Olig2"]==0)
        bins = np.floor(np.log2(np.maximum(d,500)/500)*(2 if mode=="fine" else 1)).astype(int)
        strata = bins*10 + (0 if mode=="depth" else tags)
        data.append((sel,strata))
    common = set.intersection(*(set(s[m]) for m,s in data))
    mass = {k:min(((s==k)&m).sum() for m,s in data) for k in common}
    out = []
    for (d,g,i,j,y),(m,s) in zip(arms,data):
        w = np.zeros(len(d))
        for k in common:
            keep = m & (s==k)
            w[keep] = mass[k]/keep.sum()
        w /= w.sum()
        ok = w>0
        # Indicator weighted by the same stratum mixture as the abundance mean.
        take = ok[j]
        ix, col = i[take], j[take]
        cpm = np.bincount(ix, weights=1e6*w[col]*y[take]/d[col], minlength=len(names))
        det = np.bincount(ix, weights=w[col], minlength=len(names))
        umi = np.bincount(ix, weights=y[take], minlength=len(names))
        assert np.isclose(cpm.sum(),1e6)
        for t in PANEL:
            assert np.isclose(cpm[names.index(t)],1e6*w[ok]@(g[t][ok]/d[ok]))
        out.append((int(ok.sum()),cpm,det,umi))
    (n,a,p,u),(m,b,q,v) = out
    delta = np.log2(1+b)-np.log2(1+a)
    shared = np.array([s not in EXCLUDE and s != "Nnt" for s in names])
    for t in PANEL:
        k = names.index(t)
        avg = (a+b)/2
        freq = (p+q)/2
        alt = (shared & (abs(np.log2(1+avg)-np.log2(1+avg[k]))<=.5) &
               (freq>=.5*freq[k]) & (freq<=2*freq[k]) & (freq>0))
        ref2 = delta[alt]
        tail2 = (ref2<=delta[k]).sum() if delta[k]<0 else (ref2>=delta[k]).sum()
        mask = (shared & (abs(np.log2(1+a)-np.log2(1+a[k]))<=.5) &
                (p>=.5*p[k]) & (p<=2*p[k]) & (p>0))
        ref = delta[mask]
        tail = (ref<=delta[k]).sum() if delta[k]<0 else (ref>=delta[k]).sum()
        med = np.median(ref) if len(ref) else np.nan
        yield [("exc","inh","astro")[kind],mode,t,n,m,sum(mass.values()),int(u[k]),int(v[k]),
               *np.round([a[k],b[k],100*p[k],100*q[k],delta[k],med,delta[k]-med],5),
               len(ref),int(tail),int(min(u[k],v[k])>=20),len(ref2),int(tail2)]


if __name__=="__main__":
    names,ctrl = load(Path(sys.argv[1]),"ctrl")
    other,ko = load(Path(sys.argv[1]),"ko")
    assert names==other
    arms = [ctrl,ko]
    with (HERE/"balance.tsv").open("w") as f:
        wr = csv.writer(f,delimiter="\t",lineterminator="\n")
        wr.writerow(("class mode gene ctrl_n ko_n weight ctrl_UMI ko_UMI ctrl_CPM ko_CPM ctrl_detection_pct "
                     "ko_detection_pct delta_log2p1 matched_median excess matched_n as_far_n adequate_counts both_n both_as_far_n").split())
        for mode in ("primary","depth","fine","two","original","alternative"):
            markers,scores = classes(arms,mode=="original")
            for kind in ([2] if mode=="alternative" else range(3)):
                wr.writerows(compare(arms,markers,scores,names,kind,mode))
