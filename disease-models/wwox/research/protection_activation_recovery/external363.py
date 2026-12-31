"""Public M1 negative-step covariates and fixed-input coverage, no cell output in the repository.
Call CACHE SCRATCH OUT after fixed361.py. See design363.md."""
from pathlib import Path
import numpy as np
from grouped362 import read,MODE,col,features
from match262 import labelled,qc,resistance
import json,sys,csv

def prep(q,b,out):
    info={}
    for (pr,f,l),mouse,uid,n,md,rec in labelled(q):
        dd=rec.get('trace')
        if qc(dd)!='accepted':continue
        info[uid]=[resistance(dd),np.mean([dd[str(i)]['pre'] for i in [20,40,60]]),mouse]
    (b/'passive363.json').write_text(json.dumps(info,allow_nan=False))
    with (out/'external363.tsv').open('w',newline='')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('group temp current n_valid n_eligible n_common animals positive_r rho_R pearson_v input_v_mean'.split())
        for group in ('Pvalb','IT','Sst'):
            for temp in ('room','warm'):
                z={p:read(b,'exon',p,group,temp=temp)for p in (60,100,140)}
                common=set.intersection(*[{r['asset']for r in obs} for obs in z.values()])
                for p,obs in z.items():
                    a=np.array([info[r['asset']][:2]for r in obs])
                    assert all(info[r['asset']][2]==r['mouse']for r in obs)
                    eligible=[r for r in obs if info[r['asset']][0]>0]
                    vals=[np.corrcoef(np.log(a[:,0]),col(obs,'r'))[0,1]if min(a[:,0])>0 else np.nan,
                          np.corrcoef(a[:,1],col(obs,'input_v'))[0,1],np.mean(col(obs,'input_v'))]
                    write([group,temp,p,len(obs),len(eligible),len(common),len(set(col(eligible,'mouse'))),sum(a[:,0]>0),*np.round(vals,6)])
def subset(b,mode,pa=100,group='Pvalb',temp='room',joint=False):
    a=read(b,mode,pa,group,temp=temp)
    if joint:
        ids=set.intersection(*[{r['asset']for r in read(b,mode,p,group,temp=temp)}for p in (60,100,140)])
        a=[r for r in a if r['asset'] in ids]
    m=json.loads((b/'passive363.json').read_text())
    for r in a:
        u,v,g=m[r['asset']]
        assert r['mouse']==g and u>0
        r.update(log_neg=np.log(u),inverse_neg=1000/u,negative_v=v)
    return a
if __name__=='__main__':prep(*map(Path,sys.argv[1:]))
