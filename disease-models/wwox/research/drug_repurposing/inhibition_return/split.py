"""Descriptive guide background for a post hoc age difference. Not a null distribution."""
from pathlib import Path
import numpy as np
from perturb import load,write
import sys


def main(cache):
    names,ids,y,cat,litter,age,d,c,sels=load(cache,True)
    j=np.flatnonzero(sels['ctxPV'])
    ref=j[np.isin(y[j],ids)]
    q=np.searchsorted(np.quantile(d[ref],np.arange(1,5)/5),d[j])
    key,u=np.unique(np.column_stack([cat[j],q]),axis=0,return_inverse=True)
    u=u.ravel()
    tags=y[j]
    s=np.stack([c[h][j]/d[j] for h in ('Syt1','Syt2')],axis=1)
    ctrl=[]
    for group in ids[1:]:
        keep=tags==group
        n=np.bincount(u[keep],minlength=len(key))
        a=np.array([np.bincount(u[keep],weights=v[keep],minlength=len(key)) for v in s.T]).T
        ctrl.append((n,a/np.maximum(n[:,None],1)))
    available=np.minimum(ctrl[0][0],ctrl[1][0])
    valid=np.flatnonzero((tags>=4)&(available[u]>0))
    valid=valid[np.argsort(tags[valid],kind='stable')]
    alltags,starts,counts=np.unique(tags[valid],return_index=True,return_counts=True)
    records=[];ranks=[]
    def ratio(a):
        if a.min()<=0:return np.array([np.nan]*2)
        b=a[:,0]/a[:,1]
        return b[0]/b[1:]
    def summary(a,wt,cluster):
        x=np.stack([np.average(a[cluster==k],weights=wt[cluster==k],axis=0) for k in np.unique(cluster)])
        return x.mean(axis=0)
    for k,start,n in zip(alltags,starts,counts):
        ix=valid[start:start+n]
        unique,inv,num=np.unique(u[ix],return_inverse=True,return_counts=True);inv=inv.ravel()
        wt=np.minimum(num,available[unique])[inv]/num[inv]
        v=np.stack([s[ix],ctrl[0][1][u[ix]],ctrl[1][1][u[ix]]],axis=1)
        vals=[]
        for time in (37,42):
            keep=age[j[ix]]==time
            if not keep.any():break
            a=v[keep];w=wt[keep]
            lit=litter[j[ix[keep]]];m=cat[j[ix[keep]],0]
            levels=np.unique(lit)
            values=dict(cell=np.average(a,weights=w,axis=0),litter=summary(a,w,lit),mouse=summary(a,w,m))
            if k==ids[0]:
                for b,g in values.items():
                    records.append([time,b,len(a),w.sum(),len(set(m)),len(levels),*ratio(g)])
                for l in levels:
                    part=lit==l
                    records.append([time,'litter_'+str(int(l)),sum(part),w[part].sum(),len(set(m[part])),1,*ratio(np.average(a[part],weights=w[part],axis=0))])
            vals.extend([w.sum(),len(set(m)),len(levels),*ratio(values['cell']),*ratio(values['litter']),*ratio(values['mouse'])])
        if len(vals)==18:ranks.append((k,vals))
    write('split_litter','days method n weight mice litters vs_non vs_safe',records)
    a=np.array([v for k,v in ranks]).reshape(-1,2,9)
    i=[k for k,v in ranks].index(ids[0])
    assert np.allclose(a[i,:,:3],[[32,15,3],[66,30,5]])
    assert np.allclose(a[i,:,3:5],[[.617941,.689543],[.991798,1.037474]],atol=2e-6)
    out=[]
    for col,name in [(3,'cell'),(5,'litter'),(7,'mouse')]:
        for tight in [False,True]:
            ok=(a[:,:,2]==a[i,:,2])&(a[:,:,0]>=.8*a[i,:,0])&(a[:,:,0]<=1.25*a[i,:,0])
            if tight:ok&=(a[:,:,1]>=.8*a[i,:,1])&(a[:,:,1]<=1.25*a[i,:,1])
            ok[i]=False
            for stamp in ('37','42','37_over_42'):
                w=a[:,:,col:col+2]
                if stamp=='37_over_42':
                    r=(w[:,0]/w[:,1]).max(axis=1);mask=ok.all(axis=1)
                else:
                    d=int(stamp=='42');r=w[:,d].max(axis=1);mask=ok[:,d]
                x=r[mask&np.isfinite(r)]
                if len(x):out.append([stamp,name,int(tight),r[i],int(sum(x<=r[i])),len(x),*np.quantile(x,[.05,.5,.95])])
    write('split_background','contrast method match_mice target at_or_below others q05 median q95',out)


if __name__=='__main__':main(Path(sys.argv[1]))
