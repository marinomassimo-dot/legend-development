"""Common gene ratios with no pseudocount. Compare author and deposited count scales separately."""
import numpy as np,csv,sys
from pathlib import Path
from compare_guides import writer
def rows(s):return list(csv.DictReader(open(s+'.tsv'),delimiter='\t'))
b='ATP6V0B'
a='ATP6V1A'
core='ATP6V0A1 ATP6V0B ATP6V0D1'
short='ATP6V0A1 ATP6V0D1'
v1='ATP6V1A ATP6V1B2 ATP6V1H'
sv='SYP SV2A VAMP2 SYN1'
pairs=[(b,a),(b,sv),(core,v1),(short,v1),('ATP6V0A1',a),('DNM2','DNM1'),('DNM2',sv),('SH3GL1 SH3GL2',sv),('SLC32A1',sv),(b,'DNM2'),(b,'ATP6V0A1'),('SLC38A1','GAD1')]
def build(v):
    def ratio(genes):return np.prod([v[k] for k in genes.split()],axis=0)**(1/len(genes.split()))
    for g,r in pairs:
        x,y=ratio(g),ratio(r)
        if np.all(x>0) and np.all(y>0):yield g,r,x/y
def delta(x):return np.exp(np.mean(np.log(x)))
def run(w,key,v,ko):
    ranges=[]
    for g,r,z in build(v):
        c=z[~ko];k=z[ko]
        est=delta(k)/delta(c)
        drop=[delta(np.delete(k,j))/delta(c) for j in range(len(k))]+[delta(k)/delta(np.delete(c,j)) for j in range(len(c))]
        w([key,g,r,len(k),len(c),*np.round([est,min(drop),max(drop)],6)])
if __name__=='__main__':
    w=writer('balance','region numerator denominator KO WT estimate omit_low omit_high')
    L=rows('input_panel')
    for key in dict.fromkeys(r['model'] for r in L):
        sub=[r for r in L if r['model']==key]
        v={g:np.array([float(r[g]) for r in sub]) for g in list(L[0])[3:]}
        run(w,key,v,np.array([r['group']=='KO' for r in sub]))
    L=rows('nuclei')
    for key in dict.fromkeys(r['selection'] for r in L):
        v={r['gene']:np.array([float(r[g+'_std_CPM']) for g in ['WT','KO']]) for r in L if r['selection']==key}
        for g,r,z in build(v):
            w([key,g,r,1,1,round(z[1]/z[0],6),'NA','NA'])
