"""Output summaries only from local vb382.py batch extracts."""
import numpy as np,sys,csv,hashlib,gzip
from pathlib import Path
from vb382 import pop
def pairs(d):
    t=d['start_time']
    a=np.flatnonzero(d['active']);p=np.flatnonzero(~d['active'])
    assert len(a)==len(p) and len(a)*2==len(t)
    for k in ['omitted','is_change','image_name']:
        assert np.array_equal(d[k][a],d[k][p],equal_nan=False),(k,len(a))
    name=d['image_name'][a]
    om=d['omitted'][a]==1
    repeat=d['flashes_since_change'][a]
    valid=np.ones(len(a),bool);valid[:2]=False;valid[-2:]=False
    for ix in [a,p]:
        step=np.abs(np.diff(t[ix])-.75)<.05
        for j in [-2,-1,0,1]:valid[2:-2]&=step[2+j:len(a)-2+j]
    for j in [-2,-1,1,2]:
        valid&=~np.roll(om,j)&(np.roll(name,1)==np.roll(name,j))
    exposed=np.flatnonzero(om & valid)
    pool=list(np.flatnonzero(~om&valid&(name==np.roll(name,1))&(d['is_change'][a]==0)))
    # Omission resets some repeat counters. Match using the immediately preceding image only.
    match=[]
    for i in exposed:
        ok=[j for j in pool if name[j]==name[i-1]]
        if not ok:continue
        j=min(ok,key=lambda j:(abs(int(repeat[j-1])-int(repeat[i-1])),abs(j-i),j))
        match.append((j,i))
        pool.remove(j)
    assert match
    return a,p,np.asarray(match),sum(om),len(exposed)
def run(q,out):
 sessions,_=pop(q)
 flow=[];ans=[]
 for i,s in enumerate(sorted(sessions),1):
    path=q/f'{s}.npz'
    if not path.exists():print(i,'missing');continue
    with np.load(path)as f:d=dict(f)
    a,p,m,total,eligible=pairs(d)
    image,omit=m.T
    flow.append([i,s,sessions[s]['image_set'],str(d['etag']).strip('"'),len(a),total,eligible,len(m),len(d['counts']),int(d['readbytes'])])
    for block,ix in zip(['active','replay'],[a,p]):
        z=d['counts']
        for k,sub in [('all',np.ones(len(z),bool)),('short',d['dur']<.4),('long',d['dur']>=.4)]:
            if not np.any(sub):continue
            for pos in [-1,0,1,2]:
                for j,(lo,hi)in enumerate(d['win']):
                    r=z[sub][:,ix[image+pos],j];o=z[sub][:,ix[omit+pos],j]
                    ans.append([i,block,k,pos,round(lo*1000),round(hi*1000),len(r),r.size,int(np.sum(r>0)),int(np.sum(o>0)),int(r.sum()),int(o.sum())])
 for fname,h,rows in [('coverage','index public_session set etag images omissions eligible matches units bytes',flow),('hits','index block waveform relative ms end units opportunities real_hits omitted_hits real_spikes omitted_spikes',ans)]:
    with (out/('vb_'+fname+'382.tsv')).open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(h.split());wr.writerows(rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
