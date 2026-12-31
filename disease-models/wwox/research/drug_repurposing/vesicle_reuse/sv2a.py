"""Empirical background, exact triple overlap per assignment. Benchmark, not causal inference."""
import numpy as np
from pathlib import Path
import sys
from paired_summary import read,save
from adaptor import band
def ratio(a,b):return a/b if b else float('nan')
def arm(site,A,labels,b,m,raw,cmp):
    f=np.flatnonzero(b);d=A['dep'][f];g=A['gu'][f]
    tile=[A[j][f]for j in ('source','batch','group','sub')]
    dep=band(d,5);tile.append(dep)
    if m!='depth':tile.append(band(g,3))
    if m=='state':tile.append(band((A['Syt1'][f].astype(float)+A['Snap25'][f]+A['Stxbp1'][f])/d,3))
    key=np.unique(np.stack(tile,1),axis=0,return_inverse=True)[1].ravel()
    t=A['t'][f].astype(int)
    cell,idx=np.unique(key*len(labels)+t,return_inverse=True)
    idx=idx.ravel()
    u,s=cell%len(labels),cell//len(labels)
    n=np.bincount(idx)
    z=np.stack([np.bincount(idx,weights=A[k][f]*1e6/d)/n for k in ('Sv2a','Wwox','Syp','Syn1','Vamp2','Snap25','Stxbp1','Syt1')],axis=1)
    mat=np.full((2,key.max()+1),-1)
    for k in (0,1):mat[k,s[u==2+k]]=np.flatnonzero(u==2+k)
    unit=np.zeros(len(mat[0]),int);unit[key]=tile[0]
    fam=np.zeros(len(mat[0]),int);fam[key]=A['lit'][f]
    ok=(u>=4)&(mat[:,s]>=0).all(0)
    j=np.flatnonzero(ok);ids=np.stack([j,*mat[:,s[j]]]).astype(int)
    weights=n[ids].min(0)
    target=u[j]
    def sums(k,p):
        w=weights*p
        return np.stack([np.bincount(target,weights=w*v,minlength=len(labels))for v in z[ids[k]].T],1)
    def get(p):
        a,b,c=[sums(k,p)for k in range(3)]
        tot=np.bincount(target,weights=weights*p,minlength=len(labels))
        with np.errstate(divide='ignore',invalid='ignore'):
            comp=np.stack([np.stack([a[:,0]/q[:,0],a[:,1]/q[:,1],(a[:,0]/a[:,2:5].sum(1))/(q[:,0]/q[:,2:5].sum(1)),(a[:,0]/a[:,5:].sum(1))/(q[:,0]/q[:,5:].sum(1)),a[:,0]/tot,q[:,0]/tot],1) for q in (b,c)])
        return tot,comp
    total,q=get(1)
    rem=np.stack([get(fam[s[j]]!=k)[1]for k in np.unique(fam[s[j]])])
    for name in ['Wwox','Sv2a']:
        k=labels.index(name)
        if not total[k]:continue
        row=dict(site=site,mode=m,target=name,weight=int(total[k]),units=len(np.unique(unit[s[j[target==k]]])),litters=len(np.unique(fam[s[j[target==k]]])))
        for v,ref in enumerate(('NT','ST')):
            a=q[v,k]
            omit=rem[:,v,k,0];omit=omit[np.isfinite(omit)]
            raw.append(dict(**row,control=ref,sv=a[0],wwox=a[1],rel3=a[2],relRelease=a[3],mean=a[4],refMean=a[5],lo=omit.min()if len(omit)else None,hi=omit.max()if len(omit)else None))
        for bandname,fac in [('narrow',1.25),('wide',2)]:
            use=(total>=max(10,total[k]/fac))&(total<=total[k]*fac)&np.isfinite(q[:,:,0]).all(0)
            use[labels.index('Sv2a')]=use[labels.index('Wwox')]=False
            if not use.any():continue
            for meth,x in [('raw',0),('three',2),('release',3)]:
                qx=q[:,:,x]
                select=use&np.isfinite(qx).all(0)
                data=np.sqrt(qx[0,select]*qx[1,select]);y=np.sqrt(qx[0,k]*qx[1,k])
                if len(data):cmp.append(dict(**row,match=bandname,ref=meth,value=y,n=len(data),atOrBelow=sum(data<=y),q05=np.quantile(data,.05),med=np.median(data),q95=np.quantile(data,.95)))
def run(path):
    z=np.load(path/'mix.npz')
    keys='source batch group sub dep gu t lit Syp Sv2a Syn1 Vamp2 Wwox Snap25 Stxbp1 Syt1 cx pv I'.split()
    a={k:z[k]for k in keys};labels=list(z['labels']);out=[];ref=[]
    for site,b in [('PV',a['cx']&a['pv']&a['I']),('I',a['cx']&a['I']),('E',a['cx']&~a['I']),('HIP_E',~a['cx']&~a['I']),('HIP_I',~a['cx']&a['I'])]:
        for m in ['fullgrid','depth','state']:arm(site,a,labels,b,m,out,ref)
    for t in out:
        if t['target']=='Wwox' and t['mode']=='fullgrid':
            r=next(r for r in read('mosaic.tsv') if r['gene']=='Sv2a' and r['site']==t['site'] and r['mode']==t['mode'] and r['target']==t['target'] and int(r['refarm'])==(1 if t['control']=='NT'else 2))
            assert int(r['weight'])==t['weight'] and np.isclose(float(r['ratio']),t['sv'])
    save('sv_target.tsv',out);save('sv_background.tsv',ref)
if __name__=='__main__':run(Path(sys.argv[1]))
