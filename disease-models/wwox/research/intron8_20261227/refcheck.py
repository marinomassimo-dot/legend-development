"""Both orientations in UCSC hg38.2bit. Unmask soft repeats, exclude N blocks."""
from collections import Counter
import sys,struct,hashlib
import numpy as np
s=dict(r.split() for r in open('keys'))['J8_9']
q={'J32':s[19:51],'L24':s[11:35],'R24':s[35:59]}
matches=Counter()
lookup=np.array([bytes(b'TCAG'[(v>>i)&3] for i in [6,4,2,0]) for v in range(256)],dtype='S4')
with open(sys.argv[1],'rb') as f:
    assert hashlib.file_digest(f,'md5').hexdigest()=='dcc3ea27079aa6dc3f9deccd7275e0f8'
    f.seek(0)
    order='>' if f.read(4).hex()=='1a412743' else '<'
    def read(n=1):return struct.unpack(order+str(n)+'I',f.read(n*4))
    version,count,reserved=read(3)
    assert version==0
    chroms=[(f.read(f.read(1)[0]).decode(),read()[0]) for _ in range(count)]
    total=0
    for chrom,start in chroms:
        f.seek(start)
        size,n=read(2);total+=size
        gaps=list(zip(read(n),read(n)))
        f.seek(8*read()[0]+4,1)
        packed=np.frombuffer(f.read((size+3)//4),dtype=np.uint8)
        seq=bytearray(lookup[packed].tobytes()[:size])
        del packed
        for p,w in gaps:seq[p:p+w]=b'N'*w
        for name,a in q.items():
            for sign,key in [('+',a),('-',a.translate(str.maketrans('ATCG','TAGC'))[::-1])]:
                i=seq.find(key.encode())
                while i>=0:
                    print(name,chrom,i,sign,flush=True)
                    matches[name]+=1
                    i=seq.find(key.encode(),i+1)
        del seq
print(count,total,dict(matches))
assert (matches['J32'],matches['L24'],matches['R24'])==(0,1,1)
