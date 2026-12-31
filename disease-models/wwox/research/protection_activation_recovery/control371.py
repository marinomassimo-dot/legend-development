"""Public marker falsification, from root. Usage: control371.py VASCULAR_CACHE OUT."""
from panel370 import read,readtissue,save,FIXED,TARGET
from pathlib import Path
from collections import Counter
import csv,itertools,sys
import numpy as np

def location(cache):
    d,h,m,p,z,b=read(cache,True)
    ns=Counter(k.upper()for k in d)
    keys=sorted(k for k in d if ns[k.upper()]==1)
    mat=np.stack([d[k]for k in keys])
    def cpm(flag):
        return 1e6*mat[:,flag].sum(1)/z[flag].sum()
    ec=cpm(np.isin(h,'aEC capilEC vEC EC1 EC2 EC3'.split()))
    use=np.ones(len(keys),bool)
    features=[]
    for mouse in sorted(set(m[h=='PC'])):
        pc=(h=='PC')&(m==mouse)
        sm=np.isin(h,['aSMC','aaSMC','vSMC'])&(m==mouse)
        broad=(mat[:,pc]>0).mean(1)
        inside=cpm(pc)
        out=np.maximum(cpm(sm),ec)
        use&=(inside>=25)&(broad>=.25)&(inside>out)
        features.extend([np.log1p(inside),broad,np.log1p(out)-np.log1p(inside)])
    return {gene.upper():np.array([v[i] for v in features]) for i,gene in enumerate(keys) if use[i]}

def run(cache,out):
    info=location(cache)
    with Path(__file__).with_name('source370.tsv').open()as f:
        banned=set(r['gene'] for r in csv.DictReader(f,delimiter='\t'))|set(TARGET)|set(sum(FIXED.values(),[]))
    table=[];controls=[]
    for name,method,data,c,_ in readtissue(sorted(info)):
        if name not in ('GSE158681','GSE158682'):continue
        pos=sorted(g for g in info if g not in banned and min(data[g])>0)
        genes=['KCNJ8',*pos]
        assert min(data['KCNJ8'])>0 and 'KCNJ8' in info and len(pos)>=20
        x=np.log2(np.array([data[g]for g in genes]))
        profiles=np.array([info[g]for g in genes])
        perms=np.array([np.isin(np.arange(len(c)),k) for k in itertools.combinations(range(len(c)),c.sum())])
        i0,=np.nonzero((perms==c).all(1))[0]
        folds=x@((~perms).T/(~c).sum()-perms.T/c.sum())
        for label,y in [('all',profiles),('reference',profiles),('plus_bulk',np.column_stack([profiles,x.mean(1)]))]:
            y=(y-y.mean(0))/y.std(0)
            deltas=[]
            for j,g in enumerate(genes):
                dist=np.linalg.norm(y-y[j],axis=1)
                # Do not let the target enter a pseudo-target's reference.
                ix=np.array([k for k in np.argsort(dist,kind='stable') if k and k!=j])
                if label!='all':ix=ix[:20]
                own=folds[j]-folds[ix].mean(0)
                deltas.append(own)
                if j:continue
                for a in ix:
                    controls.append([name,method,label,genes[a],round(dist[a],5),round(2**folds[a,i0],7),
                                     int(folds[a,i0]<=folds[j,i0])])
                observed=own[i0]
                results=[name,method,label,len(pos),len(ix),round(float(2**folds[j,i0]),6),
                         round(float(2**folds[ix,i0].mean()),6),round(float(2**observed),6),
                         int(sum(folds[ix,i0]<=folds[j,i0])),len(perms),sum(own<=observed+1e-10)]
            a=np.stack(deltas)
            table.append([*results,int(sum(a[1:,i0]<=a[0,i0]+1e-10)),int(sum(a.min(0)<=a[0,i0]+1e-10))])
    save(out/'control371.tsv','study scope method available n target reference relative as_low assignments placements controls_as_low minimal_placements',table)
    save(out/'genes371.tsv','study scope method gene distance raw_fold as_low',controls)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
