"""Secondary controls for maturation and reactive state, no inference across data types."""
import csv,sys,gzip,hashlib
from pathlib import Path
from collections import defaultdict
import numpy as np
import openpyxl
P=Path(__file__).parent
manifest=dict(list(csv.reader((P.parent/'astro_carbon/rival_inputs.tsv').open(),delimiter='\t'))[1:])
def load(name):
    p=Path(sys.argv[1])/name
    assert hashlib.sha256(p.read_bytes()).hexdigest()==manifest[name]
    return p
def read():
    with gzip.open(load('GSE272573_all_TPM.csv.gz'),'rt') as f:
        it=csv.reader(f)
        labs=next(it)[2:-1]
        z=defaultdict(lambda:np.zeros(len(labs)))
        for r in it:
            if 'NA' not in r[2:-1]: z[r[-1]]+=np.array(r[2:-1],float)
    for older in ('P14','P21','P28'):
        young='P7' if older=='P14' else 'P14'
        yield 'age',labs,z,older+'_',young+'_'
    book=openpyxl.load_workbook(load('GSE237321_counts_all_samples.xlsx'),read_only=True,data_only=True)
    rd=book.worksheets[0].values
    labs=next(rd)[1:]
    z=defaultdict(lambda:np.zeros(len(labs)))
    for r in rd:z[r[0]]+=np.array(r[1:],float)
    for typ in ['IP','input']:
        yield 'injury',labs,z,'PBS_'+typ+'_','KA_'+typ+'_'
with (P/'alternative.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('context reference contrast n_ref n_contrast pair ratio omit_min omit_max'.split())
 for label,labs,z,c,k in read():
    x,y=[[i for i,t in enumerate(labs) if t.startswith(b)] for b in (c,k)]
    assert min(len(x),len(y))>=2
    for g in ('Atp1a2','Atp1b2','Atp1b1','Atp1a1','Ckb','Slc6a8','Fxyd1'):
        for h in ('Atp1b2','Atp1a2','Ckb','Aldh1l1','Slc1a2','Slc1a3'):
            if g==h:continue
            if np.min(z[h][x+y])<=0 or np.sum(z[g][x]>0)<2:continue
            a,b=[z[g][I]/z[h][I] for I in (x,y)]
            om=[np.delete(b,i).mean()/a.mean() for i in range(len(b))]+[b.mean()/np.delete(a,i).mean() for i in range(len(a))]
            w.writerow([label,c,k,len(x),len(y),g+'/'+h,*np.round([b.mean()/a.mean(),min(om),max(om)],5)])
