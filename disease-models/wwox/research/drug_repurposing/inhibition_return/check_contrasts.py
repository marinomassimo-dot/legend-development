"""Independent arithmetic checks of the primary published-data reanalysis, with no imported estimators."""
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import math
import sys
import csv
import numpy as np

def require(rows,**key):
    selected=[r for r in rows if all(r[k]==str(v) for k,v in key.items())]
    assert len(selected)==1,(key,len(selected))
    return selected[0]

def tab(name):
    with Path(__file__).with_name(name+'.tsv').open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def verify(path):
    d=np.load(path)
    groups=defaultdict(list)
    for record,z in zip(d['info'],d['samples']):
        if record[7]!='PV-ex' or int(record[10]) not in (250,4000):continue
        if not (np.isfinite(z[:,0]).all() and (z[:,1]==1).all() and (z[:,12]==1).all()):continue
        if not ((z[:,5]>0).all() and (z[:,4]>=-.060).all() and (z[:,4]<=.080).all()):continue
        if abs(z[8,4]-z[0,4])>.002 or abs(z[8,5]-z[0,5])>.05*z[0,5]:continue
        assert float(record[8])<0
        groups[(record[3],record[0],int(record[10]))].append(z)
    def aggregate(rows):
        by_prefix=defaultdict(list)
        for (prefix,k),v in rows.items():by_prefix[prefix].append(v)
        return len(by_prefix), np.mean([np.mean(v,0) for v in by_prefix.values()],0)
    count=0
    for limit in (None,.05,.1):
        chosen={}
        for k,v in groups.items():
            w=np.array(v)
            if limit:
                latency=w[:,[0,8],10]-w[:,[0,8],9]
                w=w[np.abs(np.diff(latency,axis=1)[:,0])<=limit*.001+1e-10]
            if len(w)>=3:chosen[k]=w
        for gap in (250,4000):
            out={}
            moment={}
            for (g,k,t),w in chosen.items():
                if gap!=t or (g,k,4250-t) not in chosen:continue
                a=-1000*w[:,:,0]
                out[g,k]=np.mean(a,axis=0)
                if limit is None:
                    b=-1000*w[:,:,2]
                    vals=[]
                    for x,y,z in permutations(range(len(a)),3):
                        pre=(a[x,0]**2-b[x,0]**2)*a[y,8]*a[z,8]
                        post=(a[x,8]**2-b[x,8]**2)*a[y,0]*a[z,0]
                        vals.append(post-pre)
                    moment[g,k]=math.fsum(vals)/len(vals)
            n,v=aggregate(out)
            if limit is None:
                r=require(tab('absolute'),circuit='PV-ex',short_ms=250,actual_ms=gap,filter='stable',metric='response')
                keys=['first','early','return1','return_later']
                calc=[v[0],v[1:4].mean(),v[8],v[9:12].mean()]
                drow=require(tab('dispersion'),sample='paired',filter='stable',minimum=3,correction='second',slot='first',gap_ms=gap)
                assert abs(float(drow['diff_mV4'])-aggregate(moment)[1])<5.01e-7
            else:
                r=require(tab('lag_match'),ms=limit,gap_ms=gap,sample='restricted')
                keys=['pre_mV','post_mV']
                calc=[v[0],v[8]]
            assert n==int(r['prefixes']) and len(out)==int(r['pairs'])
            for k,val in zip(keys,calc):assert abs(val-float(r[k]))<5.01e-7,(k,val,r[k])
            count+=len(keys)+int(limit is None)
    print(count,'amplitudes and moments verified from pulse cache')

if __name__=='__main__':verify(sys.argv[1])
