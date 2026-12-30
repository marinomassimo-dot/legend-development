"""Public mouse reference transfer. Run pop289.py CACHE OUT with Allen caches from 288.
Pass 'first' as optional third argument for original protocol files only.
"""
import numpy as np
from pathlib import Path
import sys
import flash288 as flash
import tag288 as tag
import light288 as light
import match288 as motion
import count288 as trialcheck
from interaction249 import dump
from collections import defaultdict
PANELS=['brain_observatory_1.1','functional_connectivity']
def aggregate(cache,row):
    f,p,t,c,t10,states=flash.metadata(cache,row)
    lab=tag.classify(f,p,t10,0)
    line=row['genotype'].split('-')[0]
    trial=np.arange(len(t));g=defaultdict(list)
    for i in np.flatnonzero(p['valid_data']):
        loc=(p['probe_id'][i],p['group_name'][i])
        ok=flash.validity(p,t-.2,t+.49,*loc)
        s=f[f'u{i}']
        h=flash.window(s,t,-.2,0)
        e=flash.window(s,t,.040,.100)/.060-h/.2
        l=flash.window(s,t,.15,.24)/.09-h/.2
        v=np.stack([h/.2,e,l,l-e],axis=1)
        for pol in [-1,1]:
            keep=ok&(c==pol)
            if keep.sum()<8:continue
            val=v[keep].mean(0)
            for k,include in [('all',True),('VISp',p['area'][i]=='VISp'),('outside',not lab['main'][i]),('main',lab['main'][i]),('paired',lab['paired'][i])]:
                if include:g[pol,k,'unrestricted'].append(val)
            rest=keep&states['rest'];run=keep&states['running']
            if min(rest.sum(),run.sum())<8:continue
            for key,code in [('raw',0*h),('pre',h),('time',trial//10),('time_pre',(trial//10)*(1+h.max())+h),('long_pre',(trial//30)*(1+h.max())+h)]:
                n,w=motion.match(rest,run,code)
                if w is not None:g[pol,'all',key].append(w@v)
    f.close()
    out=[]
    for pol in [-1,1]:
        for group,measure in [(k,'unrestricted')for k in ('all','VISp','outside','main','paired')]+[('all',k)for k in ('raw','pre','time','time_pre','long_pre')]:
            data=g[pol,group,measure];n=len(data);z=np.array(data)
            if n>=3:
                v=[*np.median(z,axis=0),np.mean(z[:,3]),int(np.sum(z[:,3]<-1e-10)),int(np.sum(abs(z[:,3])<=1e-10))]
            else:v=[np.nan]*7
            out.append([row['id'],line,pol,group,measure,len(g[pol,'all','unrestricted']),n,int(n>=3),*v])
    return out
def go(cache,out,task,ver):
    tab=[]
    for row in flash.cohort(cache,task):
        tab.extend(aggregate(cache,row))
    dump(out/('population'+ver+'.tsv'),'session line polarity pool design eligible supported usable pre early late diff mean_diff negative tied',tab)
    from csv import DictReader
    with (out/('tag'+ver+'.tsv')).open()as f:
        m={(r['session'],int(r['polarity']),r['tag']):float(r['diff'])for r in DictReader(f,delimiter='\t') if r['tag']in ('main','paired')and r['state']=='any'and r['usable']=='1'}
    q={(s,pol,k):v[3]for s,a,pol,k,b,_,_,ok,*v in tab if k in ('main','paired')and ok}
    assert set(m)==set(q) and all(abs(m[k]-q[k])<1e-6 for k in m)
    assert all(abs(v[0])<1e-6 for _,_,_,_,b,_,_,ok,*v in tab if b.endswith('pre') and ok)
    return tab
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:3])
    if len(sys.argv)>3:
        if sys.argv[3]=='first':go(cache,out,PANELS[0],'288')
        else:raise ValueError('Unknown protocol')
    else:
        task=PANELS[1]
        assert not {x['specimen_id'] for x in flash.cohort(cache,task)}&{x['specimen_id'] for x in flash.cohort(cache,PANELS[0])}
        for mod in (flash,tag,light,motion,trialcheck):mod.go(cache,out,task=task,name='289')
        for x,t in enumerate(PANELS):go(cache,out,t,str(288+x))
