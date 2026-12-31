"""Finite recording and reuse contrasts for S15, not conditional estimates in diseased terminals."""
from tools_vt import *
from slice_check import read
import numpy as np
from itertools import product
cols=dict(Baf='A D H K',Con='O R V Y',Diph='AC AF AJ AM',SidK='AQ AT AX BA')
def extract(path):
    assert sha(path)=='2aabf049962b9f90625c06140c351c5e83822eb34d8cf1e75b7d8675c1c11cd8'
    main,s=map(lambda x:x[1],read(path,[4,30]))
    for i,(k,columns) in enumerate(cols.items()):
        for c,(mode,arm) in zip(columns.split(),product(('ON','OFF'),('pre','post'))):
            assert k.lower() in s[c+'3'].lower()
            a=np.array([v for key,v in s.items() if key.rstrip('0123456789')==c and isinstance(v,float) and int(key[len(c):])>=4])
            win=900 if arm=='post' or k=='SidK' else 600
            assert np.all(a%3==0) and a.min()>0 and a.max()<win
            mean=main[chr(79+i*2+int(arm=='post'))+('11' if mode=='ON' else '16')]
            yield k,mode,arm,win,c,a,mean,(s['B'+'FGHI'[i]+'4'] if arm=='post' and mode=='OFF' else None)
def quantile(a,w):
    i=np.argsort(a)
    return list(a[i][np.searchsorted(np.cumsum(w[i]),np.array([.25,.5,.75,.9])*w.sum())])
def calc(path):
    out=[];info=[];comp=[];cf={}
    for k,mode,arm,win,c,a,t,f in extract(path):
        info.append([k,mode,arm,c,win,len(a),a.min(),a.max(),t,a.mean(),a.mean()-t,f])
        for method in ('unweighted','common_window','same_range'):
            w=np.ones_like(a)
            if method=='common_window':w=np.maximum(0,(600-a)/(win-a))
            if method=='same_range':w=(a<600)*w
            avg=lambda x:np.average(x,weights=w)
            out.append([k,mode,arm,method,sum(w>0),w.sum(),avg(a),*quantile(a,w)])
            for horizon in (3,6,9,15,30,60,120,240):
                cf[k,mode,arm,method,horizon]=[avg(a<=horizon),avg(np.minimum(a,horizon))/avg(a)]
    write('event_audit','arm mode period col window_s events lo hi reported_s mean_s difference_s censored_fraction_S15e',info)
    write('window','arm mode period method positive_n total_weight mean_s q25 q50 q75 q90',out)
    for (k,mode,arm,method,h),ab in cf.items():
        if arm!='pre':continue
        cd=cf[k,mode,'post',method,h]
        comp.append([k,mode,method,h,*ab,*cd,cd[0]-ab[0],cd[1]-ab[1]])
    write('return','arm mode method horizon_s start_pre random_pre start_post random_post diff_start diff_random',comp)
if __name__=='__main__':calc(Path(sys.argv[1]))
