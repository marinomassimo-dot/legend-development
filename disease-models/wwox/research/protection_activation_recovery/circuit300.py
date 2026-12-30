"""Public postnatal guide and P47T checks. Run circuit300.py CACHE OUT with the inputs for 284 and 295."""
from pathlib import Path
import sys,json
import numpy as np
from mature284 import load,band,weighted,contrast,dump
from size295 import lengths,summarize,counts,labels,REGIONS

def mosaic(cache,out):
    info={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):
        return ct&np.isin(code(sub)[raw(sub)],[4,5,6,7,22,30,52,53])
    X,d,mice,lit,tg,gg,pv,col=load(cache,'sensor299.sha256',select)
    types=code(sub)[col(sub)]
    names=['Syt7','Syt1','Sv2a','Wwox']
    ctl=[gg.index(a)for a in ['Non_target','Safe_target']]
    target=gg.index('Wwox')
    y=np.column_stack([X[g]for g in names])
    allcells={};matched={};detail=[];stats=[];pairs=[]
    for group,mask in [('PV',pv),('SST',types==53),('IT',types<=7),('ET',types==22),('CT',types==30),('Glut',types<52)]:
        depth=np.zeros(len(tg),int)
        for t in np.unique(types[mask]):
            m=types==t
            depth[m]=band(d[m],5)
        codecell=np.unique(np.column_stack([mice,col('batch'),types,depth]),axis=0,return_inverse=True)[1].ravel()
        i,w,v=weighted(y*1e6/d[:,None],mask,tg,ctl,codecell)
        detail.extend(contrast(y,tg,gg,i,w,v,lit,names,group,['Wwox']))
        wt=np.bincount(tg[i],w,minlength=len(gg))
        z=np.stack([np.bincount(tg[i],w*v[:,j,0],minlength=len(gg))for j in range(3)])
        for j,r in [(1,'N'),(2,'S')]:
            for tol in (1.25,2.0):
                ok=(wt>=wt[target]/tol)&(wt<=wt[target]*tol)&(z[j]>0)&(np.arange(len(gg))!=target)
                if not ok.any():continue
                q=z[0,ok]/z[j,ok]
                value=z[0,target]/z[j,target]
                stats.append([group,r,tol,value,len(q),int((q<=value).sum()),*np.quantile(q,[.025,.5,.975])])
        if group in ('PV','SST'):
            mat=np.zeros((len(gg),int(mice.max())+1,1+3*len(names)))
            np.add.at(mat,(tg[i],mice[i]),np.column_stack([w,w[:,None]*v.reshape(len(w),-1)]))
            allcells[group]=mat
        use=tg[i]==target
        a=np.zeros((mice.max()+1,4))
        np.add.at(a,mice[i[use]],np.column_stack([w[use],w[use,None]*v[use,:,0]]))
        matched[group]=a
    lookup=dict(zip(mice,lit))
    for one,two in [('PV','SST'),('Glut','PV'),('Glut','SST')]:
        both=np.stack([matched[k]for k in [one,two]])
        keep=np.where(both[:,:,0].min(axis=0)>0)[0]
        block=np.array([lookup[a]for a in keep])
        h=both[:,keep,:]
        for tag,w in [('equal',np.ones(len(keep))),('overlap',h[:,:,0].min(axis=0))]:
            b=w[None,:,None]*h[:,:,1:]/h[:,:,0:1]
            for j,r in [(1,'N'),(2,'S')]:
                def diff(t):
                    a=b[:,t].sum(1)
                    d=a[:,0]/a[:,j]
                    return [*d,d[0]/d[1]]
                terms=diff(np.ones(len(block),bool))
                deletions=[diff(block!=i)[-1]for i in np.unique(block)]
                pairs.append([one,two,r,tag,len(block),len(np.unique(block)),w.sum(),*terms,min(deletions),max(deletions)])
    # Which other target labels produce comparable two-class differences on shared mice?
    b=np.stack([allcells[z]for z in ('PV','SST')])
    weights=b[:,:,:,0]
    common=weights.min(0)>0
    count=common.sum(1)
    raw=b[:,:,:,1:].reshape(*weights.shape,3,len(names))
    mean=(raw/(np.where(weights>0,weights,1)[:,:,:,None,None])*common[None,:,:,None,None]).sum(2)
    ref=[]
    for j,k in [(1,'N'),(2,'S')]:
        for q,g in enumerate(names):
            ok=(mean[:,:,[0,j],q].min(axis=(0,2))>0)
            odds=np.full(len(gg),np.nan)
            m=mean[:,ok,0,q]/mean[:,ok,j,q]
            odds[ok]=m[0]/m[1]
            for tol in (1.25,2.0):
                select=ok&(count>=count[target]/tol)&(count<=count[target]*tol)&(np.arange(len(gg))!=target)
                hist=odds[select]
                ref.append([k,g,tol,count[target],odds[target],len(hist),int((hist>=odds[target]).sum()),*np.quantile(hist,[.025,.5,.975])])
    dump(out/'others300.tsv','ref gene factor mice quotient others at_or_above q025 median q975',ref)
    dump(out/'input300.tsv','class perturbation gene ref weight litters raw_umi mean_guide mean_reference ratio omit_min omit_max',detail)
    dump(out/'range300.tsv','class ref factor ratio others at_or_below q025 median q975',stats)
    dump(out/'paired300.tsv','first second ref weighting mice litters weight ratio1 ratio2 quotient low high',pairs)

def bulk(out):
    ids,dd=counts();sizes=lengths();r=[]
    for reg in REGIONS:
        take=np.array([i.startswith(reg+'_')for i in ids]);names=np.array(ids)[take]
        panel=sorted(g for g in dd if min(dd[g][take])>0)
        x=np.log2(np.stack([dd[g][take]for g in panel]))
        center=np.median(x-x.mean(axis=1,keepdims=True),axis=0)
        genes=[g for g in panel if g in sizes and g!='SYT7']
        values=np.log2(np.stack([dd[g][take]for g in genes]))-center
        a=np.log2(dd['SYT7'][take])-center
        _,_,w,q=labels(names)
        for tag,fn in [('median',np.median),('max',max)]:
            distance=(values.mean(1)-a.mean())**2+np.log2(np.array([fn(sizes[g])for g in genes])/fn(sizes['SYT7']))**2
            for n in (100,200,400):
                idx=np.argsort(distance,kind='stable')[:n]
                rank=int(((values[idx]@w[q])<=(a@w[q])).sum())
                r.append([reg,tag,n,rank,fn(sizes['SYT7']),np.sqrt(distance[idx[-1]]),*summarize(a-np.median(values[idx],axis=0),names)])
    dump(out/'similar300.tsv','region length count at_or_below nt max_distance ratio male female omit_low omit_high allocations extreme',r)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    mosaic(cache,out)
    bulk(out)
