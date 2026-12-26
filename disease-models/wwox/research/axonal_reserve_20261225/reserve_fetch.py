"""Populate a separate public UCSC feature cache using the exact replay manifests."""
import hashlib
import json
from pathlib import Path
import sys
from fetch import get


def run(cache):
    cache.mkdir(parents=True,exist_ok=True)
    records={}
    for stem in ('receiver','pv','reserve','reserve_meta'):
        for line in Path(__file__).with_name(stem+'.sha256').read_text().splitlines():
            sha,name=line.split()
            assert records.setdefault(name,sha)==sha
    index_path=get(cache,'index.json','exprMatrix.json')
    index=json.loads(index_path.read_text())
    for name,digest in sorted(records.items()):
        if name.endswith('.bin'):
            path=get(cache,name,'exprMatrix.bin',index[name[:-4]])
        elif name.endswith('.gz'):
            path=get(cache,name,'metaFields/'+name[:-3]+'.bin.gz')
        elif name=='media-3.xlsx':
            path=get(cache,name,'https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx')
        elif name=='index.json':
            path=index_path
        else:
            path=get(cache,name)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            raise ValueError(f'Input mismatch for {name}')


if __name__=='__main__':
    run(Path(sys.argv[1]))
