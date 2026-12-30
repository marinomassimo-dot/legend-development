"""Read selected public mouse NWB fields from Allen Visual Coding via verified HTTPS ranges."""
from pathlib import Path
import h5py, io, time, sys, re, urllib.request, numpy as np, collections, hashlib
BASE='https://allen-brain-observatory.s3.us-west-2.amazonaws.com/visual-coding-neuropixels/ecephys-cache/'
class MouseFile(io.RawIOBase):
 def __init__(self,id):
    self.url=BASE+f'session_{id}/session_{id}.nwb'; self.off=0; self.fetched=0; self.gets=0;self.chunks=collections.OrderedDict();self.etag=None
    with urllib.request.urlopen(urllib.request.Request(self.url,method='HEAD'),timeout=30)as h:
        self.size=int(h.headers['Content-Length']);self.etag=h.headers['ETag']
 def seek(self,offset,whence=0):
    self.off=[0,self.off,self.size][whence]+offset
    assert self.off>=0
    return self.off
 def tell(self):return self.off
 def readable(self):return True
 def seekable(self):return True
 def pull(self,lo,hi):
    for i in range(4):
        try:
            q=urllib.request.Request(self.url,headers={'Range':f'bytes={lo}-{hi-1}','If-Match':self.etag})
            with urllib.request.urlopen(q,timeout=60)as h:
                assert h.status==206 and h.headers['Content-Range']==f'bytes {lo}-{hi-1}/{self.size}'and h.headers['ETag']==self.etag
                b=h.read(hi-lo+1)
                if len(b)!=hi-lo: raise OSError('short')
                self.fetched+=len(b);self.gets+=1;return b
        except (OSError,ValueError):
            if i>=3:raise
            time.sleep(3*(i+1))
 def readinto(self,b):
    b=memoryview(b).cast('B')
    n=min(len(b),self.size-self.off)
    if n<=0:return 0
    i=0;seg=1024**2
    while i<n:
        a=self.off//seg*seg
        if a not in self.chunks:
            end=min(self.size,max(a+seg,min(a+seg*8,((self.off+n-i+seg-1)//seg)*seg)))
            v=self.pull(a,end)
            for s in range(a,end,seg):self.chunks[s]=v[s-a:s-a+seg]
            while len(self.chunks)>96:self.chunks.popitem(last=False)
        self.chunks.move_to_end(a)
        page=self.chunks[a];k=min(n-i,len(page)-(self.off-a))
        assert k>0;b[i:i+k]=page[self.off-a:self.off-a+k];i+=k;self.off+=k
    return n
import csv
DIGEST='cdd12b8becac84d284f222718a2a94f4155893fb9f26f1a9c725f541acc738f8'
def cohort(cache,task):
    cache.mkdir(exist_ok=True,parents=True)
    file=cache/'sessions.csv'
    if not file.exists():urllib.request.urlretrieve(BASE+file.name,file)
    assert hashlib.sha256(file.read_bytes()).hexdigest()==DIGEST
    allrows=[r for r in csv.DictReader(file.open()) if r['session_type']==task and r['genotype'].split('-')[0] in ('Pvalb','Sst')]
    assert len(allrows)==len(set(r['specimen_id'] for r in allrows))
    return sorted(allrows,key=lambda r:r['id'])
def unpack(h,k):
    x=h[k][:]
    return x.astype('U')if x.dtype.kind in 'SO' else x
def extract(g,info):
    h=g['units'];e=g['general/extracellular_ephys/electrodes']
    index={v:i for i,v in enumerate(e['id'][:])}
    ix=np.array([index[v]for v in h['peak_channel_id'][:]])
    area=unpack(e,'location')[ix]
    loc=np.char.startswith(area,'VIS')
    good=(h['quality'][:]==b'good')&(h['presence_ratio'][:]>.95)&(h['isi_violations'][:]<.5)&(h['amplitude_cutoff'][:]<.1)
    keep=loc&good
    info['n']=np.array([len(loc),sum(loc),sum(keep)])
    info['area']=area[keep]
    for k in ['probe_id','group_name','valid_data']:
        info[k]=unpack(e,k)[ix[keep]]
    for k in ['firing_rate','amplitude_cutoff','isi_violations','presence_ratio','waveform_duration']:
        info[k]=unpack(h,k)[keep]
    for label,group,keys in [('tag','processing/optotagging/optogenetic_stimulation','start_time stop_time duration level stimulus_name condition'),
        ('run','processing/running/running_speed','data timestamps'),
        ('flash','intervals/flashes_presentations','start_time stop_time color'),
        ('invalid','intervals/invalid_times','start_time stop_time tags tags_index')]:
        if group not in g:
            if label=='invalid':continue
            raise KeyError(group)
        for k in keys.split():info[label+'_'+k]=unpack(g[group],k)
    assert g['processing/running/running_speed/data'].attrs['unit'] in ['cm/s',b'cm/s']
    pos=np.r_[0,h['spike_times_index'][:]]
    trace=h['spike_times'];assert pos[-1]==trace.shape[0]
    # The NWB dataset contains all units. Read and keep only selected slices.
    kernel=hashlib.sha256()
    for i,j in enumerate(np.flatnonzero(keep)):
        times=trace[pos[j]:pos[j+1]]
        assert np.isfinite(times).all() and (np.diff(times)>=0).all()
        kernel.update(times.tobytes());info[f'u{i}']=times
    info['spike_hash']=kernel.hexdigest()
def prepare(row,q):
    name=row['id'];p=q/(name+'.npz')
    if p.exists():return
    f=MouseFile(name)
    info={'etag':f.etag,'size':f.size}
    print('start',name,row['genotype'][:5],time.strftime('%H:%M:%S',time.gmtime()),flush=True)
    with h5py.File(f,'r')as g:extract(g,info)
    tmp=p.with_suffix('.tmp')
    with tmp.open('wb')as z:np.savez(z,**info)
    tmp.replace(p)
    print('done',name,info['n'],f.fetched,f.gets,time.strftime('%H:%M:%S',time.gmtime()),flush=True)
if __name__=='__main__':
    cache=Path(sys.argv[1])
    panel=cohort(cache,sys.argv[2])
    if len(sys.argv)>3:panel=panel[:int(sys.argv[3])]
    for row in panel:prepare(row,cache)
