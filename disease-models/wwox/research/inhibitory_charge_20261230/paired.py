"""Exploratory post-selection stress test. Same animals and controls as footprints.py. Run paired.py CACHE OUT."""
import sys,json
import numpy as np
from pathlib import Path
from footprints import here,load,band,weighted,save
def compare(U,Z,w,j,lm,weight):
    both=(U[:,:,0]>0)&(Z[:,:,0]>0)
    n=both.sum(axis=1)
    if n[w]<2:return None
    def totals(A):
        z=A[:,:,1:]*both[:,:,None]
        return z/np.maximum(A[:,:,:1],1) if weight=='equal_mouse' else z
    def ratios(x):
        e=x.reshape((-1,3,2))
        with np.errstate(divide='ignore',invalid='ignore'):
            v=e[:,0,:]/e[:,j,:]
            return np.column_stack([v,v[:,0]/v[:,1]])
    X,Y=totals(U),totals(Z)
    a,b=ratios(X.sum(1)),ratios(Y.sum(1))
    with np.errstate(divide='ignore',invalid='ignore'):r=a[:,2]/b[:,2]
    h=np.flatnonzero(both[w]);L=np.array([lm[i] for i in h])
    z=[]
    for k in np.unique(L):
        xx,yy=[ratios(t[w,h[L!=k]].sum(0))[0,2] for t in (X,Y)]
        if yy>0 and np.isfinite(xx/yy):z.append(xx/yy)
    result=[int(n[w]),len(set(L)),*a[w],*b[w],r[w],len(z),min(z,default=np.nan),max(z,default=np.nan)]
    for cut in [10,20,30]:
        v=r[(np.arange(len(r))!=w)&(n>=cut)&(r>0)&np.isfinite(r)]
        result.extend([len(v),int(sum(v<=r[w]))])
    return result
def main(d,out):
    info={v['name']:v for v in json.loads((d/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):return ct&np.isin(code(sub)[raw(sub)],[4,5,6,7,52])
    x,depth,mouse,lit,tg,gg,pv,col=load(d,str(here/'flags.sha256'),select)
    types=code(sub)[col(sub)]
    ctrl=[gg.index(a)for a in ('Non_target','Safe_target')]
    w=gg.index('Wwox')
    def binned(vec,n):
        z=np.zeros(len(tg),int)
        for t in np.unique(types):
            h=types==t
            z[h]=band(vec[h],n)
        return z
    dep=binned(depth,5);gu=binned(col('guideUMIs'),3)
    flags='Pecam1 Cldn5 Flt1 Aqp4 Slc1a2 Aldh1l1 Mog Plp1'.split()
    cnt=sum((x[k]>0).astype(int) for k in flags)
    genes='Nptn Bsg Slc12a2 Slc12a5 Wwox Gabbr2'.split()
    y=np.column_stack([x[g] for g in genes])
    lm=dict(zip(mouse,lit))
    allrows=[];details=[];outliers=[]
    for rule in ['guide','depth','exclude2','exclude1','one','cap','detect']:
        msk=np.ones(len(tg),bool)
        if rule.startswith('exclude'):msk&=cnt<int(rule[-1])
        if rule=='one':msk&=col('num_guides')==1
        data={}
        for pop,base in [('PV',pv),('IT',~pv)]:
            k=msk&base
            if not k.any():continue
            K=[mouse[k],types[k],col('batch')[k],dep[k]]
            if rule!='depth':K.append(gu[k])
            st=np.unique(np.column_stack(K),axis=0,return_inverse=True)[1].ravel()
            z=1e6*y[k]/depth[k,None]
            if rule=='cap':z=1e6*np.minimum(y[k],3)/depth[k,None]
            if rule=='detect':z=(y[k]>0).astype(float)
            i,a,V=weighted(z,np.ones(k.sum(),bool),tg[k],ctrl,st)
            idx=np.flatnonzero(k)[i]
            X=np.zeros((len(gg),int(mouse.max())+1,1+3*len(genes)))
            np.add.at(X,(tg[idx],mouse[idx]),np.c_[a,a[:,None]*V.reshape(len(i),-1)])
            data[pop]=X
            wh=idx[tg[idx]==w]
            for t in np.unique(types[wh]):
                j=wh[types[wh]==t]
                details.append([pop,rule,t,len(j),len(set(mouse[j])),len(set(lit[j])),int(sum(cnt[j]>0)),int(sum(cnt[j]>1)),int(sum(y[j,2])),int(sum(y[j,3])),int(sum(y[j,2]>0)),int(sum(y[j,3]>0)),int(max(y[j,2])),int(max(y[j,3]))])
        if len(data)!=2:continue
        for offset in [0,2,4]:
            both=[0]+[1+len(genes)*j+k for j in range(3) for k in (offset,offset+1)]
            U,Z=[data[g][:,:,both] for g in ('PV','IT')]
            for j,c in [(1,'N'),(2,'S')]:
                for weight in ['equal_mouse','overlap_weight']:
                    row=compare(U,Z,w,j,lm,weight)
                    if row is None:continue
                    if rule=='guide' and weight=='equal_mouse' and c=='N' and offset==0:
                        assert abs(row[8]-.8323282)<1e-6
                    allrows.append([rule,c,weight,genes[offset],genes[offset+1],*row])
                    if offset!=2:continue
                    eligible=(U[w,:,0]>0)&(Z[w,:,0]>0)
                    ab=[]
                    for q in np.flatnonzero(eligible):
                        def quotient(A):
                            rows=A[w,eligible].copy()
                            arr=rows/(rows[:,0,None] if weight=='equal_mouse' else 1)
                            p=arr.sum(0)-arr[np.flatnonzero(eligible)==q][0]
                            u=p[1:].reshape((3,2))
                            return (u[0,0]/u[j,0])/(u[0,1]/u[j,1])
                        ab.append(quotient(U)/quotient(Z))
                    outliers.append([rule,c,weight,len(ab),min(ab),max(ab)])
    save(out,'paired','rule control weight numerator denominator mice litters pv_num pv_den pv_ratio it_num it_den it_ratio interaction omitted lit_min lit_max other10 below10 other20 below20 other30 below30',allrows)
    save(out,'influence','rule control weight mice drop_min drop_max',outliers)
    save(out,'composition','class rule subclass nuclei mice litters one_flag many_flags nkcc_umi kcc_umi nkcc_positive kcc_positive nkcc_max kcc_max',details)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
