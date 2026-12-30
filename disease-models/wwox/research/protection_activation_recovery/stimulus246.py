"""Public GSE215425 × profiles of GSE52564 and source data of PMID 33033238 Fig 2d.
Run python3 stimulus246.py XLSX OUT from root. See cycles 242, 244.
"""
import sys

if __name__ == "__main__" and any(arg in ("-h", "--help") for arg in sys.argv[1:]):
    print(__doc__)
    raise SystemExit(0)

import csv
import hashlib
from pathlib import Path
import numpy as np
from ph242 import save,SHA,workbook
from repeated216 import counts, design, labels, tagsets, REGIONS
from covary245 import logcenter, A, B

def cov(x,y):
    u=x-x.mean(-1,keepdims=True)
    v=y-y.mean(-1,keepdims=True)
    return (u*v).sum(-1)/np.sqrt((u*u).sum(-1)*(v*v).sum(-1))

def getpairs():
    f=Path(__file__).with_name('neighbors244.tsv')
    with f.open()as fd: ref=list(csv.DictReader(fd,delimiter='\t'))
    a,b=[[r['neighbor']for r in ref if r['target']==g]for g in ['SLC4A4','GJA1']]
    assert len(set(a))==len(set(b))==50
    return [('SLC4A4','GJA1')]+[(x,y)for x in a for y in b if x!=y]

def run(out):
    names,data=counts()
    tags,_=tagsets(names)
    regions=REGIONS[:3]
    D=design(names,tags,regions)
    ko,male,w,actual=labels(['CTX_'+t for t in tags])
    pairs=getpairs()
    k=np.arange(len(tags))
    raw=np.array([v[D] for v in data.values()])
    center=np.array([logcenter(l) for l in raw.transpose(1,0,2)])
    x,y=[np.log2(np.array([data[i][D] for i in v]))for v in zip(*pairs)]
    a,b=[np.log2(np.array([data[i][D]for i in gs])).mean(0) for gs in (A,B)]
    details=[];checks=[]
    for panel,c1,c2 in [('size',center,center),('split-ab',a,b),('split-ba',b,a)]:
        u,v=x-c1,y-c2
        for metric in ('raw','rank','sex-centered'):
            def get(mask,first=False):
                def tx(z):
                    m=z[:1] if first else z
                    m=m[...,mask]
                    if metric=='rank':return m.argsort(-1,kind='stable').argsort(-1)
                    if metric=='sex-centered':
                        for j in [male[mask],~male[mask]]:
                            m[...,j]-=m[...,j].mean(-1,keepdims=True)
                    return m
                return cov(tx(u),tx(v))
            mut,ctl=get(ko),get(~ko)
            diff=mut-ctl
            diff=np.c_[diff,diff.mean(1)]
            for label,mask,vals in [('control',~ko,ctl),('P47T',ko,mut)]:
                drop=np.array([get(mask&(k!=j),True)[0]for j in k[mask]])
                for i,r in enumerate(regions):
                    details.append([panel,metric,label,r,vals[0,i],drop[:,i].min(),drop[:,i].max()])
            null=np.array([(get(vec>0,True)-get(vec<0,True))[0]for vec in w])
            null=np.c_[null,null.mean(1)]
            assert np.allclose(diff[0],null[actual])
            for i,r in enumerate(regions+('mean',)):
                z=diff[0,i]
                checks.append([panel,metric,r,z,int((diff[1:,i]>=z-1e-10).sum()),len(pairs)-1,
                               int((np.abs(null[:,i])>=abs(z)-1e-10).sum()),len(null)])
    save(out/'coherence246.tsv','panel metric genotype region correlation omit_min omit_max',details)
    save(out/'placebo246.tsv','panel metric region mutant_minus_control similar_pairs_ge similar_n tags_abs_ge tags_n',checks)

def pulse(path,out):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==SHA
    t=dict(workbook(path))['Fig 2d']
    rows=[]
    for mode,c,d in [('acid_single','B','C'),('acid_burst','E','F'),('alkaline_single','H','I'),('alkaline_burst','K','L')]:
        assert t[c+'4']=='3mA' and t[d+'4']=='32mA'
        sign=-1 if mode.startswith('acid') else 1
        lw,hi=[{k[1:]:s*sign for k,s in t.items() if k.startswith(j)and int(k[1:])>=5}for j in [c,d]]
        assert lw.keys()==hi.keys()
        x=np.array(list(lw.values()))
        y=np.array([hi[k]for k in lw])
        # Exact extremal counts over all possible pairings. Weakest stronger values first.
        def matches(minimum):
            left=sorted(x)
            n=0
            for z in sorted(y):
                if minimum:
                    feasible=[i for i,v in enumerate(left)if v>=z]
                    if feasible:left.pop(feasible[0])
                    else:n+=1
                elif left and z>left[0]:
                    n+=1
                    left.pop(0)
            return n
        lo,up=matches(True),matches(False)
        assert lo<=sum(y>x)<=up
        rows.append([mode,len(x),x.mean(),y.mean(),np.median(x),np.median(y),np.median(y-x),
                    sum(y>x),sum(y==x),lo,up,np.mean(y[:,None]>x),sum(x<0),sum(y<0)])
    save(out/'stimulus246.tsv','mode rows low high low_median high_median median_diff higher ties min_higher max_higher all_pair_fraction reverse_low reverse_high',rows)
if __name__=='__main__':
    dest=Path(sys.argv[2])
    run(dest)
    pulse(Path(sys.argv[1]),dest)
