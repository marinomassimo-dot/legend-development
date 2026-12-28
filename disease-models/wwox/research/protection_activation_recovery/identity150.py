"""Identify cortical marker groups without using the Pvalb transcript. Descriptive only."""
from position import load_arms,expand,match,np,save,sys,Path,guide_meta
from gverify import verify

GENES='Wwox Gclm Gclc Gss Gsr Gpx1 Nnt Pgd Mpc1 Ckmt1'.split()

def profiles(cache,aux):
    gs,_,u,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a=dict(zip(gs,x.T))
    for panel in ['skpanel','synfam','neighbor','redoxpanel','position']:
        for g,y in expand(cache,panel+'.sha256',d):
            if g in a:assert np.array_equal(a[g],y)
            a[g]=y
    labels,gu,_=guide_meta(cache)
    ids,q,_,passes=verify(cache,aux,u,d,src,gu,(u==0)|(ctx&(inh|exc)))
    core=ctx&((a['Gad1']+a['Gad2'])>0)&(a['Slc17a7']==0)
    fast=sum((a[g]>0).astype(int) for g in ['Kcnc1','Kcnc2','Syt2'])
    pyr=ctx&(a['Slc17a7']>0)&(a['Camk2a']>0)&((a['Gad1']+a['Gad2'])==0)
    groups=dict(annotation=ctx&inh&pv,confident=ctx&inh&pv&passes&(q>=.8),
                two=core&(fast>=2)&(a['Sst']==0),
                lh=core&(fast>=1)&(a['Lhx6']>0)&(a['Sst']==0),
                broad=core&(fast>=2),other=core&(a['Sst']>0),pyr=pyr)
    state=np.c_[cat,(a['Dcx']+a['Sox11'])>0,a['Calb1']>0]
    return a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups

def bysource(sel,u,d,cat,src,data):
    ix,w,_=match(sel,5,u,d,cat)
    means={}
    for s in np.unique(src[ix]):
        jj=ix[src[ix]==s]
        ww=w[src[ix]==s]
        means[s]=np.stack([np.average(data[jj][u[jj]==j],axis=0,weights=ww[u[jj]==j]) for j in range(3)])
    return ix,means

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    assay=np.column_stack([a[g]*1.e6/d for g in GENES])
    rows=[]
    for group,mask in groups.items():
        marker=group not in ('annotation','confident')
        base=state[:,[0,1,4,5]] if marker else state
        ref=groups['pyr'] if marker else ctx&exc
        ix,b=bysource(mask,u,d,base,src,assay)
        _,e=bysource(ref,u,d,base,src,assay)
        shared=sorted(set(b)&set(e))
        sel=ix[(u[ix]==0)&np.isin(src[ix],shared)]
        if len(shared)<3:raise ValueError(group)
        block=np.array([[b[s],e[s]] for s in shared])
        ll=np.array([lit[sel[src[sel]==s][0]] for s in shared])
        def stat(keep):
            y=block[keep].mean(axis=0)
            with np.errstate(divide='ignore',invalid='ignore'):
                ratios=y[:,0]/y[:,1:].mean(axis=1)
                return np.vstack([ratios,ratios[0]/ratios[1]])
        v=stat(ll==ll)
        loo=np.stack([stat(ll!=l)[2] for l in np.unique(ll)])
        assert np.isfinite(v).all()
        for i,g in enumerate(GENES):
            rows.append([group,len(shared),len(set(ll)),len(sel),pv[sel].sum(),len(set(ids[sel])),g,
                         a[g][sel].sum(),*v[:,i],loo[:,i].min(),loo[:,i].max()])
    save(out/'identity150.tsv','rule animals litters guide_n pv_calls guides gene guide_umi fold comparator relative loo_min loo_max',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
