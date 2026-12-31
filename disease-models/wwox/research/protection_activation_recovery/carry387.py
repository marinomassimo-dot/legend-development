"""Public Allen r2.1 slice contributions, reuse of interval296 and 386 eligible trains. CACHE OUT."""
import sys
import numpy as np
from collections import defaultdict
from interval296 import data,clock,match,linear_sum_assignment
from work373 import dump,Path
def paired(x,y,tx,ty,rule):
    t=ty[None,:]-tx[:,None]
    amp=max(.1,np.median(abs(np.r_[x[:,0],y[:,0]]))*.5)
    delta=abs(x[:,2,None]-y[None,:,2])/amp
    if rule=='joint':return match(x,y,tx,ty,'main')[:2]
    if rule=='ninth':
        cost=[delta]
    else:
        with np.errstate(divide='ignore',invalid='ignore'):
            cost=[abs(t)/120.,abs(np.log2(x[:,10,None])-np.log2(y[None,:,10])),abs(x[:,11,None]-y[None,:,11])/3,delta]
        for k in (0,1):cost.append(abs(x[:,k,None]-y[None,:,k])/amp)
    ok=(np.max(cost,axis=0)<=1)&(t!=0)
    i,j=linear_sum_assignment(np.where(ok,np.sum(cost,axis=0),1+len(cost)*(len(x)+len(y))))
    return i[ok[i,j]],j[ok[i,j]]
def summarize(x,y,tx,ty):
    a,b=x.mean(0),y.mean(0);v=b-a
    return np.r_[v[:5],v[7:10],v[11:14],v[2]-v[12],v[3]-v[13],np.mean(y[:,7:10].min(1))-np.mean(x[:,7:10].min(1)),ty.mean()-tx.mean(),np.log2(y[:,10]).mean()-np.log2(x[:,10]).mean()]
def main(c,out):
    gs=(125,250,500,1000,4000);panel=defaultdict(list)
    for a,z in data(c,clock(c),gs):
        if not a['main']or a['label']not in ('pvalb_E','E_pvalb','sst_E','E_sst'):continue
        for small,big in ((125,4000),(125,250),(250,500),(500,1000),(1000,4000)):
            x,tx,_=z[small];y,ty,_=z[big]
            if min(len(x),len(y))<3:continue
            for rule in ['all','joint','joint9','ninth','direction']:
                if rule=='all':
                    i=np.arange(len(x));j=np.arange(len(y))
                elif rule=='direction':
                    i,j=paired(x,y,tx,ty,'joint');dirn=ty[j]>tx[i]
                    if not dirn.any()or dirn.all():continue
                else:i,j=paired(x,y,tx,ty,rule)
                if min(len(i),len(j))<2:continue
                def take(l,r):return summarize(x[l],y[r],tx[l],ty[r])
                v=take(i,j) if rule!='direction' else .5*(take(i[dirn],j[dirn])+take(i[~dirn],j[~dirn]))
                for subtype in ['subset','open']:
                    if subtype=='subset'and min(len(z[g][0])for g in gs)<3:continue
                    panel[a['label'],small,big,subtype,rule].append((a['slice_id'],min(len(i),len(j)),v))
    rows=[]
    for keys,points in sorted(panel.items()):
        s,k,a=zip(*points)
        if len(set(s))<3:continue
        v=np.stack([np.mean([w for i,w in zip(s,a)if i==j],axis=0)for j in np.unique(s)])
        rng=np.random.default_rng(387100)
        weights=rng.multinomial(len(v),np.ones(len(v))/len(v),12000)/len(v)
        ci=np.quantile(weights@v,[.025,.975],axis=0)
        for i,tag in enumerate('first late ninth follow total ten eleven twelve voltage noise9 noiseF corrected9 correctedF minimum seconds prev'.split()):
            if not np.all(np.isfinite(v[:,i])):continue
            rows.append([*keys,tag,len(points),len(v),sum(k),np.mean(v[:,i]),*ci[:,i],sum(v[:,i]>0)])
    dump(out/'carry387.tsv','path shorter longer set rule tag connections slices support delta low high positive',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
