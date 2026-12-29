"""Cross-preparation check for the genes raised by the pooled nuclei.
python3 bulk180.py OUT from root with cycle 176 inputs and GSE215425.
"""
from profiles177 import readtissue, Path, sys, np, save, itertools
from variant178 import counts, labels, REGIONS

NEURON = "SYN1 MAP2 SNAP25 SYT1".split()
TARGET = "SRR PHGDH PSAT1 PSPH SLC38A1 SLC38A2 SLC7A5 SLC3A2 SLC1A4 SLC7A10 SLC6A9 DAO GRIN1 GRIN2A GRIN2B".split()
GENES = TARGET+NEURON


def sources():
    for study,scope,t,ctrl,mat in readtissue(GENES):
        masks = np.array([np.isin(np.arange(len(ctrl)),s) for s in itertools.combinations(range(len(ctrl)),sum(~ctrl))])
        w = masks/(~ctrl).sum()-(~masks)/ctrl.sum()
        yield study,scope,t,mat,w,np.flatnonzero((masks==~ctrl).all(1)).item(),np.zeros(len(ctrl),int)
    names,data = counts()
    for rg in REGIONS:
        keep = np.array([s.startswith(rg+"_") for s in names])
        _,m,w,z = labels(np.array(names)[keep])
        yield rg,"counts",{g:data[g][keep] for g in GENES},np.stack(list(data.values()))[:,keep],w,z,m


def run(out):
    rows = []
    for rg,scope,t,mat,w,z,s in sources():
        eligible = mat.min(1)>0
        data = np.log2(mat[eligible])
        fields = np.column_stack([t[g] for g in GENES])
        logs = np.full(fields.shape,np.nan)
        ok = fields.min(0)>0
        logs[:,ok] = np.log2(fields[:,ok])
        assert ok[-4:].all()
        def adjust(w):
            gene = w@logs
            center = np.median(w@data.T,axis=-1)
            neurons = np.mean(gene[...,-4:],axis=-1)
            return np.stack((gene,gene-center[...,None],gene-neurons[...,None]),axis=-1)
        full = adjust(w)
        leave = []
        for j in range(len(s)):
            a = w[z].copy()
            mask = (s==s[j])&(np.sign(a)==np.sign(a[j]))
            if mask.sum()==1:
                continue
            a[mask] *= mask.sum()/(mask.sum()-1)
            a[j] = 0
            assert np.isclose(a.sum(),0)
            leave.append(a)
        loo = adjust(np.stack(leave))
        for i,g in enumerate(TARGET):
            if not ok[i]:
                rows.append([rg,scope,g,"unavailable",sum(eligible)]+["NA"]*6)
                continue
            for b,label in enumerate(["raw","median","neuronal"]):
                fc = full[z,i,b]
                tails = sum(abs(full[:,i,b])>=abs(fc)-1e-10)
                rows.append([rg,scope,g,label,sum(eligible),2**fc,len(loo),2**loo[:,i,b].min(),
                             2**loo[:,i,b].max(),len(full),tails])
    save(out/"bulk180.tsv","cohort scope gene rule positive ratio omissions low high assignments at_least",rows)


if __name__=="__main__":
    run(Path(sys.argv[1]))
