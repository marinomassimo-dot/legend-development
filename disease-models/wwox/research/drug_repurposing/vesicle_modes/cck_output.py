"""Recalculate the separate transmitters before comparing ratios in 32053107."""
from tools_vt import *
from slice_check import read
from collections import Counter
import numpy as np
def check(src):
    sheets={}
    files=[]
    for q in (1,4,5):
        d=src/f'cck{q}.xlsx'
        sheets[q]=next(iter(read(d,[1])))[1]
        files.append([d.name,sha(d),'https://pmc-oa-opendata.s3.amazonaws.com/PMC7039679.1/elife-51996-fig%d-data1.xlsx'%q])
    write('cck_inputs','name sha256 url',files)
    def collect(q,cols,start=4,stop=120):
        t=sheets[q]
        data=[[t.get(c+str(j))for c in cols]for j in range(start,stop)]
        return np.array([[x if isinstance(x,float)else np.nan for x in line]for line in data if any(isinstance(v,float) for v in line)])
    summ=[];complete=[];raw=[]
    for arm,cols in [('control','ABC'),('GADblock','DEF'),('B6present','RST'),('B6limited','UVW')]:
        y=collect(5,cols)
        raw.append(y[:,:2])
        for n,t in enumerate(('GABA','Glu','ratio')):
            d=y[np.isfinite(y[:,n]),n]
            summ.append([arm,cols[n],t,len(d),np.sum(d==0),d.mean(),np.median(d),d.min(),d.max()])
        full=y[np.all(np.isfinite(y),axis=1)]
        a,b,v=full.T
        assert np.allclose(a/b,v,atol=.002)
        complete.append([arm,len(y),len(v),a.mean(),b.mean(),v.mean(),a.mean()/b.mean(),(a<b).sum(),np.median(v),np.mean(a/(a+b)),np.sum(a)/np.sum(a+b)])
    write('cck_all','arm column feature available zeros mean median low high',summ)
    write('cck_pairs','arm any linked GABA Glu avgRatio ratioMeans lowerGABA medianRatio avgInhibShare pooledInhibShare',complete)
    mats=[collect(4,'HI',3),*raw]
    names='Fig4C control GADblock B6present B6limited'.split()
    sets=[Counter(map(tuple,u[np.isfinite(u).all(1)]))for u in mats]
    write('cck_overlap','first second n m identicalPairs',[[names[i],names[j],sum(x.values()),sum(v.values()),sum((x&v).values())]for i,x in enumerate(sets)for j,v in enumerate(sets)if i<j])
    dev=[]
    for age,start,stop in [(5,4,21),(15,22,33),(30,34,54),(60,55,120)]:
        for j,g in enumerate(('CA1','CA3')):
            z=collect(1,'AB',start,stop)[:,j]
            z=z[np.isfinite(z)]
            dev.append([age,g,len(z),z.mean(),np.median(z)])
    write('cck_stage','P site n mean median',dev)
if __name__=='__main__':check(Path(sys.argv[1]))
