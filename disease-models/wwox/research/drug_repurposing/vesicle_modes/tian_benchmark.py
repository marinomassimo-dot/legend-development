"""Whole-screen calibration with independent seeds per comparison, aggregate public outputs."""
from tian_all import *
import json,time
priority='ATP6AP2 DMXL1 DNAJC6 SYNJ1 GSR PSAP VPS35 ATP1A3 SARM1 NSF COX10 NDUFS8 SOD1 TRAP1 RAB7A'.split()
look=priority+'WWOX CENPH HCN1 ATP6V1A ATP6V0C ATP6V0D1 ATP6V1B2'.split()
head='target regions arm1 arm2 refs genes target_umi_ref target_detect target_z1 target_z2 target_zpool target_concord target_both target_pool other_peak_both other_tail_both other_peak_pool other_tail_pool n_both n_pool cutoff_both cutoff_pool n_both_down n_both_up seed reallocations'
def trial(a,names,x,gene,draws,cache):
    out=cache/f'{gene}_{draws}.json'
    if out.exists():return json.loads(out.read_text())
    mask=np.isin(a['group'],[gene,'control'])
    assert (a['group'][mask]=='control').sum()==437
    g=a['guide'][mask];labs=sorted(set(a['guide'][a['group']==gene]))
    assert len(labs)==2
    lane=a['lane'][mask]
    idx=np.select([g==v for v in labs],[0,1],2)
    blocks=[[np.flatnonzero((lane==k)&(idx==l))for l in range(3)]for k in np.unique(lane)]
    blocks=[b for b in blocks if all(len(i)for i in b)]
    raw=x[:,mask]
    use=raw.getnnz(1)>=20
    X=raw[use].T.toarray().astype(float)*(1e6/a['UMI'][mask,None])
    w,parts,sd=setup(X,blocks);good=(sd>1e-9).all(0)
    X=np.ascontiguousarray(X[:,good]);genes=names[use][good];sd=sd[:,good]
    delta=w@X;z=delta/sd;v=two(z);p=abs(z[2])
    ns=[sum(len(x[i])for x in blocks)for i in range(3)]
    hit=genes==gene
    seed=int(hashlib.sha256(('reference_'+gene).encode()).hexdigest()[:8],16)
    rng=np.random.default_rng(seed)
    hist=[];tot=np.zeros(2,dtype=int)
    for k in range(0,draws,256):
        h=min(256,draws-k)
        ww=np.zeros((3,h,len(X)))
        for sel,q in parts:
            j=rng.random((h,len(sel))).argsort(axis=1)
            ww[:,:,sel]=q[:,j]
        b=(ww.reshape(-1,len(X))@X).reshape(3,h,-1)/sd[:,None,:]
        d1=two(b);d2=abs(b[2])
        if hit.any():
            tot[0]+=np.sum(d1[:,hit]>=v[hit]-1e-8)
            tot[1]+=np.sum(d2[:,hit]>=p[hit]-1e-8)
            d1[:,hit]=0;d2[:,hit]=0
        hist.append(np.column_stack([d1.max(1),d2.max(1)]))
    null=np.vstack(hist)
    c=np.stack([tail(null[:,0],v),tail(null[:,1],p)])
    yes=(c<=.05)&~hit
    f=np.argmax(v*(~hit));r=np.argmax(p*(~hit))
    if hit.any():
        i=np.flatnonzero(hit)[0]
        u=[*z[:,i],v[i],*((tot+1)/(draws+1))]
    else:u=[None]*6
    m=names==gene
    d=[int(raw[m][:,idx==2].sum()),int(raw[m].nnz)] if m.any()else [None,None]
    summary=[gene,len(blocks),*ns,len(v),*d,*u,genes[f],c[0,f],genes[r],c[1,r],*yes.sum(1),*np.quantile(null,.95,axis=0),*(np.sum(yes[0]&(z[0]*i>0))for i in [-1,1]),seed,draws]
    subset=np.flatnonzero(np.isin(genes,look))
    extra=[[gene,genes[i],int((X[:,i]>0).sum()),*delta[:,i],*z[:,i],v[i],*c[:,i]] for i in subset if not hit[i]]
    result=json.dumps([summary,extra],default=lambda o:o.item(),allow_nan=False)
    tmp=out.with_suffix('.partial');tmp.write_text(result);tmp.replace(out)
    return json.loads(result)
def run(d,n):
    t=d/'tian';cache=t/'benchmark';cache.mkdir(exist_ok=True)
    a=loadsum(d)
    genes=sorted(set(a['group'])-{'WWOX','control'})
    genes=[v for v in priority+sorted(set(genes)-set(priority))if len(set(a['guide'][a['group']==v]))==2]
    assert len(genes)==181
    with h5py.File(t/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
    s=[];b=[];ts=time.monotonic()
    for i,g in enumerate(genes):
        row,j=trial(a,names,x,g,n,cache);s.append(row);b+=j
        print(i+1,g,round(time.monotonic()-ts,2),flush=True)
    write('tian_benchmark',head,s)
    write('tian_reverse','target feature detected d1 d2 dpool z1 z2 zpool concord family_both family_pooled',b)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
