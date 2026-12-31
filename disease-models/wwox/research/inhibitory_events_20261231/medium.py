"""Read-only public Allen Institute r2.1 medium release by conditional ranges.
No local database copy required. SQL kept separate. Cache restricted to the fixed version.
"""
import apsw,os,requests,hashlib,time,sys
from pathlib import Path
url='https://allen-synphys.s3-us-west-2.amazonaws.com/synphys_r2.1_medium.sqlite'
tag='d954cbad0d7c7b0002bf3a2879e40e90-1327'
size=11125997568
cache=Path(os.environ['A'])/tag
class Source:
    def __init__(self):
        self.http=requests.Session()
        self.requests=0;self.received=0
        cache.mkdir(exist_ok=True)
    def xRead(self,n,at):
        assert at>=0 and at+n<=size
        u=65536
        i,j=divmod(at,u)
        assert j+n<=u
        part=cache/str(i)
        start=i*u;end=min(size,start+u)-1
        if not part.exists():
            if self.requests>=int(os.environ.get('SYN_LIMIT',4000)):raise RuntimeError('range budget exhausted')
            for k in range(3):
                try:
                    r=self.http.get(url,headers={'Range':f'bytes={start}-{end}','If-Match':'"'+tag+'"','Accept-Encoding':'identity'},timeout=30,stream=True)
                    with r:
                        assert r.status_code==206 and r.headers['ETag'].strip('"')==tag
                        assert r.headers['Content-Range']==f'bytes {start}-{end}/{size}'
                        d=r.content
                        assert len(d)==end-start+1
                    break
                except requests.RequestException:
                    if k==2:raise
                    time.sleep(2**k)
            tmp=part.with_suffix('.'+str(os.getpid()))
            tmp.write_bytes(hashlib.sha256(d).digest()+d);tmp.replace(part)
            self.requests+=1;self.received+=len(d)
        raw=part.read_bytes();data=raw[32:]
        assert raw[:32]==hashlib.sha256(data).digest() and len(data)==end-start+1
        return data[j:j+n]
    def xFileSize(self):return size
    def xClose(self):self.http.close()
    def xDeviceCharacteristics(self):return apsw.SQLITE_IOCAP_IMMUTABLE
    def xSectorSize(self):return 4096
    def xLock(self,k):pass
    def xUnlock(self,k):pass
    def xCheckReservedLock(self):return False
    def xFileControl(self,op,v):return False
class NwbIndex(apsw.VFS):
    def __init__(self):
        super().__init__('synindex','')
    def xOpen(self,name,flags):
        assert flags[0]&apsw.SQLITE_OPEN_READONLY and flags[0]&apsw.SQLITE_OPEN_MAIN_DB
        flags[1]=apsw.SQLITE_OPEN_READONLY
        self.src=Source()
        return self.src
def connect():
    v=NwbIndex()
    db=apsw.Connection('file:synphys_r2.1_medium.sqlite?immutable=1&mode=ro',vfs='synindex',flags=apsw.SQLITE_OPEN_READONLY|apsw.SQLITE_OPEN_URI)
    db.execute('pragma query_only=ON; pragma temp_store=MEMORY; pragma trusted_schema=OFF; pragma cache_size=-32768')
    assert db.pragma('page_size')==4096 and db.pragma('page_count')*4096==size
    return db,v
if __name__=='__main__':
    db,v=connect()
    for t in ['sync_rec','stim_pulse','stim_spike','recording','pulse_response','pulse_response_fit','pair','experiment']:
        print(t,' '.join(idx[1] for idx in db.execute('pragma index_list('+t+')')))
    print('ranges',v.src.requests,v.src.received)
