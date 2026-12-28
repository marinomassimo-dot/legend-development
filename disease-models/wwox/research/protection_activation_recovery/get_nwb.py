"""Fetch only six EEG-only assets from Claar et al., DANDI 000458/0.230317.0039, CC BY 4.0."""
from pathlib import Path
import requests,json,hashlib,sys

API='https://api.dandiarchive.org/api/'
LIST=API+'dandisets/000458/versions/0.230317.0039/assets/?page_size=100'


def selected(cache):
    cache.mkdir(exist_ok=True,parents=True)
    metadata=cache/'catalog.json'
    if not metadata.exists():
        r=requests.get(LIST,timeout=40)
        r.raise_for_status()
        metadata.write_text(json.dumps(r.json(),indent=2))
    assets=json.loads(metadata.read_text())['results']
    assert len(assets)==24
    keep=[x for x in assets if x['size']<1200000000]
    assert len(keep)==6 and sum(a['size'] for a in keep)<3600000000
    return sorted(keep,key=lambda x:x['asset_id'])


def download(cache):
    for i,x in enumerate(selected(cache)):
        uid=x['asset_id']
        path=cache/(uid+'.nwb')
        partial=path.with_suffix('.part')
        size=x['size']
        for attempt in range(4):
            if path.exists():break
            start=partial.stat().st_size if partial.exists() else 0
            if start==size:
                partial.rename(path)
                break
            try:
                with requests.get(API+'assets/'+uid+'/download/',headers={'Range':f'bytes={start}-{size-1}'},
                                  stream=True,timeout=80) as r:
                    if r.status_code!=206 or r.headers.get('Content-Range')!=f'bytes {start}-{size-1}/{size}':
                        raise IOError(r.status_code)
                    with partial.open('ab') as stream:
                        for chunk in r.iter_content(2**20):stream.write(chunk)
                if partial.stat().st_size==size:
                    partial.rename(path)
            except requests.RequestException:
                if attempt==3:raise
        assert path.stat().st_size==size
        with path.open('rb') as f:
            print(hashlib.file_digest(f,'sha256').hexdigest(),path.name,flush=True)


if __name__=='__main__':
    download(Path(sys.argv[1]))
