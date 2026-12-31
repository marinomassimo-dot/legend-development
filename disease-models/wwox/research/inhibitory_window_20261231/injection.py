"""One-sided synthetic signal in measured target background, pA and ms."""
from holding import observations,vc_match
from collections import defaultdict
from pathlib import Path
import numpy as np,sys
from bulk import save
t=(np.arange(3425)+.5)/5-450 # relative to last command
def wave(on=2,r=10):
    v=np.exp(-np.maximum(t-on,0)/r)*(t>=on)
    # exact discrete normalization for an unbounded interval
    return v*(1-np.exp(-.2/r))*np.exp(.1/r)
def synth(scale):
    v=wave()
    unit=scale/np.mean(v[(t>=4)&(t<16)])
    out=dict(reference=v,amount=v*.5,timing=(v+wave(60))*.5,blank=v*0,
             slow=wave(2,40),early=(v+wave(25))*.5,beyond=(v+wave(110))*.5)
    return {k:x*unit for k,x in out.items()}
def mix(rows,rule):
    a=defaultdict(list)
    for i,s,h,(r,x,y),b in vc_match(rows,rule,True):
        a[i,h].append(x.astype(float)-np.mean([k for _,k,_ in b],axis=0,dtype=float))
    sub=sorted({i for i,h in a if (i,-55)in a and (i,-70)in a})
    return np.array([np.mean(a[i,-55],0)-np.mean(a[i,-70],0)for i in sub])
def window(x,a,b):
    return x[..., (t>=a)&(t<b)].mean(-1)
def transform(x,method,ref):
    bl=window(x,*((-390,-355)if ref=='train'else(-15,-2)))
    windows=[(4,16),(60,110)] if method=='two'else [(4,16),(16,30),(30,45),(45,60),(60,75),(75,90),(90,110),(110,140),(140,180)]
    return np.stack([window(x,l,u)-bl for l,u in windows],-1)
def run(rows,out):
    results=[];theory=[]
    for rule in ['all','stable']:
        bg=mix(rows,rule)
        if len(bg)==0:continue
        for scale in [1.5,3,6]:
            mod=synth(scale)
            for name,m in mod.items():
                if rule=='all':theory.append([scale,name,*np.round([m.sum()/5,*transform(m,'two','train')],6)])
            for ref in ['train','local']:
                for method in ['two','many']:
                    centers=transform(np.stack(list(mod.values())[:3]),method,ref)
                    for name,m in mod.items():
                        x=transform(bg+m,method,ref)
                        d=((x[:,None,:]-centers[None,:,:])**2).sum(-1)
                        assert (np.diff(np.sort(d,1),axis=1)[:,0]>0).all()
                        votes=np.bincount(d.argmin(1),minlength=3)
                        results.append([rule,scale,ref,method,name,len(bg),*votes,sum(x[:,0]>0),sum((window(bg+m,60,110)-window(bg+m,*((-390,-355)if ref=='train'else(-15,-2))))>0)])
    save(out/'injected.tsv','scale scenario area_to_235_pAms prompt_pA late_pA',theory)
    save(out/'injection.tsv','rule scale baseline windows scenario experiments reference amount timing prompt_positive late_positive',results)
if __name__=='__main__':
    run(observations(Path(sys.argv[1]),33,100)[1],Path(sys.argv[2]))
