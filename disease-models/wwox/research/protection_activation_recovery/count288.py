"""Post hoc trial-count check on apparent concentration of optical responses.
Run count288.py CACHE OUT on the original panel of adult mice.
"""
from pathlib import Path
import numpy as np
from tag288 import bh
from flash288 import metadata, validity, window
from visual288 import cohort,sys
from interaction249 import dump
from scipy.stats import binom
def screen(den,b,a,mask):
    v=den[:,mask].sum(1)
    before=b[:,mask];after=a[:,mask]
    pairs=(before>0)!=(after>0)
    wins=np.sum(pairs&(after>0),axis=1)
    prob=binom.sf(wins-1,pairs.sum(1),.5)
    el=v>=25
    cut=np.zeros(len(el),bool);cut[el]=bh(prob[el])
    base=before.sum(1)/(.008*v.clip(1));resp=after.sum(1)/(.008*v.clip(1))
    main=el&(resp/(base+1)>2)&(resp-base>=10)
    return int(main.sum()),int((main&cut).sum())
def go(cache,out,task='brain_observatory_1.1',name='288'):
    rows=[]
    for row in cohort(cache,task):
        f,p,t,col,t10,masks=metadata(cache,row)
        level=p['tag_level'][(abs(p['tag_duration']-.01)<.00001)&(p['tag_stimulus_name']=='pulse')]
        groups=[np.flatnonzero(level==lv)for lv in np.unique(level)]
        if len(t10)<=45 or len(groups)!=3 or min(len(v)for v in groups)<15:
            f.close();continue
        ix=np.flatnonzero(p['valid_data'])
        den=np.stack([validity(p,t10-.01,t10+.01,p['probe_id'][i],p['group_name'][i])for i in ix])
        sp=[f[f'u{i}']for i in ix]
        b=np.stack([window(s,t10,-.01,-.002)for s in sp])*den
        a=np.stack([window(s,t10,.001,.009)for s in sp])*den
        full=screen(den,b,a,np.arange(len(t10)))
        rng=np.random.default_rng(int(row['id']))
        use=[np.concatenate([rng.choice(v,15,replace=False)for v in groups])for _ in range(500)]
        z=np.array([screen(den,b,a,m)for m in use])
        for j,k in enumerate(['main','paired']):
            rows.append([row['id'],row['genotype'].split('-')[0],len(t10),k,full[j],len(z),*np.percentile(z[:,j],[0,5,50,95,100])])
        f.close()
    dump(out/('count'+name+'.tsv'),'session line pulses screen full draws min p05 median p95 max',rows)
if __name__=='__main__':go(Path(sys.argv[1]),Path(sys.argv[2]))
