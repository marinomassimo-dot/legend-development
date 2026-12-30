"""Exploratory composition bounds and conditional sodium / pH constraints. Run after paths257."""
from pathlib import Path
from itertools import product
import sys,csv,math
import numpy as np
from tissue176 import readtissue
from transfer251 import fold
from interaction249 import dump
pairs={'canonical':('SYN1 SNAP25 SYT1 MAP2','ALDH1L1 SOX9 HEPACAM GLUL'),
       'alternative':('TUBB3 RBFOX3 NEFL STX1A','AQP4 SLC1A2 SLC1A3 GJA1'),
       'membrane':('SLC17A7 ATP1A3 CAMK2A','ATP1A2 KCNJ10 SLC1A2')}
def mixed(o):
    with open(o/'tpm257.tsv') as f:raw=list(csv.DictReader(f,delimiter='\t'))
    need=sorted(set(' '.join(t for p in pairs.values()for t in p).split()))
    results=[]
    for name,l,x,c,_ in readtissue(need):
        if name not in ['GSE158681','GSE158682']:continue
        region='cortex' if name.endswith('2')else 'hippocampus'
        def select(y):
            z=[i for i in raw if i['region']==region and i['topology']==y]
            assert np.array_equal(c,['Ctrl' in i['library']for i in z])
            return np.log2([float(i['TPM']) for i in z])
        b=select('B');u=select('C')
        for panel,(n,a) in pairs.items():
            def log(g):return np.log2([x[h]for h in g.split()]).mean(axis=0)
            for ng,ag in [(n,a),*product(n.split(),a.split())]:
                nr=log(ng);ar=log(ag)
                vals=[*fold(nr-ar,c),*fold(b-u-nr+ar,c),*fold(b-nr,c),*fold(u-ar,c)]
                results.append([region,l,panel,ng.replace(' ',','),ag.replace(' ',','),*vals])
    dump(o/'composition257.tsv','region layer panel N A '+' '.join(k+s for k in ('N_A','relative_B_C','B_N','C_A')for s in ('','_min','_max')),results)

def voltage(o):
    rows=[]
    for k,i,p,v,d in product([3,6],[13,23,38],[6.97,7.18],[-80,-70,-60,-50,-40],[-.02016,0,.044]):
        outer=154-k
        rev=26.7*(math.log(i/outer)+2*math.log(10)*(p-7.4-d))
        i0=outer*math.exp(v/26.7)*10**(2*(7.4+d-p))
        assert (v>rev)==(i<i0)
        rows.append([k,i,p,v,d,outer,rev,v-rev,i0])
    dump(o/'gradient257.tsv','K_o Na_i pH_i Vm delta_pH_o Na_o reversal_mV inward_margin_mV critical_Na_i',rows)
    rows=[]
    for d in [.02,.02016,.044,.05,.1,.2,math.log10(2)]:
        for x in [0,.5,1,10]:
            r=10**d
            rows.append([d,x,1/r,r,(1+x)/(r+x),r*(1+x)/(1+r*x)])
    dump(o/'cystine257.tsv','delta_pH initial_over_Km min_fraction_ratio max_fraction_ratio min_rate_ratio max_rate_ratio',rows)
if __name__=='__main__':
    out=Path(sys.argv[1]);voltage(out);mixed(out)
