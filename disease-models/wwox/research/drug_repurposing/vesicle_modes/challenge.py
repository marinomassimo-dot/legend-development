"""Known-parameter holdout comparison. Entirely synthetic, no inference on the movie's treatment."""
from known import *
labels=['ref','OFF','ON','rise','height','decay','dual']
features='return60 return30 return120 eligible high repeat area plateau floor rise fall sd lag3 lag12 lag45 lag90'.split()
def describe(x,batch):
    n=len(x)//batch
    def avg(a):return a.reshape(n,batch).mean(1)
    s=nd.uniform_filter1d(x,5,axis=1);y=cross(s,4)
    vals=[]
    for h in [20,10,40]:
        a,b=resolve(y,h)
        vals.append((avg(b)*batch+.5)/(avg(a)*batch+1))
    v=s[:,1:]-s[:,:-1];z=s-s.mean(1)[:,None]
    vals.extend(avg(q)for q in (resolve(y,20)[0],y[0]>0,y[0]>1,s.mean(1),np.quantile(s,.95,axis=1),np.quantile(s,.05,axis=1),np.quantile(v,.975,axis=1),np.quantile(v,.025,axis=1),s.std(1)))
    for lag in (1,4,15,30):
        vals.append(avg(np.mean(z[:,lag:]*z[:,:-lag],axis=1)/(np.mean(z*z,axis=1)+1e-8)))
    return np.stack(vals,axis=1)
def sample(d,p,N):
    pool=field(d);leaks=[10**x for name,x,f in data(p)]
    out=[];folder=d/'known';folder.mkdir(exist_ok=True)
    for i,phase in enumerate(['train','test','drift','mixed']):
        for j,mode in enumerate(labels if i<3 else ['mixed','masked']):
            f=folder/f'{phase}_{mode}_{N}.npy'
            if not f.exists():
                seed=84846+i*13004+j*1691
                rng=np.random.default_rng(seed)
                collected=[]
                for b in range(0,N,16):
                    num=min(16,N-b)
                    y=rng.uniform(size=(num,1))
                    amp=np.exp(rng.uniform(np.log(4.5),np.log(11),size=(num,1))+.22*rng.standard_normal((num,32)))
                    rise=np.exp(rng.uniform(np.log(3),np.log(21),size=(num,1))+.20*rng.standard_normal((num,32)))
                    args=arms[mode].copy()
                    if i==2:
                        amp*=.8;rise*=1.35;args['leak_scale']=1.4
                    x=generate(rng,num*32,pool,leaks,amp.reshape(-1,1),rise.ravel(),**args)[0]
                    if i==2:x-=np.linspace(0,.6,x.shape[1])
                    collected.append(describe(x,32))
                mat=np.vstack(collected)
                np.save(f,mat)
            m=np.load(f);assert m.shape==(N,len(features))
            out.append((phase,mode,mode in ('OFF','masked'),m))
            print(phase,mode,m.shape,flush=True)
    return out
def analyze(v):
    rows=[];metrics=[];centers=[]
    for label,q in [('time',1),('opportunity',6),('trace',len(features))]:
        use=[a[:,:q]for t,m,k,a in v if t=='train']
        allx=np.vstack(use);sd=allx.std(0);mu=allx.mean(0)
        ref=[(x-mu)/sd for x in use];means=np.stack([x.mean(0)for x in ref])
        S=np.mean([np.atleast_2d(np.cov(x.T))for x in ref],0)
        inv=np.linalg.inv(S+.07*np.eye(q))
        weights=inv@means.T;bias=-.5*np.diag(means@weights)
        def pred(x):
            z=(x[:,:q]-mu)/sd@weights+bias
            u=np.exp(z-z.max(1,keepdims=True));return u/u.sum(1,keepdims=True)
        clear=np.quantile(np.hstack([pred(x)[:,1]for j,x in enumerate(use)if j!=1]),.95)
        for t in ('train','test','drift','mixed'):
            tot=[]
            for ph,m,k,x in v:
                if ph!=t:continue
                pr=pred(x);b=pr[:,1];y=np.argmax(pr,1)
                rows.append([label,t,m,int(k),len(b),b.mean(),np.mean((b-int(k))**2),np.sum(b>=.5),clear,np.sum(b>=clear),*(np.sum(y==i)for i in range(len(labels)))])
                tot.append([np.column_stack([b,np.full(len(b),int(k))])])
                if label=='trace':centers.append([t,m,len(b),*x.mean(0)])
            scores=np.vstack([u[0]for u in tot]);a,s=scores.T
            from scipy.stats import rankdata
            true=s==1;np1=true.sum();np0=len(a)-np1
            auc=(rankdata(a)[true].sum()-np1*(np1+1)/2)/(np0*np1)
            metrics.append([label,t,len(a),np1,np.mean((a-s)**2),np.mean((s-1/7)**2),auc,(a[true]>=.5).mean(),(a[~true]>=.5).mean(),(a[true]>=clear).mean(),(a[~true]>=clear).mean()])
    write('challenge','readout phase mode faster ensembles mean_p Brier calls cutoff calls95 '+' '.join(labels),rows)
    write('challenge_summary','readout phase n positives Brier flat_1of7 AUC sensitivity FPR sensitivity95 FPR95',metrics)
    write('challenge_centers','phase mode n '+' '.join(features),centers)
if __name__=='__main__':analyze(sample(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])))
