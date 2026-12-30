"""Concordance check between two summaries of the same mouse libraries.
No names changed. Compare within HPC, and within arm. No claim about genotype.
"""
from pathlib import Path
import numpy as np
from links import read,save
from collections import defaultdict
import sys,gzip,hashlib,csv
def main(p,d,o):
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='d654f6bdd2a4ac5b3e24741f16962503a711575c72aa92a2c729a7a0cf04c18c'
 labels={r['gsm']:r['sample']for r in read(d/'geo.tsv')}
 x=defaultdict(lambda:np.zeros(len(labels)));y0=read(d/'shared.tsv')
 with gzip.open(p,'rt')as f:
    it=csv.reader(f,delimiter='\t')
    h=next(it)
    ix=[h.index(t)-2 for t in labels.values()]
    for _,g,*v in it:
        z=np.array([int(v[i])for i in ix]);x[g]+=z;x['lib']+=z
 out=[];access=list(labels)
 for key in ('1','2','sum'):
    y=defaultdict(lambda:np.zeros(len(labels)))
    for r in y0:
        if key in (r['run_order'],'sum'):y[r['gene']][access.index(r['gsm'])]+=int(r['n'])
    for r in read(d/'qc.tsv'):
        if key in (r['run_order'],'sum'):y['lib'][access.index(r['gsm'])]+=int(r['reads'])
    genes=sorted(g for g in y if g!='lib' and x[g].min()>0 and y[g].min()>0)
    for filt in ['all','other']:
        exc=set('Atp6v0a1 Nptn Gabrg2 Snap25 Lhfpl4 Syt1 Syt2 Gad1 Gad2 Slc32a1 Pvalb Kcnc1 Camk2a Slc17a7 Slc12a2 Slc12a5 Aqp4 Aldh1l1 Gfap Slc6a1'.split())if filt=='other'else set()
        sel=[g for g in genes if g not in exc]
        for grouping in ['HPC','WT','P47T']:
            loc=[i for i,t in enumerate(labels.values())if grouping in t]
            def norm(w):
                z=np.log(np.array([w[g]/w['lib']for g in sel])[:,loc])
                assert z.std(axis=1).min()>0
                return (z-z.mean(axis=1)[:,None])/z.std(axis=1)[:,None]
            a,b=norm(y),norm(x)
            cc=np.corrcoef(a.T,b.T)[:len(loc),len(loc):]
            for i,j in enumerate(loc):
                mx=np.max(np.delete(cc[i],i))
                out.append([key,filt,grouping,len(sel),access[j],cc[i,i],mx,1+sum(cc[i]>cc[i,i]),access[loc[cc[i].argmax()]]])
 save(o/'matching.tsv','order panel group genes gsm own_r best_other_r rank_own best_gsm',out)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
