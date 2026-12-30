"""Orthogonal screen as a specificity challenge, not complete loss. CACHE OUT."""
import sys,json
import numpy as np
from pathlib import Path
from footprints import here,load,band,weighted,save

def main(d,out):
    info={v['name']:v for v in json.loads((d/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):return ct&np.isin(code(sub)[raw(sub)],[4,5,6,7,52])
    x,depth,mouse,lit,tg,gg,pv,col=load(d,str(here/'subunit.sha256'),select)
    types=code(sub)[col(sub)]
    ctrl=[gg.index(a)for a in ('Non_target','Safe_target')]
    def binned(vec,n):
        z=np.zeros(len(tg),int)
        for t in np.unique(types):
            h=types==t
            z[h]=band(vec[h],n)
        return z
    dep=binned(depth,5);gu=binned(col('guideUMIs'),3)
    genes='Gabrb2 Gabrb3 Gabrg2 Gabra1 Gabra2 Gabra3 Atp2b2 Atp2b3 Nptn Gphn Slc12a2 Slc12a5 Wwox'.split()
    targets=[g for g in genes if g in gg]
    flags='Pecam1 Cldn5 Flt1 Aqp4 Slc1a2 Aldh1l1 Mog Plp1'.split()
    cnt=sum((x[k]>0).astype(int) for k in flags)
    stage=((x['Dcx']>0)|(x['Sox11']>0)).astype(int)+2*(x['Calb1']>0)
    allkeys=[mouse,types,col('batch'),dep,gu]
    K=np.isin(tg,[gg.index(g) for g in targets]+ctrl)
    plans={'main':[], 'state':[stage],'flags':[np.minimum(cnt,2)],'both':[stage,np.minimum(cnt,2)]}
    rows=[];stats=[]
    for rule,extra in plans.items():
        for pop,m in [('PV',K&pv),('IT',K&~pv)]:
            keys=allkeys+extra
            st=np.unique(np.column_stack([v[m] for v in keys]),axis=0,return_inverse=True)[1].ravel()
            Y=np.column_stack([x[g][m] for g in genes])
            y=np.column_stack([1e6*Y/depth[m,None],(Y>0).astype(float)])
            i,a,V=weighted(y,np.ones(m.sum(),bool),tg[m],ctrl,st)
            idx=np.flatnonzero(m)[i]
            for label in targets:
                mask=tg[idx]==gg.index(label)
                if mask.sum()==0:continue
                mice=np.unique(mouse[idx[mask]])
                means=[];litter=[]
                for h in mice:
                    keep=mask&(mouse[idx]==h)
                    means.append(np.average(V[keep],weights=a[keep],axis=0))
                    litter.append(lit[idx[keep]][0])
                means=np.stack(means)
                def metric(A,k):
                    with np.errstate(divide='ignore',invalid='ignore'):
                        f=A[0]/A[k]
                        return np.array([f[0]/f[1],f[1]/f[2],f[3]/f[4],f[6]/f[8],f[7]/f[8],f[10]/f[11]])
                for k,ct in [(1,'N'),(2,'S')]:
                    M=means.mean(0)
                    prefix=[rule,pop,label,ct,mask.sum(),a[mask].sum(),len(mice),len(set(litter))]
                    for j,g in enumerate(genes):
                        if label!='Wwox' and g!=label:continue
                        r,s=M[0,j],M[k,j]
                        stats.append([*prefix,g,int(Y[i[mask],j].sum()),r,s,r/s if s else np.nan,M[0,len(genes)+j],M[k,len(genes)+j]])
                    q=metric(M,k)
                    alt=np.stack([metric(means[np.array(litter)!=b].mean(0),k)for b in np.unique(litter)]) if len(set(litter))>1 else np.full((1,len(q)),np.nan)
                    for j,t in enumerate(['B2_B3','B3_G2','A1_A2','PMCA2_Nptn','PMCA3_Nptn','NKCC1_KCC2']):
                        rows.append([*prefix,t,q[j],min(alt[:,j]),max(alt[:,j]),np.sum(alt[:,j]<1)])
    head='rule pop label ctrl nuclei weight mice litters '
    save(out,'subunit_mosaic',head+'contrast fold omit_litter_low omit_litter_high below_one',rows)
    save(out,'subunit_guides',head+'gene guide_UMI CPM ref_CPM ratio detect ref_detect',stats)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
