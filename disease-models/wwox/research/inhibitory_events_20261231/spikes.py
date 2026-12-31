"""Event probability by matched opportunities. No claim of independent stimulus replicates."""
from slots import *
areas=['VISp','CA1']
blocks=['active','replay']
labels=['R','O','BR','BO','G','N','BG','BN','PR','PO']
def design(z,history=2,dist=None):
 k,p,m=pairs(z,history,dist)
 x=p[:,0];y=p[:,1];n=len(x)
 t=z['start_time']
 v=np.array([y,x,y,x,x+1,y+1,x+1,y+1,y-1,x-1])
 times=t[np.array([v,v+k])]
 offset=np.array([0,0,-200,-200,0,0,-200,-200,0,0])[None,:,None]
 return times+offset/1000.,p
def panels(z,times,reg,win=(30,130),cells=range(8)):
 lo,hi=(times+q/1000 for q in win);counts=[];lags=[]
 for j in cells:
    a=z[reg+str(j)]
    il,ir=a.searchsorted(lo),a.searchsorted(hi)
    counts.append(ir-il)
    lags.append(np.where(ir-il>0,1000*(a[np.minimum(il,len(a)-1)]-times),np.nan))
 return np.array(counts),np.array(lags)
def collect(row,z,history=2,dist=None,win=(30,130),save=None):
 times,p=design(z,history,dist)
 if not len(p):return
 data={}
 for reg in areas:
    counts,lags=panels(z,times,reg,win=win)
    data[reg]=counts.astype('i2')
    data[reg+'_lag']=lags.astype('f')
    for b,block in enumerate(blocks):
        for j,label in enumerate(labels):
            c=counts[:,b,j,:];l=lags[:,b,j,:];hits=int((c>0).sum())
            assert np.isfinite(l).sum()==hits and ((l[~np.isnan(l)]>=win[0]-1e-6)&(l[~np.isnan(l)]<win[1]+1e-6)).all()
            yield dict(file=row['file'],mouse=row['mouse'],first=row['first'],area=reg,block=block,slot=label,pairs=c.shape[-1],slots=c.size,hits=hits,spikes=int(c.sum()),p=round(hits/c.size,8),mean=round(c.mean(),8),latency=round(float(np.nanmedian(l)),5) if hits else '')
 if save:np.savez(save,**data,idx=p)
def process(folder):
 trials=[];meta=[]
 for row in roster():
    f=root/(row['file']+'.npz')
    if not f.exists():continue
    with np.load(f) as z:
        meta.append(stats(row,z))
        trials.extend(collect(row,z,save=root/('slots_'+f.name)))
 dump(folder/'slots.tsv',meta)
 dump(folder/'trials.tsv',trials)
if __name__=='__main__':process(Path(sys.argv[1]))
