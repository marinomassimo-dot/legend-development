"""Resolution scenarios on the control distribution. Synthetic changes only. No inference about patients."""
from tian_all import *
import hashlib
names=initial+['ATP6V1A','ATP6V0C','GSR']
scenarios=[('null',0,1,1),('weak',.1,1,1),('modest',.2,1,1),('large',.4,1,1),('few',.4,.25,.25),('subset',.8,.25,.25),('single',.4,1,0),('near_loss',.8,1,1)]
def test(a,design,n):
    b=cuts(a)[design]
    cells=np.isin(a['group'],['WWOX','control'])
    sub=strat(a,cells,b)
    y=np.column_stack([a[f][cells]for f in names]).astype('int64')
    dep=a['UMI'][cells]
    w,parts,sd=setup(y*1e6/dep[:,None],sub)
    obs=w@(y*1e6/dep[:,None])
    assert np.all(sd>0)
    def draw(seed,u,p,r):
        rng=np.random.default_rng(seed)
        out=[]
        for start in range(0,n,128):
            h=min(n-start,128)
            delta=np.zeros((h,3,len(names)))
            # sample exclusively within controls at actual arm sizes
            for block in sub:
                x,y2,c=block
                for l,where in enumerate((x,y2,c)):
                    sample=rng.choice(c,(h,len(where)))
                    z=y[sample]
                    if u and l<2:
                        eligible=(rng.random((h,len(where),1))<(p if not l else r))
                        z=z-rng.binomial(z,u)*eligible
                    avg=(z*(1e6/dep[sample])[:,:,None]).sum(1)
                    delta+=avg[:,None,:]*w[:,where[0]][None,:,None]
            out.append(delta)
        return np.concatenate(out,0)
    cal=draw(7638,0,1,1)
    scale=cal.std(0)
    def score(a):
        return np.stack([-a[:,2,:]/scale[2],(-a[:,:2,:]/scale[:2]).min(1)],axis=1)
    calib=score(cal)
    narrow=np.quantile(calib,.95,axis=0)
    wide=np.quantile(calib[:,:,1:9].max(2),.95,axis=0)
    rows=[]
    for i,(tag,u,p,r)in enumerate(scenarios):
        rep=draw(917786+i,u,p,r)
        sc=score(rep)
        for t,k in enumerate(['pooled','both']):
            for j,g in enumerate(names):
                rows.append([design,k,g,tag,n,len(sub),sum(len(s[0])for s in sub),sum(len(s[1])for s in sub),sum(len(s[2])for s in sub),u,p,r,narrow[t,j],wide[t] if 1<=j<9 else None,(sc[:,t,j]>narrow[t,j]).mean(),(sc[:,t,j]>wide[t]).mean() if 1<=j<9 else None,(sc[:,t,j]<=score(obs[None])[0,t,j]).mean(),score(obs[None])[0,t,j]])
        print(design,tag,flush=True)
    family=[]
    for t,k in enumerate(['pooled','both']):
        valid=score(draw(9245,0,1,1))[:,t,1:9].max(1)
        family.append([design,k,n,wide[t],(valid>wide[t]).mean()])
    return rows,family
def run(path,n):
    a=loadsum(path)
    rows=[];family=[]
    for design in ('lane','depth','state'):
        r,f=test(a,design,n);rows+=r;family+=f
    write('thinning','design criterion feature shift draws blocks i3 i4 ref drop i3Share i4Share cut panelCut singleRate panelRate fractionWeakerThanObserved observedScore',rows)
    write('thinning_control','design criterion draws cutoff falsePositive',family)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
