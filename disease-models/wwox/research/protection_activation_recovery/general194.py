"""Scope of an early-cortex signature on additional RNA event families.
python3 general194.py IG1_CACHE 193_SCRATCH OUTPUT. Requires dpanel193.py first.
"""
from dpanel193 import *
from itertools import combinations
from collections import Counter
import math
rows=read('ig1_paths.tsv')
genes=np.array([r['gene'] for r in rows])
ids=np.array([r['event'] for r in rows])
off=~np.isin(genes,['Nptn','Gabrg2','Kcnc1','Grin1'])
total=Counter(genes)
single=np.array([total[g]==1 for g in genes])
models={'S_CTX':(2,[0,1,2,3],[4,5,6]),'S_HIP':(1,[0,1],[2,3,4]),'N_HIP':(1,[5,6],[7,8]),'KO_HIP':(1,[11,12,13],[9,10])}
def fraction(a,b):
    return np.divide(a,a+b,out=np.full(a.shape,np.nan),where=a+b>0)
def static(scratch,which):
    z=np.load(scratch/('junctions193_'+which+'.npz'))
    assert np.array_equal(ids,z['events'])
    return z['labels'],z['junctions'].astype(float)
def reference(scratch,a,b):
    meta,x=static(scratch,'age')
    keep=lambda k:x[:,:,meta[:,0]==k]
    def f(v):
        l,r,s=v.transpose(1,0,2)
        return np.stack([fraction(i,s)for i in [l,r,(l+r)/2]],1),(l+r)/2+s
    early,ne=f(keep(a))
    late,nl=f(keep(b))
    d=early.mean(-1)-late.mean(-1)
    target=d[:,2]
    all_pairs=(early[:,2,:,None]-late[:,2,None,:])
    good=(np.sign(d[:,:2])==np.sign(target[:,None])).all(1)&(np.sign(all_pairs)==np.sign(target[:,None,None])).all((1,2))
    return target,good,np.minimum(ne.min(1),nl.min(1))
def source(cache):
    coding=set();allids={t for r in rows for k in ('in_ids','skip_ids')for t in r[k].split(',')}
    with gzip.open(cache/'gtf.gz','rt')as f:
        for l in f:
            if '\ttranscript\t' in l and 'transcript_biotype "protein_coding"' in l:
                t=l.split('transcript_id "')[1].split('"')[0]
                if t in allids:coding.add(t)
    for num in (2,1):
        with gzip.open(next(cache.glob('GSE15868'+str(num)+'*TPM*gz')),'rt')as f:
            rd=csv.reader(f,delimiter='\t')
            names=next(rd)[3:]
            counts={r[0].split('.')[0]:np.array(r[3:],float) for r in rd if r[0].split('.')[0] in allids}
        for mode,allowed in [('coding',coding),('all',allids)]:
            def mass(r,k):
                return sum((counts[t] for t in r[k].split(',') if t in counts and t in allowed),np.zeros(len(names)))
            a,b=[np.stack([mass(r,k)for r in rows])for k in ('in_ids','skip_ids')]
            for model,(nn,ctrl,loss) in models.items():
                if nn!=num:continue
                ix=ctrl+loss
                assert all(('Ctrl' in names[i] or 'WT' in names[i]) for i in ctrl) and all('KO' in names[i] for i in loss)
                x,y=a[:,ix],b[:,ix]
                d=np.where((x.sum(1)>0)&(y.sum(1)>0),(x+y).min(1),0)
                yield model,mode,np.array(names)[ix],len(ctrl),fraction(x,y),d
def diffmat(n,m):
    q=np.arange(n)
    group=q>=m
    def w(control,loss):
        return loss/loss.sum()-control/control.sum()
    loo=[w((q!=i)&~group,(q!=i)&group) for i in q]
    perms=[np.isin(q,j) for j in combinations(q,n-m)]
    weights=np.stack([w(~group,group),*loo,*[w(~p,p) for p in perms]])
    return weights
def collapse(a,sel):
    names,ix,freq=np.unique(genes[sel],return_inverse=True,return_counts=True)
    b=a[sel]
    z=np.empty((len(names),b.shape[1]))
    z[ix]=b
    for i in np.flatnonzero(freq>1):z[i]=np.median(b[ix==i],0)
    return z
def record(tag,v,sel,n):
    if not sel.any():return
    z=collapse(v,sel)
    m=np.median(z,axis=0)
    return [*tag,sum(sel),len(z),sum(z[:,0]>0),m[0],np.min(m[1:n+1]),np.max(m[1:n+1]),np.sum(m[n+1:]>=m[0]-1e-10),len(m)-n-1],m[n+1:]
def save(f,name,cols,rr):
    def val(v):
        if not isinstance(v,(float,np.floating)):return v
        return round(float(v),7) if math.isfinite(v) else 'NA'
    write_table(f/(name+'194.tsv'),cols,[[val(x)for x in r]for r in rr])
def run(cache,scratch,out):
    check(cache,'ig1.sha256')
    refs={(a,b):reference(scratch,a,b) for a,b in [('P7','P15'),('P15','P30'),('P4','P15')]}
    scores=[];report=[];cal=[];est=[];lout=[];events=[]
    for model,scope,labels,m,y,t in source(cache):
        n=len(labels)
        v=y@diffmat(n,m).T
        for (a,b),(target,good,reads) in refs.items():
            sing=single
            z=v*np.sign(target[:,None])
            primary=off&good&(reads>=20)&(t>=5)&(np.abs(target)>=.1)
            for name,subset in [('joint',primary),('rise',primary&(target<0)),('fall',primary&(target>0))]:
                if not subset.any():continue
                h=collapse(z,subset)
                s=np.median(h,axis=0)
                est.append([model,scope,a,b,name,int(sum(subset)),len(h),sum(h[:,0]>0),s[0],min(s[1:n+1]),max(s[1:n+1]),sum(s[n+1:]>=s[0]-1e-10),len(s[n+1:])])
                if model=='S_CTX' and a=='P7':
                    for r in np.flatnonzero(subset):
                        if name=='joint':
                            events.append([scope,genes[r],ids[r],t[r],reads[r],target[r],v[r,0],z[r,0],min(z[r,1:n+1]),max(z[r,1:n+1])])
                    for j,k in enumerate(labels):
                        lout.append([scope,name,k,s[j+1]])
            if model!='S_CTX' or a!='P7':continue
            for name,subset in [('primary',primary),('stable',off&(t>=5)&(reads>=20)&(np.abs(target)<.02)),('all',off&(t>=5)&(reads>=20))]:
                for j,k in enumerate(labels):
                    h=collapse((y[:,j]-np.median(np.delete(y,j,axis=1),axis=1))[:,None],subset).ravel()
                    med=np.median(np.abs(h))
                    peers=np.arange(n)
                    g=(peers<m)==(j<m)
                    ref=np.median(y[:,g&(peers!=j)],1)
                    gap=collapse((y[:,j]-ref)[:,None],subset).ravel()
                    cal.append([scope,name,k,len(h),med,np.mean(np.abs(h)),sum(abs(h)>.2),np.median(abs(gap)),np.mean(abs(gap)),sum(abs(gap)>.2)])
            fixed=[]
            for limit,mag,cov,form,direction in product([1,5,10],[.05,.10,.15,.20],[10,20,50],['one','any'],['joint','rise','fall']):
                keep=off&good&(np.abs(target)>=mag)&(reads>=cov)&(t>=limit)
                if form=='one':keep=keep&sing
                if direction=='rise':keep=keep&(target<0)
                if direction=='fall':keep=keep&(target>0)
                if len(np.unique(genes[keep]))<8:continue
                one,alts=record([scope,limit,mag,cov,form,direction],z,keep,n)
                scores.append(one)
                fixed.append([*one[0:6],one[9],*alts])
            mat=np.stack([np.asarray(r[6:])for r in fixed])
            # Maximum across settings for the same labels, preserving covariance.
            largest=mat.max(0)
            central=np.median(mat,0)
            for label,w in [('max',largest),('median',central)]:
                report.append([scope,label,len(fixed),sum(mat[:,0]>0),w[0],sum(w[1:]>=w[0]-1e-10),len(w)-1])
    tail=' events genes agree median omit_min omit_max ge total'
    save(out,'panel','model scope early late direction'+tail,est)
    save(out,'event','scope gene event min_tpm min_ref_count earlier_loss_axis loss_control signed omit_low omit_high',events)
    save(out,'sensitivity','scope min_tpm min_shift min_reads form direction'+tail,scores)
    save(out,'envelope','scope summary settings positive value ge total',report)
    save(out,'dispersion','scope subset library genes median_all mean_all large_all median_group mean_group large_group',cal)
    save(out,'leave','scope direction omitted median',lout)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
