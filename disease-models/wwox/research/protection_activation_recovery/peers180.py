"""Specificity and analytical read thinning within the public P17 hippocampal pools.
No expression imputation or between-animal inference. Run python3 peers180.py OUT.
"""
from neuron180 import prepare,match,Path,sys,np,save,FOCUS
import gzip,collections


def matrix():
    # prepare() checks the exact digests before this additional read.
    base = Path("files/geo/GSE158684")
    arms = []
    for group in ("ctrl","ko"):
        with gzip.open(next(base.glob("*_"+group+"_filtered_features.tsv.gz")),"rt") as s:
            ids = [r.split("\t")[1].upper() for r in s]
        if arms:
            assert ids==names
        else:
            names = ids
        with gzip.open(next(base.glob("*_"+group+"_filtered_matrix.mtx.gz")),"rt") as s:
            ng,n,nz = map(int,next(l for l in s if not l.startswith("%")).split())
            g,c,m = np.fromstring(s.read(),dtype=np.int32,sep=" ").reshape(-1,3).T
        assert ng==len(names) and nz==len(m) and m.max()<65535
        x = np.zeros((ng,n),dtype=np.uint16)
        x[g-1,c-1] = m
        assert x.sum()==m.sum()
        arms.append(x)
    return names,np.column_stack(arms)


def detect(m,d,n):
    # Exact expected presence after retaining n UMIs uniformly without replacement.
    # Prob(no target) = product_j (1 - n/(depth - j)), j=0 to target_count-1.
    absent = np.ones(len(d))
    for j in range(int(m.max())):
        ok = m>j
        absent[ok] *= np.maximum(0,1-n/(d[ok]-j))
    return 1-absent


def run(out):
    d,k,a,hits,masks = prepare()
    names,x = matrix()
    assert np.array_equal(d,x.sum(0))
    counts = collections.Counter(names)
    valid = (x>0).sum(1)>=50
    ids = np.array([i for i,g in enumerate(names) if valid[i] and counts[g]==1])
    symbols = [names[i] for i in ids]
    assert "SRR" in symbols
    score,rare = [],[]
    terms = [((a["DCX"]+a["SOX11"])>0).astype(int)]
    terms += [(a[t]>0).astype(int) for t in ("CALB1","PROX1","WFS1","GRIK4","C1QL2","NEUROD1")]
    for gate in ["Exc2","Exc3"]:
        for bins in [5,10,20]:
            for n in [0,2,5,7]:
                levels = [hits["Exc"]]+terms[:n]
                for floor in [0,500,1000,2000,4000]:
                    ix,w,st = match(k,d,masks[gate]&(d>=floor),levels,bins,1)
                    if len(ix)<10:
                        continue
                    weights = np.stack([w*(k[ix]==b) for b in (0,1)])
                    weights /= weights.sum(1,keepdims=True)
                    common = [gate,bins,n,floor,len(ix),round(w.sum()/2)]
                    z = a["SRR"][ix]
                    r = weights@(z/d[ix]*1e6)
                    v = weights@(z>0)
                    dest = floor if floor else int(d[ix].min())
                    f = weights@detect(z,d[ix],dest)
                    rare.append(common+[dest,*r,r[1]/r[0],*v,v[1]/v[0],*f,f[1]/f[0]])
                    if floor!=0:
                        continue
                    # Gene selection pooled across both arms. Diagnose local abundance and detection.
                    mean = weights/d[ix]*1e6
                    Y,D = [],[]
                    for chunk in np.array_split(ids,20):
                        block = x[np.ix_(chunk,ix)]
                        Y.append(block@mean.T)
                        D.append((block>0)@weights.T)
                    Y,D = np.vstack(Y),np.vstack(D)
                    assert np.allclose(Y[symbols.index("SRR")],r)
                    filt = (D.mean(1)>=0.02)&(Y.min(1)>0)
                    pool = np.flatnonzero(filt)
                    L = np.log2(Y[pool].mean(1))
                    P = np.log2(D[pool].mean(1))
                    rel = Y[pool,1]/Y[pool,0]
                    for gene in FOCUS+["GRIN1","GRIN2A","GRIN2B"]:
                        if gene not in symbols or not filt[symbols.index(gene)]:
                            continue
                        j = np.flatnonzero(pool==symbols.index(gene)).item()
                        dist = (P-P[j])**2+(L-L[j])**2
                        dist[j] = np.inf
                        order = np.argsort(dist,kind="stable")
                        for npeer in [100,500]:
                            peers = order[:npeer]
                            score.append(common[:3]+[gene,len(pool),rel[j],int(sum(rel<=rel[j])),npeer,
                                                     np.median(rel[peers]),int(sum(rel[peers]<=rel[j])),
                                                     rel[j]/np.median(rel[peers]),np.sqrt(max(dist[peers]))])
    save(out/"peers180.tsv","gate bins state gene universe ratio le peers median peer_le relative radius",score)
    save(out/"thin180.tsv","gate bins state min_depth n support draw cpmC cpmK cpm_fold posC posK positive downC downK down_fold",rare)


if __name__=="__main__":
    run(Path(sys.argv[1]))
