"""Public mouse screen only. Run class302.py CACHE OUT. Compare the cell class of a possible target."""
import json
from pathlib import Path
import numpy as np
from mature284 import load,band,weighted,dump,sys

def run(cache,out):
    info={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):
        return ct&np.isin(code(sub)[raw(sub)],[4,5,6,7,22,30,52,53])
    x,d,mice,lit,tg,gg,pv,col=load(cache,'class302.sha256',select)
    types=code(sub)[col(sub)]
    names=['Grin2d','Grin2c','Grin1','Wwox']
    ctl=[gg.index(a)for a in ('Non_target','Safe_target')]
    tests=['Wwox','Fmr1','Grin2d','Grin1']
    y=np.column_stack([x[g]for g in names])
    ll=dict(zip(mice,lit))
    obs=[];details=[];pairs=[]
    for group,mask in [('PV',pv),('SST',types==53),('IT',types<=7),('ET',types==22),('CT',types==30),('Glut',types<52),('bothI',types>=52)]:
        for t in tests+['Non_target','Safe_target']:
            a=mask&(tg==gg.index(t))
            for j,g in enumerate(names):
                obs.append([group,t,g,int(a.sum()),len(np.unique(mice[a])),len(np.unique(lit[a])),int(sum(y[a,j]>0)),int(y[a,j].sum()),1e6*y[a,j].sum()/d[a].sum()])
    for recipe in ('depth','guide'):
        store={}
        for group,mask in [('PV',pv),('SST',types==53),('IT',types<=7),('ET',types==22),('CT',types==30),('Glut',types<52),('bothI',types>=52)]:
            k=mask&np.isin(tg,[*ctl]+[gg.index(t)for t in tests])
            def quant(a,n):
                z=np.zeros(len(tg),int)
                for c in np.unique(types[mask]):
                    b=types==c;z[b]=band(a[b],n)
                return z
            keys=[mice[k],types[k],col('batch')[k],quant(d,5)[k]]
            if recipe=='guide':keys.append(quant(col('guideUMIs'),3)[k])
            strata=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            ids,w,v=weighted(1e6*y[k]/d[k,None],np.ones(k.sum(),bool),tg[k],ctl,strata)
            i=np.flatnonzero(k)[ids]
            for t in tests:
                a=tg[i]==gg.index(t);L=lit[i[a]]
                b=w[a,None,None]*v[a]
                h=b.sum(0)
                c=np.zeros((int(mice.max())+1,4))
                np.add.at(c,mice[i[a]],np.c_[w[a],b[:,:,0]])
                store[group,t]=c
                for j,g in enumerate(names):
                    for rid,label in [(1,'N'),(2,'S')]:
                        dlt=lambda z:z[0,j]/z[rid,j] if z[rid,j]>0 else np.nan
                        subvals=[dlt(b[L!=l].sum(0)) for l in np.unique(L)]
                        ok=[r for r in subvals if np.isfinite(r)]
                        details.append([recipe,group,t,g,label,w[a].sum(),len(np.unique(L)),int(y[i[a],j].sum()),h[0,j]/w[a].sum(),h[rid,j]/w[a].sum(),dlt(h),len(ok),min(ok,default=np.nan),max(ok,default=np.nan)])
        for first,second in [('Glut','bothI'),('Glut','PV'),('Glut','SST')]:
            for t in tests:
                a=np.stack([store[first,t],store[second,t]])
                take=np.where(a[:,:,0].min(axis=0)>0)[0]
                z=a[:,take,1:]/a[:,take,:1]
                for r,lab in [(1,'N'),(2,'S')]:
                    def ratio(Z):
                        q=Z.sum(1)
                        if (q[:,r]<=0).any():return [np.nan]*3
                        u,v=q[:,0]/q[:,r]
                        return [u,v,u/v if v>0 else np.nan]
                    L=np.array([ll[b]for b in take])
                    drops=[ratio(z[:,L!=l])[-1]for l in np.unique(L)]
                    ok=[x for x in drops if np.isfinite(x)]
                    pairs.append([recipe,first,second,t,lab,len(take),len(np.unique(L)),*ratio(z),len(ok),min(ok,default=np.nan),max(ok,default=np.nan)])
    dump(out/'unmatched302.tsv','class perturb gene n mice litters detected molecules cpm',obs)
    dump(out/'receptor302.tsv','recipe class perturb gene control weight litters molecules mean control_mean ratio omitted low high',details)
    dump(out/'preference302.tsv','recipe first second perturb control mice litters ratio1 ratio2 quotient omitted low high',pairs)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
