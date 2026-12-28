"""Count exact junction signatures in public P47T cerebral cortex read-one files.
Usage: python3 junctions.py CACHE OUTPUT. Use --pump for the cycle 98 panel. Use --fetch to obtain public reads.
"""
import time
import csv,gzip,hashlib,sys,concurrent.futures,urllib.request,itertools
from pathlib import Path
from collections import Counter
cache,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True,parents=True)
pump='--pump' in sys.argv
prefix='pump' if pump else 'ig1'
if pump and '--second' in sys.argv:raise ValueError('Cycle 98 only uses the first technical set.')
partname="pump_" if pump else ""
targets={'Atp2b3':('ENSMUST00000114479',3711,154),'Nptn':('ENSMUST00000177292',287,348)} if pump else {'Nptn':('ENSMUST00000177292',287,348),'Gabrg2':('ENSMUST00000070735',306+152+68+221+83+138+153+206,24)}
sequences={}
def records():
    with gzip.open(cache/'Mus_musculus.GRCm38.cdna.all.fa.gz','rt') as f:
        for l in f:
            if l.startswith('>'):
                if sequences:yield tuple(sequences.popitem())
                sequences[l[1:].split('.')[0]]=[]
            else:next(iter(sequences.values())).append(l.strip())
        yield tuple(sequences.popitem())
def rev(s):return s.translate(str.maketrans('ACGT','TGCA'))[::-1]
probes={}
for t,lines in records():
    for gene,(tid,at,n) in targets.items():
        if tid!=t:continue
        s=''.join(lines)
        for label,x,j in [('left',s,at),('right',s,at+n),('skip',s[:at]+s[at+n:],at)]:
            p=x[j-15:j+15]
            probes[gene+'_'+label]=(p,rev(p))
assert len(probes)==6
with gzip.open(cache/'215425matrix.gz','rt') as f:
    rows=list(csv.reader(f,delimiter='\t'))
names=next(a[1:] for a in rows if a and a[0]=='!Sample_title')
ids=next(a[1:] for a in rows if a and a[0]=='!Sample_relation' and 'SRX' in a[1])
samples={a.split('=')[-1]:name for a,name in zip(ids,names) if name.startswith('CTX_')}
assert len(samples)==10
assert hashlib.sha256((cache/'Mus_musculus.GRCm38.cdna.all.fa.gz').read_bytes()).hexdigest()=='7d2fcb0cbe069c08eff61a77a056f76baadad5f112dcc4e9dd7888832084e3e7'
with (cache/'PRJNA890254.tsv').open() as f:
    data=list(csv.DictReader(f,delimiter='\t'))
assert all(sum(r['experiment_accession']==x for r in data)==2 for x in samples)
choose=max if '--second' in sys.argv else min
runs=[choose((r for r in data if r['experiment_accession']==x),key=lambda v:v['run_accession']) for x in samples]
class Prefix:
    """Sequential range requests allow recovery from a short network response."""
    def __init__(self,url):
        self.url=url
        self.pos=0
        self.part=b''
    def read(self,n):
        if not self.part:
            size=8_000_000 if pump else 48_000_000
            end=self.pos+size-1
            for attempt in range(7):
                try:
                    req=urllib.request.Request(self.url,headers={'Range':f'bytes={self.pos}-{end}'})
                    with urllib.request.urlopen(req,timeout=90) as fd:
                        if fd.status!=206 or not fd.headers.get('Content-Range','').startswith(f'bytes {self.pos}-'):
                            raise IOError('Range mismatch')
                        chunk=fd.read(size)
                        if not chunk:raise EOFError(self.url)
                        self.part=memoryview(chunk)
                        break
                except (OSError, EOFError):
                    if attempt==6:raise
                    time.sleep(2**attempt)
        part=bytes(self.part[:n])
        self.part=self.part[len(part):]
        self.pos+=len(part)
        return part

def scan(row):
    e=row['experiment_accession']
    r=row['run_accession']
    url='https://'+row['fastq_ftp'].split(';')[0]
    assert url.startswith('https://ftp.sra.ebi.ac.uk/') and url.endswith('_1.fastq.gz')
    dest=out/(partname+r+'.txt')
    if dest.exists():
        fields=dest.read_text().rstrip().split('\t')
        if len(fields)!=11 or fields[:4]!=[r,e,samples[e],'6000000']:
            raise ValueError('Stale partial result '+r)
        return
    print('start',r,flush=True)
    total=Counter()
    digest=hashlib.sha256()
    with gzip.GzipFile(fileobj=Prefix(url),mode='rb') as gz:
        for block in range(60):
            lines=list(itertools.islice(gz,400000))
            assert len(lines)==400000 and lines[0].startswith(('@'+r+'.').encode())
            reads=b''.join(lines[1::4])
            digest.update(reads)
            for label,pair in probes.items():
                total[label]+=sum(reads.count(seq.encode()) for seq in pair)
            if block%10==0:print(r,block,flush=True)
    values=[r,e,samples[e],6000000,digest.hexdigest()]+[total[k] for k in sorted(probes)]
    dest.write_text('\t'.join(map(str,values))+'\n')
    print('done',r,flush=True)
if '--fetch' in sys.argv:
    failures=[]
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        for job in concurrent.futures.as_completed([pool.submit(scan,r) for r in runs]):
            if job.exception():failures.append(repr(job.exception()))
    if failures:raise RuntimeError(failures)
    assert all((out/(partname+r['run_accession']+'.txt')).is_file() for r in runs)
if '--verify' in sys.argv:
    hits={k:[] for k in probes}
    for t,lines in records():
        seq=''.join(lines)
        for k,ps in probes.items():
            if any(p in seq for p in ps):hits[k].append(t)
    for k in hits:print(k,sorted(hits[k]))
name=prefix+('_second.tsv' if '--second' in sys.argv else '_reads.tsv')
if all((out/(partname+r['run_accession']+'.txt')).exists() for r in runs):
    (out/name).write_text('\t'.join(['run','experiment','group','read1_n','sha256_sequence_lines']+sorted(probes))+'\n'+
      ''.join((out/(partname+r['run_accession']+'.txt')).read_text() for r in runs))
