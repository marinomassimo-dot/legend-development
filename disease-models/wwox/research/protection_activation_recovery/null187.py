"""Calibrate directed kinase/channel departures separately for all cortical SST and PV.
Public mouse research only. Run after stand187.py. Caches are resumable per run.
Counts are empirical descriptors conditional on assumed exchangeability.
"""
from stand187 import *
from concurrent.futures import ProcessPoolExecutor
def permute(args):
    j,ctrl,case,ix,w,s,a,values,observed_fold=args
    rng=np.random.default_rng([187,case,j,ctrl])
    # Permute the target within the same stratum against one control type.
    # Retain the other arm. Each source and stratum keeps its original counts.
    fixed=w[a==3-ctrl]@values[a==3-ctrl]
    strata=[]
    for h in np.unique(s):
        sub=(s==h)&((a==0)|(a==ctrl))
        y=values[sub]
        n=sum(sub&(a==0))
        c=w[(s==h)&(a==ctrl)][0]
        t=w[(s==h)&(a==0)][0]
        assert n and n<len(y)
        strata.append((y,n,t,c))
    ref=observed_fold[5]
    second=observed_fold[6]
    pos=0
    pieces=[]
    for end in (10000,100000):
        while pos<end:
            r=min(500,end-pos)
            tx=np.zeros((r,5))
            cx=tx.copy()+fixed
            for y,n,t,c in strata:
                h=len(y)
                if n==1:z=y[rng.integers(h,size=r)]
                else:
                    idx=np.argpartition(rng.random((r,h)),n-1,axis=1)[:,:n]
                    z=y[idx].sum(1)
                tx+=t*z
                cx+=c*(y.sum(0)-z)
            with np.errstate(divide='ignore',invalid='ignore'):
                f=2*tx/cx
                k=f[:,1]/f[:,2]
                h=f[:,3:5].min(1)
            pieces.append(np.c_[k,h,f[:,0]])
            pos+=r
        y=np.concatenate(pieces)
        valid=np.isfinite(y[:,:2]).all(1)&(y[:,:2]>0).all(1)
        k,h,w0=y[valid].T
        joint=(k<=ref)&(h>=second)
        # Refine the smallest tails so that ranks do not depend on a single draw.
        if joint.sum()>30 and (k<=ref).sum()>30:break
    return [case,j,ctrl,pos,len(k),np.sum(k<=ref),np.sum(h>=second),sum(joint),np.sum(w0<=observed_fold[0]),
            np.quantile(k,.025),np.quantile(k,.975),np.quantile(h,.025),np.quantile(h,.975)]
def run(cache,out,tmp):
    start=time.monotonic()
    names,tag,d,meta,gu,cat,v,lit=study(cache)
    target=names.index('Wwox')
    token=hashlib.sha256(Path(__file__).read_bytes()+b''.join((HERE/f).read_bytes() for f in ('stand187.py','match185.py','pool184.sha256'))).hexdigest()[:16]
    control=np.flatnonzero(tag<4)
    header='case id comparator draws valid kinase_le channel_ge joint wwox_le q025_k q975_k q025_h q975_h'
    batch=40
    table=[];jobs=[]
    with ProcessPoolExecutor(max_workers=2) as ex:
        for case,mask in enumerate([~cat,cat]):
            for first in range(4,len(names),batch):
                file=tmp/('draw187-'+token+'-'+str(case)+'-'+str(first)+'.tsv')
                jobs=[]
                for j in range(first,min(len(names),first+batch)):
                    use=np.r_[np.flatnonzero(tag==j),control]
                    p=population(j,use,tag,d,meta,mask,5)
                    q=subset(p,np.ones(len(p[0]),bool))
                    if q is None or len(set(q[-1]))<12:continue
                    ix,w,s,a,src=q
                    _,f=observed(q,v)
                    z=calc(f)
                    if not np.isfinite(z).all() or not (z>0).all():continue
                    table.append([case,j,len(set(src)),sum(a==0),*z])
                    if not file.exists():
                        for ctrl in [1,2]:jobs.append((j,ctrl,case,ix,w,s,a,v[ix,:5],z))
                if not file.exists():
                    scratch=file.with_suffix('.partial')
                    save(scratch,header,list(ex.map(permute,jobs)))
                    scratch.replace(file)
                if (first-4)%200==0:print(case,first,len(table),round(time.monotonic()-start,1),flush=True)
    records=np.concatenate([np.loadtxt(f,skiprows=1,ndmin=2) for f in sorted(tmp.glob('draw187-'+token+'-*.tsv'))])
    assert len(records)==len(table)*2
    data=np.array(table)
    np.savez_compressed(tmp/'calibrated187.npz',data=data,records=records,target=target)
    rows=[]
    for case,label in enumerate(['SST','PV']):
        a=data[data[:,0]==case]
        order=np.argsort(a[:,1]);a=a[order]
        i,=np.flatnonzero(a[:,1]==target)
        n=a[i,2:4]
        near=((a[:,2:4]>=.75*n)&(a[:,2:4]<=1.25*n)).all(1)
        rs=[]
        for ctrl in [1,2]:
            r=records[(records[:,0]==case)&(records[:,2]==ctrl)]
            r=r[np.argsort(r[:,1])]
            assert np.array_equal(a[:,1],r[:,1])
            rs.append((r[:,5:9]+1)/(r[:,4:5]+1))
        z=np.stack(rs)
        for ctrl,w in zip(['non','safe','larger'],[*rs,z.max(0)]):
            for lab,sel in [('all',a[:,1]!=target),('near',near&(a[:,1]!=target))]:
                for k,metric in enumerate(['kinase_low','both_high','joint','wwox_low']):
                    ref=w[i,k]
                    vals=w[sel,k]
                    rows.append([label,ctrl,lab,metric,*map(int,n),ref,len(vals),sum(vals<=ref),*np.quantile(vals,[.025,.5,.975])])
    save(out/'calibrated187.tsv','class comparator condition metric mice cells tail backgrounds at_most q025 median q975',rows)
    save(out/'resampling187.tsv',header.replace(' id ',' '),[list(np.delete(r,1)) for r in records[records[:,1]==target]])
    print('complete',len(table),int(records[:,3].sum()),round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
