"""Public postnatal screen. Run specific310.py CACHE OUT with the mosaic309 manifest.
Contrast assigned Wwox guides with the observed spread across all single-gene guide labels.
"""
from pathlib import Path
import numpy as np
import sys,json
from mature284 import load,band,weighted,dump
from receptor308 import ratio
from sharing306 import baseline
AREAS=[('Isocortex',52,'PV'),('Isocortex',53,'SST'),('TH',151,'TH151'),('TH',93,'RTZI93'),
       ('HIP',37,'DG'),('HIP',16,'CA1'),('HIP',17,'CA3')]
GENES='Wwox Gabrd Gabrg2 Gabra1 Gabra2 Gabra3 Gabra4 Gabra5 Gabrb2 Gabrb3 Slc12a5 Nptn Gphn Gabbr1 Gabbr2 Grin2d'.split()

def sets(cache):
    info={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):
        use=np.zeros_like(ct)
        types=code(sub)[raw(sub)]
        for region,id_,label in AREAS:use|=match('region_level2',region)&(types==id_)
        return use&~(match('gene_target','Unassigned')|match('gene_target','Multiple'))
    x,d,mice,lit,tg,gg,pv,col=load(cache,'mosaic309.sha256',select)
    types=code(sub)[col(sub)]
    for region,id_,label in AREAS:
        ix=types==id_
        if not ix.any():continue
        yield label, {g:x[g][ix]for g in GENES},d[ix],mice[ix],lit[ix],tg[ix],gg,col('batch')[ix],col('guideUMIs')[ix]

def pertype(objs,recipe):
    group,x,d,mice,lit,tg,gg,batch,gu=objs
    raw=np.column_stack(list(x.values()))
    ctl=[gg.index(a)for a in ('Non_target','Safe_target')]
    keys=[mice,batch,band(d,5)]
    if recipe=='guide':keys.append(band(gu,3))
    strata=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
    i,w,v=weighted(raw*1e6/d[:,None],np.ones(len(tg),bool),tg,ctl,strata)
    den=GENES.index('Gabrg2')
    for t in np.unique(tg[i]):
        k=tg[i]==t
        L=np.unique(lit[i[k]])
        X=w[k,None,None]*v[k]; h=X.sum(0)
        gene=gg[t]
        rcount=raw[i[k]].sum(0)
        support=np.array([k.sum(),w[k].sum(),len(np.unique(mice[i[k]])),len(L)])
        for c,label in [(1,'N'),(2,'S')]:
            for j,g in enumerate(GENES):
                r=ratio(h[0,j],h[c,j])
                rel=ratio(r,ratio(h[0,den],h[c,den]))
                yield [group,recipe,gene,g,label,*support,int(rcount[j]),h[0,j]/support[1],h[c,j]/support[1],r,rel]

def run(cache,out):
    summary=[];trace=[];refs=[]
    explicit={'Wwox','Gabrd','Gabrg2','Gabra1','Slc12a5','Scn1a','Grin2d','Fmr1'}
    for z in sets(cache):
        for recipe in ('guide','depth'):
            rows=list(pertype(z,recipe))
            trace.extend(q for q in rows if q[2]in explicit)
            if z[0]=='PV' and recipe=='guide':
                b,=[q for q in rows if q[2:5]==['Wwox','Gabrd','N']]
                baseline('PV delta',b[-2],1.0833977,axes=[('weight',b[6]),('mice',b[7]),('litters',b[8])],
                         reference_axes=[('weight',95),('mice',44),('litters',8)],
                         settings=b[:5],reference_settings=['PV','guide','Wwox','Gabrd','N'],atol=1e-7)
            for gene in ['Wwox','Gabrd','Nptn','Slc12a5','Gabra2','Gabra3','Gabrg2']:
                for c in ('N','S'):
                    sel=[q for q in rows if q[3]==gene and q[4]==c]
                    obs=[q for q in sel if q[2]=='Wwox']
                    if not obs:continue
                    a,=obs
                    for lim in [25,50,75]:
                        if a[6]<lim or a[8]<5:continue
                        for metric,j in [('cpm',-2),('relative',-1)]:
                            if gene=='Gabrg2' and metric=='relative':continue
                            if not np.isfinite(a[j]):continue
                            use=[q for q in sel if q[6]>=lim and q[8]>=5 and q[2]!='Wwox' and np.isfinite(q[j])]
                            v=np.array([q[j]for q in use])
                            if not len(v):continue
                            delta=np.abs(v-1)>=abs(a[j]-1)
                            summary.append([*a[:2],gene,c,metric,lim,len(v),a[j],*np.quantile(v,[.1,.5,.9]),
                                            int(sum(v<=a[j])),int(sum(v>=a[j])),int(sum(delta))])
                    if gene in ('Gabrd','Wwox') and recipe=='guide':
                        refs.extend(q for q in sel if q[6]>=25 and q[8]>=5)
    keys='class recipe label gene control nuclei support mice litters umi cpm control_cpm ratio relative'
    dump(out/'panel310.tsv',keys,trace)
    if '--labels' in sys.argv:dump(out/'other310.tsv',keys,refs)
    dump(out/'spread310.tsv','class recipe gene control metric minimum_weight other_labels ratio p10 median p90 at_most at_least abs_deviation_at_least',summary)
if __name__=='__main__':run(*map(Path,sys.argv[1:3]))
