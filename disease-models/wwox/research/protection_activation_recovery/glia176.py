"""Cell-source and support sensitivity, one public hippocampal pool per genotype.
From repo root use python3 path/to/glia176.py OUTPUT with the pinned public inputs.
"""
from tissue176 import READER, importlib, np, save, sys, Path, gzip

PANELS = {
    "Astro":"ALDH1L1 AQP4 SLC1A3 HEPACAM",
    "Endo":"PECAM1 CLDN5 KDR FLT1",
    "Exc":"SLC17A7 CAMK2A RBFOX3 SATB2",
    "Inh":"GAD1 GAD2 SLC32A1",
    "Oligo":"SOX10 MOG PLP1 OLIG2",
    "Myeloid":"P2RY12 CX3CR1 TYROBP",
    "Mural":"RGS5 PDGFRB CSPG4"
}
TARGETS = "SLC38A3 SLC38A5 GLUL PCX GCLM GCLC GSS SLC38A1 PHGDH".split()


def read(paths, group):
    def source(suffix):
        return gzip.open(next(p for p in paths if f"_{group}_filtered_{suffix}" in p.name),"rt")
    with source("features") as src:
        names = [s.split("\t")[1].upper() for s in src]
    with source("matrix") as src:
        ng,n,nz = map(int,next(t for t in src if not t.startswith("%")).split())
        ids,col,y = np.fromstring(src.read(),dtype=np.int32,sep=" ").reshape(-1,3).T
    assert len(names)==ng and nz==len(y)
    d = np.bincount(col-1,weights=y,minlength=n)
    genes = TARGETS+" ".join(PANELS.values()).split()
    assert all(names.count(g)==1 for g in genes)
    idx = np.full(ng+1,-1)
    idx[[names.index(g)+1 for g in genes]] = np.arange(len(genes))
    selected = idx[ids]>=0
    a = np.zeros((len(genes),n))
    np.add.at(a,(idx[ids[selected]],col[selected]-1),y[selected])
    return d,a


def run(out):
    spec = importlib.util.spec_from_file_location("public_reader",READER)
    r = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths = r.check_inputs()
    c,k = [read(paths,group) for group in ("ctrl","ko")]
    d = np.r_[c[0],k[0]]
    ko = np.arange(len(d))>=len(c[0])
    x = np.concatenate((c[1],k[1]),axis=1)
    z = x[:len(TARGETS)].T
    pos = len(TARGETS)
    hits = {}
    for key,panel in PANELS.items():
        end = pos+len(panel.split())
        hits[key] = (x[pos:end]>0).sum(axis=0)
        pos = end
    single = np.sum([a>=2 for a in hits.values()],axis=0)==1
    rows = []
    for key in ["Astro","Endo","Inh","Exc","All"]:
        for threshold in ([0] if key=="All" else [2,3]):
            mask = single & (hits[key]>=threshold) if threshold else np.ones(len(d),bool)
            for bins in [1,5,10]:
                if not mask.any():
                    continue
                q = np.searchsorted(np.quantile(d[mask],np.arange(1,bins)/bins),d)
                ct = np.bincount(2*q[mask]+ko[mask],minlength=2*bins).reshape(-1,2)
                support = ct.min(1)
                sides = []
                for i in [0,1]:
                    ix = np.flatnonzero(mask & (ko==i))
                    w = support[q[ix]]/ct[q[ix],i]
                    v = np.average(1e6*z[ix]/d[ix,None],weights=w,axis=0) if w.sum() else [None]*len(TARGETS)
                    sides.append((len(ix),z[ix].sum(0),(z[ix]>0).sum(0),v))
                for j,g in enumerate(TARGETS):
                    t,b = sides[1][-1][j],sides[0][-1][j]
                    row = [key,threshold,bins,g,support.sum()]
                    for n,y,h,v in sides:
                        row += [n,int(y[j]),int(h[j]),v[j] if v[j] is not None else "NA"]
                    rows.append(row+[t/b if b else "NA"])
    save(out/"glia176.tsv","group hits bins gene overlap nC umiC posC cpmC nK umiK posK cpmK ratio",rows)

    # Reassess pool ratios with no depth matching and after removing each
    # identity marker in turn. Keep the two-hit rule and mixed-class exclusion.
    sensitivity = []
    for key in ["Astro","Endo"]:
        start = len(TARGETS)
        for name,panel in PANELS.items():
            if name==key:
                break
            start += len(panel.split())
        for drop in ["none"]+PANELS[key].split():
            h = hits[key].copy()
            if drop!="none":
                h -= (x[start+PANELS[key].split().index(drop)]>0)
            mask = single & (h>=2)
            for panel in ["SLC38A3","GLUL","PCX","GCLC","GSS","PHGDH"]:
                values = z[:,TARGETS.index(panel)]
                record = [key,drop,panel]
                norm = []
                for i in [0,1]:
                    sub = mask & (ko==i)
                    umi = int(values[sub].sum())
                    record += [int(sub.sum()),umi,int((values[sub]>0).sum())]
                    norm.append([umi/d[sub].sum(),(values[sub]/d[sub]).mean(),(values[sub]>0).mean()])
                sensitivity.append(record+[b/a if a else "NA" for a,b in zip(*norm)])
    save(out/"omit176.tsv","group removed gene nC umiC posC nK umiK posK pooled_fold mean_fold detection_fold",sensitivity)

if __name__=="__main__":
    run(Path(sys.argv[1]))
