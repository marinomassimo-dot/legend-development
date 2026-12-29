"""Falsification of an ecological transfer using alternate enrichment markers.
From the repository root run python3 lining179.py OUT after mix179.py.
"""
from mix179 import PANEL, np, sys, Path, save
import itertools

ORIGINAL = "PECAM1 CLDN5 KDR FLT1".split()
OTHER = "CDH5 ESAM TEK TIE1".split()
BARRIER = "MFSD2A ABCB1A ABCG2 OCLN".split()
TARGET = ["SLC7A5","SLC38A2","SLC3A2","SLC38A5"]


def run(out):
    PANEL.extend(OTHER+BARRIER)
    from glia176 import PANELS
    # Reconstruct the four original marker columns as targets without duplicate reads.
    from glia176 import READER,importlib
    import glia176 as g
    spec = importlib.util.spec_from_file_location("public_reader",READER)
    r = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    old = g.TARGETS
    try:
        g.TARGETS = PANEL.copy()
        paths = r.check_inputs()
        inputs = [g.read(paths,s) for s in ("ctrl","ko")]
    finally:
        g.TARGETS = old
    d = np.concatenate([a for a,_ in inputs])
    k = (np.arange(len(d))>=len(inputs[0][0])).astype(int)
    x = np.concatenate([a for _,a in inputs],axis=1).T
    names = PANEL+" ".join(PANELS.values()).split()
    def hits(marker):
        return (x[:,[names.index(t) for t in marker]]>0).sum(1)
    co = np.any([hits(m.split())>=2 for key,m in PANELS.items() if key!="Endo"],axis=0)
    y = x[:,[names.index(t) for t in TARGET]]
    rows = []
    combinations = list(itertools.combinations(ORIGINAL+OTHER,4))
    combinations += [tuple(BARRIER),tuple(ORIGINAL+OTHER)]
    for markers in combinations:
        h = hits(markers)
        for cut in ([2,3] if len(markers)==4 else [3,4,5]):
            for exclusion in ["exclusive","inclusive"]:
                mask = (h>=cut)&((~co) if exclusion=="exclusive" else True)
                for bins in [1,5,10]:
                    if not mask.any():
                        continue
                    q = np.searchsorted(np.quantile(d[mask],np.arange(1,bins)/bins),d)
                    c = np.bincount(2*q[mask]+k[mask],minlength=2*bins).reshape(-1,2)
                    support = c.min(1)
                    if support.sum()==0:
                        continue
                    summary = []
                    for arm in [0,1]:
                        ix = np.flatnonzero(mask&(k==arm)&(support[q]>0))
                        w = support[q[ix]]/c[q[ix],arm]
                        pooled = y[ix].sum(0)
                        avg = np.average(1e6*y[ix]/d[ix,None],weights=w,axis=0)
                        pos = np.average(y[ix]>0,weights=w,axis=0)
                        summary.append((len(ix),pooled,avg,pos))
                    a,b = summary
                    def folds(i):
                        return [x/z if z>0 else "NA" for x,z in zip(b[i],a[i])]
                    def ratio(num,den):
                        return num/den if den else "NA"
                    v = folds(2)
                    inter = ratio(v[0],v[1]) if v[0]!="NA" and v[1]!="NA" else "NA"
                    p = ratio(b[1][0]*a[1][1],b[1][1]*a[1][0])
                    key = "standard" if list(markers)==ORIGINAL else "alternate" if list(markers)==OTHER else "barrier" if list(markers)==BARRIER else "broad" if len(markers)==8 else "mixed"
                    rows.append([key,",".join(markers),cut,exclusion,bins,support.sum(),a[0],b[0],
                                 *a[1].astype(int),*b[1].astype(int),*v,*folds(3),inter,p])
    save(out/"lining179.tsv","panel markers cut filter bins support nC nK "+" ".join(s+t for s in ["ctrl_","ko_","fold_","detection_"] for t in TARGET)+" adjusted_ratio pooled_ratio",rows)


if __name__=="__main__":
    run(Path(sys.argv[1]))
