"""Public mouse reference. Match flash responses with interleaved trial splits.
Run visual290.py CACHE OUT on the two visual288 caches.
"""
import numpy as np
from flash288 import metadata,validity,window,cohort,Path,sys,dump
from pop289 import PANELS
from tag288 import classify
from scipy.optimize import linear_sum_assignment
def pairing(x,y,z,band):
    ii=np.flatnonzero(x);jj=np.flatnonzero(y)
    if not len(ii)*len(jj):return np.array([],int),np.array([],int)
    diff=abs(z[ii,None]-z[None,jj])
    cost=np.max(diff/band,axis=2)
    a,b=linear_sum_assignment(np.where(cost>1,100000,cost))
    ok=cost[a,b]<=1
    return ii[a[ok]],jj[b[ok]]
def session(cache,row):
    f,p,t,c,t10,states=metadata(cache,row)
    lab=classify(f,p,t10,0)
    line=row['genotype'].split('-')[0];sid=row['id'];area=p['area']
    out=[];v=np.full((2,2,len(area),3),np.nan)
    for i in np.flatnonzero(p['valid_data']):
        s=f[f'u{i}'];args=p['probe_id'][i],p['group_name'][i]
        ok=validity(p,t-.2,t+.49,*args)
        y=np.stack([window(s,t,l,r)/(r-l) for l,r in [(-.2,0),(.04,.10),(.15,.24)]],axis=1)
        for pol in [-1,1]:
            trials=np.flatnonzero(ok&(c==pol))
            if len(trials)<12:continue
            for half in [0,1]:v[int(pol==1),half,i]=y[trials[half::2]].mean(0)
    f.close()
    for pol,data in zip([-1,1],v):
        for half in [0,1]:
            fit=data[half];evaluate=data[1-half];delta=evaluate[:,2]-evaluate[:,1]
            eligible=np.isfinite(fit[:,0])&np.isfinite(delta)
            pool=eligible&lab['paired']
            outside=eligible&~lab['main']
            for name,band in [('area',np.array([np.inf,np.inf])),('wide',np.array([5.,10.])),('narrow',np.array([2.,5.]))]:
                left=[];right=[]
                for a in np.unique(area):
                    sel=area==a
                    if name=='area':
                        i=np.flatnonzero(pool&sel);j=np.flatnonzero(outside&sel)
                        if len(j):
                            left.extend(delta[i])
                            right.extend([np.median(delta[j])]*len(i))
                    else:
                        i,j=pairing(pool&sel,outside&sel,fit[:,:2],band)
                        left.extend(delta[i]);right.extend(delta[j])
                a,b=np.array(left),np.array(right)
                z=[np.median(a),np.median(b),np.median(a-b),np.mean(a-b)]if len(a)>=3 else [np.nan]*4
                if pool.sum()>=3:out.append([sid,line,pol,half,name,pool.sum(),len(a),*z])
    return out
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:]);allrows=[]
    for j,key in enumerate(PANELS):
        for row in cohort(cache,key):
            allrows.extend([[j+1]+a for a in session(cache,row)])
    dump(out/'area290.tsv','panel session line polarity training_half match tagged retained paired_change other_change median_delta mean_delta',allrows)
