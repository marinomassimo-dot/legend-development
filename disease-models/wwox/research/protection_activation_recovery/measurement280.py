"""r2.1, mouse, command and fitted-amplitude audit. Aggregate output only.
Run python3 measurement280.py DB_CACHE OUTPUT after events280.py.
"""
from events280 import PAIRS,VARS,np,group,connect,HASH,Path,sys
from interaction249 import dump
from collections import Counter,defaultdict
TYPES=['all','pvalb_E','sst_E','E_pvalb','E_sst']
def pairs(q):
    db=connect(q,'medium',None)
    with np.load(q/'events280.npz',allow_pickle=False) as dat:
        assert dat['hash'].item()==HASH
        for a in db.execute(PAIRS):
            yield a,dat[str(a['pair_id'])]
def view(a,x):
    r=dict(zip(VARS,x.T))
    r['fit']=(r['iq' if a['sign']=='in' else 'eq']==1)&np.isfinite(r['amp'])
    r['one']=(r['ns']==1)&np.isfinite(r['time'])
    r['mv']=r['amp']*(-1000 if a['sign']=='in' else 1000)
    return r
def stats(u):
    r=u['fit']
    m=Counter(cmd=len(r),none=np.sum(u['ns']==0),spike=np.sum(u['one']),multi=np.sum(u['ns']>1),
              missing=np.sum(~np.isfinite(u['ns'])),single_no_time=np.sum((u['ns']==1)&~np.isfinite(u['time'])),response=np.isfinite(u['pr']).sum(),fit=r.sum(),
              allgood=(r&u['one']).sum(),fit_no_spike=(r&(u['ns']==0)).sum())
    return m
def matrix(u):
    # No offset inferred from the name of a column. Check pulse ids against onset order.
    order=np.lexsort((u['onset'],u['rec']))
    if not len(order):return None
    ids,blocks=np.unique(u['rec'][order],return_inverse=True)
    rank=u['k'][order].astype(int)
    key=blocks*100+rank
    assert len(key)==len(np.unique(key))
    low,high=rank.min(),rank.max()
    assert low in (0,1) and high-low in (11,61)
    assert len(key)==len(ids)*(high-low+1)
    rank=rank-low
    assert np.all(np.diff(rank.reshape(len(ids),-1),axis=1)==1)
    t={}
    for k in ('amp','mv','onset','fit','one','freq','gap','time','noise','ns','prev','delay','v','sd','err','src','stim'):
        out=np.full((len(ids),int(high-low)+2),np.nan)
        out[blocks,rank]=u[k][order]
        t[k]=out
    t['low']=low
    for v in t['onset']:
        assert np.all(np.diff(v[np.isfinite(v)])>=0)
    return t
def med(x):
    return float(np.median(x)) if len(x) else np.nan
def close(x,y):
    return np.isclose(x,y,rtol=1e-6,atol=1e-10,equal_nan=True)
def metrics(a,x,t):
    count=stats(x)
    count.update(pairs=1,used=int(len(x['k'])>0),qc=int(bool(a['qc_pass'])),
                 n_match=int(count['fit']==a['n_source_events']))
    if t is None:return count
    f=t['fit']==1
    count['sweeps']=len(f)
    count['zero']=int(t['low']==0)*len(f)
    count['long62']=np.isfinite(t['onset'][:,12]).sum()
    count['full_pattern']=np.all(np.isfinite(t['onset'][:,:12]),1).sum()
    for off in (0,1):
        m=f[:,off]&(t['freq'][:,off]==50)
        both=m&f[:,off+1]
        first=med(t['amp'][m,off])
        second=med(t['amp'][both,off+1])
        ab=both&(t['amp'][:,off]!=0)
        ppr=med(t['amp'][ab,off+1]/t['amp'][ab,off])
        n=a['pulse_amp_90th_percentile']
        ini=med((t['amp'][both,off+1]-t['amp'][both,off])/n) if n else np.nan
        gap=(abs(t['gap'][:,off]-.250)<=.005)&np.all(f[:,off:off+9],1)
        rec=med((t['amp'][gap,off+8]-t['amp'][gap,off])/n) if n else np.nan
        for key,z in zip(['pulse_amp_first_50hz','pulse_amp_stp_initial_50hz','paired_pulse_ratio_50hz','stp_initial_50hz','stp_recovery_single_250ms'],[first,second,ppr,ini,rec]):
            if a[key] is not None:
                count['n_'+key]=1
                count[str(off)+'_'+key]=int(close(z,a[key]))
            elif np.isfinite(z):
                count[str(off)+'_extra_'+key]=1
                count[str(off)+'_unpassed_extra_'+key]=int(not a['qc_pass'])
    return count
def main(q,out):
    tbl=defaultdict(Counter)
    fs=defaultdict(Counter)

    for a,z in pairs(q):
        u=view(a,z)
        t=matrix(u)
        counts=metrics(a,u,t)
        for label in ('all',group(a)):
            if label=='other':continue
            tbl[label].update(counts)
            if t is None or t['onset'].shape[1]!=13:continue
            for hz in [20,50,'any']:
                rows=np.isfinite(t['onset'][:,0]) if hz=='any' else t['freq'][:,0]==hz
                if not rows.any():continue
                g=fs[label,hz];g.update(pairs=1,qc=int(bool(a['qc_pass'])),first=rows.sum())
                for k in [1,2,8,9,12]:
                    tag=str(k)
                    full=rows & np.isfinite(t['onset'][:,0])
                    for j,what in [('cmd',np.isfinite(t['onset'])),('spk',t['one']==1),('fit',t['fit']==1),('both',(t['one']==1)&(t['fit']==1))]:
                        hit=full&what[:,:k].all(1)
                        g[j+tag]+=hit.sum();g['pair'+j+tag]+=int(hit.any())
                    if k==9:
                        m=full&np.isfinite(t['onset'][:,8]);delta=t['onset'][:,8]-t['onset'][:,7]
                        g['gapvalid']+=(m&(abs(delta-t['gap'][:,0])<.0002)).sum()
                        g['gapvalid2']+=(m&(abs(delta-t['gap'][:,0])<=.002)).sum()
                        g['gapvalid5']+=(m&(abs(delta-t['gap'][:,0])<=.005)).sum()
                        nom=m&(abs(t['gap'][:,0]-.25)<=.005)
                        g['nominal250']+=nom.sum()
                        g['confirmed250']+=(nom&(abs(delta-.25)<=.005)).sum()
                        g['gapstored']+=(m&np.isfinite(t['gap'][:,0])).sum()
    for name,v in [('measurement',tbl),('opportunity',fs)]:
        keys=sorted(set().union(*(set(w)for w in v.values())))
        dims=['projection']+(['freq'] if name=='opportunity'else [])
        rows=[([k] if type(k)==str else list(k))+[int(t[key])for key in keys]for k,t in v.items()]
        dump(out/(name+'280.tsv'),' '.join(dims+keys),rows)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
