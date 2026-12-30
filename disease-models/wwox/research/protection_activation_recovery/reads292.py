"""Public mouse only. Run reads292.py CACHE REGION [--mate] [--fetch] [--verify].
The mate flag selects the second technical run, always read one. Cache holds local summaries only.
"""
import csv,gzip,hashlib,sys,concurrent.futures,urllib.request,itertools,time
from pathlib import Path
from collections import Counter,defaultdict

def fasta(path):
    name=None
    with gzip.open(path,'rt')as f:
        for s in f:
            if s.startswith('>'):
                if name:yield name,''.join(v)
                name=s[1:].split('.')[0];v=[]
            else:v.append(s.strip().upper())
    if name:yield name,''.join(v)

def panel(cache):
    ref=cache/'Mus_musculus.GRCm38.cdna.all.fa.gz'
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='7d2fcb0cbe069c08eff61a77a056f76baadad5f112dcc4e9dd7888832084e3e7'
    ids=[26631,95529,108909,82209,28377,200829,177292,70735,35371,188842,64054,4756]
    lookup={'ENSMUST%011d'%x:x for x in ids}
    tx={lookup[t]:s for t,s in fasta(ref)if t in lookup}
    assert sorted(tx)==sorted(ids)
    seq={}
    def add(k,t,i):
        seq[k]=tx[t][i-15:i+15]
    for code,tid,pos in [('247',26631,574),('252',95529,618)]:
        add('Fgf14_'+code,tid,pos)
        for j in range(5):add('Fgf14_'+code+'_i'+str(j),tid,pos-30*(j+1))
    add('Fgf14_shared',26631,574+111)
    for code,tid,start in [('Scn8a_D',108909,833),('Scn8a_N',82209,729),('Scn2a_N',28377,901),('Scn2a_D',200829,706)]:
        add(code+'_L',tid,start);add(code+'_R',tid,start+92)
    for k,j in [('long',108909),('short',82209)]:
        loc=([165,330,119,90,129,92,222,64,142,207,294,387] if j==108909 else [61,330,119,90,129,92,222,64,142,207,294,357])
        add('Scn8a_11_'+k,j,sum(loc))
    for k,t,i,length in [('Nptn',177292,287,348),('Gabrg2',70735,306+152+68+221+83+138+153+206,24),('Scn8a_18',82209,sum([61,330,119,90,129,92,222,64,142,207,294,357,133,239,174,357,471,118]),155)]:
        add(k+'_left',t,i);add(k+'_right',t,i+length);seq[k+'_skip']=tx[t][i-15:i]+tx[t][i+length:i+length+15]
    for k,t,i in [('Syt2',188842,155+209+204+167+120),('Syt1',64054,407+101+66+180+185+123),('Sv2a',35371,153+969+181),('Wwox',4756,224+65+58+179)]:
        add(k,t,i)
    mapping={w.encode():k for k,s in seq.items()for w in (s,s.translate(str.maketrans('ACGT','TGCA'))[::-1])}
    assert len(mapping)==2*len(seq)and all(len(w)==30 for w in mapping)
    return mapping,ref

def runs(cache,reg,other):
    with gzip.open(cache/'215425matrix.gz','rt')as f:
        rows=list(csv.reader(f,delimiter='\t'))
    names=next(a[1:]for a in rows if a and a[0]=='!Sample_title')
    ids=next(a[1:]for a in rows if a and a[0]=='!Sample_relation'and 'SRX'in a[1])
    samples={x.split('=')[-1]:n for x,n in zip(ids,names)if n.startswith(reg+'_')}
    assert len(samples)=={'CB':7,'CTX':10,'HPC':10,'PFC':10}[reg]
    with (cache/'PRJNA890254.tsv').open()as f:data=list(csv.DictReader(f,delimiter='\t'))
    assert len(data)==74
    for e,n in sorted(samples.items()):
        v=sorted([r for r in data if r['experiment_accession']==e],key=lambda x:x['run_accession'])
        assert len(v)==2
        yield n,v[int(other)]
class Prefix:
    """Sequential range requests allow recovery from a short network response."""
    def __init__(self,url):
        self.url=url
        self.pos=0
        self.part=b''
    def read(self,n):
        if not self.part:
            size=20_000_000
            end=self.pos+size-1
            for attempt in range(7):
                try:
                    req=urllib.request.Request(self.url,headers={'Range':f'bytes={self.pos}-{end}'})
                    with urllib.request.urlopen(req,timeout=90) as fd:
                        if fd.status!=206 or not fd.headers.get('Content-Range','').startswith(f'bytes {self.pos}-'):
                            raise IOError('Range mismatch')
                        chunk=fd.read(size)
                        if not chunk or (not self.pos and not chunk.startswith(b'\x1f\x8b')):raise EOFError(self.url)
                        self.part=memoryview(chunk)
                        break
                except (OSError, EOFError):
                    if attempt==6:raise
                    time.sleep(2**attempt)
        part=bytes(self.part[:n])
        self.part=self.part[len(part):]
        self.pos+=len(part)
        return part

def scan(cache,item,mapping):
    name,row=item
    rid=row['run_accession'];dest=cache/('edge292_'+rid+'.tsv')
    genes=sorted(set(mapping.values()))
    header=['run','experiment','sample','read1_n','sha256_sequence_lines']+genes
    digest=hashlib.sha256();stamp=hashlib.sha256(repr(sorted(mapping.items())).encode()).hexdigest()
    if dest.exists():
        lines=dest.read_text().splitlines()
        assert lines[0]==stamp and lines[1].split('\t')==header and lines[2].startswith(rid+'\t')
        return
    url='https://'+row['fastq_ftp'].split(';')[0]
    assert url.startswith('https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR218/') and url.endswith('/'+rid+'_1.fastq.gz')
    total=Counter()
    # Short exact seeds at both ends, grouped to avoid redundant scans.
    seeds=sorted(set(x[:15]for x in mapping))
    print('start',rid,name,flush=True)
    with gzip.GzipFile(fileobj=Prefix(url),mode='rb')as f:
        for j in range(60):
            lines=list(itertools.islice(f,400000))
            assert len(lines)==400000 and lines[0].startswith(('@'+rid+'.').encode())
            payload=b''.join(lines[1::4]);digest.update(payload)
            for seed in seeds:
                at=payload.find(seed)
                while at>=0:
                    hit=mapping.get(payload[at:at+30])
                    if hit:total[hit]+=1
                    at=payload.find(seed,at+1)
            if j%10==0:print(rid,j,flush=True)
    vals=[rid,row['experiment_accession'],name,6000000,digest.hexdigest(),*[total[v] for v in genes]]
    dest.write_text(stamp+'\n'+'\t'.join(header)+'\n'+'\t'.join(map(str,vals))+'\n')
    print('done',rid,flush=True)

def main(cache,reg):
    mapping,ref=panel(cache)
    if '--verify'in sys.argv:
        hits=defaultdict(set)
        for t,s in fasta(ref):
            data=s.encode()
            for word,k in mapping.items():
                if word in data:hits[k].add(t)
        print(*[(k,len(hits[k]))for k in sorted(set(mapping.values()))],flush=True)
        for k in sorted(set(mapping.values())):
            print(k,*sorted(hits[k]),flush=True)
    if '--fetch'in sys.argv:
        # --all starts with the primary tissue set. The optional region argument is used in single-region replay.
        todo=[(n,r)for region in (['CB','CTX']if '--all'in sys.argv else [reg]) for other in ([0,1]if '--all'in sys.argv else ['--mate'in sys.argv]) for n,r in runs(cache,region,other)]
        with concurrent.futures.ThreadPoolExecutor(2)as pool:
            jobs=[pool.submit(scan,cache,item,mapping)for item in todo]
            for f in concurrent.futures.as_completed(jobs):f.result()
if __name__=='__main__':main(Path(sys.argv[1]),sys.argv[2])
