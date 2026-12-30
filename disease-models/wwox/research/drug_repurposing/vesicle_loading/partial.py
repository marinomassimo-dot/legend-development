"""Public P47T contrast, normalized within region. Respect shared animal suffixes."""
from common import *
from resources import *
import sys,gzip
from itertools import combinations,product
path=Path(sys.argv[1])/'deepening_downloads/gse215425'
def read(key):
    with gzip.open(next(path.glob('GSE215425_'+key+'*.gz')),'rt') as f:
        return list(csv.reader(f,delimiter='\t'))
raw=read('processed')
names=raw[0][2:]
assert sorted(names)==sorted(next(l[1:] for l in read('series') if l and l[0]=='!Sample_title'))
symbols=[r[1] for r in raw[1:]]
data=np.array([r[2:] for r in raw[1:]],float)
markers={g:data[symbols.index(g)] for g in ['Xist','Kdm5d','Ddx3y']}
for mkr in ('Kdm5d','Ddx3y'):
    assert all((markers[mkr][i]>markers['Xist'][i])==(n.split('_')[-1][0]=='M') for i,n in enumerate(names))
data_by_id={g:data[symbols.index(g)] for g in genes+extra if symbols.count(g)==1}
for k,s in panels.items():
    if all(i in data_by_id for i in s.split()):
        data_by_id[k]=sum(data_by_id[i] for i in s.split())
rows=[]
for region in ('HPC','PFC','CTX','CB'):
    use=np.array([n.startswith(region+'_') for n in names])
    y=np.array(['P47T/P47T' in n for n in names])[use]
    suffix=[n.split('_')[-1] for n in np.array(names)[use]]
    assert len(set(suffix))==len(y)
    m=np.array([u[0]=='M' for u in suffix])
    strata=(np.where(m)[0],np.where(~m)[0])
    sizes=[len(np.where(y[j])[0]) for j in strata]
    alloc=[]
    for a,b in product(*(combinations(j,n) for j,n in zip(strata,sizes))):
        alloc.append(np.isin(np.arange(len(y)),a+b))
    z=data[:,use]
    u=np.log2(z[z.min(1)>0])
    shift=np.median(u-u.mean(1,keepdims=True),axis=0)
    for k,j in [(k,None) for k in sorted(data_by_id)]+[('v0','v1'),('Slc32a1','Gad2'),('Slc32a1','Gad1'),('Slc38a1','Slc16a7'),('Mpc1','Mpc2'),('Gad2','Gad1')]:
        v=data_by_id[k][use]
        if v.min()==0:continue
        L=np.log2(v)-(np.log2(data_by_id[j][use]) if j else shift)
        def delta(assign,omit=-1):
            t=np.arange(len(y))!=omit
            rel=[(t&assign&k,t&~assign&k) for k in (m,~m)]
            return np.mean([L[a].mean()-L[b].mean() for a,b in rel]) if all(a.any() and b.any() for a,b in rel) else np.nan
        f=delta(y)
        loo=np.array([delta(y,p) for p in range(len(y))])
        rawdelta=L[y].mean()-L[~y].mean()
        rows.append([region,k,j or 'library',sum(~y),sum(y),2**rawdelta,2**f,2**np.nanmin(loo),2**np.nanmax(loo),sum(np.isfinite(loo)),sum(abs(delta(q))>=abs(f)-1e-10 for q in alloc),len(alloc)])
save('partial.tsv','region target reference ctl loss raw sex_equal omit_min omit_max valid_omissions extreme allocations',rows)
