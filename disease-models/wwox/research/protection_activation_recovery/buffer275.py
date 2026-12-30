"""Public aggregate RNA contrasts. From repository root with tissue176 and variant178 inputs.
python3 path/to/buffer275.py > buffer275.tsv
"""
from tissue176 import readtissue
from variant178 import counts, labels, REGIONS
import numpy as np
from itertools import combinations
import csv,sys
A,B='SLC4A8','SLC4A10'
syn='SYN1 SNAP25 SYT1 MAP2'.split()
genes=[A,B]+syn+['SLC17A7','GAD1','SLC4A4','SLC12A5']
def data():
    yield from readtissue(genes)
    names,values=counts()
    for r in REGIONS:
        i=np.array([j for j,s in enumerate(names)if s.startswith(r+'_')])
        selected=[names[x]for x in i]
        yield 'GSE215425-'+r,'gene',{k:values[k][i]for k in genes},~labels(selected)[0],np.stack(list(values.values()))[:,i]
def signed(a,c):
    return float(a[~c].mean()-a[c].mean())
def contrasts(vals,ctrl,mat):
    pos=mat[(mat>0).all(1)]
    gl=np.log2(pos)
    scale=np.median(gl-gl.mean(1,keepdims=True),0)
    z={g:np.log2(t) for g,t in vals.items() if min(t)>0}
    assert all(g in z for g in [A,B]+syn)
    ref=dict(median=scale,SYN=np.stack([z[k]for k in syn]).mean(0))
    ref.update(z)
    for k in (A,B):
        for h,x in ref.items():
            if k==h:continue
            val=z[k]-x
            d=signed(val,ctrl)
            rng=[signed(np.delete(val,i),np.delete(ctrl,i))for i in range(len(ctrl))]
            alloc=np.array([signed(val,np.isin(np.arange(len(ctrl)),s))for s in combinations(range(len(ctrl)),sum(ctrl))])
            yield (k,h,sum(ctrl),sum(~ctrl),2**d,2**min(rng),2**max(rng),int(sum(abs(alloc)>=abs(d)-1e-10)),len(alloc),min(vals[k]),max(vals[k]))
if __name__=='__main__':
    writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    writer.writerow('study input numerator reference n_control n_mutant fold loo_min loo_max extreme allocations minimum maximum'.split())
    for design,kind,y,c,mat in data():
        for row in contrasts(y,c,mat):
            writer.writerow([design,kind]+[round(float(v),6) if isinstance(v,(float,np.floating)) else v for v in row])
