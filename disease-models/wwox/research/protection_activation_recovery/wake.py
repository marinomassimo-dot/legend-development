"""Aggregate ordinary waking runs. No participant-level output.
Derived from Sleep-EDF Expanded SC, B Kemp et al., PhysioNet 1.0.0, ODC-By 1.0.
"""
import collections
from pathlib import Path
import re
import sys
import numpy as np
from get_hypnograms import files
from statecell import save


def intervals(data):
    terms = re.findall(rb'\+([\d.]+)\x15([\d.]+)\x14Sleep stage (.)\x14',data)
    assert len(terms)==data.count(b'Sleep stage ')
    t=0
    runs=[]
    for start,length,stage in terms:
        assert float(start)>=t and float(start)%30==float(length)%30==0
        if float(start)>t:
            runs.append(['?',int(float(start))-t])
        t=int(float(start))+int(float(length))
        s=stage.decode()
        if runs and runs[-1][0]==s:
            runs[-1][1]+=int(float(length))
        else:
            runs.append([s,int(float(length))])
    out=[]
    sleep='1234R'
    for i,(v,d) in enumerate(runs):
        if i and v=='W' and runs[i-1][0] in sleep:
            after=runs[i+1][0] if i+1<len(runs) else '?'
            out.append((runs[i-1][0],d,after in sleep))
    return out


def read(cache):
    pairs={}
    for digest,filename in files(cache):
        name=Path(filename).name
        pair=(name[3:5],int(name[5]))
        assert pair not in pairs and pair[1] in (1,2)
        pairs[pair]=intervals((cache/(digest+'.tal')).read_bytes())
    assert len({k[0] for k in pairs})==78
    return pairs


def ranks(x):
    labels,inv,n=np.unique(x,return_inverse=True,return_counts=True)
    return (np.cumsum(n)-(n-1)/2)[inv]


def rerank(d1,d2):
    ix=sorted(set(d1)&set(d2))
    x=np.array([d1[k] for k in ix])
    y=np.array([d2[k] for k in ix])
    return len(ix),np.mean(x),np.mean(y),np.median(y-x),np.mean(y-x),np.corrcoef(ranks(x),ranks(y))[0,1]


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    daily=read(cache)
    summary={}
    rows=[]
    for name,predicate in [('bounded',lambda s,d,b:b),('all_onsets',lambda s,d,b:True),
                           ('REM',lambda s,d,b:b and s=='R'),('N2',lambda s,d,b:b and s=='2')]:
        for night in (0,1,2):
            byperson=collections.defaultdict(list)
            for (p,n),a in daily.items():
                if night==0 or n==night:
                    byperson[p].extend(d for s,d,b in a if predicate(s,d,b))
            for landmark,target in [(30,60),(30,120),(60,120),(60,150),(30,300)]:
                q={p:np.array(z)[np.array(z)>=landmark] for p,z in byperson.items()}
                rates={p:(z>=target).mean() for p,z in q.items() if z.size}
                summary[name,night,landmark,target]=rates
                den=sum(z.size for z in q.values())
                num=sum((z>=target).sum() for z in q.values())
                rows.append([name,night,landmark,target,len(rates),den,num,num/den,
                             np.mean(list(rates.values())),np.median(list(rates.values()))])
    save(out/'wake.tsv','sample night already_s target_s people runs retained pooled equal_person median_person',rows)
    rows=[]
    for label in ('bounded','all_onsets','REM','N2'):
        for t in ((30,120),(60,120),(60,150)):
            rows.append([label,'first_vs_second',*t,*rerank(summary[label,1,*t],summary[label,2,*t])])
    for n in (0,1,2):
        for t in ((30,120),(60,120),(60,150)):
            rows.append(['N2_vs_REM',n,*t,*rerank(summary['N2',n,*t],summary['REM',n,*t])])
        for a,b in [('bounded','all_onsets')]:
            rows.append([a+'_vs_'+b,n,30,120,*rerank(summary[a,n,30,120],summary[b,n,30,120])])
        for target in [120,150]:
            rows.append(['entry30_to120_vs_entry60',n,60,target,
                         *rerank(summary['bounded',n,30,120],summary['bounded',n,60,target])])
    save(out/'wake_pairs.tsv','sample comparison landmark2 target2 people mean_first mean_second median_change mean_change spearman',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

