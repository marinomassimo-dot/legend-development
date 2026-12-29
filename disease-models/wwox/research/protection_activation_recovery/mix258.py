"""Two-source bound, changes needed to negate B/C, and an independent older RefSeq view."""
import csv,hashlib,tarfile,gzip,sys
from pathlib import Path
import numpy as np
from itertools import product
from interaction249 import dump
from transfer251 import fold

def read(o,n):
    with open(o/n)as f:return list(csv.DictReader(f,delimiter='\t'))
def historical(src,o):
    import xlrd
    path=src/'GSE52564_RAW.tar'
    assert hashlib.file_digest(path.open('rb'),'sha256').hexdigest()=='4cb522fba1720a0a900511593a7ebb3ed8a6be5beeb14a7cf22d3824f99427d0'
    res=[]
    with tarfile.open(path)as f:
        for i in f:
            if not ('Astrocyte'in i.name or 'Neuron'in i.name or '_WC'in i.name):continue
            book=xlrd.open_workbook(file_contents=gzip.decompress(f.extractfile(i).read()))
            s=book.sheet_by_index(1)
            assert s.cell_value(0,1)=='isoform.Symbol'
            values={s.cell_value(j,1):s.cell_value(j,2)for j in range(1,s.nrows)if s.cell_value(j,0).lower()=='slc4a4'}
            assert len(values)==3
            b,c,e=[values[k] for k in ('NM_018760','NM_001136260','NM_001197147')]
            res.append([i.name,b,c,e,c/(b+c),c/(b+c+e)])
    assert len(res)==7
    dump(o/'old258.tsv','file NM_018760 NM_001136260 NM_001197147 C_BC C_BCE',res)
def adjust(d,o):
    r=[l for l in read(d,'tpm257.tsv')if l['region']=='cortex' and l['topology']in ['B','C']]
    x,y=[np.array([float(i['TPM'])for i in r if i['topology']==k])for k in ('B','C')]
    a=np.arange(len(x))<4
    q=y/(x+y)
    baseline=fold(np.log2(x/y),a)[0]
    out=[]
    # fraction of each library B+C allocation moved to C in loss or away from C in control.
    for move in ('loss','control','both'):
        v=np.where(a,-int(move!='loss'),int(move!='control'))
        def fn(k):
            p=q+v*k
            return fold(np.log2((1-p)/p),a)
        lo=0;hi=.999*min([q[a].min() if move!='loss' else 1,(1-q[~a]).min() if move!='control' else 1])
        for target in range(3):
            lower=lo;upper=hi
            if fn(upper)[target]>1:continue
            for _ in range(50):
                mid=(lower+upper)/2
                if fn(mid)[target]>1:lower=mid
                else:upper=mid
            out.append([move,('central','minimum_after_omission','maximum_after_omission')[target],upper,*fn(upper)])
    dump(o/'allocation258.tsv','shift bound transferred_fraction B_C_fold min_omit max_omit',out)
    return baseline
def maximum(t,q):
    # q = (B/C neuron) divided by (B/C astro), t = fold in neuron/astro weights.
    return ((1+np.sqrt(t*q))/(np.sqrt(t)+np.sqrt(q)))**2
def bound(d,o):
    R=adjust(d,o)
    lrs=read(o,'lr258.tsv');out=[]
    for a in lrs:
        if a['class']!='Astro':continue
        for n in lrs:
            if n['age']!=a['age']or n['animal']!=a['animal']or n['region']!=a['region']:continue
            if n['class']not in ('ExciteCx','ExciteDG','ExciteCA'):continue
            def values(j):return [float(j[k])for k in ('B207','C208','total')]
            ba,ca,na=values(a);bn,cn,nn=values(n)
            if min(ba,ca,bn,cn)<=0:continue
            q=(bn*ca)/(ba*cn)
            b_rate=(bn/nn)/(ba/na);c_rate=(cn/nn)/(ca/na)
            # If q < 1 an increase in neuronal fraction can only reduce B/C.
            need=((np.sqrt(R*q)-1)/(np.sqrt(q)-np.sqrt(R)))**2 if q>R else np.nan
            ups=[]
            for t in (1.447,2,4,10):
                h=maximum(t,q) if q>=1 else 1.
                worst=1/(t*b_rate*c_rate)**.5
                y=lambda x:(1+t*b_rate*x)*(1+c_rate*x)/(1+t*c_rate*x)/(1+b_rate*x)
                assert abs(y(worst)-maximum(t,q))<1e-8
                assert (y(np.logspace(-10,10,801))<=h+1e-9).all()
                if np.isfinite(need):assert abs(maximum(need,q)-R)<1e-9
                ups.append(h)
            out.append([a['age'],a['animal'],a['region'],n['class'],q,need,*ups])
    dump(o/'envelope258.tsv','age animal region class neuron_BC_over_astro_BC weight_fold_needed_for_cortex max_ratio_t1447 max_ratio_t2 max_ratio_t4 max_ratio_t10',out)
if __name__=='__main__':
    d=Path(__file__).parent
    src,o=map(Path,sys.argv[1:])
    historical(src,o);bound(d,o)

