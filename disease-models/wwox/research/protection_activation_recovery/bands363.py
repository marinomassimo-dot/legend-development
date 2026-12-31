"""Public UCSC mosaic. Sensitivity to a maturation-related signature. CACHE OUT, also accepts scratch .npz."""
from screen360 import data,support,observed,np,csv,Path,sys
import zlib,hashlib,gzip,json
from statecell import get

def prepare(cache):
    # Direct cache read. Metadata and shared feature checks from 359.
    d=data(cache)
    idx=json.loads((cache/'index.json').read_text())
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def mask(k,tags):
        names=[z[0]for z in fields[k]['valCounts']]
        v=np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
        return np.isin(v,[names.index(s)for s in tags])
    use=mask('gene_target',['Wwox','Non_target','Safe_target'])&mask('region_level2',['Isocortex','HIP','TH'])
    cols={}
    for line in Path(__file__).with_name('mature284.sha256').read_text().splitlines():
        h,name=line.split()
        if name not in ['Cplx1.bin','Nefh.bin']:continue
        g=name[:-4]
        p=cache/name
        if not p.exists():get(cache,name,'exprMatrix.bin',idx[g])
        assert hashlib.sha256(p.read_bytes()).hexdigest()==h
        b=zlib.decompress(p.read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        v=np.expm1(np.frombuffer(b,'<f4',offset=pos)[use].astype(float))*d['depth']/10000
        assert np.min(v)>=0 and np.abs(v-np.rint(v)).max()<.001
        cols[g]=np.rint(v)
    assert len(cols)==2
    d['genes']=np.r_[d['genes'],list(cols)]
    d['raw']=np.column_stack([d['raw'],*cols.values()])
    return d

def analyze(d,out):
    mask=d['ctx']&d['pv']
    g=list(d['genes'])
    maturity='Pvalb Syt2 Cplx1 Nefh'.split()
    markers='Kcnq5 Kcnq2 Kcnq3 Kcnj11 Abcc8 Ethe1 Gpx1'.split()
    x=d['raw'][:,[g.index(k)for k in markers]]
    ident=d['raw'][:,[g.index(k)for k in maturity]]
    depth=d['depth']
    sig=np.log1p(1e4*ident/np.maximum(depth[:,None],1))
    u=d['arm']
    b=d['cat']
    l=d['litter']
    outrows=[]
    with (out/'bands363.tsv').open('w',newline='')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('training signature q comparison gene reference n_tagged m_total mice litters raw_umi tagged_cpm control_cpm ratio omit_min_fixed omit_max_fixed'.split())
        for training in ['N','S','NS']:
            for omit in ['none',*maturity]:
                used=[k for k,z in enumerate(maturity)if z!=omit]
                for bins in [1,2,3,5]:
                    if bins==1 and (training!='NS'or omit!='none'):continue
                    cut=np.zeros(len(u),int)
                    for lit in np.unique(l[mask]):
                        sel=mask&(l==lit)
                        train=mask&(l!=lit)&np.isin(u,['WNS'.index(k)for k in training])
                        z=(sig-sig[train].mean(0))/sig[train].std(0)
                        a=z[:,used].mean(1)
                        cut[sel]=np.searchsorted(np.quantile(a[train],np.arange(1,bins)/bins),a[sel])
                    matched=b.copy().astype(int)
                    matched[:,3]=cut
                    sets=support(mask,matched,u,depth,5)
                    idx=np.concatenate([q[0]for q in sets])
                    # Alternative reference on identical tagged subset, depth cutpoints unchanged.
                    original=support(mask,b,u,depth,5)
                    old=[[np.intersect1d(q[0],idx),q[1],q[2]]for q in original]
                    old=[q for q in old if len(q[0])]
                    for label,zz in [('score',sets),('fixed_tagged',old)]:
                        assert np.array_equal(np.sort(np.concatenate([t[0]for t in zz])),np.sort(idx))
                        total=sum(min(map(len,t))for t in zz)
                        for j in (1,2):
                            v=observed(zz,np.column_stack([x,depth]),j,l)
                            a=1e6*v[:,:,:-1]/v[:,:,[-1]]
                            for k,name in enumerate(markers):
                                ratios=a[:,0,k]/a[:,1,k]
                                write([training,omit,bins,label,name,'WNS'[j],len(idx),total,len(set(d['animal'][idx])),len(v)-1,
                                       int(x[idx,k].sum()),*np.round([*a[0,:,k],ratios[0],min(ratios[1:]),max(ratios[1:])],6)])
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:3])
    d=data(cache)if cache.suffix=='.npz'else prepare(cache)
    if len(sys.argv)>3:np.savez(sys.argv[3],**d)
    analyze(d,out)
