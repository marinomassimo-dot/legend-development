"""Third mouse set. Negative control using nominally unconnected inputs.
One value per sweep then experiment, no animal count inferred.
"""
from decay import *
def matched(vv,criterion,measure,post):
    pairs=defaultdict(list)
    for (i,s),rr in vv.items():
        a=[v for v in rr if v['arm']==1]
        b=[v for v in rr if v['arm']!=1]
        if criterion=='blank':
            a,b=[v for v in b if v[post]>=500],[v for v in b if v[post]<500]
        elif criterion=='both':
            a,b=([v for v in arm if v[post]>=500] for arm in [a,b])
        elif criterion=='other':
            a,b=[v for v in a if v[post]>=500],[v for v in b if v[post]<500]
        elif criterion=='connected':
            a,b=[v for v in a if v[post]<500],[v for v in b if v[post]>=500]
        if not (a and b):continue
        pairs[i].append(np.mean([v[measure] for v in a])-np.mean([v[measure]for v in b]))
    return pairs

def calc(folder,out,begin,end,tag):
    selected=select(folder)
    rows=dataset(folder,begin,end)
    history(rows,folder,begin,end)
    freq=Counter();clock=[];data=[];swaps=[]
    for i in range(begin,end+1):
        vv=[v for v in rows if v['idx']==i]
        if not vv:continue
        with np.load(folder/(selected[i]['ext_id']+'.npz'))as f:
            spikes=np.split(f['cs'],np.cumsum(f['ns'])[:-1])
            for v,cs,p in zip(vv,spikes,f['p'],strict=True):
                for j,k in enumerate(p):
                    actual=cs[(cs>=k)&(cs<k+8)]-k
                    v['t'+str(j)]=actual[0] if len(actual)==1 else np.nan
                    if v['arm']==1:freq[j,min(2,len(actual))]+=1
            if 'recency' in f:
                for v,t in zip(vv,f['recency'],strict=True):
                    v['actual']=t
        for rule in ['all','main']:
            x=[v for v in vv if v['arm']==1 and valid(v,rule,'relative') and np.isfinite(v['t0']+v['t8'])]
            if len(x)<4:continue
            y=np.array([[v[k]for k in ('t0','t8')]for v in x])
            clock.append((rule,i,len(x),*y.mean(0),*y.std(0,ddof=1),*np.median(abs(y-np.median(y,axis=0)),axis=0)))
    for rule in ['main','stable','all']:
        for metric in ['shift','first','last','late','offset','absolute','relative']:
            vv=defaultdict(list)
            for v in rows:
                if valid(v,rule,metric):vv[v['idx'],v['sweep']].append(v)
            for post in (['own','actual']if begin>=65 else ['own']):
                original=matched(vv,'any',metric,post)
                for criterion in ['any','blank','both','other','connected']:
                    sample=matched(vv,criterion,metric,post)
                    d=[np.mean(x)for x in sample.values()]
                    data.append([rule,post,criterion,metric,sum(map(len,sample.values())),len(d),*stats(d)])
                    if criterion=='both':
                        ref=[np.mean(original[i])for i in sample]
                        swaps.append([rule,post,metric,len(ref),round(np.median(ref),6) if ref else '-',*stats(np.array(d)-np.array(ref))])
    time=[]
    for rule in ['main','all']:
        a=np.array([v[2:] for v in clock if v[0]==rule])
        if not len(a):continue
        for j,k in enumerate(['latency','sd','mad']):
            t=a[:,2*j+1:2*j+3]
            for label,vec in [('first',t[:,0]),('probe',t[:,1]),('change',t[:,1]-t[:,0])]:
                time.append([rule,k,label,int(sum(a[:,0])),len(a),*stats(vec)])
    header=' positive q25 median q75 mean leave_low leave_high'
    save(out/(tag+'_negative.tsv'),'rule history comparison outcome sweeps experiments'+header,data)
    save(out/(tag+'_support.tsv'),'rule history outcome experiments original_common'+header,swaps)
    save(out/(tag+'_clock.tsv'),'rule clock position sweeps experiments'+header,time)
    save(out/(tag+'_counts.tsv'),'position zero one multiple',[[j+1,freq[j,0],freq[j,1],freq[j,2]]for j in range(9)])
if __name__=='__main__':calc(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
