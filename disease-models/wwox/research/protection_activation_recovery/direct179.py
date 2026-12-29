"""Direct within-library ratio without external reference. No pseudocounts."""
from profiles177 import readtissue, Path, sys, np, save, itertools
from variant178 import counts, labels, REGIONS

GENES = "SLC7A5 SLC38A2 PHGDH SLC3A2".split()


def direct():
    for study,scope,t,ctrl,_ in readtissue(GENES):
        if scope!="coding":
            continue
        masks = np.array([np.isin(np.arange(len(ctrl)),s) for s in itertools.combinations(range(len(ctrl)),sum(~ctrl))])
        w = masks/(~ctrl).sum()-(~masks)/ctrl.sum()
        yield study,t,w,np.flatnonzero((masks==~ctrl).all(1)).item()
    names,data = counts()
    for rg in REGIONS:
        keep = np.array([s.startswith(rg+"_") for s in names])
        _,_,w,z = labels(np.array(names)[keep])
        yield rg,{g:data[g][keep] for g in GENES},w,z


def run(out):
    counts_names = counts()[0]
    rows = []
    for rg,t,w,z in direct():
        for num,den in [("SLC7A5","SLC38A2"),("SLC7A5","SLC3A2"),("SLC38A2","SLC3A2"),("PHGDH","SLC38A2")]:
            assert min(t[num])>0 and min(t[den])>0
            x = np.log2(t[num]/t[den])
            d = w@x
            loo = []
            for j in range(len(x)):
                # Preserve the weights for every other arm and sex, if applicable.
                a = w[z].copy()
                if rg in REGIONS:
                    names = [s for s in counts_names if s.startswith(rg+"_")]
                    m = np.array(["_M" in q for q in names])
                    ix = (m==m[j])&(np.sign(a)==np.sign(a[j]))
                else:
                    ix = np.sign(a)==np.sign(a[j])
                if ix.sum()==1:
                    continue
                a[ix] *= ix.sum()/(ix.sum()-1)
                a[j] = 0
                assert abs(a.sum())<1e-10
                loo.append(2**(a@x))
            rows.append([rg,num,den,2**d[z],len(loo),min(loo),max(loo),len(d),int(sum(abs(d)>=abs(d[z])-1e-10))])
    save(out/"direct179.tsv","group num den ratio n_omit min_omit max_omit assignments abs_ge",rows)


if __name__=="__main__":
    run(Path(sys.argv[1]))
