"""One local NWB at a time, documented mouse selection. Do not redistribute traces."""
import os,datetime,shutil,requests,hashlib,time,sys,json
from pathlib import Path
from choose import select
from trace import extract
ROOT='https://allen-synphys.s3-us-west-2.amazonaws.com/'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def fetch(folder,row,idx):
    ex=row['ext_id']
    url=ROOT+'synphys-'+ex+'.nwb'
    f=Path(os.environ.get('SYNPHYS_TEMP',folder))/('transit-'+ex+'.nwb')
    dest=folder/(ex+'.json')
    if dest.exists() and (folder/(ex+'.npz')).exists():
        return
    info=dict(index=idx,ext_id=ex)
    print(now(),idx,ex,'checking',flush=True)
    for k in range(3):
        try:
            head=requests.head(url,timeout=60)
            head.raise_for_status()
            size=int(head.headers['Content-Length'])
            etag=head.headers['ETag']
            info.update(size=size,etag=etag.strip('"'))
            if size>3_000_000_000 or shutil.disk_usage(f.parent).free < size+2_000_000_000:
                info['skip']='size'
                break
            if idx==0 and (folder/'pilot.nwb').exists():
                f=folder/'pilot.nwb'
            if not f.exists() or f.stat().st_size!=size:
                offset=f.stat().st_size if f.exists() else 0
                headers={'If-Match':etag,'Accept-Encoding':'identity'}
                if offset:headers['Range']=f'bytes={offset}-'
                with requests.get(url,headers=headers,stream=True,timeout=120) as r:
                    r.raise_for_status()
                    if r.status_code==200:offset=0
                    else:assert r.status_code==206 and r.headers['Content-Range']==f'bytes {offset}-{size-1}/{size}'
                    assert r.headers['ETag']==etag
                    with f.open('ab' if offset else 'wb') as w:
                        for data in r.iter_content(2**19):
                            w.write(data)
            assert f.stat().st_size==size
            sha=hashlib.sha256()
            parts=[]
            with f.open('rb') as h:
                while data:=h.read(2**23):
                    sha.update(data)
                    parts.append(hashlib.md5(data).digest())
            signature=hashlib.md5(b''.join(parts)).hexdigest()+'-'+str(len(parts))
            info.update(sha256=sha.hexdigest(),multipart8=signature==etag.strip('"'))
            if idx==0:assert info['sha256']=='46bfc767084fa4d4f6252fb125267922c897045dd9dc927348787c9a3b0cb182'
            info['audit']=extract(folder,row,f)
            info.pop('error',None)
            break
        except (requests.RequestException,OSError) as exc:
            print(now(),idx,type(exc).__name__,flush=True)
            info['error']=type(exc).__name__
            if k<2:time.sleep(4)
        except Exception as exc:
            print(now(),idx,type(exc).__name__,str(exc)[:120],flush=True)
            info['error']=type(exc).__name__
            break
    if f.name.startswith('transit-'): f.unlink(missing_ok=True)
    dest.write_text(json.dumps(info,indent=2)+'\n')
    print(now(),idx,info.get('audit',info.get('error',info.get('skip'))),flush=True)

if __name__=='__main__':
    folder=Path(sys.argv[1])
    rows=select(folder)
    for i in range(int(sys.argv[2]),int(sys.argv[3])+1):
        fetch(folder,rows[i],i)
