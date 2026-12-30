"""Within-unit movement check on public mouse sessions. Run match288.py CACHE OUT [optional file count].
One observation per session, polarity, optical tag and design.
"""
import numpy as np
from collections import defaultdict
from tag288 import classify
from flash288 import metadata, validity, window
from visual288 import cohort,Path,sys
from interaction249 import dump
def match(rest,run,states):
    n=len(states)
    def average(mask):
        bins,count=np.unique(states[mask],return_counts=True)
        return dict(zip(bins,count))
    a=average(rest);b=average(run)
    both=set(a)&set(b)
    mass={k:min(a[k],b[k])for k in both}
    h=sum(mass.values())
    if h<8:return h,None
    w=np.zeros(n)
    for k in both:
        idx=states==k
        w[idx&rest]=-mass[k]/a[k]
        w[idx&run]=mass[k]/b[k]
    assert np.isclose(w.sum(),0) and np.isclose(np.abs(w).sum(),2*h)
    return h,w/h
def session(cache,row):
    f,p,t,col,t10,masks=metadata(cache,row)
    labels=classify(f,p,t10,0)
    a=row['genotype'].split('-')[0];sid=row['id'];out=[]
    sets=defaultdict(list);counts=defaultdict(list)
    block=np.arange(len(t))//10
    for i in np.flatnonzero(labels['main']):
        ok=validity(p,t-.2,t+.49,p['probe_id'][i],p['group_name'][i])
        s=f[f'u{i}'];b=window(s,t,-.2,0)
        e=window(s,t,.04,.100)/.060-b/.2
        l=window(s,t,.15,.24)/.09-b/.2
        v=np.stack([b/.2,e,l,l-e],axis=1)
        for pol in [-1,1]:
            mask=ok&(col==pol)
            for tag in ['main','paired','five']:
                if not labels[tag][i]:continue
                for design,state in [('raw',block*0),('time',block),('time_pre',block*(b.max()+1)+b)]:
                    k=tag,pol,design
                    h,w=match(mask&masks['rest'],mask&masks['running'],state)
                    counts[k].append(h)
                    if w is not None:sets[k].append(w@v)
    for k,N in counts.items():
        data=sets[k]
        valid=len(data)>=3
        out.append([sid,a,*k,len(N),np.median(N),len(data),int(valid),*(np.median(data,axis=0)if valid else [np.nan]*4)])
    f.close()
    return out
def go(cache,out,limit=None,task='brain_observatory_1.1',name='288'):
    data=[]
    for row in cohort(cache,task)[:limit]:data.extend(session(cache,row))
    dump(out/('movement'+name+'.tsv'),'session line screen polarity design units median_overlap supported usable pre early late diff',data)
if __name__=='__main__':go(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else None)
