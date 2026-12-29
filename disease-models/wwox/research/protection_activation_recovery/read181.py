"""Independent technical check of P47T cortex. No network request without --fetch.
Use the ig1.sha256 inputs and ENA PRJNA890254.tsv as in ig1.md.
python3 read181.py CACHE OUT [--fetch]
"""
from pathlib import Path
import concurrent.futures, csv, gzip, hashlib, itertools, sys, time, urllib.request, http.client, threading
from collections import Counter

here=Path(__file__).parent
cache,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True,parents=True)
def table(file,sha):
    assert hashlib.sha256(file.read_bytes()).hexdigest()==sha,file
    with file.open() as f:return list(csv.DictReader(f,delimiter='\t'))
urls=table(cache/'PRJNA890254.tsv','7eebfaa1d953364baeb227c2282e4a143a8d31b490848b4a1d5c5100732b31e0')
targets=table(here/'signatures181.tsv','0ea951dc5534e18a9cabdab26b2194c5301265c38af7947732338944bafb0c76')
r1=table(here/'ig1_reads.tsv','7d5543bb5182daf732b743bee1a84eb0fa58c0103c09b9a2d28048f687e64fec')
r2=table(here/'ig1_second.tsv','23dc4845284bdd34f6f7f40bc05ade14872069b9d7f6582a4c10a4b15fca9aa0')
# Alternate genotypes and technical sets in the transfer queue.
rows=[row for i in range(5) for j in [i,i+5] for row in (r1[j],r2[j])]
assert len(set(r['run'] for r in rows))==20
seq={}
for rec in targets:
    s=rec['signature']
    seq[rec['label']]=(s.encode(),s.translate(str.maketrans('ACGT','TGCA'))[::-1].encode())
assert len(set(itertools.chain(*seq.values())))==34
columns=['run','experiment','group','read1_n','sha256_sequence_lines']+sorted(seq)
halt=threading.Event()
class Stream:
    def __init__(self,url):
        self.url=url;self.offset=0;self.part=memoryview(b'')
    def read(self,n):
        if halt.is_set():raise RuntimeError('Transfer halted')
        if not self.part:
            start=self.offset
            size=32000000
            for attempt in range(6):
                if halt.is_set():raise RuntimeError('Transfer halted')
                try:
                    req=urllib.request.Request(self.url,headers={'Range':f'bytes={start}-{start+size-1}'})
                    with urllib.request.urlopen(req,timeout=125) as f:
                        if f.status!=206 or not f.headers.get('Content-Range','').startswith(f'bytes {start}-'):
                            raise IOError('Range mismatch')
                        chunk=f.read(size)
                        if not chunk:raise EOFError(self.url)
                        if (f.headers.get_content_type().startswith('text/') or chunk[:2]==b'<!'
                            or (start==0 and chunk[:2]!=b'\x1f\x8b')):
                            raise IOError('Non-FASTQ payload')
                        if not f.headers['Content-Range'].startswith(f'bytes {start}-{start+len(chunk)-1}/'):
                            raise IOError('Incomplete range')
                        self.part=memoryview(chunk)
                        break
                except (OSError, EOFError, http.client.HTTPException) as e:
                    if getattr(e,'code',None) in (401,403,429):
                        halt.set()
                        raise
                    size=max(4000000,size//2)
                    print('retry',self.url.split('/')[-1],start,str(e)[:90],flush=True)
                    if attempt==5:raise
                    time.sleep(2**attempt)
        data=bytes(self.part[:n]);self.part=self.part[len(data):];self.offset+=len(data)
        return data

def path(row):
    return out/(row['run']+'_181.tsv')
def scan(row):
    if halt.is_set() or path(row).exists():return
    run=row['run']
    obj,=[r for r in urls if r['run_accession']==run and r['experiment_accession']==row['experiment']]
    url='https://'+obj['fastq_ftp'].split(';')[0]
    assert url.startswith('https://ftp.sra.ebi.ac.uk/vol1/fastq/') and url.endswith('/'+run+'_1.fastq.gz')
    print(time.asctime(),run,'start',flush=True)
    total=Counter();digest=hashlib.sha256()
    stream=Stream(url)
    with gzip.GzipFile(fileobj=stream,mode='rb') as gz:
        for i in range(60):
            lines=list(itertools.islice(gz,400000))
            assert len(lines)==400000 and lines[0].startswith(('@'+run+'.').encode())
            reads=b''.join(lines[1::4])
            digest.update(reads)
            for k,(a,b) in seq.items():
                total[k]+=reads.count(a)+reads.count(b)
            if i%10==0:print(time.asctime(),run,i+1,stream.offset,flush=True)
    assert row['read1_n']=='6000000' and digest.hexdigest()==row['sha256_sequence_lines']
    path(row).write_text('\t'.join([row[c] for c in columns[:5]]+[str(total[c]) for c in columns[5:]])+'\n')
    print(time.asctime(),run,'done',flush=True)
if '--fetch' in sys.argv:
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        jobs=[pool.submit(scan,row) for row in rows]
        errors=[]
        for job in concurrent.futures.as_completed(jobs):
            if job.exception():errors.append(repr(job.exception()))
        if errors:raise RuntimeError(errors)
if all(path(row).exists() for row in rows):
    lines=['\t'.join(columns)]
    for row in rows:
        rec=path(row).read_text().strip().split('\t')
        assert len(rec)==len(columns) and [row[c] for c in columns[:5]]==rec[:5]
        assert all(int(x)>=0 for x in rec[5:])
        lines.append('\t'.join(rec))
    (out/'reads182.tsv').write_text('\n'.join(lines)+'\n')
