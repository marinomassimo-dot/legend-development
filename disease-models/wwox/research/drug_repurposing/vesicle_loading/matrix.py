"""Public P17 GSE158684. Rebuild dense counts and map gene span for nuclear counts."""
import os,sys,gzip,contextlib,re
from collections import Counter
from common import *
here=Path(__file__).parent.resolve()
sys.path.insert(0,str(here.parents[1]/'axonal_reserve_20261225'))
import astrostate
def build(root,cache):
    with contextlib.chdir(root):
        r,paths,d,x,arm=astrostate.read()
    block=[];labels=None
    for tag in ('ctrl','ko'):
        def stream(part):
            return gzip.open(next(root/p for p in paths if '_'+tag+'_filtered_'+part in p.name),'rt')
        with stream('features') as f:raw=[s.split('\t')[:2] for s in f]
        if labels is None:labels=raw
        assert labels==raw
        with stream('matrix') as f:
            ng,n,nz=map(int,next(t for t in f if not t.startswith('%')).split())
            feat,cell,value=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3).T
        assert ng==len(raw) and len(feat)==nz and value.max()<65535
        mat=np.zeros((ng,n),dtype=np.uint16)
        mat[feat-1,cell-1]=value
        assert mat.sum()==value.sum()
        block.append(mat)
    z=np.hstack(block)
    assert np.array_equal(d,z.sum(0))
    ids,genes=zip(*labels)
    genes=[i.upper().strip() for i in genes]
    for g,v in x.items():assert np.array_equal(v,z[genes.index(g)])
    length={}
    with gzip.open(root/'files/coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz','rt') as f:
        for line in f:
            if '\tgene\t' not in line:continue
            u=line.split('\t')
            if 'gene_biotype "protein_coding"' in u[-1]:
                key=re.search(r'gene_id "([^"]+)"',u[-1]).group(1)
                length[key]=int(u[4])-int(u[3])+1
    span=np.array([length.get(i.split('.')[0],0) for i in ids])
    print(z.shape,len(span),sum(span>0),r.CLASSES)
    assert sum(span>0)>14000
    np.savez_compressed(cache/'nuclear.npz',z=z,arm=arm,d=d,names=genes,span=span)
if __name__=='__main__':build(Path(sys.argv[1]),Path(sys.argv[2]))
