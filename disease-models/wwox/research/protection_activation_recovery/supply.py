"""Descriptive pathway markers on the public three-arm common support."""
import numpy as np
from pathlib import Path
import sys
from statecell import load_arms,save
from within import match
from public_features import expand
from sst import guide_meta

INH=[('Slc38a1','Gad1+Gad2'),('Slc6a8','Ckb+Ckmt1'),('Syt2','Syt1')]
EXC=[('Slc12a5','Atp1a3')]


def weights(cache):
    genes,_,arms,depth,x,source,litter,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a={'Wwox':x[:,genes.index('Wwox')]}
    a.update(expand(cache,'supply.sha256',depth))
    labels,gu,div=guide_meta(cache)
    sst=np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels['predicted_subclass']['valCounts']) if l.startswith('053 ')])
    return a,arms,depth,source,litter,cat,ctx,exc,inh,pv,sst,th,gu


def shuffle(st,arm,w,data,rng,num):
    result=np.zeros((num,3,data.shape[1]))
    for k in np.unique(st):
        idx=np.flatnonzero(st==k)
        order=rng.random((num,len(idx))).argsort(axis=1)
        for j in range(3):
            use=np.flatnonzero(arm[idx]==j)
            result[:,j]+=data[idx][order[:,use]].sum(axis=1)*w[idx[use[0]]]
    return np.stack([result[:,0],result[:,1:].mean(axis=1)],axis=1)


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    a,arms,depth,source,litter,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    rows,sim=[],[]
    rng=np.random.default_rng(119)
    for name,sel,primary in [('PV',ctx&inh&pv,INH),('SST',ctx&inh&sst,INH),('exc',ctx&exc,EXC)]:
        for mode,bins in [('base',5),('depth',3),('depth',10),('guide',5)]:
            use=cat if mode!='guide' else np.column_stack([cat,gu>10])
            ix,w,st=match(sel,bins,arms,depth,use)
            arm=arms[ix]
            raw={g:y[ix]*1e6/depth[ix] for g,y in a.items()}
            for g in ('Gad1+Gad2','Ckb+Ckmt1'):
                raw[g]=sum(raw[v] for v in g.split('+'))
            data=np.column_stack(list(raw.values()))
            def stats(mask):
                y=np.stack([np.average(data[q],axis=0,weights=w[q])
                            for j in range(3) for q in [mask&(arm==j)]])
                y=np.vstack([y,y[1:].mean(0)])
                results=dict(zip(raw,y.T))
                for g,den in primary:
                    for alt in (den,'Snap25',*den.split('+')):
                        if np.all(results[alt]>0):
                            results[g+'/'+alt]=results[g]/results[alt]
                return results
            means=stats(arm>=0)
            om=[stats(litter[ix]!=l) for l in np.unique(litter[ix])]
            for g,vals in means.items():
                obs=[s[g][0]/s[g][-1] for s in om if g in s and s[g][-1]>0]
                ratio=[vals[0]/v if v>0 else 'NA' for v in vals[1:]]
                rows.append([name,mode,bins,g,*np.bincount(arm),len(set(source[ix])),len(set(litter[ix])),
                             w[arm==0].sum(),(raw[g.split('/')[0]]>0)[arm==0].sum(),*vals,*ratio,
                             min(obs,default='NA'),max(obs,default='NA')])
            if mode!='base':continue
            cnt=4999
            y=shuffle(st,arm,w,np.column_stack([raw[t] for pair in primary for t in pair]),rng,cnt)
            for i,(g,den) in enumerate(primary):
                k=g+'/'+den
                obs=means[k][0]/means[k][-1]
                q=y[:,:,2*i]/y[:,:,2*i+1]
                vals=q[:,0]/q[:,1]
                assert np.isfinite(vals).all() and (vals>0).all()
                tail=(abs(np.log(vals))>=abs(np.log(obs))).sum()
                sim.append([name,k,cnt,obs,*np.quantile(vals,[.025,.5,.975]),tail,
                            (tail+1)/(cnt+1),min(1,7*(tail+1)/(cnt+1))])
    save(out/'supply.tsv','group mode bins metric W_n N_n S_n mice litters weight W_detect W N S combined vs_N vs_S fold omit_min omit_max',rows)
    save(out/'supply_shuffle.tsv','group metric draws fold q025 median q975 tail add_one sevenfold',sim)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

