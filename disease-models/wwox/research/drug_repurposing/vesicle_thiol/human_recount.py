"""Re-estimate selected contrasts from verified human library hits. No aliases, zero imputation or hidden pairing."""
from tools_vt import *
import numpy as np
from itertools import combinations
def arrays(cache):
    sizes=list(tsv('archived_counts.tsv'))
    assert [r['run'] for r in sizes]==['SRR1245354'+str(i)for i in range(6)]
    raw=[]
    for r in sizes:
        f=cache/(r['run']+'.hits')
        assert sha(f)==r['hits_sha256']
        raw.append(load(f,'feature'))
    assert all(r.keys()==raw[0].keys() for r in raw)
    return sizes,raw
def effect(y):
    assert all(np.isfinite(y))
    ctrl=np.arange(len(y))<2
    def d(mask):
        return y[~mask].mean()-y[mask].mean()
    z=d(ctrl)
    leave=[d2(np.delete(y,i),np.delete(ctrl,i)) for i in range(len(y))]
    assign=[d(np.isin(np.arange(len(y)),p))for p in combinations(range(len(y)),2)]
    return [z,min(leave),max(leave),sum(abs(v)>=abs(z)-1e-12 for v in assign)]
def d2(y,g):
    return y[~g].mean()-y[g].mean()
def run(cache):
    sizes,raw=arrays(cache)
    total=np.array([int(r['reads'])for r in sizes])/1e6
    cols=list(next(iter(raw[0].values())))[1:]
    table=[]
    for (f,) in raw[0]:
        for r,vals in zip(sizes,raw):
            table.append([f,r['run']]+[int(vals[(f,)][c])for c in cols])
    write('human_unit','feature run '+' '.join(cols),table)
    rows=[]
    for c in ('reads','Q20','five_words','twenty_words','antisense'):
        def col(r,f):
            return int(r[(f,)]['reads'])-int(r[(f,)]['forward'])if c=='antisense'else int(r[(f,)][c])
        v={f:np.array([col(r,f)for r in raw]) for f, in raw[0] if ':' not in f}
        def gm(words):
            return np.prod([v[f].astype(float) for f in words.split()],axis=0)**(1/len(words.split()))
        ref={'all':total,'synaptic':gm('SYP SYN1 VAMP2 SV2A'),'glycolytic':gm('HK1 PGK1 ALDOA PKM'),'pump':gm('ATP6V1A ATP6V1B2 ATP6V0A1'),'inhibitory':gm('GAD1 GAD2 SLC32A1')}
        v.update({'oxPPP':gm('G6PD PGD'),'ligase':gm('GCLC GCLM')})
        for f,y in v.items():
            for n,x in ref.items():
                if np.any(y==0) or np.any(x==0):continue
                a=y/x
                z=effect(np.log2(a))
                rows.append([f,n,c,min(y),*a,*(2**t for t in z[:3]),z[-1]])
    write('human_fold','feature denominator filter min_hits ctrl1 ctrl2 loss1 loss2 loss3 loss4 fold omit_min omit_max of_15_as_extreme',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
