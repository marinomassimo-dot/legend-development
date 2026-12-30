"""Post hoc marker and exact support checks for the Wwox-labelled contrast only. python3 strata.py CACHE OUT"""
import sys,json
import numpy as np
from pathlib import Path
from footprints import here,load,band,weighted,save
from paired import compare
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
    g=['Slc12a2','Slc12a5','Wwox','Nptn','Gphn','Gabrg2','Gabbr1','Gabbr2','Atp2b2','Atp2b3']+flags
    K=np.isin(tg,[w,*ctrl])
    z=np.column_stack([x[k][K] for k in g])
    allkeys=[mouse[K],types[K],col('batch')[K],dep[K],gu[K]]
    lm=dict(zip(mouse,lit))
    tg=tg[K];depth=depth[K];lit=lit[K];mouse=mouse[K];pv=pv[K];types=types[K]
    plans={'base':[], 'flags':[np.minimum(cnt[K],2)], 'Slc1a2':[np.minimum(x['Slc1a2'][K],1)],'Plp1':[np.minimum(x['Plp1'][K],1)],
       'glial':[np.minimum(sum(x[k][K] for k in flags if k not in ('Slc1a2','Plp1')),1)],'both':[np.minimum(x['Slc1a2'][K],1),np.minimum(x['Plp1'][K],1)],
       'depth10':[binned(depth,10)],'depth20':[binned(depth,20)],'deep':[binned(depth,10),np.minimum(cnt[K],2)]}
    rows=[];stats=[];comp=[]
    for rule,extra in plans.items():
        D={}
        for pop,m in [('PV',pv),('IT',~pv)]:
            keys=allkeys+extra
            st=np.unique(np.column_stack([v[m] for v in keys]),axis=0,return_inverse=True)[1].ravel()
            y=np.column_stack([1e6*z[m]/depth[m,None],(z[m]>0).astype(float),depth[m]])
            i,a,V=weighted(y,np.ones(m.sum(),bool),tg[m],ctrl,st)
            idx=np.flatnonzero(m)[i]
            assert (tg[idx]==w).all()
            X=np.zeros((len(gg),int(mouse.max())+1,7))
            np.add.at(X,(tg[idx],mouse[idx]),np.c_[a,a[:,None]*V[:,:,:2].reshape(len(i),-1)])
            D[pop]=X
            M=np.average(V,axis=0,weights=a)
            for j,gene in enumerate(g):
                for k,ct in [(1,'N'),(2,'S')]:
                    obs,ref=M[0,j],M[k,j]
                    do,dr=M[0,j+len(g)],M[k,j+len(g)]
                    stats.append([rule,pop,ct,len(idx),len(set(mouse[idx])),gene,do,dr,obs,ref,obs/ref if ref else np.nan,(obs/do)/(ref/dr) if do*dr*ref else np.nan,M[0,-1]/M[k,-1]])
            for mode in ('cpm','detected','conditional'):
                for j,ct in [(1,'N'),(2,'S')]:
                    def ratio(h):
                        q=h[:2];r=h[len(g):len(g)+2]
                        u=q if mode=='cpm' else r if mode=='detected' else q/r
                        return u[0]/u[1]
                    rows.append([rule,pop,ct,mode,len(i),len(set(lit[idx])),ratio(M[0]),ratio(M[j]),ratio(M[0])/ratio(M[j])])
        for j,c in [(1,'N'),(2,'S')]:
            t=compare(D['PV'],D['IT'],w,j,lm,'equal_mouse')
            if t:
                comp.append([rule,c,*t[:12]])
    save(out,'components','rule population control mode nuclei litters observed reference ratio',rows)
    save(out,'markers','rule population control nuclei mice gene detected ref_detected cpm ref_cpm fold positive_fold depth_ratio',stats)
    save(out,'common','rule control mice litters pv_num pv_den pv_ratio it_num it_den it_ratio interaction omitted lit_min lit_max',comp)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
