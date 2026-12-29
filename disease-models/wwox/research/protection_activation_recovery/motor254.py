"""Public mouse Fig. 4 source data. PMID 37774097. Aggregate results only.
python3 motor254.py SOURCE_DIR OUT
Fetch 42240537 and 42240558 from https://doi.org/10.6084/m9.figshare.24076239.v1
as source-ID.prism. Check within-arm exposure variation before attempting partial correlation.
"""
import csv, io, json, zipfile, hashlib, sys
from collections import Counter
import numpy as np
from pathlib import Path
from ph242 import save
from phase254 import DOSES, holm
from dual253 import exclusion
PIN={'42240537':'4a57b9ee71fa28e83df71f06af360991d53be28c099f4332e321fca3ffddd5b4',
     '42240558':'d1bf9d36b97cdf06ac816a03a165e581eed806bd6ab21c7fac00e18d22743669'}
def load(base,key):
    src=base/('source-'+key+'.prism')
    assert hashlib.sha256(src.read_bytes()).hexdigest()==PIN[key]
    with zipfile.ZipFile(src) as z:
        def js(n):return json.loads(z.read(n))
        for t in js('document.json')['sheets']['data']:
            p=js('data/sheets/'+t+'/sheet.json');w=p['table']
            rows=list(csv.reader(io.StringIO(z.read('data/tables/'+w['uid']+'/data.csv').decode())))
            a=np.array([[float(x)if x else np.nan for x in r[1:]]for r in rows])
            ok=np.isfinite(a);kind=w['format']
            if kind=='xy':
                assert not ok[:,2:].any()
                assert not any(exclusion(r) for r in js('data/sets/'+w['xDataSet']+'.json')['replicates'])
            for k,uid in enumerate(w['dataSets']):
                d=js('data/sets/'+uid+'.json')
                if kind!='xy':
                    assert float((d['title']['string'] if isinstance(d['title'],dict) else d['title']).split()[0])==DOSES[k]
                if kind=='column':
                    assert len(d['replicates'])==1
                    for i in exclusion(d['replicates'][0]):ok[i,k]=False
                else:
                    for part in d['replicate ranges']:
                        ex=exclusion(part['replicate'])
                        if ex:
                            assert part['range']=='0' and kind=='xy'
                            for i in ex:ok[i,1]=False
            yield a,ok
def split(src):
    a,ok=src
    return [v[w]for v,w in zip(a.T,ok.T)]
def exact(x,y):
    # All assignments of labels at fixed group sizes by counting equal-valued sums.
    a,b=len(x),len(y);v=np.r_[x,y];z=np.rint(v*10000).astype(int)
    assert np.allclose(z/10000,v,rtol=0,atol=1e-8)
    d=y.mean()-x.mean(); diff=abs(z.sum()*a-z[:a].sum()*(a+b))
    h=[Counter()for _ in range(a+1)];h[0][0]=1
    for t in z:
        for j in range(a,0,-1):
            h[j].update({s+int(t):n for s,n in h[j-1].items()})
    n=sum(h[a].values());hits=sum(m for s,m in h[a].items()if abs(z.sum()*a-s*(a+b))>=diff)
    loo=[y.mean()-(x.sum()-u)/(a-1) for u in x]+[(y.sum()-t)/(b-1)-x.mean() for t in y]
    return [d,min(loo),max(loo),n,hits/n]
def corr(groups,table):
    a,ok=table
    x,y=a[ok[:,:2].all(1),:2].T
    assert np.array_equal(np.unique(x),DOSES)
    h=np.array([list(DOSES).index(v) for v in x])
    count=[sum(h==i)for i in range(3)]
    assert count==list(map(len,groups))
    match=[sorted(y[h==i])==sorted(z) for i,z in enumerate(groups)]
    ss=sum(np.sum((x[h==i]-u)**2) for i,u in enumerate(DOSES))
    assert ss==0
    return [len(x),len(np.unique(x)),np.corrcoef(x,y)[0,1],int(all(match)),ss,'undefined']
def run(base,out):
    falls,fall_xy,train=list(load(base,'42240537'))
    count,dist,count_xy,dist_xy=list(load(base,'42240558'))
    val=split(falls);a,ok=train
    assert a.shape==(2,39) and np.array_equal(ok[0],ok[1])
    pre,day=[[v[q]for v,q in zip(np.split(r,3),np.split(ok[0],3))]for r in a]
    assert list(map(len,day))==[12]*3
    assert [np.array_equal(sorted(x),sorted(y))for x,y in zip(day,val)]==[True,False,True]
    sets={'falls':val,'distance_per_bout':split(dist),'bout_count':split(count),
          'falls_with_flag':split((falls[0],np.isfinite(falls[0]))),
          'training':pre,'same_table_day':day,
          'day_minus_training':[x-y for x,y in zip(day,pre)]}
    summary=[];test=[]
    for nm,vs in sets.items():
        for k,x in enumerate(vs):
            summary.append([nm,DOSES[k],len(x),np.mean(x),np.median(x),np.std(x,ddof=1)/np.sqrt(len(x))])
        for i,j in [(0,1),(1,2),(0,2)]:
            test.append([nm,DOSES[i],DOSES[j],*exact(vs[i],vs[j])])
    holm(test)
    pooled=[['falls',*corr(val,fall_xy)],['distance_per_bout',*corr(sets['distance_per_bout'],dist_xy)],
            ['bout_count',*corr(sets['bout_count'],count_xy)]]
    save(out/'motor254.tsv','outcome perfusate_mM n mean median sem',summary)
    save(out/'effects254.tsv','outcome low_mM high_mM delta omit_min omit_max assignments p_two_sided holm21',test)
    save(out/'partial254.tsv','outcome n distinct_K pooled_r group_values_agree within_K_SS within_r',pooled)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
