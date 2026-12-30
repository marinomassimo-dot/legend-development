"""Fit overdrive and assay-depth checks. python3 grid266.py M1_CACHE OUT. See independent266.md.
No validation claims from the M1 sensitivity analyses. Same recordings as cycle 265.
"""
from verify265 import *
import gzip, re

def local(q):
    p=q/'pool266.npz'
    if not p.is_file():
        n='m1_patchseq_'
        m={r['Cell']:r for r in csv.DictReader(open(q/(n+'meta_data.csv')),delimiter='\t')}
        names={}
        for path in sorted(q.glob('data8*.json')):
            for x in json.loads(path.read_bytes())['results']:
                names[x['asset_id']]=x['path'].split('cell-')[-1].split('_icephys')[0].replace('-','_')
        r=[x for x in combined(q,q,'exon')[0]if x['group']=='Pvalb'and x['prep']=='room']
        ids=[names[x['asset']]for x in r]
        rows=[m[i]for i in ids]
        cache=dict(uid=[x['asset']for x in r],batch=[z['Sequencing batch']for z in rows],sex=[z['Mouse gender']for z in rows],
                   intr_reads=[int(z['Intron reads'])for z in rows],sample=[z['Sample']for z in rows])
        for kind in ('exon','intron'):
            mat=[];genes=[];lib=np.zeros(len(ids))
            with gzip.open(q/(n+kind+'_counts.csv.gz'),'rt')as f:
                labels=f.readline().strip().split(',')[1:]
                ix=np.array([labels.index(i)for i in ids])
                for line in f:
                    g,vs=line.rstrip().split(',',1)
                    x=np.fromstring(vs,sep=',',dtype=np.int64)[ix]
                    lib+=x;mat.append(x);genes.append(g)
            cache[kind]=np.array(mat).T
            cache[kind+'_genes']=genes
        np.savez_compressed(p,**cache)
    return dict(np.load(p))

def normalize(X):
    return np.log1p(1e6*X/X.sum(1,keepdims=True))

def dummies(a):
    return np.column_stack([a==k for k in sorted(set(a))]).astype(float)
def runmodels(x,c,z,y,ms,penalty=1):
    # Simultaneous solution for each one-feature extension, same train-only normalization.
    n=len(x);k=z.shape[1]
    obs=np.zeros(n);extra=np.zeros_like(z,dtype=float);slopes=[]
    for group in list(sorted(set(ms)))+[None]:
        train=ms!=group if group is not None else np.ones(n,bool)
        A=x-x[train].mean(0);sd=x[train].std(0)
        A/=np.where(sd<1e-8,1,sd)
        A=np.c_[A,c-c[train].mean(0)]
        Z=z-z[train].mean(0);sd=z[train].std(0)
        Z/=np.where(sd<1e-8,1,sd)
        mu=y[train].mean();Y=y-mu
        Xt=A[train];Zt=Z[train]
        inv=np.linalg.solve(Xt.T@Xt+penalty*np.eye(Xt.shape[1]),Xt.T)
        b=inv@Y[train];gam=inv@Zt
        w=Zt.T@(Y[train]-Xt@b)/(np.sum(Zt*Zt,0)+penalty-np.sum(gam*(Xt.T@Zt),0))
        slopes.append(w)
        obs[~train]=mu+A[~train]@b
        extra[~train]=obs[~train,None]+(Z[~train]-A[~train]@gam)*w
    mice,keys=np.unique(ms,return_inverse=True)
    wt=1/np.bincount(keys)[keys]/len(mice)
    def loss(a):return np.sum(wt[:,None]*(a-y[:,None])**2,0)
    mse=loss(obs[:,None])[0];mse1=loss(extra)
    deltas=(obs[:,None]-y[:,None])**2-(extra-y[:,None])**2
    unit=np.zeros((len(mice),k))
    np.add.at(unit,keys,deltas*wt[:,None]*len(mice))
    m=np.array(slopes)
    return np.column_stack([m[-1],m[:-1].min(0),m[:-1].max(0),np.repeat(mse,k),mse1,1-mse1/mse,(unit>0).sum(0)])
def controls(x,names,key='Kcnq5'):
    pos=x>0
    detection=pos.mean(0)
    intensity=x.sum(0)/np.maximum(pos.sum(0),1)
    center=names.index(key)
    keep=(detection>.05)&(detection<.95)
    A=np.c_[detection,intensity];scale=A[keep].std(0)
    d=np.linalg.norm((A-A[center])/scale,axis=1)
    return [i for i in np.argsort(d,kind='stable') if i!=center and keep[i] and names[i]not in glist][:200],A

def add(r,q):
    b=raw(r,q,'base')
    if not b or 'lat20'not in b:return {}
    t=json.loads((q/'positive'/(r['asset']+'.json')).read_text())['trace']
    I=b['I'];off=I-b['rheo']
    row=t[str(I+20)];b['pretrial']=row['pre']
    b['off']=off
    b['lag40']=None
    if str(I+40) in t and 0<=off<=20:
        vv=t[str(I+40)]['base'][1]
        if vv:b['lag40']=(np.log(vv)*(20-off)+np.log(b['lat20'])*off)/20
    b['gap']=np.nan
    i=I-20
    if str(i)in t:b['gap']=t[str(i)]['max']-t[str(i)]['pre']
    return b
def evaluate(q,out):
    pool=local(q)
    r=[x for x in combined(q,q,'exon')[0]if x['group']=='Pvalb'and x['prep']=='room']
    assert [a['asset']for a in r]==list(pool['uid'])
    names=list(pool['exon_genes'])
    X=normalize(pool['exon']);Y=normalize(pool['intron'])
    g=names.index('Kcnq5');h=list(pool['intron_genes']).index('Kcnq5')
    assert np.allclose(X[:,g],col(r,'Kcnq5'))
    comparable,A=controls(X,names)
    ex=X[:,g];it=Y[:,h];det=ex>0
    feats=['Kcnq5','detect','intron','Kcnq2','Kcna1','Gpx1','panel']
    Z=np.column_stack([ex,det,it]+[col(r,k)for k in feats[3:]]+[X[:,i] for i in comparable])
    tab=[];neg=[];poolstats=[]
    for colname in ['Kcnq5','reference_min','reference_max','reference_mean']:
        a=A[g] if colname=='Kcnq5' else getattr(np,colname[10:])(A[comparable],0)
        poolstats.append([colname,*a])
    rr=[add(t,q) for t in r]
    for mode in ('published','raw','offset','batch','matched40','detected','intron','with_peak','high'):
        keep=np.arange(len(r)) if mode=='published'else np.array([i for i,x in enumerate(rr)if x and x['bracket']and (mode!='matched40'or x['lag40']is not None)and(mode!='detected'or det[i])and(mode!='with_peak'or np.isfinite(x['gap']))and(mode!='high'or'lat100'in x)])
        rs=[(r if mode=='published'else rr)[i]for i in keep]
        z=Z[keep]
        f,k=features(rs,'passive')
        x,c=f[:,:k],f[:,k:]
        y=col(rs,'late'if mode=='published'else 'lat100' if mode=='high' else'lat20')
        if mode not in ('published','raw'):
            off=col(rs,'off');amp=col(rs,'I')
            x=np.c_[x,off,off**2,amp,amp**2,col(rs,'pretrial')]
        if mode in ('batch','detected','intron','matched40','high'):
            c=np.c_[c,dummies(pool['batch'][keep]),dummies(pool['sex'][keep])]
            x=np.c_[x,np.log1p(pool['intr_reads'][keep])]
        if mode=='with_peak':x=np.c_[x,col(rs,'gap')]
        if mode=='intron':x=np.c_[x,it[keep]]
        if mode=='matched40':y=col(rs,'lag40').astype(float)
        ms=col(rs,'mouse')
        results=runmodels(x,c,z,y,ms);base=results[0,5];ref=results[len(feats):,5]
        for j,key in enumerate(feats):
            if (mode=='detected'and key=='detect')or(mode=='intron'and key=='intron'):continue
            tab.append([mode,key,len(rs),len(set(ms)),*results[j]])
        if mode=='published':assert np.isclose(base,.0525393,atol=2e-6)
        neg.append([mode,len(keep),base,len(ref),sum(ref>=base),sum(ref>0),*np.quantile(ref,[.5,.9,.95,1])])
    dump(out/'grid266.tsv','mode feature n mice slope min_train max_train base_MSE candidate_MSE fractional_MSE_drop improved_mice',tab)
    dump(out/'reference266.tsv','mode n focal_gain matched at_least positive p50 p90 p95 max',neg)
    dump(out/'matching266.tsv','panel detection mean_positive_logCPM',poolstats)
if __name__=='__main__':evaluate(*map(Path,sys.argv[1:]))
