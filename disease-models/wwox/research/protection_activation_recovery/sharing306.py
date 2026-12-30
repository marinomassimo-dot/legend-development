"""Run from repository root with CACHE OUT as in cycle 304. Healthy reference only."""
import csv
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
from coincide297 import data,clock,selections
from interaction249 import dump
sys.path.insert(0,str(Path(__file__).resolve().parents[4]/'framework/scripts'))
from loop4_checks import baseline,coverage

def read_pairs(q):
    sets=defaultdict(dict)
    for a,z in data(q,clock(q)):
        if not a['main']:continue
        for model,v,w in selections(z):
            uid=(a['slice_id'],a['driver'],a['target'])
            d=sets[model,a['label']]
            assert uid not in d
            d[uid]=v
    return sets

def flags(v,threshold=0.):
    return ((v[:2]>threshold)&(v[5:7]>threshold)&(v[7:9]>threshold)).astype(int)

def prior(sets,out):
    with open(out/'joint304.tsv')as f:
        ref={r['path']:r for r in csv.DictReader(f,delimiter='\t')if r['criterion']=='all'}
    seen=[]
    for (m,lab),d in sets.items():
        if m!='strict_both':continue
        r=ref[lab];x,y=np.array([flags(v)for v in d.values()]).T
        for k,t in zip(['first','later','both'],[x.sum(),y.sum(),(x*y).sum()]):
            baseline(k,t,int(r[k]),axes=[('pair',len(x))],reference_axes=[('pair',int(r['pairs']))],
                     settings=(lab,m),reference_settings=(r['path'],'strict_both'),atol=0.)
        seen.append(lab)
    assert coverage('joint304/all',ref,seen,required=['first','later','both'],available=r)['status']=='complete'

def dyads(d):
    for i,j in combinations(sorted(d),2):
        if i[0]!=j[0]:continue
        label='driver' if i[1]==j[1] else ('receiver' if i[2]==j[2] else 'disjoint')
        yield label,i,j

def summarize(sets,out):
    report=[]
    for (model,lab),d in sorted(sets.items()):
        for cutoff in (0.,.020):
            x={k:flags(v,cutoff)for k,v in d.items()}
            for name in ['driver','receiver','disjoint']:
                pairs=[(i,j)for z,i,j in dyads(x)if z==name]
                units=set(k for p in pairs for k in p)
                slices=sorted(set(k[0]for k in units))
                for n,t in enumerate(['first','later','both']):
                    y={k:(int(v[n])if n<2 else int(v.all()))for k,v in x.items()}
                    a=sum(y[i]*y[j]for i,j in pairs)
                    b=sum(y[i]!=y[j]for i,j in pairs)
                    c=len(pairs)-a-b
                    zr=[np.mean([y[i]!=y[j]for i,j in pairs if i[0]==s])for s in slices]
                    report.append([model,lab,cutoff,name,t,len(d),len(units),len(slices),len(pairs),a,b,c,
                                   np.mean(zr)if zr else 'NA'])
    dump(out/'sharing306.tsv','rule path cutoff_mV shared window connections represented slices comparisons yes_yes discordant no_no discordant_equal_slice',report)

if __name__=='__main__':
    q,out=map(Path,sys.argv[1:])
    sets=read_pairs(q);prior(sets,out);summarize(sets,out)
