"""Specificity of 10 ms tags in the mouse archive. Use beside flash288.py.
From project root tag288.py CACHE OUT [optional maximum number of files for verification only].
"""
import numpy as np
from scipy.stats import binom
from collections import defaultdict
from flash288 import metadata,cohort,window,validity,tags,dump,Path,sys
def bh(p):
    rank=np.argsort(p)
    keep=np.zeros(len(rank),bool)
    idx=np.flatnonzero(p[rank]<=.05*np.arange(1,len(p)+1)/len(p))
    if len(idx):keep[rank[:idx[-1]+1]]=True
    return keep
def test(spk,t,l,r,lb,rb):
    before=window(spk,t,lb,rb)>0
    after=window(spk,t,l,r)>0
    discord=(after!=before).sum();win=(after&~before).sum()
    return int(2*win)-int(discord),float(binom.sf(win-1,discord,.5))
def classify(f,p,t10,off):
    t10=t10-off
    t5=p['tag_start_time'][(abs(p['tag_duration']-.005)<.00001)&(p['tag_stimulus_name']=='pulse')]-off
    stats=[]
    for i in range(len(p['area'])):
        args=p['probe_id'][i],p['group_name'][i]
        a=t10[validity(p,t10-.01,t10+.01,*args)]
        b=t5[validity(p,t5-.01,t5+.005,*args)]
        spk=f[f'u{i}']
        paired,pvalue=test(spk,a,.001,.009,-.010,-.002)
        other,p2=test(spk,b,.001,.004,-.005,-.002)
        res,stat=tags(spk,a)
        stats.append([p['valid_data'][i]and len(a)>=25,len(b)>=25,res['main'],res['strict'],pvalue,other,p2])
    s=np.array(stats);el=s[:,0].astype(bool)
    reject=np.zeros(len(s),bool);reject[el]=bh(s[el,4])
    x=el&(s[:,2]>0)
    return dict(main=x,paired=x&reject,five=x&reject&(s[:,1]>0)&(s[:,5]>=3),five05=x&reject&(s[:,1]>0)&(s[:,5]>=3)&(s[:,6]<=.05))
def session(cache,row):
    f,p,t,col,t10,masks=metadata(cache,row)
    labels=classify(f,p,t10,0)
    a=row['genotype'].split('-')[0];sid=row['id']
    count=[];resp=[];sets=defaultdict(list)
    for lag in (0,.1,.2,.3,.4):
        screen=classify(f,p,t10,lag)if lag else labels
        count.append([sid,a,lag,*[int(v.sum()) for v in screen.values()]])
    for i in np.flatnonzero(labels['main']):
        ok=validity(p,t-.2,t+.49,p['probe_id'][i],p['group_name'][i])
        tr=f[f'u{i}']
        pre=window(tr,t,-.2,0)/.2
        e=window(tr,t,.04,.100)/.060-pre
        l=window(tr,t,.15,.24)/.09-pre
        y=np.stack([pre,e,l,l-e],axis=1)
        for pol in [-1,1]:
            fmask=ok&(col==pol)
            for tag,flag in labels.items():
                if not flag[i]:continue
                both={}
                for mv,mask in masks.items():
                    h=fmask&mask
                    if h.sum()<8:continue
                    point=y[h].mean(0);both[mv]=point
                    sets[tag,pol,mv].append(point)
                if 'rest'in both and 'running'in both:
                    sets[tag,pol,'run_rest'].append(both['running']-both['rest'])
    for (tag,pol,mv),arr in sorted(sets.items()):
        valid=len(arr)>=3
        resp.append([sid,a,tag,pol,mv,len(arr),int(valid),*(np.median(arr,0)if valid else [np.nan]*4)])
    f.close()
    return count,resp
def go(cache,out,limit=None,task='brain_observatory_1.1',name='288'):
    tests=[];resp=[]
    for row in cohort(cache,task)[:limit]:
        t,r=session(cache,row);tests.extend(t);resp.extend(r)
    dump(out/('sham'+name+'.tsv'),'session line lag main paired five five05',tests)
    dump(out/('tag'+name+'.tsv'),'session line tag polarity state units usable pre early late diff',resp)
if __name__=='__main__':go(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else None)
