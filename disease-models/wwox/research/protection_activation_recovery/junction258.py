"""Stream NeMO public mouse ONT AllInfo tar archives, retaining only aggregate summaries.
Run python3 junction258.py OUT mouse_name [more...] or provide local tar paths.
"""
from pathlib import Path
from collections import defaultdict, Counter
import csv,sys,gzip,hashlib,time,tarfile,re
from urllib.request import Request,urlopen
base='https://data.nemoarchive.org/biccn/grant/rf1_tilgner/tilgner/transcriptome/scell/oxford_nanopore/mouse/processed/other/'
def blocks(name,file,chunk=16*1024**2):
    if file:
        with file.open('rb') as f:
            while (b:=f.read(chunk)):yield b
        return
    url=base+name+'_AllInfo.tsv.tar'
    offset=0;size=None
    while size is None or offset<size:
        end=offset+chunk-1 if size is None else min(size-1,offset+chunk-1)
        for tries in range(4):
            start=time.monotonic()
            try:
                with urlopen(Request(url,headers={'Range':f'bytes={offset}-{end}'}),timeout=130)as r:
                    assert r.status==206
                    a,b,n=map(int,re.fullmatch(r'bytes (\d+)-(\d+)/(\d+)',r.headers['Content-Range']).groups())
                    assert a==offset and b==min(n-1,end) and size in (None,n)
                    body=r.read(chunk+1);assert len(body)==b-a+1
                    size=n
                break
            except Exception:
                if tries==3:raise
                time.sleep(2**(tries+1))
        offset+=len(body)
        print(name,offset,size,round(time.monotonic()-start,2),file=sys.stderr,flush=True)
        yield body
        # Courteous shared public archive throughput, aggregate stream per process.
        time.sleep(max(0,len(body)/7000000-(time.monotonic()-start)))
class Buffered:
    def __init__(self,blocks):
        self.it=blocks;self.head=memoryview(b'');self.hash=hashlib.sha256();self.n=0
    def read(self,n):
        out=[]
        while n:
            if not self.head:
                b=next(self.it,None)
                if b is None:break
                self.hash.update(b);self.n+=len(b);self.head=memoryview(b)
            m=min(n,len(self.head));out.append(self.head[:m]);self.head=self.head[m:];n-=m
        return b''.join(out)
def classify(p):
    chrom=b';%;chr5_'
    chain=p[5]
    def contains(a,b):return chrom+str(a).encode()+b'_'+str(b).encode()+b'_+' in chain
    before=contains(89225974,89228825);after=contains(89234877,89235506)
    skip=contains(89228988,89234796)
    left=contains(89228988,89232763);right=contains(89232861,89234796)
    assert not (skip and (left or right))
    return 'skip' if skip else 'include' if left and right else 'partial' if left or right else 'neither',before and after
def aggregate(it,name):
    n=0;data=defaultdict(lambda:defaultdict(Counter))
    for line in it:
        n+=1
        if b'ENSMUSG00000060961.' not in line:continue
        p=line.rstrip().split(b'\t')
        if not p[1].startswith(b'ENSMUSG00000060961.'):continue
        a,m,r,major,mid,sub=p[2].decode().split('::')
        assert f"{a}_SC_{m}_"+{'VisCortex':'VIS','Hippocampus':'HIPP'}[r]==name
        if len(p[3])!=16 or len(p[4])!=12:raise ValueError('check molecular label')
        data[(a,m,r,mid,sub)][p[3],p[4]][classify(p)]+=1
    summary=[]
    for k,d in sorted(data.items()):
        s=Counter();s['distinct']=len(d)
        for unit in d.values():
            s['reads']+=sum(unit.values())
            forms={f for f,b in unit}
            for (f,b),nn in unit.items():s['reads_'+f]+=nn
            if 'include' in forms and 'skip' in forms:s['conflict']+=1;continue
            if 'partial' in forms and 'skip' in forms:s['conflict']+=1;continue
            v=next(f for f in ('include','skip','partial','neither')if f in forms)
            s[v]+=1;s['flanked_'+v]+=int((v,True)in unit)
        assert s['distinct']==sum(s[f]for f in ('include','skip','partial','neither','conflict'))
        cols='reads distinct reads_skip reads_include reads_partial reads_neither skip include partial neither conflict flanked_skip flanked_include'
        summary.append([*k,*[s[c]for c in cols.split()]])
    return n,['age','mouse','region','class','subclass']+cols.split(),summary
def run(o,arg):
    file=Path(arg) if arg.endswith('.tar') else None
    name=Path(arg).name.split('_AllInfo')[0]
    assert re.fullmatch('P(14|21|28|56)_SC_M[1-9]_(HIPP|VIS)',name)
    stream=Buffered(blocks(name,file))
    with tarfile.open(fileobj=stream,mode='r|',bufsize=262144)as tar:
        f=next(iter(tar));assert f.isfile() and f.name.endswith(name+'_AllInfo.tsv.gz')
        with gzip.open(tar.extractfile(f),'rb')as x:n,h,s=aggregate(x,name)
        assert tar.next() is None
    while stream.read(1024**2):pass
    with open(o/(name+'.summary.tsv'),'w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h);w.writerows(s)
    print(name,stream.hash.hexdigest(),stream.n,n,len(s),flush=True)
if __name__=='__main__':
    for arg in sys.argv[2:]:run(Path(sys.argv[1]),arg)

