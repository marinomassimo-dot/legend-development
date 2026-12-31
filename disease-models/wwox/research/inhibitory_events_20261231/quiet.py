"""One-second quiet returns versus 125/250 ms with time and first-response sensitivities."""
from scipy.optimize import linear_sum_assignment
import numpy as np
from ordinals import save
from choices import rows
from collections import defaultdict
def pairs(m,n,cut):
    diff=abs(m[:,0,None]-n[None,:,0])
    # Max number of in-band assignments, then minimize total time separation within band.
    pen=(diff.max()+1)*(min(diff.shape)+1)
    i,j=linear_sum_assignment(np.where(diff<=cut,diff,pen))
    ok=diff[i,j]<=cut
    return i[ok],j[ok]
def main():
    q=defaultdict(list)
    names=['t','hold','preOwn','gap']+[a+'_'+b for a in ('first','eight','probe') for b in ('net','rawnet')]
    extra=['elapsed_abs','first_abs','hold_abs','net_change','raw_change']
    for r in rows('rec_self.tsv'):
        if r['mode']!='ic'or int(r['other'])!=0 or float(r['gap'])not in (125.,250.,1000.):continue
        assert int(r['own'])==0 and r['A']==r['B']
        key=(r['cls'],r['slice'],r['target'],r['A'])
        q[key,float(r['gap'])==1000.].append([float(r[k])for k in names])
    out=[];summary=[]
    for cls in ('ex','in'):
        for cap in (float('inf'),120,60,30,15):
            pooled=defaultdict(list)
            support=[]
            for key,arm in sorted(q):
                if not arm or key[0]!=cls or (key,False)not in q:continue
                a,b=(np.array(q[key,t])for t in (True,False))
                i,j=pairs(a,b,cap)
                if not len(i):continue
                d=a[i]-b[j];mat=np.column_stack([d,abs(d[:,0]),abs(d[:,4]),abs(d[:,1]),d[:,8]-d[:,4],d[:,9]-d[:,5]])
                support.append((len(a),len(b),len(i)))
                pooled[key[1:3]].append(mat.mean(0))
                out.append([cls,cap,*key[1:],len(a),len(b),len(i),*mat.mean(0)])
            cells=defaultdict(list)
            for (s,k),a in pooled.items():cells[s].append(np.mean(a,axis=0))
            if not cells:continue
            u=np.array([np.mean(a,0)for a in cells.values()])
            for name,v in zip(names+extra,u.T):
                leave=[np.median(np.delete(v,i))for i in range(len(v))]if len(v)>1 else ['NA']
                summary.append([cls,cap,len(cells),len(pooled),len(support),*np.sum(support,0),name,np.median(v),np.mean(v),sum(v>0),min(leave),max(leave)])
    save('quiet_route.tsv','recipient cap slice target pair long short matched '+' '.join(names+extra),out)
    save('quiet_matched.tsv','recipient cap slices targets routes long short matched term median mean positive loo_min loo_max',summary)
if __name__=='__main__':main()
