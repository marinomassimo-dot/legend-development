"""Cross-model contrasts of astrocytic and oligodendroglial RNA.
From the repository root, python3 junction215.py OUT
"""
from variant178 import counts,labels,REGIONS
from tissue176 import readtissue
from pathlib import Path
import numpy as np
from itertools import product
import sys,csv
def write_table(out,names,rows):
    with open(out,'w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(names.split())
        for row in rows:
            assert len(row)==len(names.split())
            w.writerow(row)
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
panels={'AS':'ALDH1L1 AQP4 SOX9 HEPACAM','OL':'MAG MOG OPALIN MYRF','AS2':'SLC1A3 GLUL ALDOC SLC1A2','OL2':'PLP1 CNP CLDN11 MBP'}
targets='GJA1 GJB6 GJC2 GJB1 GJD2 GJA1/GJB6 GJC2/GJB1 GJA1/GJC2'.split()
genes=targets[:5]+[g for v in panels.values()for g in v.split()]
def datasets():
    for model,layer,d,ctrl,mat in readtissue(genes):
        yield model,layer,d,ctrl,mat,None,None
    names,dd=counts()
    for reg in REGIONS:
        keep=np.array([v.startswith(reg+'_')for v in names])
        mut,sex,q,k=labels(np.array(names)[keep])
        yield 'GSE215425-'+reg,'count',{g:dd[g][keep]for g in genes},~mut,np.array([a[keep]for a in dd.values()]),q,k
def run(out):
    stats=[];support=[];ref=[]
    for model,method,x,c,allrows,q,k in datasets():
        n=len(c);a=np.arange(n)
        L={g:np.log2(v)if min(v)>0 else np.full(n,np.nan)for g,v in x.items()}
        for name,geneset in panels.items():L[name]=np.mean([L[g]for g in geneset.split()],axis=0)
        V={g:L[g]for g in targets[:5]}
        for g in genes:support.append([model,method,g,min(x[g]),sum(x[g]>0),len(c)])
        good=allrows[np.all(allrows>0,axis=1)]
        M=np.log2(good)
        for t in targets[5:]:
            g,h=t.split('/');V[t]=L[g]-L[h]
        for tag in ['','2']:
            u,v='AS'+tag,'OL'+tag
            for b,d in [('GJA1',u),('GJB6',u),('GJC2',v),('GJB1',v)]:V[b+'/'+d]=L[b]-L[d]
            V['TILT'+tag]=L['GJA1']-L[u]-L['GJC2']+L[v]
        def contrast(d):
            t=c[d].astype(float);return (1-t)/sum(1-t)-t/sum(t)
        V['AS/OL']=L['AS']-L['OL']
        cond=np.array([contrast(a)]+[np.insert(contrast(a[a!=i]),i,0)for i in a])
        lg=np.median(M-M.mean(1,keepdims=True),axis=0)
        for t,v in V.items():
            w=v-lg if t in targets[:5]else v
            f=cond@w
            alt=cond@v
            ps=np.full(3,np.nan)
            if q is not None and np.isfinite(w).all():
                r=q@w
                ps=[2**r[k],np.sum(abs(r)>=abs(r[k])-1e-12),len(r)]
            stats.append([model,method,t,sum(c),sum(~c),2**f[0],2**min(f[1:]),2**max(f[1:]),2**alt[0],*ps])
        for h,l in product(panels['AS'].split(),panels['OL'].split()):
            t=L['GJA1']-L[h]-L['GJC2']+L[l]
            f=cond@t
            ref.append([model,method,h,l,2**f[0],2**min(f[1:]),2**max(f[1:])])
    save(out,'junction','study level gene nC nW relative min_omit max_omit raw sexfold extreme assignments',stats)
    save(out,'support','study level gene min positive n',support)
    save(out,'tilt','study level astro_ref ol_ref ratio min_omit max_omit',ref)
if __name__=='__main__':run(Path(sys.argv[1]))
