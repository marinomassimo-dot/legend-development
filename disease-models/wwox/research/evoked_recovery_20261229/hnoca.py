"""Public UCSC metadata and exact gene ranges. No barcode, individual or demographic export."""
from pathlib import Path
import numpy as np
import sys,json,time,zlib,hashlib,gzip
sys.path.insert(0,str(Path(__file__).parent.parent/'axonal_reserve_20261225'))
from fetch import get
root='https://cells.ucsc.edu/hnoca/all/'
fields='assay_differentiation assay_type_differentiation assay_sc disease bio_sample cell_line organoid_age_days publication total_counts annot_level_1 annot_level_2 annot_ntt_rev2 annot_region_rev2 suspension_type gm state_exact'.split()
targets='SLC4A8 SLC4A10 ADORA1 SLC16A7 KCNQ2 HCN2 KCNQ3 SLC12A5 SLC12A2 SLC6A8 SLC17A7 GAD1 SYN1 SNAP25 SYT1 SLC4A4 SLC4A7 WWOX ADK MPC1 DCX SLC32A1 PVALB ATP1A3 SV2A'.split()
def obtain(d,meta_only=False):
    d.mkdir(exist_ok=True,parents=True)
    ref=Path(__file__).with_name('hnoca.sha256')
    hashes=dict(reversed(row.split()) for row in ref.read_text().splitlines()) if ref.exists() else {}
    def fetch(name,path,pair=None):
        for i in range(3):
            try:
                f=get(d,name,root+path,pair)
                break
            except (ValueError,OSError):
                if i==2:raise
                time.sleep(2**i)
        if hashes:assert hashlib.sha256(f.read_bytes()).hexdigest()==hashes[name]
        return f
    fetch('dataset.json','dataset.json')
    ix=json.loads(fetch('index.json','exprMatrix.json').read_text())
    for k in fields:fetch(k+'.gz','metaFields/'+k+'.bin.gz')
    if not meta_only:
        for k in targets:
            z=[a for a in ix if a.split('|')[-1]==k]
            assert len(z)==1,(k,z)
            fetch(k+'.bin','exprMatrix.bin',ix[z[0]])
def load(d):
    doc=json.loads((d/'dataset.json').read_text())
    assert doc['sampleCount']==1770578
    meta={r['name']:r for r in doc['metaFields']}
    cat={}
    for k in fields:
        r=meta[k]
        a=np.frombuffer(gzip.decompress((d/(k+'.gz')).read_bytes()),dtype=r['arrType'].lower())
        assert len(a)==doc['sampleCount']
        if 'valCounts' in r:
            assert np.array_equal(np.bincount(a),[n for _,n in r['valCounts']])
            cat[k]=[s for s,n in r['valCounts']]
        cat['@'+k]=a
    return cat
def gene(d,k):
    b=zlib.decompress((d/(k+'.bin')).read_bytes())
    pos=2+int.from_bytes(b[:2],'little')
    assert b[2:pos].decode().split('|')[-1]==k
    x=np.frombuffer(b,dtype='<f4',offset=pos)
    assert len(x)==1770578 and x.min()>=0 and np.isfinite(x).all()
    return x
if __name__=='__main__':obtain(Path(sys.argv[1]),'--meta' in sys.argv)
