"""Public Allen Brain Observatory mouse visual-coding reference.
From project root: flash288.py CACHE OUT [optional maximum number of files for verification only].
Aggregate by unit then session. Times in seconds, spike counts converted to Hz.
"""
import numpy as np
from visual288 import cohort,Path,sys
from interaction249 import dump
from collections import defaultdict
def validity(p,begin,end,probe,group):
    valid=np.ones(len(begin),bool)
    ix=p.get('invalid_tags_index',[])
    assert len(ix)==len(p.get('invalid_start_time',[]))
    for j,k in enumerate(ix):
        fields=p['invalid_tags'][int(ix[j-1]) if j else 0:int(k)]
        if 'EcephysProbe' in fields and str(probe) not in fields and group not in fields:continue
        valid&=(begin>=p['invalid_stop_time'][j])|(end<=p['invalid_start_time'][j])
    return valid
def window(spike,ts,l,r):
    return np.searchsorted(spike,ts+r)-np.searchsorted(spike,ts+l)
def speed(p,t):
    v=p['run_data'];a=p['run_timestamps'];assert v.shape==a.shape and np.all(np.diff(a)>=0)
    def val(i,j):
        b=v[i:j];b=b[np.isfinite(b)]
        return np.median(abs(b)) if len(b)>=15 else np.nan
    return np.array([val(i,j)for i,j in zip(np.searchsorted(a,t-.5),np.searchsorted(a,t-.05))])
def tags(spike,t):
    if len(t)<25:return {'main':False,'loose':False,'strict':False},[np.nan]*3
    base=window(spike,t,-.010,-.002).mean()/.008
    ev=window(spike,t,.001,.009).mean()/.008
    r=ev/(base+1)
    return dict(main=r>2 and ev-base>=10,loose=r>2,strict=r>3 and ev-base>=25),[base,ev,r]
def metadata(cache,row):
    path=cache/(row['id']+'.npz')
    f=np.load(path,allow_pickle=False)
    p={k:f[k] for k in f.files if not k.startswith('u')}
    t=p['flash_start_time'];col=p['flash_color'].astype(float)
    assert np.all(np.isin(col,[-1.,1.]))
    # One held-out session contains a 233.5 ms flash. Exclude its responses
    # without changing the order used to assign trial blocks.
    ok=p['flash_stop_time']-t>.240
    if not ok.all():
        assert row['id']=='789848216' and np.sum(~ok)==1
        col[~ok]=np.nan
    t10=p['tag_start_time'][(abs(p['tag_duration']-.01)<.00001)&(p['tag_stimulus_name']=='pulse')]
    v=speed(p,t)
    masks={'any':ok,'rest':ok&(v<=1),'running':ok&(v>=3)}
    return f,p,t,col,t10,masks
def session(cache,row):
    f,p,t,col,t10,masks=metadata(cache,row)
    n=len(p['area']);arr=defaultdict(list);samples=[];rr=[]
    cond=['pre','early','late','diff','post']
    ntrial=defaultdict(list)
    for i in range(n):
        if not p['valid_data'][i]:continue
        tr=f[f'u{i}'];args=p['probe_id'][i],p['group_name'][i]
        on=validity(p,t10-.01,t10+.01,*args)
        tag,_=tags(tr,t10[on])
        sham,_=tags(tr,t10[validity(p,t10-.21,t10-.19,*args)]-.2)
        samples.append([sum(on)>=25,*[tag[k]for k in tag],sham['main']])
        if not any(tag.values()):continue
        ok=validity(p,t-.2,t+.49,*args)
        b=window(tr,t,-.2,0)/.2
        e=window(tr,t,.04,.100)/.060-b
        l=window(tr,t,.15,.24)/.09-b
        off=window(tr,t,.3,.49)/.19-b
        per_trial=np.stack([b,e,l,l-e,off],axis=1)
        for pol in [-1,1]:
            for mode,keep in tag.items():
                if not keep:continue
                both={}
                for mv,mask in masks.items():
                    h=ok&(col==pol)&mask
                    if h.sum()<8:continue
                    point=per_trial[h].mean(0)
                    both[mv]=point
                    arr[mode,pol,mv].append(point)
                    ntrial[mode,pol,mv].append(h.sum())
                if 'rest'in both and 'running'in both:
                    arr[mode,pol,'run_rest'].append(both['running']-both['rest'])
    line=row['genotype'].split('-')[0];sid=row['id']
    quality=[sid,line,*p['n'],*np.sum(samples,axis=0),len(t),masks['rest'].sum(),masks['running'].sum(),int(p['size']),p['etag'].item().strip('"'),p['spike_hash'].item()]
    for (mode,pol,mv),vals in sorted(arr.items()):
        z=np.array(vals);n=len(z);counts=ntrial[mode,pol,mv]
        rr.append([sid,line,mode,pol,mv,n,min(counts,default=np.nan),int(n>=3),*(np.median(z,0)if n>=3 else [np.nan]*5),sum(z[:,3]<-1e-10)])
    f.close()
    return quality,rr
def summarize(rows):
    x=defaultdict(list);out=[]
    for rec in rows:
        sid,line,mode,pol,mv,n,nt,ok,*v=rec
        if ok:x[line,mode,pol,mv].append([n,*v[:-1]])
    for key,r in sorted(x.items()):
        z=np.array(r)
        out.append([*key,len(z),int(z[:,0].sum()),*np.median(z[:,1:],0),int(sum(z[:,4]<-1e-10)),min(z[:,4]),max(z[:,4])])
    return out
def go(cache,out,limit=None,task='brain_observatory_1.1',name='288'):
    panel=cohort(cache,task)[:limit]
    qa=[];result=[]
    for row in panel:
        q,rs=session(cache,row);qa.append(q);result.extend(rs)
    dump(out/('visual'+name+'.tsv'),'session line total visual selected eligible main loose strict sham flashes rest running bytes etag selected_spikes_sha256',qa)
    dump(out/('mouse'+name+'.tsv'),'session line tag polarity state units min_trials usable pre early late diff post_offset declining_units',result)
    dump(out/('flash'+name+'.tsv'),'line tag polarity state mice unit_appearances pre early late diff post_offset declining_mice min_diff max_diff',summarize(result))
if __name__=='__main__':go(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else None)
