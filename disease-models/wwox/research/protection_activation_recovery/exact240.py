"""Cross-tag pairing test with fixed sex and genotype. From root, python3 exact240.py OUT"""
import itertools
from shared240 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def main(out):
    cols,x=counts()
    tags,cb=tagsets(cols)
    rows=[]
    for group,reg in [(tags,REGIONS[:3]),(cb,REGIONS)]:
        jj=design(cols,group,reg)
        g,s,w,j=labels(['CTX_'+t for t in group])
        levels=2*g+s
        blocks=[np.flatnonzero(levels==k)for k in np.unique(levels)]
        order=[]
        for p in itertools.product(*(itertools.permutations(block) for block in blocks)):
            ix=np.arange(len(g))
            for block,t in zip(blocks,p):ix[block]=t
            order.append(ix)
        def L(a):return np.log2(x[a][jj])
        def residual(u):
            z=u-u.mean(0)
            for block in blocks:z[:,block]-=z[:,block].mean(1,keepdims=True)
            return z/np.linalg.norm(z)
        As=np.mean([L(k)for k in 'ALDH1L1 AQP4 SOX9 HEPACAM'.split()],0)
        Bs=np.mean([L(k)for k in 'ALDOC SLC1A3 GLUL'.split()],0)
        left={'GJA1/GJB6':L('GJA1')-L('GJB6'),'GJA1/AS':L('GJA1')-As,'GJB6/AS':L('GJB6')-As,'GJA1/AS2':L('GJA1')-Bs,'GJB6/AS2':L('GJB6')-Bs}
        right={'ATP1A2/SLC1A2':L('ATP1A2')-L('SLC1A2'),'GSR/SLC1A2':L('GSR')-L('SLC1A2'),'SLC7A11/SLC1A2':L('SLC7A11')-L('SLC1A2')}
        cross=[]
        for k,r in left.items():
            for n,t in right.items():
                a,b=residual(r),residual(t)
                z=np.array([(a*b[:,i]).sum() for i in order])
                cross.append([len(group),k,n,z])
        ref=np.max(np.abs([t[3] for t in cross]),0)
        for p,q,r,z in cross:rows.append([p,q,r,z[0],sum(abs(z)>=abs(z[0])-1e-10),len(z),sum(ref>=abs(z[0])-1e-10)])
    save(out,'permuted','tags left right r extreme assignments max15',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
