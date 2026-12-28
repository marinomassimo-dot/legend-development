"""Cross-model comparison, GSE215425 versus cycle 177. Run from repository root.
python3 variant178.py OUT. Requires pinned GSE52564 and cycle 177 tables.
"""
from profiles177 import reference, profile, Path, sys, np, save, HERE, itertools, collections, gzip, hashlib
import csv

PATH = Path("files/deepening_downloads/gse215425/GSE215425_processed_data.csv.gz")
HASH = "d654f6bdd2a4ac5b3e24741f16962503a711575c72aa92a2c729a7a0cf04c18c"
REGIONS = ("CTX","PFC","HPC","CB")
PRIMARY = "SLC38A5 ABCC1 GGT1 GGT5".split()


def counts():
    assert hashlib.sha256(PATH.read_bytes()).hexdigest()==HASH
    with gzip.open(PATH,"rt") as f:
        it = csv.reader(f,delimiter="\t")
        names = next(it)[2:]
        a = list(it)
    assert len(a)==55010 and len(set(names))==len(names)==37
    n = collections.Counter(row[1].upper() for row in a)
    return names,{r[1].upper():np.array(r[2:],float) for r in a if n[r[1].upper()]==1}


def labels(names):
    mut = np.array(["P47T/P47T" in i for i in names])
    male = np.array(["_M" in i for i in names])
    for m in (male,~male):
        assert min(sum(m&mut),sum(m&~mut))>0
    options = [np.isin(np.arange(len(mut)),x) for x in itertools.combinations(range(len(mut)),sum(mut)) if male[list(x)].sum()==sum(male&mut)]
    weights = []
    observed = None
    for i,mask in enumerate(options):
        if (mask==mut).all():
            observed = i
        w = np.zeros(len(mask))
        for m in (male,~male):
            w[m&mask]=0.5/sum(m&mask)
            w[m&~mask]=-0.5/sum(m&~mask)
        weights.append(w)
    assert observed is not None
    return mut,male,np.array(weights),observed


def run(out):
    names,data = counts()
    genes,raw = reference()
    ref = raw.mean(axis=2)
    with (HERE/"compare177.tsv").open() as f:
        previous = {(s["study"],s["gene"]):s for s in csv.DictReader(f,delimiter="\t")}
    panel = sorted(g for a,g in previous if a=="GSE158682")
    assert len(panel)==30
    obs = []
    folds = []
    families = []
    for reg in REGIONS:
        keep = np.array([s.startswith(reg+"_") for s in names])
        mut,male,w,z = labels(np.array(names)[keep])
        ids = np.array([i for i,g in enumerate(genes) if g in data and min(data[g][keep])>0 and ref[i].sum()>=1])
        symbols = np.array(genes)[ids]
        d = {g:i for i,g in enumerate(symbols)}
        pool = np.flatnonzero(~np.isin(symbols,panel))
        y = np.log2(np.stack([data[g][keep] for g in symbols]))
        loglevel = y.mean(1)
        contrasts = w@y.T
        omit = []
        for j in np.arange(len(mut)):
            remain = np.arange(len(mut))!=j
            if any(not (remain&m&k).any() for m in [male,~male] for k in [mut,~mut]):
                continue
            omit.append(np.mean([y[:,remain&m&mut].mean(1)-y[:,remain&m&~mut].mean(1) for m in [male,~male]],axis=0))
        single = [y[:,m&mut].mean(1)-y[:,m&~mut].mean(1) for m in [male,~male]]
        h = profile(ref[ids])
        for method in ["same_hippocampus","same_cortex","rematch"]:
            selected = []
            for g in panel:
                if g not in d:
                    print("unavailable",reg,g)
                    continue
                i = d[g]
                if method=="rematch":
                    dist = ((h-h[i])**2).sum(1)/2+((loglevel-loglevel[i])/8)**2
                    s = pool[np.argsort(dist[pool],kind="stable")[:50]]
                else:
                    accession = "GSE158681" if method=="same_hippocampus" else "GSE158682"
                    s = np.array([d[k] for k in previous[accession,g]["names"].split(",") if k in d])
                assert len(s)>=20
                def effect(a):
                    return a[...,i]-np.median(a[...,s],axis=-1)
                delta = effect(contrasts)
                bysex = effect(np.stack(single))
                loo = 2**effect(np.array(omit))
                glob = contrasts[z,i]-np.median(contrasts[z])
                selected.append((g,delta))
                obs.append([reg,method,g,len(s),sum(~mut),sum(mut),len(w),2**glob,2**delta[z],*2**bysex,
                            len(loo),min(loo),max(loo),sum(abs(delta)>=abs(delta[z])-1e-10),
                            ",".join(symbols[s])])
            for group,choices in [("primary",PRIMARY),("transfer",panel)]:
                maximum = np.max(np.abs([x for g,x in selected if g in choices]),axis=0)
                for g,a in selected:
                    if g in PRIMARY:
                        families.append([reg,method,group,g,len(w),sum(maximum>=abs(a[z])-1e-10)])
        for g,b in [("GGT1","ABCC1"),("GGT5","ABCC1"),("GGT1","GGT5"),("SLC38A5","SLC38A2"),("SLC38A5","SLC38A3"),("SLC38A5","PHGDH")]:
            x = y[d[g]]-y[d[b]]
            delta = w@x
            folds.append([reg,g,b,2**delta[z],*[2**(k[d[g]]-k[d[b]]) for k in single],len(w),sum(abs(delta)>=abs(delta[z])-1e-10)])
    save(out/"variant178.tsv","region match gene n_peer ctrl mutant permutations global_fold relative male female n_omit min_omit max_omit abs_ge peers",obs)
    save(out/"panel178.tsv","region match family gene permutations max_ge",families)
    save(out/"ratios178.tsv","region numerator denominator relative male female permutations abs_ge",folds)


if __name__=="__main__":
    run(Path(sys.argv[1]))
