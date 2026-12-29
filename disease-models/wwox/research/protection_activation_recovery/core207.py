"""Direct contrast of PV versus other neurons, requiring joint overlap.
From repository root: python3 core207.py PUBLIC_CACHE OUTPUT
"""
from subunit204 import *
import statecell
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
from matched206 import div
from itertools import product
genes='Pank1 Pank2 Pank3 Pcca Pccb Mccc1 Mccc2 Hlcs Slc5a6 Btd Wwox Sirt3 Rbfox3 Pdha1 Cplx2 Cplx1 Syn1 Kcnc2 Kcnc1 Mdh2 Pvalb Sst Snap25 Syt1 Syt2 Atp1a3 Mpc1 Mpc2 Ckmt1 Sdha Ckb Slc32a1 Gad2 Gad1'.upper().split()
pairs=['PCCA/PCCB','MCCC1/MCCC2','SLC5A6/HLCS','PCCB/SDHA','PCCB/MDH2','PCCB/RBFOX3','PCCB/SNAP25','SYT2/SYT1','CPLX1/CPLX2','KCNC1/KCNC2']
names=genes+pairs
def readall(cache):
    old=statecell.inputs
    def select_input(folder):
        ck=Path(__file__).parent/'pv207.sha256'
        old(folder)
        check(folder,ck.name)
        gg={n.stem.upper():n.stem for n in map(Path,[l.split()[1]for l in ck.read_text().splitlines()])}
        return [gg[g]for g in genes]
    try:
        statecell.inputs=select_input
        gs,labels,a,d,x,source,litter,cat,ctx,hip,exc,inh,pv,th,nn=statecell.load_arms(cache)
        assert [s.upper()for s in gs]==genes
    finally:statecell.inputs=old
    return a,d,x,source,litter,cat,ctx,exc,inh,pv
def contrasts(x,y):
    # x and y have last dimension gene and other dimensions unrestricted
    return np.concatenate([div(x,y),*[div(div(x[...,genes.index(s[0])],y[...,genes.index(s[0])]),div(x[...,genes.index(s[1])],y[...,genes.index(s[1])]))[...,None] for s in map(lambda t:t.split('/'),pairs)]],axis=-1)
def match(a,d,cat,use,k,bins):
    mask=use&np.isin(a,[0,k])
    idx=np.flatnonzero(mask)
    depth=np.searchsorted(np.quantile(d[mask],np.arange(1,bins)/bins),d[mask])
    _,group=np.unique(np.column_stack([cat[idx][:,[0,1,3]],depth]),axis=0,return_inverse=True)
    by=[]
    for j in np.unique(group):
        h=idx[group.ravel()==j]
        p,q=h[a[h]==0],h[a[h]==k]
        if min(len(p),len(q))>0:by.append((p,q))
    return by
def common(refs,cat,style):
    # First match on subclass and depth within each population. Across
    # populations keep only common source by batch, and equalize the weights.
    def key(a):return tuple(cat[a[0],:2])
    sizes=[]
    for rr in refs:
        c=Counter()
        for p,q in rr:c[key(p)]+=min(len(p),len(q))
        sizes.append(c)
    shared=sizes[0]&sizes[1]
    if style=='source':
        one=Counter(k[0]for k in shared)
        shared={k:1/one[k[0]]for k in shared}
    keep=[]
    for j,rr in enumerate(refs):
        v=[]
        for p,q in rr:
            b=key(p)
            if b not in shared:continue
            w=min(len(p),len(q))*shared[b]/sizes[j][b]
            v.append((p,q,w))
        keep.append(v)
    return keep
def summarize(rows,x,d,lit):
    idx=np.concatenate([np.r_[p,q]for p,q,w in rows])
    arm=np.concatenate([np.r_[np.ones(len(p)),np.zeros(len(q))]for p,q,w in rows]).astype(bool)
    wt=np.concatenate([np.r_[np.repeat(w/len(p),len(p)),np.repeat(w/len(q),len(q))] for p,q,w in rows])
    z=x[idx];den=d[idx];l=lit[idx]
    assert np.isclose(sum(wt[arm]),sum(wt[~arm]))
    def comp(take):
        m=np.stack([wt@((z/den[:,None])*t[:,None])/sum(wt[t])for t in [arm&take,(~arm)&take]])
        p=np.stack([wt@(z*t[:,None])/(wt@(den*t))for t in [arm&take,(~arm)&take]])
        return contrasts(m[0],m[1]),contrasts(p[0],p[1])
    raw=[np.r_[z[t].sum(0),np.full(len(pairs),np.nan)]for t in [arm,~arm]]
    v,p=comp(l==l)
    loo=np.stack([comp(l!=ll)[0]for ll in np.unique(l)])
    return v,p,loo,raw,wt[arm].sum(),len(np.unique(l)),np.count_nonzero(arm)
def run(cache,out):
    assert digest(out/'plan207.md')=='b95265b5fe732f562654ed623bec879b62c4f82596cee0cd38afc38c6c2a6d39'
    a,d,x,src,lit,cat,ctx,exc,inh,pv=readall(cache)
    assert np.all(inh[pv&ctx])
    data=[]
    for group,k,bins in product(['nonPV','exc'],(1,2),(1,5,10)):
        refs=[match(a,d,cat,mask,k,bins)for mask in [ctx&pv,ctx&((inh&~pv)if group=='nonPV'else exc)]]
        for style in ('overlap','source'):
            left,right=common(refs,cat,style)
            mice=len(set(src[p[0]]for p,q,w in left))
            f,g,h,r,s,l,n=summarize(left,x,d,lit)
            u,v,t,j,e,l2,n2=summarize(right,x,d,lit)
            assert abs(s-e)<1e-6 and l==l2
            dif=div(f,u);drop=div(h,t);pooled=div(g,v)
            for i,name in enumerate(names):
                w=drop[:,i]
                defined=w[np.isfinite(w)]
                data.append([group,k,bins,style,mice,l,s,n,n2,name,r[0][i],r[1][i],j[0][i],j[1][i],f[i],u[i],dif[i],pooled[i],len(defined),min(defined)if len(defined)else np.nan,max(defined)if len(defined)else np.nan])
    save(out,'interaction','other comparator bins weighting sources litters overlap PV_target other_target feature PV_W_UMI PV_C_UMI other_W_UMI other_C_UMI PVfold otherfold ratio_of_ratios pooled_relative defined_litter_drops min_drop max_drop',data)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
