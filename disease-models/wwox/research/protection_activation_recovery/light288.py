"""Public mouse reference timing, fixed challenges independent of tag definition.
Run light288.py CACHE OUT [optional maximum number of files for verification only].
"""
import numpy as np
from collections import defaultdict
from tag288 import classify
from flash288 import metadata, validity, window
from visual288 import cohort,Path,sys
from interaction249 import dump
def pulse_readout(spikes,onsets,l,r):
    v=window(spikes,onsets,l,r)>0
    b=window(spikes,onsets,-r,-l)>0
    n=v.mean(axis=0);p=b.mean(axis=0);v1=n[:2].mean();v2=n[-2:].mean()
    d1=v1-p[:2].mean();d2=v2-p[-2:].mean()
    return [n[0],n[-1],v1,v2,v2-v1,p[:2].mean(),p[-2:].mean(),d1,d2,d2-d1]
def session(cache,row):
    f,p,t,col,t10,masks=metadata(cache,row)
    labels=classify(f,p,t10,0)
    a=row['genotype'].split('-')[0];sid=row['id']
    ix=p['tag_stimulus_name']=='fast_pulses'
    assert set(p['tag_condition'][ix])=={'2.5 ms pulses at 10 Hz'}
    assert np.allclose(p['tag_duration'][ix],1)
    on=p['tag_start_time'][ix];lv=p['tag_level'][ix]
    moving=p['run_timestamps']
    meta=[sid,a,len(on),len(t10),','.join(map(str,np.unique(lv))),float(on.min()-t.max()),int(np.sum((on>moving.min())&(on+1<moving.max())))]
    out=[];groups=defaultdict(list)
    for i in np.flatnonzero(labels['main']):
        ok=validity(p,on-.01,on+1,p['probe_id'][i],p['group_name'][i])
        s=f[f'u{i}']
        for power in ['all',*np.unique(lv)]:
            use=ok if power=='all' else ok&(lv==power)
            if use.sum()<(25 if power=='all' else 8):continue
            base=on[use,None]+np.arange(10)[None,:]*.1
            for label,offset,l,r in [('signal',0,.004,.009),('shift',0,.005,.010),('middle',.05,.004,.009)]:
                v=pulse_readout(s,base+offset,l,r)
                for tag,sel in labels.items():
                    if sel[i]:groups[tag,label,power].append(v)
    for (tag,win,level),data in groups.items():
        valid=len(data)>=3
        out.append([sid,a,tag,win,level,len(data),int(valid),*(np.median(data,axis=0) if valid else [np.nan]*10)])
    f.close()
    return meta,out
COLS='first last early late raw_diff pre_early pre_late early_adj late_adj adj_diff'
def go(cache,out,limit=None,task='brain_observatory_1.1',name='288'):
    timings=[];detail=[];summary=[];sets=defaultdict(list)
    for row in cohort(cache,task)[:limit]:
        tm,resp=session(cache,row);timings.append(tm);detail.extend(resp)
        for sid,a,tag,window,level,n,use,*v in resp:
            if use and level=='all':sets[a,tag,window].append(v)
    for info,data in sorted(sets.items()):
        arr=np.array(data);summary.append([*info,len(data),*np.median(arr,0),int(sum(arr[:,-1]<-1e-10))])
    dump(out/('timing'+name+'.tsv'),'session line trains singles_10ms levels gap_s run_covered',timings)
    dump(out/('light'+name+'.tsv'),'session line screen window level n eligible '+COLS,detail)
    dump(out/('prob'+name+'.tsv'),'line screen window mice '+COLS+' fewer_adjusted',summary)
if __name__=='__main__':go(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else None)
