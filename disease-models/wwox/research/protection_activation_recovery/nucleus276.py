"""Public GSE158684. Extend the redox-lipid replay classifier without changing thresholds.
Run from repository root with pinned inputs. python3 nucleus276.py OUT
"""
from branch276 import pinned,save,A,B,Path,sys,gzip,np
def load(genes):
    r,paths=pinned()
    want=list(dict.fromkeys(genes+(" ".join(r.CLASSES.values())+' '+r.STATE).split()))
    def arm(tag):
        def source(suffix):
            return gzip.open(next(p for p in paths if f'_{tag}_filtered_{suffix}' in p.name),'rt')
        with source('features')as f:
            names=[a.split('\t')[1].strip().upper()for a in f]
        with source('matrix')as f:
            ng,n,nz=map(int,next(t for t in f if not t.startswith('%')).split())
            i,j,y=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3).T
        assert ng==len(names)and nz==len(y)and all(names.count(g)==1 for g in want)
        depth=np.bincount(j-1,weights=y,minlength=n)
        idx=np.full(ng,-1)
        idx[[names.index(g)for g in want]]=np.arange(len(want))
        use=idx[i-1]>=0
        z=np.zeros((n,len(want)));np.add.at(z,(j[use]-1,idx[i[use]-1]),y[use])
        return depth,z
    dc,c=arm('ctrl');dk,k=arm('ko')
    d=np.r_[dc,dk];z=np.vstack((c,k));loss=np.arange(len(d))>=len(dc)
    def hits(panel):
        return z[:,[want.index(g) for g in panel.split()]]>0
    markers={t:hits(v)for t,v in r.CLASSES.items()}
    unique=np.sum([a.sum(1)>=2 for a in markers.values()],axis=0)==1
    state=hits(r.STATE)
    state=np.column_stack([state[:,:2].any(1),state[:,2:]])
    return want,z,d,loss,markers,unique,state

def run(out):
    want,z,d,ko,markers,unique,state=load([A,B,'GRM2','SLC12A5','SLC4A4'])
    x=z[:,:2];result=[];allsets=[]
    for group in ('exc','inh','astro','oligo'):
        m=markers[group]
        for mode in ('depth','pattern','state','strict','state3'):
            if mode.startswith('state') and group!='exc':continue
            sel=(d>=500)&unique&(m.sum(1)>=(3 if mode in ('strict','state3')else 2))
            for nb in (5,3,10):
                h=np.searchsorted(np.quantile(d[sel],np.arange(1,nb)/nb),d,side='right')
                if mode!='depth':h=h*16+m@(2**np.arange(m.shape[1]))
                if mode.startswith('state'):h=h*32+state@(2**np.arange(5))
                inds=[np.flatnonzero(sel&t)for t in (~ko,ko)]
                freq=[np.bincount(h[i],minlength=max(h)+1)for i in inds]
                common=np.minimum(*freq);total=common.sum()
                if not total:continue
                arms=[];raw=[];contrib=[]
                for i,n in zip(inds,freq):
                    t=i[common[h[i]]>0];w=common[h[t]]/n[h[t]]/total
                    assert np.isclose(sum(w),1)
                    u=x[t];dep=d[t]
                    y=w[:,None]*u/dep[:,None]*1e6
                    agg=np.stack((y.sum(0),w@u/(w@dep)*1e6,w@(u>0)))
                    arms.append(agg)
                    raw.extend([len(t),*u.sum(0),np.all(u>0,1).sum()])
                    contrib.append(np.stack([np.bincount(h[t],weights=b,minlength=len(common))for b in y.T],axis=1))
                a,b=arms
                def frac(v,w):
                    if min(*v,*w)<=1e-10:return np.nan
                    return w[0]*v[1]/(v[0]*w[1])
                drop=[frac(a[0]-contrib[0][j],b[0]-contrib[1][j]) for j in np.flatnonzero(common)]
                ok=[u for u in drop if np.isfinite(u)]
                result.append([group,mode,nb,total,*raw,*a[0],*b[0],*[frac(v,w)for v,w in zip(a,b)],len(drop),len(ok),min(ok,default=np.nan),max(ok,default=np.nan)])
    save(out,'nucleus','gate mode depth_bins support ctrl_n a8c a10c joint_c ko_n a8k a10k joint_k a8c_cpm a10c_cpm a8k_cpm a10k_cpm ratio pool positive strata resolved_drop min_drop max_drop',result)
if __name__=='__main__':run(Path(sys.argv[1]))
