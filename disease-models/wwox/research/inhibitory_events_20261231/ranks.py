"""Count discrimination and direction transfer. Same archive as spikes.py."""
import numpy as np
from describe import *
def roc(x,y):
 # each row contains counts from one unit
 if not np.issubdtype(x.dtype,np.integer) or not np.issubdtype(y.dtype,np.integer):raise TypeError
 assert min(x.min(),y.min())>=0
 size=int(max(x.max(),y.max()))+1
 def hist(q):return np.array([np.bincount(v,minlength=size)for v in q])/q.shape[1]
 a=hist(x);b=hist(y)
 return (a*(b.cumsum(axis=1)-.5*b)).sum(axis=1)
def check():
 from scipy.stats import rankdata
 g=np.random.default_rng(411)
 for nx,ny in [(7,9),(10,10),(25,23)]:
    x=g.poisson(.5,(8,nx));y=g.poisson(.6,(8,ny))
    r=rankdata(np.c_[x,y],axis=1)
    assert np.allclose((r[:,:nx].sum(axis=1)-nx*(nx+1)/2)/(nx*ny),roc(x,y))
    z=x.clip(max=1);w=y.clip(max=1)
    assert np.allclose(roc(z,w),.5*(1+z.mean(axis=1)-w.mean(axis=1)))
def score_row(row,path):
 with np.load(path)as z:
    for area in areas:
        c=z[area]
        i=z['idx']
        for j,block in enumerate(blocks):
            d=dict(zip(labels,c[:,j].transpose(1,0,2)))
            for a,b in [('R','O'),('O','BO'),('G','N'),('BR','BO'),('R','BR')]:
                x=d[a];y=d[b]
                auc=roc(x,y);s=roc(x.clip(max=1),y.clip(max=1))
                assert np.allclose(2*s-1,(x>0).mean(axis=-1)-(y>0).mean(axis=-1))
                res=dict(file=row['file'],mouse=row['mouse'],first=row['first'],area=area,block=block,contrast=a+'-'+b,count=np.mean(auc),binary=np.mean(s),naive=np.mean(.5+abs(auc-.5)),below=int((auc<.5-1e-10).sum()))
                for lab,mask in [('clock',(i[:,0]<2400).astype(int)),('minute',((i[:,0]//80)%2).astype(int))]:
                    # Each pair contributes only if both slots belong to the same fold.
                    cmp=(i[:,1]<2400).astype(int) if lab=='clock' else (i[:,1]//80)%2
                    tr=[(mask==f)&(cmp==f) for f in [0,1]]
                    res[lab+'_n']=int(min(t.sum() for t in tr))
                    if res[lab+'_n']>=8:
                        v,w=[roc(x[:,t],y[:,t])-.5 for t in tr]
                        res[lab]=.5+np.mean((np.sign(v)*w+np.sign(w)*v)/2)
                        res[lab+'_raw']=.5+np.mean((v+w)/2)
                    else:res[lab]=res[lab+'_raw']=''
                yield {k:round(float(v),8) if isinstance(v,np.floating) else v for k,v in res.items()}
def run(folder):
 check();out=[]
 for r in roster():
    f=root/('slots_'+r['file']+'.npz')
    if f.exists():out.extend(score_row(r,f))
 dump(folder/'ranks.tsv',out)
if __name__=='__main__':run(Path(sys.argv[1]))
