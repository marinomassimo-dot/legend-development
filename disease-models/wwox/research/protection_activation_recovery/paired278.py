"""Public UCSC mosaic. Same retrieval and identifiers as 265. Joint signal under matched dropout.
Run from project root, python3 paired278.py CACHE OUTPUT. NumPy, scipy and openpyxl.
"""
from pathlib import Path
import numpy as np
import json,sys
import wtransfer265 as prior
from balance227 import support
from interaction249 import dump
def reader(cache):
    # Reuse the hash checker and replace only the list of pinned public features.
    read=prior.statecell.inputs
    try:
        # The original inputs of wtransfer265 remain intact.
        def fetch(q):
            names=[]
            q.mkdir(parents=True,exist_ok=True)
            for raw in Path(__file__).with_suffix('.sha256').read_text().splitlines():
                h,k=raw.split()
                f=q/k
                if k.endswith('.bin'):names.append(k[:-4])
                if not f.exists():
                    fn=prior.statecell.get
                    if k.endswith('.bin'):fn(q,k,'exprMatrix.bin',json.loads((q/'index.json').read_text())[k[:-4]])
                    elif k.endswith('.gz'):fn(q,k,'metaFields/'+k[:-3]+'.bin.gz')
                    elif k=='media-3.xlsx':fn(q,k,'https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx')
                    elif k=='index.json':fn(q,k,'exprMatrix.json')
                    else:fn(q,k,k)
                assert prior.hashlib.sha256(f.read_bytes()).hexdigest()==h,k
            return names
        prior.statecell.inputs=fetch
        return prior.statecell.load_arms(cache)
    finally:
        prior.statecell.inputs=read

def run(cache,out):
    gs,arm,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=reader(cache)
    sub=np.array([v[0]for f in json.loads((cache/'dataset.json').read_text())['metaFields']if f['name']=='predicted_subclass' for v in f['valCounts']])[cat[:,3]]
    regions={'PV':ctx&pv,'Sst':ctx&(sub=='053 Sst Gaba'),'ctxE':ctx&exc,'hipI':hip&inh,'hipE':hip&exc}
    # A joint detection is measurable, absence cannot distinguish biology and failed sampling.
    pairs=[('Grin1','Grin2d'),('Grin1','Grin2c'),('Grin1','Grin2a'),('Grin1','Grin2b'),('Grin2d','Ckmt1'),('Grin2d','Slc6a8'),('Grin2d','Ckb'),('Grin1 Grin2d','Slc6a8 Ckmt1')]
    def pos(k):return (x[:,[gs.index(g)for g in k.split()]]>0).all(1)
    pairs0=[(p.replace(' ','-'),q.replace(' ','-'),pos(p),pos(q))for p,q in pairs]
    rows=[]
    for group,mask in regions.items():
        for bins in (5,1,10):
            sets=support(mask,cat,a,d,bins)
            if not sets:continue
            u=np.array([min(map(len,z))for z in sets])
            for j,label in enumerate(arm):
                units=[z[j]for z in sets]
                n=np.array(list(map(len,units)))
                i=np.concatenate(units)
                w=np.repeat(u/n,n)
                offsets=np.cumsum(n)-n
                for p,q,b,c in pairs0:
                    i1=np.add.reduceat(b[i].astype(int),offsets)
                    i2=np.add.reduceat(c[i].astype(int),offsets)
                    both=b[i]&c[i];expected=i1*i2/n
                    rows.append([group,bins,label,p,q,len(n),sum(n),u.sum(),len(set(src[i])),len(set(lit[i])),int(i1.sum()),int(i2.sum()),int(both.sum()),expected.sum(),w@b[i]/sum(w),w@c[i]/sum(w),w@both/sum(w),np.sum(expected*u/n)/u.sum(),len(set(src[i[both]])),len(set(lit[i[both]])),sum(n>=2)])
    dump(out/'paired278.tsv','region bins group a b strata cells weight mice litters raw_a raw_b observed conditional_expected adjusted_a adjusted_b adjusted_joint adjusted_expected mice_joint litters_joint informative_size',rows)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
