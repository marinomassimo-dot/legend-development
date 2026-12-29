"""Secondary masked subclass comparisons, defined after looking at broad classes."""
import sys,json
import numpy as np
from pathlib import Path
from exchange269 import load,support,statecell,dump


def matrix(cache):
    old=statecell.inputs
    try:
        statecell.inputs=lambda folder:load(folder,cache)
        result=statecell.load_arms(cache)
    finally:
        statecell.inputs=old
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    g,_,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,_,_=result
    sub=np.array([z[:3]for z,n in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    return g,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,sub


def run(cache,out):
    g,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,sub=matrix(cache)
    signal=x*1e6/d[:,None]
    masks={'ctxPV':ctx&pv,'ctxOtherI':ctx&inh&~pv,
           'ctxPValso051':ctx&inh&np.isin(sub,['051','052']),
           'ctxIexcept051_052':ctx&inh&~np.isin(sub,['051','052']),
           'hipDG':hip&exc&(sub=='037'),'hipOutsideDG':hip&exc&(sub!='037')}
    for k in sorted(set(sub[ctx&inh&(a==0)])):
        masks['ctx'+k]=ctx&inh&(sub==k)
    rows=[];patterns=[];store={}
    for name,m in masks.items():
        for bins in [5,1,10]:
            layers=support(m,cat,a,d,bins)
            z={}
            for h in layers:
                mouse=src[h[0][0]]
                z.setdefault(mouse,np.zeros((4,3,len(g))))
                w=min(map(len,h))
                for j,k in enumerate(h):
                    assert len(set(src[k]))==1 and np.all(a[k]==j)
                    z[mouse][0,j]+=w*signal[k].mean(0)
                    z[mouse][1,j]+=w*(x[k]>0).mean(0)
                    z[mouse][2,j]+=w
                    z[mouse][3,j]+=x[k].sum(0)
            store[name,bins]=z
            if not z:continue
            u,b,w,c=sum(z.values())
            for i,gene in enumerate(g):
                if gene not in ['Slc9a1','Slc9a5','Slc4a4','Wwox','Slc16a7','Atp1a3','Slc8a1','Adora1']:continue
                with np.errstate(divide='ignore',invalid='ignore'):
                    f=u[:,i]/w[:,i]
                    p=b[:,i]/w[:,i]
                    r=f/p
                    rows.append([name,bins,gene,len(z),w[0,i],*c[:,i],*f,*p,
                                 *(f[0]/f[1:]),*(p[0]/p[1:]),*(r[0]/r[1:])])
    dump(out/'sub269.tsv','mask bins gene sources weight count_W count_N count_S W N S p_W p_N p_S foldN foldS detN detS posN posS',rows)
    for bins in (5,1,10):
        for i,gene in enumerate(g):
            if gene not in ('Slc9a1','Slc9a5','Slc4a4','Wwox','Atp1a3'):continue
            for names in (('ctxPV','ctxOtherI'),('ctxPValso051','ctxIexcept051_052'),('ctxPV','ctx053')):
                left,right=[store[k,bins]for k in names]
                ids=sorted(left.keys()&right.keys())
                if not ids:continue
                litters=np.array([lit[np.where(src==k)[0][0]] for k in ids])
                feat=[np.stack([z[k][0,:,i]/z[k][2,:,i] for k in ids])for z in [left,right]]
                u,v=feat
                for j in (1,2):
                    with np.errstate(divide='ignore',invalid='ignore'):
                        rate=lambda t:t[:,0].sum()/t[:,j].sum()
                        diff=(u[:,0]-u[:,j])-(v[:,0]-v[:,j])
                        med=diff.mean()
                        delta=[diff[litters!=k].mean()for k in set(litters)] if len(set(litters))>1 else [np.nan]
                        patterns.append([*names,bins,gene,'N' if j==1 else 'S',len(ids),len(set(litters)),rate(u),rate(v),
                                         rate(u)/rate(v),med,min(delta),max(delta),sum(diff>0),sum(diff<0)])
    dump(out/'paired269.tsv','first second bins gene ref mice litters fold1 fold2 relative diff min_omit max_omit positive negative',patterns)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
