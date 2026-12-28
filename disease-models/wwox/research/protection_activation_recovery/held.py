"""Cycle 103, new positions 6000001 to 12000000 in the first technical run. Run held.py CACHE OUT --fetch."""
import time
import csv,gzip,hashlib,sys,concurrent.futures,urllib.request,itertools
from pathlib import Path
from collections import Counter
cache,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True,parents=True)
prefix='held'
assert '--second' not in sys.argv
with (Path(__file__).with_name('editing_reads.tsv')).open() as f:
    old={x['run']:x['sha256_sequence_lines'] for x in csv.DictReader(f,delimiter='\t')}
partname='held_'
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
    if t not in ('ENSMUST00000075316','ENSMUST00000107745'):continue
    for label,pos in [('QR',2270),('RG_'+t[-5:],2740)]:
        s=''.join(lines)
        assert s[pos]=='A'
        for base in 'ACGT':
            p=s[pos-17:pos]+base+s[pos+1:pos+18]
            probes[label+'_'+base]=(p,rev(p))
assert len(probes)==12
mapping={p.encode():k for k,L in probes.items() for p in L}
assert len(mapping)==24
anchors=sorted({p[:17] for p in mapping})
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
            size=24_000_000
            end=self.pos+size-1
            for attempt in range(7):
                try:
                    req=urllib.request.Request(self.url,headers={'Range':f'bytes={self.pos}-{end}'})
                    with urllib.request.urlopen(req,timeout=90) as fd:
                        if fd.status!=206 or not fd.headers.get('Content-Range','').startswith(f'bytes {self.pos}-'):
                            raise IOError('Range mismatch')
                        chunk=fd.read(size)
                        if chunk[:6].lower() in (b'<!doct',b'<html>') or not chunk or (not self.pos and not chunk.startswith(b'\x1f\x8b')):raise EOFError(self.url)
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
        if len(fields)!=17 or fields[:4]!=[r,e,samples[e],'6000000']:
            raise ValueError('Stale partial result '+r)
        return
    print('start',r,flush=True)
    assert r in old and int(row['read_count'])>=12000000
    total=Counter()
    check=hashlib.sha256()
    digest=hashlib.sha256()
    with gzip.GzipFile(fileobj=Prefix(url),mode='rb') as gz:
        for block in range(120):
            lines=list(itertools.islice(gz,400000))
            assert len(lines)==400000 and lines[0].startswith(('@'+r+'.').encode())
            reads=b''.join(lines[1::4])
            if block<60:
                check.update(reads)
                if block==59:assert check.hexdigest()==old[r]
                continue
            digest.update(reads)
            for anchor in anchors:
                offset=reads.find(anchor)
                while offset>=0:
                    key=mapping.get(reads[offset:offset+35])
                    if key is not None:total[key]+=1
                    offset=reads.find(anchor,offset+1)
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
