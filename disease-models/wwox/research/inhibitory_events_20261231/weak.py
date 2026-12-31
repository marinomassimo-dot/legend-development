"""Public contrast sensitivity in the separate mouse archive. Local array helper."""
import json,re,numpy as np,sys
from pathlib import Path
from ranks import roc,dump,summary,read
def extract(z):
    rows=z['channels.brainLocation']
    assert rows[0].endswith('allen_ontology')
    loc=np.array([i.split('\t')[-1] for i in rows[1:]])
    pc=z['clusters.peakChannel'].astype('i')-1
    assert np.min(pc)>=0 and np.max(pc)<len(loc)
    labels=loc[pc];q=z['clusters._phy_annotation']==2
    return {'VISp':np.where(q & np.isin(labels,['VISp','VISp1','VISp2/3','VISp4','VISp5','VISp6a','VISp6b']))[0],'CA1':np.where(q & (labels=='CA1'))[0]}
def count(z,event,win):
    k=event+'_';ix=z[k+'offsets'];u=z[k+'u'];t=z[k+'lag'];q=(t>=win[0]/1000)&(t<win[1]/1000)
    idx=np.searchsorted(ix[1:],np.flatnonzero(q),side='right')
    nu=len(z['clusters.peakChannel']);assert len(ix)==len(z[event])+1 and u.max()<nu
    return np.bincount(u[q].astype('i8')+(idx*nu),minlength=nu*(len(ix)-1)).reshape(-1,nu).T
def conditions(z):
    onset=z['trials.visualStim_times'];l=z['trials.visualStim_contrastLeft'];r=z['trials.visualStim_contrastRight']
    good=np.isfinite(onset+l+r)
    total=l+r;one=(l*r==0)&good
    base=(z['trials.repNum']==1)&good
    levels=sorted(np.unique(total[one&(total>0)]))
    assert len(levels)>=2
    weak=one&(total==levels[0]);high=one&(total==levels[-1])
    zero=one&(total==0)
    return onset,l,r,levels,good,base,weak,high,zero
def compare(c,ref):
    a=roc(c,ref)
    return dict(p=float((c>0).mean()),blank=float((ref>0).mean()),dp=float((c>0).mean()-(ref>0).mean()),spikes=float(c.mean()),base_count=float(ref.mean()),dc=float(c.mean()-ref.mean()),auc=float(a.mean()),above=float((a>.5).mean()))
def subsets(z):
    onset,l,r,levels,good,base,weak,high,zero=conditions(z)
    keep=z['trials.included'].astype(bool)
    cue=z['trials.goCue_times']
    yield 'primary',base,base
    yield 'included',base&keep,base&keep
    yield 'pre_cue',base&(cue>onset+.13),base&(cue>onset+.13)
    for x,label in [(l,'left'),(r,'right')]:yield label,base&(x>0),base
    moves=z.get('wheelMoves.intervals',None)
    if moves is not None and moves.ndim==2 and moves.shape[1]==2:
        ok=~((moves[None,:,0]<(onset[:,None]+.13))&(moves[None,:,1]>(onset[:,None]-.17))).any(axis=1)
        yield 'still',base&ok,base&ok
    yield 'all',good,good
    yield 'prior_blank',base&np.r_[False,zero[:-1]],base&np.r_[False,zero[:-1]]
    yield 'prior_high',base&np.r_[False,high[:-1]],base&np.r_[False,high[:-1]]
def run(src,out):
    log=json.loads((src/'archive.json').read_text())
    assert log['md5']=='e7b684888dfdc350e5b6a4baf04221e0'
    info=[];a=[];mice={}
    for row in log['files']:
        name=row['name'];i=row['i'];mouse=mice.setdefault(name.split('_')[0],len(mice)+1)
        assert row['status']=='ok'
        with np.load(src/f'file{i}.npz') as ff:z=dict(ff)
        loc=extract(z)
        onset,l,r,lev,good,base,w,h,b=conditions(z)
        ev='trials.visualStim_times'
        bins={label:count(z,ev,win)for label,win in [('post',(30,130)),('pre',(-170,-70)),('long',(30,230))]}
        assert int(z['trials.repNum'].min())==1
        info.append(dict(file=i,mouse=mouse,low=lev[0],high=lev[-1],slots=len(onset),base=int(base.sum()),weak=int((base&w).sum()),strong=int((base&h).sum()),blank=int((base&b).sum()),**{k:len(v)for k,v in loc.items()}))
        for area,ids in loc.items():
            if not len(ids):continue
            for key,sel,controls in subsets(z):
                for cond,t in [('weak',w),('strong',h)]:
                    c=sel&t;ref=controls&b
                    if min(c.sum(),ref.sum())<3:continue
                    for typ,x in bins.items():
                        res=compare(x[ids][:,c],x[ids][:,ref])
                        a.append(dict(file=i,mouse=mouse,area=area,subset=key,condition=cond,window=typ,n=len(ids),image=int(c.sum()),blank_trials=int(ref.sum()),**{k:round(v,8)for k,v in res.items()}))
    dump(out/'weak_support.tsv',info);dump(out/'weak.tsv',a)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
