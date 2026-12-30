"""Public Allen mouse records. Run definition311.py CACHE MEDIUM OUT as in stamp311.py."""
from stamp311 import classify,Path,np,sys,dump,baseline,linear_sum_assignment

def allocation(v,w,mode):
    u,t,x=v;z,s,y=w
    if min(len(t),len(s))<2:return
    q=s[None,:]-t[:,None]
    cost=[abs(q)/120.,abs(u[:,11,None]-z[None,:,11])/3.,abs(np.log2(u[:,10,None])-np.log2(z[None,:,10]))]
    if mode=='amp':
        scale=max(.1,np.median(abs(np.r_[u[:,0],z[:,0]]))*.5)
        cost.extend(abs(u[:,k,None]-z[None,:,k])/scale for k in (0,1))
    ok=(np.max(cost,axis=0)<=1.)&(q!=0)
    a,b=linear_sum_assignment(np.where(ok,np.sum(cost,axis=0),1+len(cost)*(len(t)+len(s))))
    take=ok[a,b];a=a[take];b=b[take]
    if len(a)<2:return
    sign=q[a,b]>0
    return y[b]-x[a],sign

def select(p,complete):
    data={}
    for k,(v,s)in p.items():
        b=np.ones(len(s),bool)
        if complete:b&=np.isfinite(v[:,:9]).all(1)
        if not (b&s).any() or not (b&~s).any():continue
        data[k]=(v[b],s[b])
    return data

def balanced(z,h):
    return (np.mean(z[h],axis=0)+np.mean(z[~h],axis=0))*.5

def measure(q,medium,out):
    r=classify(q,medium,out)
    results=[];bound=[]
    for lab in sorted({k[0]for k in r}):
        bags={}
        for m in ['base','amp']:
            p={}
            for k,sub in r.items():
                if k[0]!=lab or set(sub)!={250,4000}:continue
                z=allocation(sub[250],sub[4000],m)
                if z is not None:p[k]=z
            for complete in (0,1):bags[m,complete]=select(p,complete)
        for complete in (0,1):
            both=set(bags['base',complete])&set(bags['amp',complete])
            for mode in ('base','amp'):
                br=bags[mode,complete]
                for overlap in (0,1):
                    units=sorted(both if overlap else br)
                    if not units:continue
                    a=np.stack([balanced(*br[k]) for k in units])
                    if lab=='pvalb_E'and not complete and not overlap:
                        n=23 if mode=='base' else 25
                        baseline('late slope',np.median(a[:,0]),-.0333333 if mode=='base'else -.0166667,
                                 axes=[('connection',len(a))],reference_axes=[('connection',n)],settings=mode,reference_settings=mode,atol=1.e-7)
                        assert np.isclose(np.median(a[:,9]),-.0027149 if mode=='base'else .0531085,atol=1.e-7)
                    prefix=[lab,mode,complete,overlap,len(units),len(set(k[1]for k in units)),sum(len(br[k][1])for k in units)]
                    for j,clock in enumerate(('slope','onset','peak') if complete else ('slope',)):
                        prior=a[:,j+6];d=a[:,j];y=a[:,9]
                        results.append([*prefix,clock,np.median(d),np.median(prior),np.median(d-prior),np.median(y),np.median(a[:,11]),
                            sum(d<0),sum(y>0),sum((d<0)&(y>0)),sum((d-prior)<0),sum(np.all(a[:,:3]<0,axis=1))if complete else np.nan])
                        for tol in (0,.01,.02,.05,.1):
                            # Tolerance on a contrast. Deliberately robust to ties.
                            early=d<(-tol-1e-10);late=d>(tol+1e-10)
                            bound.append([*prefix,clock,tol,early.sum(),late.sum(),len(d)-sum(early|late),
                                       sum(early&(y>0)),sum(early&(y>.05)),sum(early&(y<-.05))])
    prefix='path recipe complete overlap connections slices contrasts clock '
    dump(out/'definition311.tsv',prefix+'late_ms pre_ms late_minus_pre_ms amplitude_mV first_mV faster larger both net_faster all_clocks_faster',results)
    dump(out/'bounds311.tsv',prefix+'tolerance_ms faster slower unclear faster_and_larger plus_50uV minus_50uV',bound)
if __name__=='__main__':measure(*map(Path,sys.argv[1:]))
