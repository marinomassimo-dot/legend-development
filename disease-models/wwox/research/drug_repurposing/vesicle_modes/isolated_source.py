"""Read selected members of DOI 10.25740/ht023wd6382 using only public ranges.
Run in a separate public-input cache. No large movie is needed.
"""
from pathlib import Path
import io,subprocess,zipfile,sys,hashlib
from collections import defaultdict
url='https://stacks.stanford.edu/file/druid:ht023wd6382/Fusion%20And%20Association%20Raw%20Data/Fusion_Assay_Raw_Data.zip'
N=27464816254
last=27457630234
def read(a,b):
    f=Path(f'strange-{a}-{b}')
    if not f.exists():
        p=subprocess.check_output(['curl','-fsSL','--max-filesize','18000000','--max-time','60','-r',f'{a}-{b-1}',url])
        assert len(p)==b-a,len(p)
        f.write_bytes(p)
    return f.read_bytes()
class Source(io.RawIOBase):
    def __init__(self):self.i=0;self.block=read(last,N);self.off=last
    def tell(self):return self.i
    def seek(self,offset,whence=0):
        self.i=[0,self.i,N][whence]+offset;return self.i
    def read(self,n=-1):
        a=self.i;self.i=min(N,a+n if n>=0 else N)
        assert a>=self.off and self.i<=self.off+len(self.block)
        return self.block[a-self.off:self.i-self.off]
    def cover(self,f,g):
        a=f.header_offset;self.block=read(a,min(N,g.header_offset+g.compress_size+1024));self.off=a
def fetch():
    s=Source()
    with zipfile.ZipFile(s)as z:
        group=defaultdict(list)
        for i,f in enumerate(z.infolist()):
            if i in (39828,52562,52563,2,7310,35909,46554):
                assert f.filename.endswith(('.xlsx','.pdf'))
                s.cover(f,f)
                name=Path('assay'+str(i)+Path(f.filename).suffix)
                b=z.read(f)
                if name.exists(): assert name.read_bytes()==b
                else:name.write_bytes(b)
            parts=f.filename.split('/')
            if len(parts)<5 or parts[2]!='03102023' or not f.filename.endswith('.txt'):continue
            k=parts[1],parts[3].split('_')[0]
            if k[1] in ('film27','film29','film31'):group[k].append(f)
        summary=[]
        for k,files in sorted(group.items()):
            ordered=sorted(files,key=lambda t:t.header_offset)
            blocks=[]
            for f in ordered:
                if not blocks or f.header_offset-blocks[-1][-1].header_offset>32000:blocks.append([])
                blocks[-1].append(f)
            hashes={}
            for items in blocks:
                s.cover(items[0],items[-1])
                for f in items:
                    hashes[Path(f.filename).name]=hashlib.sha256(z.read(f)).hexdigest()
            assert len(hashes)==len(ordered)
            digest=hashlib.sha256(''.join(f'{name} {h}\n'for name,h in sorted(hashes.items())).encode()).hexdigest()
            summary.append([*k,len(ordered),digest])
            print(*summary[-1],flush=True)
        return summary
if __name__=='__main__':fetch()
