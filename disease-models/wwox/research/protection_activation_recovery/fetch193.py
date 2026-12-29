import requests,sys,hashlib
from pathlib import Path
def download(d,k):
    total=0
    for template in ('sra.sra.{}.MD.gz','sra.junctions.{}.ALL.ID.gz','sra.junctions.{}.ALL.RR.gz','sra.junctions.{}.ALL.MM.gz'):
        name=template.format(k)
        path=d/name
        kind='junctions' if 'junctions.' in name else 'metadata'
        url='https://recount-opendata.s3.amazonaws.com/recount3/release/mouse/data_sources/sra/'+kind+'/'+k[-2:]+'/'+k+'/'+name
        if not path.exists():
            with requests.get(url,timeout=60,stream=True) as resp:
                resp.raise_for_status()
                size=int(resp.headers['Content-Length'])
                total+=size
                assert size<22000000 and total<34000000
                content=resp.content
                assert len(content)==size
                path.write_bytes(content)
        print(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+name)
if __name__=='__main__':download(Path(sys.argv[1]),'SRP055008')
