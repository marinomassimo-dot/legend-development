"""Descriptive ascertainment sensitivity. Age/genotype/chemistry differ across studies."""
from gate_check import *
from itertools import product,combinations
def run(files):
    prev=bulk(files)
    path=next((files/'deepening_downloads/gse215425').glob('GSE215425_processed_*.gz'))
    with gzip.open(path,'rt')as f:doc=list(csv.reader(f,delimiter='\t'))
    order=doc[0][2:];idx=[s[4:]for s in order if s.startswith('HPC_')]
    y=np.array(['P47T' in s for s in idx]);m=np.array([s.split('_')[-1][0]=='M' for s in idx])
    blocks=[np.where(m==t)[0]for t in (1,0)]
    samples=[np.isin(np.arange(len(y)),a+b)for a,b in product(*(combinations(k,sum(y[k])) for k in blocks))]
    w=np.stack([sum([.5*((sex&k)/(sex&k).sum()-(sex&~k)/(sex&~k).sum())for sex in (m,~m)]) for k in samples])
    actual=next(i for i,t in enumerate(samples) if np.array_equal(t,y))
    symbols=[r[1] for r in doc[1:]]
    counts=np.array([r[2:] for r in doc[1:]],float)
    unique=Counter([s.upper()for s in symbols])
    keep=np.array([unique[s.upper()]==1 for s in symbols])
    a=symbols.index('Tbc1d24')
    v=[]
    for site in ('HPC','PFC','CTX'):
        data=counts[:,[order.index(site+'_'+t)for t in idx]]
        keep&=(data.min(1)>0)
        x=np.log2(data[data.min(1)>0])
        shift=np.median(x-x.mean(1,keepdims=True),axis=0)
        v.append(np.log2(np.maximum(data,1))-shift)
    b=np.array([prev.get(s.upper(),np.nan)for s in symbols])
    raw=[*v,np.mean(v,0)]
    names=['HPC','PFC','CTX','joint']
    refs='Gad1 Gad2 Slc32a1 Slc6a1 Lhx6 Erbb4 Sst Pvalb Vip Dlx1 Dlx2 Gphn Syp Sv2a Vamp2 Syn1 Meak7'.split()
    ids=[symbols.index(t) for t in refs if t in symbols and keep[symbols.index(t)]]
    high=[];peers=[];loo=[];adjust=[]
    for site,x in zip(names+['CTX_minus_HPC'],raw+[v[-1]-v[0]]):
        e=x@w.T;value=e[:,actual]
        allowed=keep.copy();allowed[a]=False
        def status(t):return [2**t[actual],sum(t>=t[actual]-1e-10),sum(t<=t[actual]+1e-10)]
        for label,j in [('none',None)]+[(symbols[k],k)for k in ids]:
            t=e[a] if j is None else e[a]-e[j]
            high.append([site,label,*status(t)])
        if site=='CTX_minus_HPC':continue
        for flag,mask in [('ref',~y),('all',np.ones_like(y))]:
            mu=x[:,mask].mean(1);sd=x[:,mask].std(1)
            for additional in [False,True]:
                ds=(mu-mu[a])**2+4*(sd-sd[a])**2
                if additional:ds+=np.log2(b/b[a])**2
                k=np.where(allowed&np.isfinite(ds))[0]
                close=k[np.argsort(ds[k],kind='stable')[:100]]
                peers.append([site,flag,int(additional),len(k),sum(value[k]>=value[a]),len(close),sum(value[close]>=value[a]),np.sqrt(max(ds[close])),np.median(b[close])if additional else None,np.median(2**value[close])])
        # Restricted same-sex pair differences. Check overlap using alternate proxies that exclude the test gene.
        markers=['Gad1 Gad2 Slc32a1','Syp Sv2a Vamp2 Syn1','Gfap Aif1','Rbfox3 Snap25 Syt1']
        Z=np.stack([np.log2(sum(2**x[symbols.index(g)]for g in line.split()))for line in markers],1)
        for tag,j in zip(('inh','ves','gliosis','neurons'),range(4)):
            delta=[(x[a,i]-x[a,l],Z[i,j]-Z[l,j])for i in np.flatnonzero(y)for l in np.flatnonzero((~y)&(m==m[i]))]
            near=[d for d in delta if abs(d[1])<=.10]
            loo.append([site,tag,len(delta),sum(r>0 for r,s in delta),sum(r>s for r,s in delta),len(near),sum(r>0 for r,s in near)])
            for h in ('all','male','female'):
                sel=np.ones(m.size,bool) if h=='all' else (m==(h=='male'))
                x0=np.stack([np.ones(m.size),y,m],1) if h=='all' else np.stack([np.ones(m.size),y],1)
                u=Z[sel,j];g=y[sel];n=x0[sel]
                lo=max(min(u[g]),min(u[~g]));hi=min(max(u[g]),max(u[~g]))
                overlap=(u>=lo)&(u<=hi)
                rank=np.linalg.matrix_rank(np.column_stack([n,u]))
                if rank<n.shape[1]+1:continue
                cc=np.linalg.lstsq(np.column_stack([n,u]),x[a,sel],rcond=None)[0]
                adjust.append([site,tag,h,len(g),sum(overlap&g),sum(overlap&~g),2**cc[1]])
    write('late_reference','region reference fold greater smaller',high)
    write('late_match','region basis condition_p17 universe above k near_above radius p17_median peer_median',peers)
    write('late_pairs','region proxy n higher higher_relative within_010 higher_near',loo)
    write('late_support','region proxy subset n in_K in_C adjusted',adjust)
if __name__=='__main__':run(Path(sys.argv[1]))
