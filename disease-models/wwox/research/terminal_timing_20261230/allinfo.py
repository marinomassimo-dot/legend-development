"""Public mouse named cell-class records. Stream one tar member by byte ranges and validate
the gzip end and CRC. Keep target rows only, locally, without distributing raw records.
"""
from pathlib import Path
from bedwindows import root,files
from age import genes
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter
import requests,sys,tarfile,gzip,zlib,hashlib,time,datetime
want={('ENSMUSG000000'+genes[g][0]+'.').encode() for g in ['Atp2b2','Atp6v0a1','Nptn','Gabrg2']}
def fetch(d,sample):
 p=d/(sample+'.tsv.gz')
 h=d/(sample+'.audit')
 if h.exists() and p.exists():return
 url=root+sample+'_AllInfo.tsv.tar'
 s=requests.Session()
 s.mount('https://',HTTPAdapter(max_retries=Retry(total=4,backoff_factor=2,status_forcelist=[429,500,502,503,504])))
 def get(i,j):
    a=bytearray()
    for trial in range(6):
        try:
            offset=i+len(a)
            with s.get(url,headers={'Range':f'bytes={offset}-{j-1}','Accept-Encoding':'identity'},timeout=40,stream=True)as r:
                assert r.status_code==206 and r.headers['Content-Range'].startswith(f'bytes {offset}-{j-1}/')
                for piece in r.iter_content(16384):
                    a.extend(piece)
                assert len(a)==j-i
                return bytes(a),int(r.headers['Content-Range'].split('/')[1])
        except (requests.RequestException,AssertionError)as err:
            print(sample,i,j,len(a),type(err).__name__,flush=True)
            if trial==5:raise
            time.sleep(2**trial)
 header,size=get(0,512)
 m=tarfile.TarInfo.frombuf(header,'utf-8','strict')
 assert m.isfile() and m.name.endswith(sample+'_AllInfo.tsv.gz') and m.size+512<=size<m.size+65536
 print(datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),sample,'member',m.size,flush=True)
 pos=512;end=512+m.size;rows=hits=0;carry=b''
 z=zlib.decompressobj(31);hash1=hashlib.sha256();hash2=hashlib.sha256()
 with gzip.open(p.with_suffix('.part'),'wb')as f:
    while pos<end:
        nxt=min(end,pos+8*1024**2)
        buf,n=get(pos,nxt)
        assert n==size
        pos=nxt;hash1.update(buf)
        for i in range(0,len(buf),2**20):
            a=carry+z.decompress(buf[i:i+2**20])
            L=a.split(b'\n')
            carry=L.pop()
            rows+=len(L)
            for l in L:
                if l.split(b'\t',2)[1][:19] in want:
                    hits+=1;hash2.update(l+b'\n');f.write(l+b'\n')
    assert z.eof and not z.unused_data and not z.flush() and not carry
 assert hits>0
 p.with_suffix('.part').replace(p)
 h.write_text('\t'.join(map(str,[sample,m.size,rows,hits,hash1.hexdigest(),hash2.hexdigest()]))+'\n')
 print(sample,rows,hits,flush=True)
 s.close()
if __name__=='__main__':
 assert all(len(k)==19 for k in want)
 d=Path(sys.argv[1]);d.mkdir(exist_ok=True)
 for i in (4,0,5,1,6,2,3,7):fetch(d,files[i])
