"""Low-space replay after reads.py reference preparation. Process one ENA run or all.
Usage: python3 -Bu stream.py CACHE [SRR...] . Only verified aggregate counts are released.
"""
from pathlib import Path
import csv,sys,subprocess,hashlib,datetime,requests
from reads import scan
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def stream(d,line):
    acc=line['run_accession']
    path=d/(acc+'.accepted.counts')
    check=['TOTAL',line['read_count'],line['base_count']]
    if path.exists():
        assert path.read_text().splitlines()[0].split()[:3]==check
        return
    url='https://'+line['fastq_ftp']
    assert url.startswith('https://ftp.sra.ebi.ac.uk/vol1/fastq/') and url.endswith('/'+acc+'.fastq.gz')
    prefix=d/(acc+'.fastq.gz')
    digest=hashlib.md5()
    n=0
    size=int(line['fastq_bytes'])
    print(now(),acc,'started',flush=True)
    with path.with_suffix('.partial').open('w') as f, subprocess.Popen([d/'scan','scan',d/'accepted.tsv','/dev/stdin'],stdin=subprocess.PIPE,stdout=f) as proc:
        def update(chunk):
            nonlocal n
            proc.stdin.write(chunk)
            digest.update(chunk)
            if (n+len(chunk))//(256<<20)>n//(256<<20):print(now(),acc,n+len(chunk),flush=True)
            n+=len(chunk)
        if prefix.exists():
            with prefix.open('rb') as g:
                while chunk:=g.read(1<<20):update(chunk)
        attempts=0
        while n<size:
            last=n
            try:
                with requests.get(url,stream=True,headers={'Range':f'bytes={n}-','Accept-Encoding':'identity'},timeout=(38,120)) as r:
                    r.raise_for_status()
                    if r.status_code==206:
                        assert r.headers.get('Content-Range')==f'bytes {n}-{size-1}/{size}',r.headers.get('Content-Range')
                    else:assert r.status_code==200 and n==0
                    for chunk in r.iter_content(256<<10):update(chunk)
            except requests.RequestException as e:print(now(),acc,'retry',type(e).__name__,n,flush=True)
            attempts=attempts+1 if last==n else 0
            if attempts>=4:raise RuntimeError('No progress')
        proc.stdin.close()
        assert proc.wait()==0
        assert n==size and digest.hexdigest()==line['fastq_md5']
    tmp=path.with_suffix('.partial')
    assert tmp.read_text().splitlines()[0].split()[:3]==check
    tmp.replace(path)
    print(now(),acc,'verified',n,flush=True)
if __name__=='__main__':
    d=Path(sys.argv[1]).resolve()
    for line in sorted(csv.DictReader(open(scan.src/'PRJNA657175.tsv'),delimiter='\t'),key=lambda a:a['run_accession']):
        if len(sys.argv)==2 or line['run_accession'] in sys.argv[2:]:stream(d,line)
