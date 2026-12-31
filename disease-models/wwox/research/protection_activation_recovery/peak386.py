"""Mouse data, public Allen r2.1, strata and input caches as cycle 297. CACHE OUT."""
import numpy as np
from interval296 import data,clock
from work373 import dump,Path
import sys
from collections import defaultdict
def halves(x,rng,reps):
    n=len(x);k=n//2
    ix=np.argsort(rng.random((reps,n)),axis=1)
    # add first half and second half temporal splits after random splits
    ix=np.vstack((ix,np.arange(n),np.arange(n-1,-1,-1)))
    a=x[ix[:,:k]].mean(1);b=x[ix[:,k:]].mean(1)
    return a,b
def run(c,out):
    gs=(125,250,500,1000,4000);n=4096
    cols=['selected_train_v_4','selected_test_v_4','selected_test_v_125','joint_positive','selected_1s','fixed_1_v_4','fixed_1_v_125','test_4_v_125']
    rng=np.random.default_rng(386069)
    panel=defaultdict(list)
    for a,z in data(c,clock(c),gs):
        if not a['main']or a['label']not in ('pvalb_E','E_pvalb','sst_E','E_sst'):continue
        if min(len(z[g][0])for g in gs)<3:continue
        trains=[];tests=[]
        for g in gs:
            x=z[g][0][np.argsort(z[g][1],kind='stable')]
            u=np.column_stack([x[:,0],x[:,2],x[:,3],x[:,4],x[:,2]-x[:,12],x[:,3]-x[:,13]])
            aa,bb=halves(u,rng,n)
            trains.append(aa);tests.append(bb)
        tr,te=map(lambda v:np.stack(v,1),(trains,tests))
        for k,tag in enumerate(['first_control','return','follow','sum','return_minus_noise','follow_minus_noise']):
            x,y=tr[:,:,k],te[:,:,k]
            if not np.isfinite(x+y).all():continue
            i=x[:,1:4].argmax(1)+1;rows=np.arange(len(i))
            sel=x[rows,i];hold=y[rows,i]
            v=np.stack([sel-x[:,4],hold-y[:,4],hold-y[:,0],(hold>y[:,0])&(hold>y[:,4]),i==3,y[:,3]-y[:,4],y[:,3]-y[:,0],y[:,4]-y[:,0]],1)
            panel[a['label'],tag].append((a['slice_id'],np.stack([v[:n].mean(0),v[-2],v[-1]])))
    log=[]
    for (group,tag),vals in sorted(panel.items()):
        s,arr=zip(*vals)
        if len(vals)<3:continue
        ids=np.unique(s);v=np.stack([np.mean([y for i,y in vals if i==j],axis=0)for j in ids])
        w=np.random.default_rng(386073).integers(len(ids),size=(12000,len(ids)))
        for j,mode in enumerate(('shuffle','fit_first','fit_last')):
            for k,metric in enumerate(cols):
                a=v[:,j,k];b=np.stack(arr)[:,j,k]
                low,hi=np.quantile(a[w].mean(1),[.025,.975])
                log.append([group,tag,mode,metric,len(s),len(ids),a.mean(),low,hi,b.mean(),np.median(b),sum(b>0)])
    dump(out/'peak386.tsv','path measure split metric pairs slices mean low high pair_mean pair_median positive',log)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
