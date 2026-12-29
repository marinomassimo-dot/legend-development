"""Bounds for a fixed class-profile model. Run from repository root
python3 path/to/mix205.py IG1_CACHE OUTPUT
"""
from subunit204 import *
from profiles177 import reference,CELL
from itertools import product
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
pairs=[('Pcca','Pccb'),('Mccc1','Mccc2'),('Slc5a6','Hlcs')]
exclude={g.upper() for g in panel}
def envelope(d,r):
    assert min(d.ravel())>0 and min(r.ravel())>0
    a=np.sqrt(d[:,None,:]*r[None,:,:])
    b=np.sqrt(d[:,None,:,None]*r[None,:,None,:])
    s=((a[:,:,:,None]+a[:,:,None,:])/(b+b.transpose(0,1,3,2)))**2
    v=s.reshape(len(d),len(r),-1)
    return v.min(2),v.max(2),v.argmin(2),v.argmax(2)
def witness(d,r,index):
    i,j=divmod(index,len(r))
    s=np.sqrt(d[i]*r[i]);t=np.sqrt(d[j]*r[j])
    p=np.zeros_like(r);p[i]=t/(s+t);p[j]+=s/(s+t)
    val=p@(d*r)/(p@d)/(p@r)
    return val,CELL[i],CELL[j],p[i]
def slack(d,r):
    lo=[];hi=[]
    for i,j in product(range(len(r)),repeat=2):
        if i==j:continue
        for e in [0.25,4]:
            a,b=d[i]/d[j],e*r[i]/r[j]
            rv=((1+np.sqrt(a*b))/(np.sqrt(a)+np.sqrt(b)))**2
            lo.append(rv);hi.append(rv)
    return min([1]+lo),max([1]+hi)
def getmarker(raw,gs):
    pool=np.array([k not in exclude for k in gs])
    lowest=raw.min(2);peak=raw.max(2)
    s=lowest/(lowest+peak.sum(1,keepdims=True)-peak+1e-20)
    mark=[]
    for i in range(len(CELL)):
        eligible=pool&(lowest[:,i]>=5)&(s.argmax(1)==i)
        a=np.argsort(np.where(eligible,-s[:,i],1),kind='stable')[:24]
        assert eligible[a].all()
        mark.append(a)
    assert len(set(np.ravel(mark)))==168
    return np.array(mark),s
def profiles(genes,raw):
    def lookup(g):
        v=raw[genes.index(g.upper())]
        return np.stack([v.mean(1)]+[v[np.arange(7),list(x)]for x in product((0,1),repeat=7)])
    return {(a,b):lookup(a)/lookup(b) for a,b in pairs}
def run(ig,out):
    assert digest(out/'plan205.md')=='cf7787161556470fbc00f0233d44a8d3adbd71e3057a2e37b08ee71dbb503499'
    gh,x=reference()
    pro=profiles(gh,x)
    bounds=[];checkrows=[];markers=[];disp=[]
    for num,span,inf,_,ids,obs in load_ex(ig):
        for scope in ('complete','coding','all'):
            raw=defaultdict(lambda:np.zeros(len(ids)))
            for t,(_,_,v)in obs.items():
                g,typ,full=inf[t]
                if not span.get(g):continue
                if scope=='coding'and typ!='protein_coding':continue
                if scope=='complete'and not full:continue
                raw[g]+=v
            cnt=Counter(g.upper()for g in raw)
            for key,(n,c,m) in models.items():
                if n!=num:continue
                sel=c+m;w=diffmat(len(sel),len(c))[:len(sel)+1]
                y={g.upper():np.log2(t[sel])for g,t in raw.items()if cnt[g.upper()]==1 and min(t[sel])>0}
                ids_ref=[i for i,g in enumerate(gh)if g in y]
                g=[gh[i]for i in ids_ref]
                mark,s=getmarker(x[ids_ref],g)
                vals=np.array([y[k]for k in g])@w.T
                for j,cell in enumerate(CELL):
                    for k,i in enumerate(mark[j]):
                        markers.append([key,scope,cell,k+1,g[i],s[i,j],2**vals[i,0]])
                for run in range(4):
                    ref=mark if run==0 else mark[:,run-1::3]
                    mult=2**np.median(vals[ref],axis=1).T
                    for j,cell in enumerate(CELL):
                        q=2**np.quantile(vals[ref[j],0],[.1,.9])
                        disp.append([key,scope,run,cell,np.min(s[ref[j],j]),np.median(s[ref[j],j]),*q,mult[0,j],min(mult[1:,j]),max(mult[1:,j])])
                    for estimand in ('aggregate','log'):
                        # Nonnegative arithmetic means preserve linear RNA mixing.
                        # Use geometric contrasts only as a stress test.
                        if estimand=='aggregate':
                            t=2**np.stack([y[g[q]]for q in mark.ravel()]).reshape(7,24,len(sel))
                            def contrast(a):
                                return np.log2((a @ np.maximum(w,0).T)/(a @ np.maximum(-w,0).T))
                            v=contrast(t)
                            r=2**np.median(v if run==0 else v[:,run-1::3],axis=1).T
                        else:r=mult
                        for (a,b),d in pro.items():
                            if a.upper() not in y or b.upper() not in y:continue
                            f=lambda g:contrast(2**y[g.upper()]) if estimand=='aggregate' else w@y[g.upper()]
                            target=2**(f(a)-f(b))
                            left,right,lo,hi=envelope(d,r)
                            ll,hh=slack(d[0],r[0])
                            outside=(target[None,:]<left-1e-10)|(target[None,:]>right+1e-10)
                            primary=[key,scope,estimand,run,a,b]
                            bounds.append([*primary,target[0],left[0,0],right[0,0],ll,hh,left[1:,0].min(),right[1:,0].max(),outside[1:,0].sum(),len(sel),outside[0,1:].sum(),outside[1:,1:].sum(),128*len(sel)])
                            for i in range(len(sel)+1):
                                lower,c1,c2,wt=witness(d[0],r[i],lo[0,i])
                                upper,_,_,_=witness(d[0],r[i],hi[0,i])
                                assert np.allclose([lower,upper],[left[0,i],right[0,i]])
                                checkrows.append([*primary,i,target[i],lower,upper,c1,c2,wt,*r[i]])
    save(out,'signatures','model scope group rank gene specificity log_method_fold',markers)
    save(out,'spread','model scope split group spec_min spec_median p10 p90 log_method_fold drop_min drop_max',disp)
    save(out,'bounds','model scope method panel left right fold min max relaxed_min relaxed_max min_128 max_128 outside_128 n outside_loo joint_outside joint_total',bounds)
    save(out,'witnesses','model scope method panel left right omission fold min max class1 class2 denominator_weight1 '+' '.join(CELL),checkrows)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
