"""Cross-check selected RNA contrasts in available public disease contexts only.
Run specimen288.py OUT at project root with 176, 178 and 275 inputs.
"""
from pathlib import Path
import numpy as np
from interaction249 import dump
from tissue176 import readtissue
from variant178 import counts,REGIONS
from branch276 import fold
import csv,gzip,sys,hashlib
TESTS=['SNPH','MYO6','TRAK1','TRAK2','MFN1','MFN2','PAK3','RHOT1','WWOX']
AXON=['SNAP25','SYT1','SYN1','MAP2']
MITO=['TOMM20','COX4I1','NDUFS1','VDAC1']
def series():
    g=TESTS+AXON+MITO
    for study,k,t,c,m in readtissue(g):yield study,k,t,c
    names,data=counts()
    for r in REGIONS:
        take=np.array([v.startswith(r+'_')for v in names])
        ctrl=np.array(['P47T/P47T' not in s for s in np.array(names)[take]])
        yield 'GSE215425',r,{key:data[key][take]for key in g if key in data},ctrl
    q=Path('files/geo/GSE126075/GSE126075_TPMexpression_all_genes_all_samples_merged.txt.gz')
    assert hashlib.sha256(q.read_bytes()).hexdigest()=='7e51e3cffa7491a7778a23516fd6e8bbe601b62cb5223536885a401219a392c2'
    with gzip.open(q,'rt')as f:
        assert next(f).split()==['Gene','hNSC','Neurons','hNSC_WWOX_del','Neurons_WWOX_del']
        a={k:np.array(x,float)for k,*x in csv.reader(f,delimiter='\t')}
    for k,r in enumerate(['hNSC','neurons']):
        yield 'GSE126075',r,{g:v[[k,k+2]] for g,v in a.items()if g in TESTS+AXON+MITO},np.array([True,False])
def main(out):
    rows=[]
    for s,k,t,c in series():
        def ref(names):
            if not all(g in t and min(t[g])>0 for g in names):return np.repeat(np.nan,len(c))
            return np.exp(np.log([t[g]for g in names]).mean(0))
        for g in TESTS:
            x=t.get(g,np.repeat(np.nan,len(c)))
            for key,den in [('MYO6',ref(['MYO6'])),('syn',ref(AXON)),('mt',ref(MITO))]:
                v=x/den
                omit=[fold(np.delete(v,i),np.delete(c,i)) for i in range(len(c))if c.sum()>1 and (~c).sum()>1]
                rows.append([s,k,g,key,c.sum(),(~c).sum(),np.min(x[c]),np.min(x[~c]),fold(x,c),fold(v,c),min(omit,default=np.nan),max(omit,default=np.nan)])
    dump(out/'specimen288.tsv','source method gene ref controls loss ctrl_min loss_min raw_ratio relative min_omit max_omit',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
