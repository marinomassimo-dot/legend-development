"""Read the four unmerged H9 samples at GEO. The series tables and sample files overlap."""
from pathlib import Path
import gzip
import argparse
import hashlib
import urllib.request
import numpy as np
from stage import GENES, contrast

D=Path(__file__).parent
FILES={1:[('GSM3336774','1'),('GSM3336775','2')],5:[('GSM6443299','18054X1'),('GSM6443300','18091X1')]}


def load(path,id,kind):
    checksum,filename=next(s.split() for s in (D/'h9.sha256').read_text().splitlines() if id in s and kind in s)
    dest=path/filename
    if not dest.exists():
        url=f'https://ftp.ncbi.nlm.nih.gov/geo/samples/{id[:-3]}nnn/{id}/suppl/{filename}'
        with urllib.request.urlopen(url,timeout=240)as r:
            body=r.read()
        if hashlib.sha256(body).hexdigest()!=checksum:
            raise ValueError(f'Check release for {filename}')
        dest.write_bytes(body)
    with dest.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=checksum:
            raise ValueError(filename)
    return dest


def sample(path,id,month):
    with gzip.open(load(path,id,'genes' if month==1 else 'features'),'rt') as f:
        genes=[line.rstrip().split('\t')[1] for line in f]
    use={genes.index(g):g for g in GENES if genes.count(g)==1}
    with gzip.open(load(path,id,'matrix'),'rb') as f:
        g,n,expected=map(int,next(r for r in f if not r.startswith(b'%')).split())
        assert len(genes)==g and len(use)>25
        cells=np.zeros(n,dtype=np.int64)
        available=np.isin(np.arange(g),list(use))
        sparse=[]
        count=0
        while True:
            body=f.read(8*1024**2)
            if not body:
                break
            block=np.fromstring(body+f.readline(),sep=' ',dtype=np.int32).reshape(-1,3)
            count+=len(block)
            gene,cell,x=block.T
            assert gene.min()>=1 and gene.max()<=g and cell.min()>=1 and cell.max()<=n and x.min()>0
            cells+=np.bincount(cell-1,weights=x,minlength=n).astype(np.int64)
            sparse.append(block[available[gene-1]])
        assert count==expected
    gene,cell,x=np.concatenate(sparse).T
    keep=cells>=1000
    by={s:np.bincount(cell[gene==j+1]-1,weights=x[gene==j+1],minlength=n)[keep] for j,s in use.items()}
    return by,cells[keep]


def read(path,age):
    samples=[(sample(path,id,age),tag) for id,tag in FILES[age]]
    assert samples[0][0][0].keys()==samples[1][0][0].keys()
    x={g:np.concatenate([a[g]for (a,_),_ in samples]) for g in samples[0][0][0]}
    depth=np.concatenate([b for (_,b),_ in samples])
    ids=np.concatenate([np.repeat(tag,len(b)) for (_,b),tag in samples])
    return x,depth,ids


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('inputs',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    a.inputs.mkdir(exist_ok=True,parents=True)
    contrast(a.inputs,a.output,read,'h9.tsv')
