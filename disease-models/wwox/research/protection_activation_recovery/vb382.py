"""Public Allen Visual Behavior Neuropixels. Read only requested ranges. No raw export."""
import io,requests,h5py,numpy as np,sys,time,collections
from pathlib import Path
BASE='https://visual-behavior-neuropixels-data.s3.us-west-2.amazonaws.com/visual-behavior-neuropixels'
class Reader(io.RawIOBase):
    def __init__(self,id):
        self.id=id; self.url=BASE+f'/behavior_ecephys_sessions/{id}/ecephys_session_{id}.nwb'
        self.s=requests.Session();self.pos=0;self.blocks=collections.OrderedDict();self.etag=None;self.calls=0;self.readbytes=0
        self.get(0,127)
    def get(self,a,b):
        for trial in range(4):
            try:
                r=self.s.get(self.url,headers={'Range':f'bytes={a}-{b}'},timeout=30,stream=True)
                with r:
                    if r.status_code!=206: raise ValueError(f'HTTP {r.status_code}')
                    if self.etag is None:
                        self.etag=r.headers['ETag'];self.size=int(r.headers['Content-Range'].split('/')[-1])
                    assert r.headers['ETag']==self.etag
                    assert r.headers['Content-Range']==f'bytes {a}-{b}/{self.size}'
                    buf=r.content
                    assert len(buf)==b-a+1
                    self.calls+=1;self.readbytes+=len(buf)
                    return buf
            except (requests.RequestException,ValueError):
                if trial==3:raise
                time.sleep(2**trial)
    def readinto(self,b):
        n=len(b);o=0;sz=98304
        while o<n and self.pos<self.size:
            k=self.pos//sz
            if k not in self.blocks:
                end=min(self.size,(k+max(1,min(20,(n-o)//sz)))*sz)
                buf=self.get(k*sz,end-1)
                for i in range(0,len(buf),sz):
                    self.blocks[k+i//sz]=buf[i:i+sz]
                    if len(self.blocks)>480:self.blocks.popitem(last=False)
            block=self.blocks[k]
            pos=self.pos-k*sz;l=min(n-o,len(block)-pos)
            b[o:o+l]=block[pos:pos+l];self.pos+=l;o+=l
        return o
    def tell(self):return self.pos
    def seekable(self):return True
    def readable(self):return True
    def seek(self,offset,whence=0):
        self.pos=[0,self.pos,self.size][whence]+offset
        return self.pos
    def close(self):
        self.s.close()
        super().close()
if __name__=='__main__' and sys.argv[1]!='batch':
    with Reader(sys.argv[1])as r,h5py.File(r,'r')as f:
        print(list(f['intervals']),list(f['units']),flush=True)
        for k in f['intervals']:
            if 'presentations'in k:print(k,list(f['intervals'][k])[:28],len(f['intervals'][k]['id']),flush=True)
        for a in ('units/spike_times','units/spike_times_index','units/id'):print(a,f[a].shape,f[a].chunks,f[a].compression)
        print(r.calls,r.readbytes)
from pathlib import Path
import gzip,csv,collections
def pop(q):
 sessions={x['ecephys_session_id']:x for x in csv.DictReader(open(q/'sessions.csv'))if x['session_number']=='1' and x['genotype']=='wt/wt'and 'VISp' in x['structure_acronyms']and not x['abnormal_activity']and not x['abnormal_histology']}
 assert len(sessions)==len({x['mouse_id'] for x in sessions.values()})==17
 b={s:{} for s in sessions}
 with gzip.open(q/'units.csv.gz','rt')as f:
    for x in csv.DictReader(f):
        i=x['ecephys_session_id']
        if i not in b or x['structure_acronym']!='VISp' or x['quality']!='good' or x['valid_data']!='True':continue
        if not (float(x['presence_ratio']or 0)>.9 and float(x['amplitude_cutoff']or 1)<.1 and float(x['isi_violations']or 1)<.5):continue
        b[i][int(x['unit_id'])]=float(x['waveform_duration'] or 'nan')
 return sessions,b
def extract(q,s,units):
    with Reader(s)as r,h5py.File(r,'r')as f:
        keys=[i for i in f['intervals'] if i.startswith('Natural')]
        assert len(keys)==1
        stim=f['intervals'][keys[0]]
        d={k:stim[k][:] for k in ['active','start_time','omitted','is_change','image_name','flashes_since_change','stimulus_block']}
        d['image_name']=np.asarray(d['image_name'],dtype='S48')
        ids=f['units/id'][:]
        end=f['units/spike_times_index'][:];sta=np.r_[0,end[:-1]]
        take=np.flatnonzero(np.isin(ids,list(units)))
        assert len(take)==len(units)
        # One byte-range pass, nearby payloads coalesced, no raw arrays retained.
        ds=f['units/spike_times'];t=d['start_time']
        win=np.array([[-240,-160],[-80,0],[0,40],[40,120],[120,200],[200,280],[0,200],[280,360]])/1e3
        counts=[];dur=[];valid=[]
        for j in take:
            y=ds[sta[j]:end[j]]
            assert np.all(np.diff(y)>=0)
            n=np.searchsorted(y,t[:,None,None]+win)
            k=np.diff(n,axis=2)[:,:,0];assert k.max()<65535
            counts.append(k.astype(np.uint16));dur.append(units[int(ids[j])])
            valid.append([len(y),int(np.sum(k))])
        assert len(counts)>0
        data=dict(**d,counts=np.stack(counts),dur=dur,valid=valid,win=win,etag=r.etag,readbytes=r.readbytes,calls=r.calls)
        path=q/f'{s}.npz'
        with path.with_suffix('.tmp').open('wb')as h: np.savez_compressed(h,**data)
        path.with_suffix('.tmp').replace(path)
        print(s,len(counts),len(t),r.calls,r.readbytes,time.strftime('%H:%M:%S',time.gmtime()),flush=True)
def batch(q):
    sessions,b=pop(q)
    for s in sorted(sessions):
        if not(q/f'{s}.npz').exists():
            try:extract(q,s,b[s])
            except Exception:
                import traceback
                traceback.print_exc()
if __name__=='__main__' and sys.argv[1]=='batch':batch(Path(sys.argv[2]))
