"""Litter- and mouse-resolved contrasts. Paired subgroup challenges, not neuronal perturbation efficacy."""
from perturb import *
from relabel import columns
from itertools import product
def stacked(p,site,cols):
 datum=defaultdict(list);exposure=defaultdict(list)
 for key,w,ix in p.pairs(site,5):
    m=key[0]
    a=np.stack([cols[j].mean(0) for j in ix])
    x=np.stack([p.raw[j].sum(0) for j in ix])
    d=np.array([p.dep[j].sum() for j in ix])
    datum[m].append((int(p.lit[ix[0][0]]),w,a,x,d))
 y={}
 for m,v in datum.items():
    l,w,a,x,d=zip(*v)
    assert len(set(l))==1
    mass=np.average(a,axis=0,weights=w)
    cp=1e6*ratio(np.sum(x,axis=0),np.sum(d,axis=0)[:,None])
    y[m]=(l[0],mass,cp)
 return y
def by_lit(dat,common,measure=1):
 lit=sorted(set(dat[m][0]for m in common))
 return np.stack([np.mean([dat[m][measure] for m in sorted(common) if dat[m][0]==l],axis=0) for l in lit])
def main(cache):
 p=Perturb(cache)
 names,cols=columns(p)
 keep=selected+['m_synthesis','m_oxPPP','m_cytPrdx','m_vesicle']
 single=keep[:-4]
 groups={k:stacked(p,k,cols) for k in ('PV','SST','cortex_I','cortex_E')}
 out=[];units=[];rem=[]
 for k,v in groups.items():
    common=set(v)
    for measure,sel in [(1,keep),(2,single)]:
        x=by_lit(v,common,measure)
        for g in sel:
            j=names.index(g);a=x[:,:,j]
            ratios=ratio(a.mean(0)[0],a.mean(0)[1:])
            support=(a[:,0:1]<a[:,1:]).sum(0)
            for i in [1,2]:units.append([k,measure,g,i,len(common),len(a),*a.mean(0)[[0,i]],*clear([ratios[i-1]]),support[i-1]])
    ix=[names.index(u)for u in ('Gclc','Gclm','Gss')]
    for omit in [-1]+ix:
        a=by_lit(v,common)[:,:,[j for j in ix if j!=omit]].sum(2)
        for i in (1,2):
            z=np.array([np.delete(a,j,axis=0).sum(0) for j in range(len(a))])
            rem.append([k,'none'if omit<0 else names[omit],i,len(common),len(a),float(a[:,0].sum()/a[:,i].sum()),*intervals(ratio(z[:,0],z[:,i]))])
 for l,r in [('PV','SST'),('PV','cortex_E'),('cortex_I','cortex_E')]:
    common=set(groups[l])&set(groups[r])
    assert all(groups[l][m][0]==groups[r][m][0] for m in common)
    u=by_lit(groups[l],common);v=by_lit(groups[r],common)
    signs=np.array(list(product([-1,1],repeat=len(u))))
    for g in keep:
        j=names.index(g)
        for i in [1,2]:
            a,b=u[:,: ,j],v[:,:,j]
            z=(a[:,0]-a[:,i])-(b[:,0]-b[:,i])
            diff=z.mean()
            tails=int((np.abs(signs@z/len(z))>=abs(diff)-1e-10).sum())
            fc1=ratio(a[:,0].mean(),a[:,i].mean());fc2=ratio(b[:,0].mean(),b[:,i].mean())
            drop=np.array([np.mean(np.delete(z,h)) for h in range(len(z))])
            out.append([l,r,i,g,len(common),len(z),*clear([fc1,fc2,ratio(fc1,fc2)]),diff,*intervals(drop),tails,len(signs)])
 write('by_litter','site method feature control mice litters mean_W mean_ctrl ratio lower_litters',units)
 write('minus_one','site removed control mice litters synthesis_ratio omit_litter_low omit_litter_high',rem)
 write('interaction','left right control feature common_mice litters left_fold right_fold ratio_folds diff_in_diff_cpm omit_low omit_high two_tail count',out)
if __name__=='__main__':main(Path(sys.argv[1]))
