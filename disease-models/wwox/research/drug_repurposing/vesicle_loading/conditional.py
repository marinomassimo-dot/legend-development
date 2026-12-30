"""Fit at the level of each connection. Hold out entire delay conditions for testing."""
from recovery import *
def tryall(dt):
    for k,X,T in grids(dt):
        yield k,X,T
        if k=='fast':
            for h in np.arange(1,20)/20:
                q=T.copy()
                q[:,-1]=h
                yield 'stable',X*(1-h)+h,q
def calc(src,path):
    start=time.monotonic()
    path=path/'conditional';path.mkdir(exist_ok=True)
    for k,(meta,dt,store,prefix) in enumerate(samples(src,paired=True)):
        for held in [(1,2,3)]+[(r,) for r in range(5)]:
            fn=path/(str(k)+'_'+''.join(map(str,held))+'.tsv')
            if fn.exists():continue
            y=store.reshape(-1,5,12)
            use=[j for j in range(5) if j not in held]
            train=np.c_[y[:,use,:8].mean(1),y[:,use,8:].reshape(len(y),-1)]
            test=y[:,held,8:].reshape(len(y),-1)
            cols=np.r_[0:8,np.array([np.arange(8+4*j,12+4*j) for j in use]).ravel()]
            target=np.array([np.arange(8+4*j,12+4*j) for j in held]).ravel()
            scores={}
            for name,X,T in tryall(dt):
                norm=np.linalg.norm(X[:,cols],axis=1)
                M=np.ascontiguousarray(X[:,cols]/norm[:,None])
                co=[];js=[]
                for b in range(0,len(y),32):
                    val=train[b:b+32]@M.T
                    j=np.argmax(val,axis=1)
                    co.extend(np.maximum(0,val[np.arange(len(j)),j]))
                    js.extend(j)
                co=np.array(co);f=co/norm[js]
                err=test-f[:,None]*X[js][:,target]
                tr=train-f[:,None]*X[js][:,cols]
                a=np.c_[co,np.mean(err**2,1),np.mean(err[:,::4]**2,1),np.mean(tr**2,1),f,T[js]]
                if name in scores:
                    improve=co>scores[name][:,0]
                    scores[name][improve]=a[improve]
                else:scores[name]=a
            rows=[]
            for name,a in scores.items():
                for j,v in enumerate(a):
                    rows.append([j//3,prefix[j//3],j%3,name,*v[1:]])
            save(fn,'pair prefix metric model test2 first2 train2 scale fast p_fast slow p_slow share',rows)
            print(k,held,len(y),round(time.monotonic()-start,1),flush=True)
def summary(path):
    means=[];contrasts=[];audit=[]
    path=path/'conditional'
    for k in range(4):
        for split,block in [('inner',['123']),('rotate',list('01234'))]:
            cube=defaultdict(list)
            for letter in block:
                p=path/f'{k}_{letter}.tsv';audit.append([p.name,digest(p)])
                for r in csv.DictReader(open(p),delimiter='\t'):
                    v=[float(r[g]) for g in ['test2','first2','train2','scale','share']]
                    cube[r['metric'],r['model'],int(r['prefix']),int(r['pair'])].append(v)
            obs=defaultdict(lambda:defaultdict(list))
            for (method,model,pairgroup,pair),a in cube.items():
                assert len(a)==len(block)
                y=np.mean(a,axis=0);y[:3]=np.sqrt(y[:3])
                obs[method,model][pairgroup].append(y)
            for j,metric in enumerate(['response','fit','corrected']):
                out={}
                for model in ['fast','slow','blend','stable']:
                    by=obs[str(j),model]
                    x=np.array([np.mean(by[c],axis=0) for c in sorted(by)])
                    key=['PV-ex' if k<2 else 'PV-in',125 if k%2==0 else 250,split,metric,len(x),sum(map(len,by.values()))]
                    means.append([*key,model,*x.mean(0)])
                    out[model]=x[:,0]
                for a,b in [('blend','fast'),('blend','stable'),('slow','fast')]:
                    d=out[a]-out[b];omit=(d.sum()-d)/(len(d)-1)
                    contrasts.append([*key,a,b,d.mean(),np.median(d),sum(d<0),min(omit),max(omit)])
    key='population first_delay split estimator prefixes pairs '
    save('conditional.tsv',key+'model test first_return train scale share',means)
    save('conditional_delta.tsv',key+'model other delta median lower loo_min loo_max',contrasts)
    save('conditional_audit.tsv','block sha256',audit)
if __name__=='__main__':
    cache=Path(sys.argv[2]);calc(Path(sys.argv[1]),cache);summary(cache)
