"""Source sensitivity of the P17 transporter set.
From repository root, python3 /path/to/profile201.py IG1_CACHE OUTPUT
"""
from glial201 import targets,save,countRNA,diffmat,Path,sys,np
from profiles177 import reference,CELL
from itertools import product
from collections import Counter

def run(cache,out):
    gs,x=reference()
    ids={g:i for i,g in enumerate(gs)}
    ref=[];data=[];var=[];nearest=[]
    for g in targets:
        if g not in ids:print('no map',g);continue
        row=x[ids[g]]
        ref.extend([[g,cell,*raw,np.mean(raw)] for cell,raw in zip(CELL,row)])
    for key,scope,m,sigs in countRNA(cache):
        cnt=Counter(g.upper()for g in sigs)
        y={g.upper():v for g,v in sigs.items()if cnt[g.upper()]==1}
        valid=[g for g in gs if g in y and np.mean(x[ids[g]],axis=1).sum()>=1]
        z=np.stack([y[g]for g in valid]);n=z.shape[1]
        raw=x[[ids[g]for g in valid]]
        w=diffmat(n,m)
        contrasts=w@z.T
        level=z.mean(axis=1)
        pool=~np.isin(valid,targets)
        choices=[None,*product((0,1),repeat=7)]
        for g in targets:
            if g not in valid:
                print('no positive map',key,scope,g);continue
            i=valid.index(g)
            for match in [0,1]:
                sel=np.flatnonzero(pool&(np.abs(level-level[i])<=1 if match else True))
                v=[]
                for b,choice in enumerate(choices):
                    r=raw.mean(2) if b==0 else raw[:,np.arange(7),choice]
                    if r[i].sum()<=0:continue
                    p=np.sqrt(r/np.maximum(r.sum(1,keepdims=True),1e-30))
                    dist=np.linalg.norm(p-p[i],axis=1)/np.sqrt(2)
                    dist[r.sum(1)==0]=np.inf
                    idx=sel[np.argsort(dist[sel],kind='stable')[:100]]
                    if b==0:
                        for k in idx:nearest.append([key,scope,g,match,valid[k],dist[k],level[k]-level[i],2**contrasts[0,k]])
                    for h in (25,50,100):
                        jj=idx[:h]
                        if len(jj)!=h or not np.isfinite(dist[jj[-1]]):continue
                        if b:
                            v.append((h,2**(contrasts[0,i]-np.median(contrasts[0,jj]))))
                        else:
                            rel=2**(contrasts[:,i]-np.median(contrasts[:,jj],axis=1))
                            r=rel[1:n+1]
                            data.append([key,scope,g,match,h,dist[jj[-1]],2**contrasts[0,i],2**np.median(contrasts[0,jj]),rel[0],min(r),max(r),np.count_nonzero(abs(np.log(rel[n+1:]))>=abs(np.log(rel[0]))-1e-10),len(rel)-n-1])
                for h in (25,50,100):
                    res=[t for k,t in v if k==h]
                    if res:var.append([key,scope,g,match,h,len(res),min(res),np.median(res),max(res)])
    save(out,'reference','gene class replicate1 replicate2 mean',ref)
    save(out,'peers','key scope gene level_match peer_n max_dist raw peers relative drop_min drop_max extreme assignments',data)
    save(out,'nearest','key scope gene level_match peer distance log2_delta fold',nearest)
    save(out,'variance','key scope gene level_match peer_n choices minimum median maximum',var)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
