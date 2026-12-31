"""One-pass local reader for Figshare 9598406 v2. Reads nested tar members as data only.
Use serial HTTP ranges, verify the full published MD5 and zip member CRC.
Extract no paths. Hold only selected arrays for this mouse research comparison.
"""
import os,hashlib,time,io,requests,struct,zlib,tarfile,sys,json,datetime
from pathlib import Path
import numpy as np
URL='https://ndownloader.figshare.com/files/17387882'
SIZE=8862131563
HASH='e7b684888dfdc350e5b6a4baf04221e0'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def fetch():
 s=requests.Session();h=hashlib.md5();n=0;z=zlib.decompressobj(-15);crc=0;out=0
 while n<SIZE:
    b=min(SIZE,n+64*2**20)-1
    for attempt in range(5):
        try:
            with s.get(URL,headers={'Range':f'bytes={n}-{b}','Accept-Encoding':'identity'},stream=True,timeout=85)as r:
                r.raise_for_status()
                assert r.status_code==206 and r.headers['Content-Range']==f'bytes {n}-{b}/{SIZE}',(r.status_code,r.headers.get('Content-Range'))
                buf=r.content
                assert len(buf)==b-n+1
            break
        except (requests.RequestException,AssertionError)as e:
            print(now(),'retry',n,type(e).__name__,flush=True)
            if attempt==4:raise
            time.sleep(2**attempt)
    h.update(buf)
    if n==0:
        assert buf[:4]==b'PK\x03\x04' and buf[8:10]==b'\x08\x00'
        expected=struct.unpack_from('<L',buf,14)[0]
        nl,xl=struct.unpack_from('<HH',buf,26)
        print(now(),buf[30:30+nl],nl,xl,expected,flush=True)
        buf=buf[30+nl+xl:]
    n=b+1
    for i in range(0,len(buf),2**18):
        x=z.decompress(buf[i:i+2**18]);crc=zlib.crc32(x,crc);out+=len(x)
        if x:yield x
    if n%(512*2**20)==0:print(now(),n,'of',SIZE,flush=True)
 assert z.eof and crc==expected and h.hexdigest()==HASH
 print(now(),'verified',h.hexdigest(),out,crc,flush=True)
class Stream:
 def __init__(self):self.src=fetch();self.buf=b''
 def read(self,n):
    while len(self.buf)<n:
        try:self.buf+=next(self.src)
        except StopIteration:break
    x,self.buf=self.buf[:n],self.buf[n:]
    return x
def member(t):
    fields={}
    for f in t:
        if not f.isfile():continue
        n=f.name.rsplit('/',1)[-1]
        if n.startswith(('trials.','passiveVisual.','wheelMoves.','passiveBeeps.','passiveValveClick.','passiveWhiteNoise.','spontaneous.')) or n in ('spikes.times.npy','spikes.clusters.npy','channels.brainLocation.tsv','clusters.peakChannel.npy','clusters._phy_annotation.npy','clusters.waveformDuration.npy'):
            assert n not in fields and f.size<1100000000
            d=t.extractfile(f).read()
            if n.endswith('.npy'):fields[n[:-4]]=np.load(io.BytesIO(d),allow_pickle=False).ravel() if 'intervals' not in n else np.load(io.BytesIO(d),allow_pickle=False)
            elif n.endswith('.tsv'):fields[n[:-4]]=np.array(d.decode().splitlines())
    return fields
def reduce(d):
    times=d.pop('spikes.times');ids=d.pop('spikes.clusters')
    assert len(times)==len(ids) and np.isfinite(times).all()
    if not (np.diff(times)>=0).all():
        j=np.argsort(times);times=times[j];ids=ids[j]
    # Store only relative spikes in a bounded window. Keep raw metadata local.
    for event in ('trials.visualStim_times','passiveVisual.times'):
        if event not in d:continue
        t=d[event];si=times.searchsorted(t-.32);en=times.searchsorted(t+.42)
        assert np.max(ids)<2**16 and np.min(ids)>=0
        d[event+'_offsets']=np.r_[0,np.cumsum(en-si)]
        d[event+'_u']=np.concatenate([ids[i:j] for i,j in zip(si,en)]).astype('u2')
        d[event+'_lag']=np.concatenate([times[i:j]-on for i,j,on in zip(si,en,t)]).astype('f')
    d['total']=len(times)
def run(dst):
    dst.mkdir(exist_ok=True)
    s=Stream();a=[]
    with tarfile.open(fileobj=s,mode='r|',bufsize=2**18)as tar:
        for f in tar:
            if not f.isfile() or not f.name.endswith('.tar'):continue
            i=len(a);name=f.name.rsplit('/',1)[-1]
            print(now(),i,name,f.size,flush=True)
            with tarfile.open(fileobj=tar.extractfile(f),mode='r|*',bufsize=2**18)as t:d=member(t)
            entry=dict(i=i,name=name,size=f.size,status='pending')
            if not i:print(list(d),flush=True)
            try:
                reduce(d)
                np.savez_compressed(dst/f'file{i}.npz',**d)
                entry['status']='ok'
            except (KeyError,ValueError,AssertionError) as e:
                entry['status']=type(e).__name__+str(e)[:80];print(entry,flush=True)
            a.append(entry)
    for x in s.src:pass
    assert a
    (dst/'archive.json').write_text(json.dumps(dict(md5=HASH,files=a),indent=2)+'\n')
if __name__=='__main__':run(Path(sys.argv[1]))
