"""Public Allen paired measurements in mouse. Run command291.py CACHE OUT on events280 + r2.1 small.
Opportunities with no recorded presynaptic spike carry zero only as a command-level sensitivity.
"""
from time287 import events,matrix,usable,Path,sys,dump
import numpy as np
from collections import defaultdict

def samples(cache):
    for a,v in events(cache):
        if not a['qc_pass'] or not a['main'] or not len(v['k']):continue
        t=matrix(v)
        if t['onset'].shape[1]!=13:continue
        ix=np.lexsort((v['onset'],v['rec']))
        n=t['onset'].shape[0]
        for col in ['sq','rq','stim']:
            t[col]=v[col][ix].reshape(n,12)
        for hz in [10,20,50,100]:
            sel=usable(t,hz)
            if np.any(sel):yield a,hz,{k:z[sel,:9]for k,z in t.items() if isinstance(z,np.ndarray)}
def classify(t):
    one=t['one']==1;fit=t['fit']==1;zero=t['ns']==0
    return (one&fit).all(1),((one&fit)|zero).all(1),zero
def analysis(cache,out):
    summary=defaultdict(list);cov=defaultdict(lambda:np.zeros(13,int))
    for a,hz,t in samples(cache):
        complete,possible,zero=classify(t)
        key=a['label'],hz
        changed=possible&~complete
        cov[key]+=np.array([len(possible),zero.sum(),(t['ns']>1).sum(),np.isnan(t['ns']).sum(),complete.sum(),possible.sum(),changed.sum(),(changed&zero.all(1)).sum(),(zero&(t['sq']==1)).sum(),(zero&(t['rq']==1)).sum(),(zero&(t['fit']==1)).sum(),(zero&(t['ns']!=0)).sum(),(zero&possible[:,None]).sum()])
        if complete.sum()<3:continue
        value=np.where(zero,0,t['mv'])
        for flag,keep in [('all',possible),('any',possible&~zero.all(1)),('qc',possible&((~zero)|((t['sq']==1)&(t['rq']==1))).all(1)),('first',possible&~zero[:,0])]:
            assert np.all(keep[complete]) and np.isfinite(value[keep]).all()
            m=value[complete].mean(0);w=value[keep].mean(0)
            for name,j in [('second',[1]),('late',[6,7]),('after',[8])]:
                h=m[j].mean()-m[0];g=w[j].mean()-w[0]
                summary[key+(flag,name)].append((a['experiment_id'],a['driver'],int(keep.sum()-complete.sum()),m[0],w[0],m[j].mean(),w[j].mean(),h,g,g-h))
    dump(out/'zeros291.tsv','path hz attempts missing_spike multiple unknown complete included added silent spike_qc_of_zero target_qc_of_zero fitted_zero impossible zero_included',[list(k)+z.tolist() for k,z in sorted(cov.items())])
    agg=[]
    for key,v in sorted(summary.items()):
        z=np.array(v)
        for subset,include in [('same_pairs',np.ones(len(z),bool)),('changed',z[:,2]>0)]:
            x=z[include]
            if not len(x):continue
            u,w=x[:,7],x[:,8];e=1e-10
            agg.append([*key,subset,len(x),len(np.unique(x[:,0])),len(np.unique(x[:,1])),x[:,2].sum(),*np.median(x[:,3:],axis=0),np.median(abs(u-w)),np.sum((u<-e)&(w>e)),np.sum((u>e)&(w<-e)),np.sum(abs(u-w)>.05)])
    dump(out/'command291.tsv','path hz screen measure subset pairs experiments drivers added_sweeps complete_first command_first complete_later command_later complete_change command_change increment median_abs decline_to_gain gain_to_decline abs_over_50uV',agg)
if __name__=='__main__':analysis(*map(Path,sys.argv[1:]))
