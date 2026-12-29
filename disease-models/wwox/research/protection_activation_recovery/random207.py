"""Direct sensitivity of Pcca/Pccb to overlap and pseudo-labels.
Run from repository root with the pinned public feature files.
python3 random207.py CACHE OUTPUT
"""
from core207 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def balance(groups,cat,style,placebo):
    if placebo:groups=[[(p,q)for p,q in h if len(q)>len(p)]for h in groups]
    def key(a):return tuple(cat[a[0],:2])
    sizes=[]
    for rr in groups:
        c=Counter()
        for p,q in rr:c[key(p)]+=min(len(p),len(q))
        sizes.append(c)
    shared=sizes[0].copy()
    for c in sizes[1:]:shared=shared&c
    one=Counter(k[0]for k in shared)
    if style=='source':shared={k:1/one[k[0]]for k in shared}
    keep=[]
    for j,rr in enumerate(groups):
        keep.append([(p,q,min(len(p),len(q))*shared[key(p)]/sizes[j][key(p)])for p,q in rr if key(p)in shared])
    return keep
def permute(table,x,rng,size,placebo):
    val=np.zeros((size+1,2,2))
    for p,q,w in table:
        obs=np.r_[p,q]
        val[0,0]+=w*x[p].mean(0)
        val[0,1]+=w*x[q].mean(0)
        eligible=q if placebo else obs
        n=len(eligible);m=len(p)
        if m==1:
            z=x[eligible[rng.integers(n,size=size)]]
        else:
            ids=np.argpartition(rng.random((size,n)),m-1,axis=1)[:,:m]
            z=x[eligible[ids]].sum(1)
        val[1:,0]+=w*z/m
        val[1:,1]+=w*(x[eligible].sum(0)-z)/(n-m)
    val[np.abs(val)<1e-6]=0
    f=div(val[:,0,0]*val[:,1,1],val[:,1,0]*val[:,0,1])
    return np.column_stack([f,div(val[:,0,0],val[:,1,0]),div(val[:,0,1],val[:,1,1])])
def summary(v):
    keep=v[1:][np.isfinite(v[1:])&(v[1:]>0)]
    obs=v[0]
    assert obs>0 and np.isfinite(obs)and len(keep)>5
    return [obs,len(keep),*np.quantile(keep,[.025,.5,.975]),sum(keep<=obs+1e-9),sum(abs(np.log(keep))>=abs(np.log(obs))-1e-9)]
def run(cache,out):
    a,d,x,src,lit,cat,ctx,exc,inh,pv=readall(cache)
    xp=x[:,[genes.index('PCCA'),genes.index('PCCB')]]*1e6/d[:,None]
    stats=[];direct=[]
    rng=np.random.default_rng(2026122907)
    for k in (1,2):
        groups=[match(a,d,cat,mask,k,5)for mask in [ctx&pv,ctx&inh&~pv,ctx&exc]]
        for mode,idx in [('PV',[0]),('PV-vs-nonPV',[0,1]),('PV-vs-exc',[0,2]),('three',[0,1,2])]:
            for style,placebo in product(('overlap','source'),(False,True)):
                have=balance([groups[j]for j in idx],cat,style,placebo)
                assert all(len(rr)for rr in have)
                n=len(set(src[p[0]]for p,q,w in have[0]))
                overlap=sum(w for p,q,w in have[0])
                design=[k,mode,style,'controls_only'if placebo else 'relabel',n,overlap]
                v=[permute(sub,xp,rng,10000,placebo)for sub in have]
                for i,t in enumerate(idx):
                    name=['PV','nonPV','exc'][t]
                    for item,mx in [(name,v[i]),*([('PV_vs_'+name,div(v[0],v[i]))]if i else [])]:
                        for j,z in enumerate(['Pcca/Pccb','Pcca','Pccb']):
                            stats.append([*design,item,z,*summary(mx[:,j])])
                if placebo or mode!='three':continue
                for item,tab in zip(['PV','nonPV','exc'],have):
                    f,g,h,r,s,l,no=summarize(tab,x,d,lit)
                    for j,name in enumerate(names):
                        vals=h[:,j][np.isfinite(h[:,j])]
                        direct.append([k,style,n,l,s,no,item,name,r[0][j],r[1][j],f[j],g[j],min(vals)if len(vals)else np.nan,max(vals)if len(vals)else np.nan])
    save(out,'null','comparator common weighting null sources overlap class gene ratio finite q025 median q975 lower extreme',stats)
    save(out,'triple','comparator weighting sources litters overlap target class feature raw_target raw_reference fold pooled min_drop max_drop',direct)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
