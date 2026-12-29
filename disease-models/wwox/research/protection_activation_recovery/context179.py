"""Cross-model context ranks. Run with OPENBLAS_NUM_THREADS=1 from root.
python3 context179.py OUT [WORK]. Requires Numpy and xlrd.
"""
from profiles177 import reference, readtissue, Path, sys, np, save, itertools
from variant178 import counts, labels
from tempfile import TemporaryDirectory
import hashlib, re, time, collections, csv

PRIMARY = ["S_Ctx","S_Hip","CTX","PFC","HPC"]
EXTRA = ["CB","Null_Hip","Nestin_Hip"]
TARGET = "SLC38A2 SLC7A5 PHGDH SLC38A5 SLC38A3 ABCC1 GGT1 GGT5 GAD2 SLC7A11".split()
CONTRASTS = [("SLC7A5","SLC38A2"),("SLC7A5","SLC38A5"),("SLC38A2","SLC38A5")]
SETTINGS = [("shape",50),("shape_level",20),("shape_level",50),("shape_level",100)]


def collect():
    genes,raw = reference()
    key = {"GSE158681":"S_Hip","GSE158682":"S_Ctx","GSE158681-null":"Null_Hip","GSE158681-nestin":"Nestin_Hip"}
    ys,weights = {},{}
    for study,scope,t,ctrl,_ in readtissue(genes):
        if scope!="coding" or study not in key:
            continue
        rg = key[study]
        ys[rg] = np.stack([t[g] for g in genes])
        weights[rg] = (~ctrl)/(~ctrl).sum()-ctrl/ctrl.sum()
    names,data = counts()
    empty = np.zeros(len(names))
    for rg in ["CTX","HPC","PFC","CB"]:
        keep = np.array([s.startswith(rg+"_") for s in names])
        ys[rg] = np.stack([data.get(g,empty)[keep] for g in genes])
        _,_,w,z = labels(np.array(names)[keep])
        weights[rg] = w[z]
    keep = (raw.mean(2).sum(1)>=1)&(raw.min(2).sum(1)>0)
    for rg in PRIMARY:
        keep &= ys[rg].min(1)>0
    genes = np.array(genes)[keep]
    assert set(TARGET)<=set(genes)
    y = {}
    for rg in PRIMARY+EXTRA:
        a = ys[rg][keep]
        value = np.full(a.shape,np.nan)
        ok = a.min(1)>0
        value[ok] = np.log2(a[ok])
        y[rg] = (value@weights[rg],value.mean(1))
    return genes,raw[keep],y


def neighbours(h,level=None):
    """Hellinger squared plus optional abundance. Drop self before choosing 100."""
    n = len(h)
    if level is not None:
        h = np.column_stack((h,level/8))
    square = (h*h).sum(1)
    ids = np.empty((n,100),np.int32)
    for i in range(0,n,192):
        j = min(i+192,n)
        dist = (h[i:j]@h.T)*-2
        dist += square[None,:]
        dist += square[i:j,None]
        dist[np.arange(j-i),np.arange(i,j)] = np.inf
        pick = np.argpartition(dist,100,axis=1)[:,:101]
        dx = np.take_along_axis(dist,pick,axis=1)
        order = np.lexsort((pick,dx),axis=1)
        seq = np.take_along_axis(pick,order,axis=1)
        for t in np.flatnonzero(dist[np.arange(j-i),seq[:,99]]==dist[np.arange(j-i),seq[:,100]]):
            seq[t] = np.argsort(dist[t],kind="stable")[:101]
        ids[i:j] = seq[:,:100]
    return ids

def analyse(genes,raw,y,k,alts):
    sample = raw.mean(2) if k==0 else raw[:,np.arange(7),alts[k-1]]
    h = np.sqrt(sample/sample.sum(1,keepdims=True)/2)
    assert np.isfinite(h).all()
    base = neighbours(h)
    d = {g:i for i,g in enumerate(genes)}
    slc = np.array([bool(re.match(r"^SLC[0-9]",g)) for g in genes])
    vascular = raw.mean(2).argmax(1)==6
    subsets = {"all":np.arange(len(genes)), "SLC":np.flatnonzero(slc), "endo":np.flatnonzero(vascular), "SLC_endo":np.flatnonzero(slc&vascular)}
    data = {}
    for region,(fc,level) in y.items():
        valid = np.isfinite(fc)
        pos = np.flatnonzero(valid)
        sm = base if valid.all() else neighbours(h[pos])
        matcher = neighbours(h[pos],level[pos])
        for method,size in SETTINGS:
            order = sm if method=="shape" else matcher
            delta = np.full_like(fc,np.nan)
            diff = fc[pos]-np.median(fc[pos][order[:,:size]],axis=1)
            delta[pos] = diff
            data[method,size,region] = delta
    rows,held,pairs = [],[],[]
    for method,size in SETTINGS:
        matrix = np.stack([data[method,size,r] for r in PRIMARY])
        for g in TARGET:
            j = d[g]
            for sign in (-1,1):
                score = (matrix*sign).min(0)
                for pool,ix in subsets.items():
                    if j in ix:
                        rows.append([k,method,size,g,sign,pool,len(ix),int(np.sum(score[ix]>=score[j]-1e-10)),score[j],*matrix[:,j]])
            for rg in EXTRA:
                held.append([k,method,size,g,rg,data[method,size,rg][j]])
        for pool in ["SLC","SLC_endo"]:
            ix = subsets[pool]
            u = matrix[:,ix]
            pair = (u[:,:,None]-u[:,None,:]).min(0)
            np.fill_diagonal(pair,-np.inf)
            for a,b in CONTRASTS:
                if d[a] not in ix or d[b] not in ix:
                    continue
                value = matrix[:,d[a]]-matrix[:,d[b]]
                pairs.append([k,method,size,a,b,pool,len(ix)*(len(ix)-1),
                              int(np.sum(pair>=min(value)-1e-10)),min(value),*value])
    return rows,held,pairs

def run(out,work):
    start = time.time()
    genes,raw,y = collect()
    print("common",len(genes),{r:int(np.isfinite(t[0]).sum()) for r,t in y.items()},flush=True)
    tag = hashlib.sha256(Path(__file__).read_bytes()+genes.tobytes()+raw.tobytes()+b"".join(v.tobytes() for r in y for v in y[r])).hexdigest()[:16]
    alts = list(itertools.product([0,1],repeat=7))
    headers = ["reference method n gene direction pool size tail weakest "+" ".join(PRIMARY),
               "reference method n gene region contrast",
               "reference method n numerator denominator pool size tail weakest "+" ".join(PRIMARY)]
    for k in range(129):
        files = [work/f"c179-{tag}-{k}-{i}.tsv" for i in range(3)]
        if not all(f.exists() for f in files):
            tables = analyse(genes,raw,y,k,alts)
            for path,header,rows in zip(files,headers,tables):
                tmp = path.with_suffix(".tmp")
                save(tmp,header,rows)
                tmp.replace(path)
        if k%16==0:print("complete",k,round(time.time()-start,1),flush=True)
    for i,(name,values) in enumerate([("single",["tail","weakest"]+PRIMARY),("held",["contrast"]),("pair",["tail","weakest"]+PRIMARY)]):
        items = collections.defaultdict(list)
        for k in range(129):
            with (work/f"c179-{tag}-{k}-{i}.tsv").open() as f:
                for s in csv.DictReader(f,delimiter="\t"):
                    key = tuple(v for h,v in s.items() if h!="reference" and h not in values)
                    items[key].append([float(s[v]) for v in values])
        idnames = [x for x in headers[i].split() if x!="reference" and x not in values]
        results = []
        for key,table in items.items():
            assert len(table)==129
            a = np.array(table)
            results.append([*key,*a[0],*a[1:].min(0),*np.median(a[1:],axis=0),*a[1:].max(0)])
        save(out/(name+"179.tsv")," ".join(idnames+[kind+t for kind in ("","min_","median_","max_") for t in values]),results)


if __name__=="__main__":
    if len(sys.argv)>2:
        run(Path(sys.argv[1]),Path(sys.argv[2]))
    else:
        with TemporaryDirectory() as work:
            run(Path(sys.argv[1]),Path(work))
