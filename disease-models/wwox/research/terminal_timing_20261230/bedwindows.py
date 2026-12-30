"""Public mouse corrected Nanopore BED12. Finite genomic start windows via HTTP range.
Treat a corrected row as an alignment. Never infer molecule or cell independence.
Usage python3 bedwindows.py CACHE [GENES...] (Atp2b2 default). Writes only scratch.
"""
from pathlib import Path
import csv,requests,hashlib,sys,re,io,gzip,os
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
root='https://data.nemoarchive.org/biccn/grant/rf1_tilgner/tilgner/transcriptome/scell/oxford_nanopore/mouse/processed/other/'
spec={'Atp2b2':(6,113700000,113757014,'-'),'Atp6v0a1':(11,101000000,101048525,'+'),'Nptn':(9,58570000,58582526,'+'),'Gabrg2':(11,41890000,41916284,'-')}
files=['P'+a+'_SC_M'+m+'_HIPP' for a,ms in [('14','56'),('21','15'),('28','12'),('56','12')] for m in ms]
class Window:
 def __init__(self,src):
    self.u=root+src+'_corrected_reads.bed'
    self.s=requests.Session()
    self.s.mount('https://',HTTPAdapter(max_retries=Retry(total=4,backoff_factor=2,status_forcelist=[429,500,502,503,504])))
    self.total=None
    a=self.get(0,2000)
    assert a.startswith(b'#chrom\tchromStart\tchromEnd')
 def get(self,a,b):
    with self.s.get(self.u,headers={'Range':f'bytes={a}-{b-1}','Accept-Encoding':'identity'},timeout=45,stream=True)as r:
        if r.status_code!=206:raise RuntimeError((r.status_code,self.u))
        h=r.headers['Content-Range']
        v=int(h.split('/')[1])
        assert self.total in (None,v) and h==f'bytes {a}-{b-1}/{v}'
        self.total=v
        data=r.content
        assert len(data)==b-a
        return data
 def key(self,l):
    c,k=l.split(b'\t',2)[:2]
    i=c[3:]
    return (int(i) if i.isdigit() else 100,int(k))
 def window(self,sp):
    chrom,minpos,maxpos,strand=sp
    target=(chrom,minpos)
    left,right=0,self.total
    while right-left>512000:
        mid=(left+right)//2
        k=self.key(self.get(mid,mid+16384).splitlines()[1])
        if k<target:left=mid
        else:right=mid
    # Corrected coordinates are only approximately sorted. Keep the whole slice,
    # use a wide margin, require tails to bracket and count local inversions.
    low=max(0,left-2097152);hi=min(self.total,right+2097152)
    data=self.get(low,hi)
    while max(map(self.key,data[:262144].splitlines()[1:-1]))>=target:
        start=max(low-2097152,0)
        assert start<low and hi-start<64000000
        data=self.get(start,low)+data
        low=start
    while min(map(self.key,data[-262144:].splitlines()[1:-1]))<=(chrom,maxpos):
        end=min(hi+2097152,self.total)
        assert end>hi and end-low<64000000
        data+=self.get(hi,end)
        hi=end
    prev=(-1,0);inversions=0;extreme=0
    records=[]
    for l in data.splitlines()[1:-1]:
        k=self.key(l)
        inversions+=int(k<prev)
        if k[0]==prev[0]:extreme=max(extreme,prev[1]-k[1])
        prev=k
        if target<=k<=(chrom,maxpos) and l.split(b'\t',6)[5].decode()==strand:
            records.append(l)
    assert prev>(chrom,maxpos)
    return b'\n'.join(records)+b'\n',[self.total,low,hi,hashlib.sha256(data).hexdigest(),inversions,extreme,len(records)]
def main(d,genes):
 d.mkdir(exist_ok=True)
 for g in genes:
    for label in files:
        p=d/(label+'_'+g+'.bed.gz')
        if p.with_suffix('.audit').exists():continue
        w=Window(label)
        lines,audit=w.window(spec[g])
        with gzip.open(p,'wb')as f:f.write(lines)
        audit=[label,g,*audit,hashlib.sha256(lines).hexdigest()]
        p.with_suffix('.audit').write_text('\t'.join(map(str,audit))+'\n')
        print(*audit[:5],audit[-2],flush=True)
        w.s.close()
if __name__=='__main__':main(Path(sys.argv[1]),sys.argv[2:] or ['Atp2b2'])
