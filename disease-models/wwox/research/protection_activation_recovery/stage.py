"""Compare final epoch and preceding modal sleep stage. Public Sleep-EDF SC."""
from pathlib import Path
import collections,re,sys
import numpy as np
from wake import files,intervals,save


def histories(data):
    chunks=re.findall(rb'\+([\d.]+)\x15([\d.]+)\x14Sleep stage (.)\x14',data)
    timeline=[]
    for t,d,b in chunks:
        timeline.extend(['?']*(int(t)//30-len(timeline)))
        timeline.extend([b.decode()]*(int(d)//30))
    s=set('1234R')
    records=[]
    for i,stage in enumerate(timeline):
        if not i or stage!='W' or timeline[i-1] not in s:continue
        pos=i+1
        while pos<len(timeline) and timeline[pos]=='W':pos+=1
        if pos==len(timeline) or timeline[pos] not in s:continue
        history=timeline[max(0,i-10):i]
        latest=history[-1]
        complete=len(history)==10 and set(history)<=s
        modal='?'
        if complete:
            counts=collections.Counter(history).most_common()
            if len(counts)==1 or counts[0][1]>counts[1][1]:
                modal=counts[0][0]
        records.append((latest,latest if complete else '?',modal,30*(pos-i)))
    assert [(s,d) for s,_,_,d in records]==[(s,d) for s,d,b in intervals(data) if b]
    return records


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    by={}
    for h,f in files(cache):
        name=Path(f).name
        by[name[3:5],int(name[5])]=histories((cache/(h+'.tal')).read_bytes())
    rows=[]
    for k,label in enumerate(['last','last_5min_support','mode_5min']):
        for threshold in (1,2,3):
            values=collections.defaultdict(dict)
            for pair,r in by.items():
                for st in ('2','R'):
                    a=[d>=120 for *cond,d in r if cond[k]==st]
                    if len(a)>=threshold:values[pair[0]][pair[1],st]=np.mean(a)
            selected=[v for v in values.values() if len(v)==4]
            if not selected:continue
            base=np.array([[v[j,st] for j in (1,2) for st in ('2','R')] for v in selected])
            gap=base[:,1::2]-base[:,::2]
            nz=gap.prod(axis=1)
            rows.append([label,threshold,len(selected),*base.mean(0),*gap.mean(0),
                         (nz>0).sum(),(nz<0).sum(),(nz==0).sum()])
    save(out/'stage.tsv','stage min_runs people N2_first REM_first N2_second REM_second gap_first gap_second same opposite tied',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

