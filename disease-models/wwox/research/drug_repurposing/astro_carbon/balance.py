"""Descriptive overlap weighting. Cell source and depth challenges, no per-cell p values."""
import numpy as np
from pathlib import Path
import sys
import stage as st
P=Path(__file__).parent
def overlap(x,y):
    # Logistic overlap weights. Intercept is unpenalized. Ridge stabilizes sparse cell flags.
    scale=x.std(axis=0)
    x=(x-x.mean(axis=0))/np.where(scale>1e-8,scale,1)
    x=np.column_stack([np.ones(len(y)),x])
    b=np.zeros(x.shape[1])
    ridge=np.eye(len(b))*.1
    ridge[0,0]=0
    for _ in range(60):
        prob=1/(1+np.exp(np.clip(-x@b,-40,40)))
        gradient=x.T@(prob-y)+ridge@b
        if abs(gradient).max()<1e-7:break
        diff=np.linalg.solve((x.T*(prob*(1-prob)))@x+ridge,gradient)
        b-=diff/max(1,abs(x@diff).max()/4)
    else:raise ArithmeticError('unstable overlap estimate')
    w=np.where(y==0,prob,1-prob)
    weights=np.stack([w*(y==k) for k in (0,1)])
    weights/=weights.sum(axis=1,keepdims=True)
    smd=np.abs(np.diff(weights@x,axis=0)).max()
    return weights,smd
def sample(a):
    d,m,h=a
    n=d-m['Ttr']
    return np.flatnonzero((n>=500)&(h['line']>=3)&(h['p']<=1)&(h['flags']<=1))
def make(d,m,h,mode):
    n=d-m['Ttr']
    x=[np.log2(n),np.log2(n)**2,h['line'],h['flags'],h['stress']]
    if mode!='base':
        for name in ('earlyall','lateall'):
            x.extend([h[name],h[name]**2])
        x.append(h['earlyall']*h['lateall'])
    if mode in ('mix','full','plext','react','all'):
        x.extend([h['contam'],h['p'],h['ex'],h['inh'],h['ol'],h['im'],h['vas']])
    if mode in ('plext','full','all'):
        x.extend([m['Ttr']>0,np.log1p(m['Ttr'])])
    if mode in ('react','full','all'):
        x.extend([m['Gfap']>0,np.log1p(m['Gfap'])])
    if mode=='all':
        x.extend([m[g]>0 for g in st.markers+st.neg])
    return np.column_stack(x)
def prepare(arms):
    I=[sample(a) for a in arms]
    y=np.repeat([0,1],list(map(len,I)))
    d=np.concatenate([a[0][i] for a,i in zip(arms,I)])
    m,h=[{g:np.concatenate([a[j][g][i] for a,i in zip(arms,I)]) for g in arms[0][j]} for j in (1,2)]
    return I,d,m,h,y
def main(root):
    arms=st.prepare(root)
    I,d,m,h,y=prepare(arms)
    rows=[]
    for mode in ('base','stage','mix','react','plext','full','all'):
        weights,smd=overlap(make(d,m,h,mode),y)
        eff=1/(weights**2).sum(axis=1)
        for g in st.test+['lateall','earlyall','leak']:
            if mode in ('react','full','all') and g=='Gfap':continue
            u=m[g]
            depth=d-m['Ttr']
            cpm=1e6*(weights@u)/(weights@depth)
            eq=weights@(1e6*u/depth)
            det=weights@(u>0)
            maxw=np.max(weights*u,axis=1)
            frac=maxw/np.maximum(weights@u,1e-10)
            safe=st.e.safe
            rows.append([mode,g,*map(len,I),*np.round(eff,3),round(smd,4),*np.round(cpm,5),
                        safe(cpm[1],cpm[0]),safe(eq[1],eq[0]),*np.round(det,4),*np.round(frac,4)])
    st.e.save('balance','adjust gene ctrl ko effective_ctrl effective_ko largest_imbalance ref_cpm loss_cpm ratio equal_cell ref_detect loss_detect peak_share_ref peak_share_loss',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
