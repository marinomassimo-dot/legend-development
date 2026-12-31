"""Whole-transcriptome conditional reference on all linked WWOX and control cells.
No individual profiles are returned. The screen does not generate biological replicate P values.
"""
from tian_null import *
from pathlib import Path
import math
def matrix(d,mask):
    with h5py.File(d/'tian'/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
        counts=x[:,mask]
        use=counts.getnnz(1)>=20
        return names[use],counts[use].T.toarray().astype(float)
def strat(a,mask,b):
    g=a['guide'][mask]
    k=b[mask]
    label=np.select([g=='WWOX_i3',g=='WWOX_i4'],[0,1],2)
    groups=[[np.flatnonzero((k==i)&(label==j))for j in range(3)] for i in np.unique(k)]
    return [v for v in groups if all(len(z)>0 for z in v)]
def setup(X,blocks):
    mass=np.sum([len(j[0])+len(j[1])for j in blocks])
    w=np.zeros((3,len(X)));var=np.zeros((3,X.shape[1]))
    parts=[]
    for a,b,r in blocks:
        m=np.array([len(a),len(b),len(r)])
        wt=(m[0]+m[1])/mass
        W=wt*np.array([[1/m[0],0,-1/m[2]],[0,1/m[1],-1/m[2]],[1/(m[0]+m[1]),1/(m[0]+m[1]),-1/m[2]]])
        z=np.concatenate((a,b,r));q=np.repeat(W,m,axis=1)
        w[:,z]=q
        var+=(q*q).sum(1)[:,None]*X[z].var(axis=0,ddof=1)
        parts.append([z,q])
    return w,parts,np.sqrt(var)
def two(v):
    return np.where(v[0]*v[1]>0,np.minimum(np.abs(v[0]),np.abs(v[1])),0.)
def tail(x,y):return (1+len(x)-np.searchsorted(np.sort(x),y-1e-8))/(1+len(x))
def run(d,spec,n):
    a=loadsum(d);mask=np.isin(a['group'],['WWOX','control'])
    assert mask.sum()==530
    genes,raw=matrix(d,mask)
    X=np.ascontiguousarray(raw*1e6/a['UMI'][mask,None])
    blocks=strat(a,mask,cuts(a)[spec])
    w,parts,sd=setup(X,blocks)
    good=np.all(sd>1e-9,axis=0)
    X=np.ascontiguousarray(X[:,good]);genes=genes[good];sd=sd[:,good]
    effect=w@X;z=effect/sd
    u=two(z);p=abs(z[2])
    ns=[sum(len(x[i])for x in blocks)for i in range(3)]
    print(spec,*ns,len(blocks),len(u),flush=True)
    tag=d/'tian'/('all_'+spec);tag.mkdir(exist_ok=True)
    seed={'lane':240314,'state':240315}[spec]
    config=hashlib.sha256(X.tobytes()+w.tobytes()+sd.tobytes()).hexdigest()
    hi=[];counts=np.zeros((2,len(u)),int);cal=[];observed=np.r_[u.max(),p.max()]
    for base in range(0,n,8192):
        m=min(8192,n-base)
        f=tag/f'{seed}_{base}_{m}.npz'
        if not f.exists():
            rng=np.random.default_rng(seed+base*2)
            totals=np.zeros_like(counts);hist=[];sm=np.zeros(3);sv=np.zeros(3)
            for k in range(0,m,256):
                h=min(256,m-k)
                ww=np.zeros((3,h,len(X)))
                for sel,q in parts:
                    idx=rng.random((h,len(sel))).argsort(axis=1)
                    ww[:,:,sel]=q[:,idx]
                b=(ww.reshape(-1,len(X))@X).reshape(3,h,-1)/sd[:,None,:]
                d1=two(b);d2=abs(b[2])
                totals[0]+=(d1>=u[None,:]-1e-8).sum(0)
                totals[1]+=(d2>=p[None,:]-1e-8).sum(0)
                hist.append(np.column_stack([d1.max(1),d2.max(1)]))
                sm+=b.mean(axis=(1,2))*h;sv+=np.square(b).mean(axis=(1,2))*h
            path=f.with_suffix('.partial.npz')
            np.savez(path,hist=np.vstack(hist),counts=totals,sm=sm/m,sv=sv/m,config=config)
            path.replace(f)
        with np.load(f)as q:
            assert q['config']==config
            hi.append(q['hist']);counts+=q['counts']
            cal.append([spec,base,m,*q['sm'],*q['sv'],*(q['hist']>=observed-1e-8).sum(0)])
        print(spec,base+m,*cal[-1][-2:],flush=True)
    full=np.vstack(hi)
    adj=np.stack([tail(full[:,0],u),tail(full[:,1],p)])
    keep=set(measures(a))
    sel=np.array([(g in keep or np.sum(u>u[i])<30 and u[i]>0 or np.sum(p>p[i])<30)for i,g in enumerate(genes)])
    ii=np.flatnonzero(sel)
    write('tian_all_'+spec,'feature detect i3_delta i4_delta pooled_delta z3 z4 zpool concord tail_both tail_pooled max_both max_pooled',[(genes[i],(X[:,i]>0).sum(),*effect[:,i],*z[:,i],u[i],*((counts[:,i]+1)/(n+1)),*adj[:,i])for i in ii])
    write('tian_max_'+spec,'mode bins i3 i4 control features draws above_zero both05 pooled05 best_both best_pool floor_both floor_pool q95_both q95_pooled',[[spec,len(blocks),*ns,len(u),n,(u>0).sum(),*(adj<=.05).sum(1),genes[u.argmax()],genes[p.argmax()],*adj.min(1),*np.quantile(full,.95,axis=0)]])
    write('tian_cal_'+spec,'mode first n mean3 mean4 mean_pool second3 second4 second_pool ge_both ge_pool',cal)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]))
