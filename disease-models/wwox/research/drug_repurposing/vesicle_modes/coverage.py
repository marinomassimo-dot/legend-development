"""Mixture of exposed and unchanged terminals, identical perturbation per responder. No dose mapping."""
from tools_vt import *
from observed import cols
import numpy as np
from itertools import product
from collections import defaultdict
def run(folder,n):
    rows=[];dist=defaultdict(list)
    for arm in cols:
        gg=load(folder/f'{arm}_{n}.tsv','pool requests_s gap policy delay stage clock change')
        for (pool,rate,gap,policy,h,scenario,delay,clock) in product([8,24,64],[1,3,10],[2,10,30,120],range(4),range(3),range(2),['standard','slower','rapid'],['optical','fastE']):
            cp=0 if clock=='optical'else 2
            def fet(t,q):return gg[tuple(map(str,(pool,rate,gap,policy,t,h,q,scenario)))]
            a=fet(dict(standard=1,slower=1.8,rapid=.3)[delay],cp+1)
            b=fet(.3 if delay=='rapid'else 1,cp)
            x,s,y,t=[float(v[k])for v in [a,b]for k in ('gain','SE')]
            dist[h,clock,scenario,pool].append((x,s,y,t))
    bound=[]
    for h,c,k,p in sorted(dist):
        z=dist[h,c,k,p]
        for safety in [0,3]:
            a,b,d,e=np.array(z).T
            x=a-safety*b;y=d+safety*e
            for mi,ma in [(.02,.005),(.01,.005),(.005,.005),(.02,.01),(.02,0.)]:
                eligible=x>=mi
                if not any(eligible):
                    rows.append([h,c,k,p,safety,mi,ma,len(z),0,0,0,0,0,None,None,None,None]); continue
                i=mi/x[eligible]; yv=y[eligible]
                j=np.ones_like(yv)
                j[yv>0]=np.minimum(1,ma/yv[yv>0])
                # j/i upper bound on fraction of responsive E relative to responsive I
                q=j/i
                rows.append([h,c,k,p,safety,mi,ma,len(z),len(i),int(sum(j>=1)),int(sum(q>=1)),int(sum(q>=.5)),int(sum(q>=.25)),min(i),np.median(i),np.median(j),max(q)])
                if safety==3 and mi==.02 and ma==.005:
                    bound.append([h,c,k,p,len(i),np.median(q),np.max(q),np.median(yv),min(yv)])
    write('coverage','stage clock action pool margin I_min E_max grids eligible all_respond some_equal half quarter min_I med_I med_max_E max_E_over_I',rows)
    write('coverage_limit','stage clock action pool eligible median_E_over_I max_E_over_I median_E_gain min_E_gain',bound)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2])
