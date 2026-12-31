"""Read selected NWB arrays by HTTP range. No write permission on source, no raw export.
Requires local Allen manifest metadata. A is the local data root. No authentication.
"""
import io,requests,json,os,h5py,time,hashlib
from pathlib import Path
root=Path(os.environ['A'])
class Range(io.RawIOBase):
 def __init__(self,row):
    self.url=row['url'];self.s=requests.Session();self.loc=0;self.size=0;self.expected=row['version_id']
    self.chunk=262144;self.blobs={};self.used=0
    self.get(0,self.chunk)
 def get(self,i,n):
    if i in self.blobs:return self.blobs[i]
    first=i*self.chunk
    last=first+n-1 if not self.size else min(self.size,first+n)-1
    for attempt in range(3):
        try:
            with self.s.get(self.url,headers={'Range':f'bytes={first}-{last}','Accept-Encoding':'identity'},timeout=38,stream=True) as r:
                r.raise_for_status()
                assert r.status_code==206 and r.headers['x-amz-version-id']==self.expected,r.headers
                size=int(r.headers['Content-Range'].split('/')[-1]);self.size=self.size or size
                assert r.headers['Content-Range']==f'bytes {first}-{last}/{self.size}',r.headers
                raw=r.content
                assert len(raw)==last-first+1
            break
        except (requests.RequestException,AssertionError):
            if attempt==2:raise
            time.sleep(2**attempt)
    self.used+=len(raw)
    for off in range(0,len(raw),self.chunk):self.blobs[i+off//self.chunk]=raw[off:off+self.chunk]
    return self.blobs[i]
 def readinto(self,b):
    v=memoryview(b);done=0
    while done<len(v) and self.loc<self.size:
        i,j=divmod(self.loc,self.chunk);nb=min(32,1+(j+len(v)-done-1)//self.chunk)
        d=self.get(i,nb*self.chunk)
        k=min(len(d)-j,len(v)-done);v[done:done+k]=d[j:j+k];done+=k;self.loc+=k
    return done
 def seek(self,offset,whence=0):
    self.loc=offset+[0,self.loc,self.size][whence];return self.loc
 def tell(self):return self.loc
 def readable(self):return True
 def seekable(self):return True
 def close(self):
    self.s.close();super().close()
def source(idx):
 return Range(json.loads((root/'manifest.json').read_text())['data_files'][str(idx)])
if __name__=='__main__':
 import sys
 with source(sys.argv[1]) as r,h5py.File(r,'r') as f:
    print('Version',r.expected,r.size,list(f.keys()),list(f['intervals']),flush=True)
    for k,v in f['intervals'].items():print(k,list(v.keys())[:40],len(v['id']),flush=True)
    for k,v in f['units'].items():print(k,v.shape,v.chunks,v.dtype,flush=True)
    print(r.used)
