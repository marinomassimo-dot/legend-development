"""Public UCSC mosaic. Same atlas and weighting as 248. Run from repository root with CACHE OUT."""
import sys,hashlib,json
from pathlib import Path
import numpy as np
from balance227 import support
import statecell
from interaction249 import dump
def matrix(cache):
    def features(folder):
        assert cache==folder
        manifest=Path(__file__).with_name('wtransfer265.sha256')
        names=[]
        folder.mkdir(parents=True,exist_ok=True)
        for t in manifest.read_text().splitlines():
            h,n=t.split()
            p=folder/n
            if n.endswith('.bin'):names.append(n[:-4])
            if not p.exists():
                if n.endswith('.bin'):
                    idx=json.loads((folder/'index.json').read_text())
                    statecell.get(folder,n,'exprMatrix.bin',idx[n[:-4]])
                elif n.endswith('.gz'):statecell.get(folder,n,'metaFields/'+n[:-3]+'.bin.gz')
                elif n=='media-3.xlsx':statecell.get(folder,n,'https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx')
                elif n=='index.json':statecell.get(folder,n,'exprMatrix.json')
                else:statecell.get(folder,n,n)
            assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
        return names
    old=statecell.inputs
    try:
        statecell.inputs=features
        return statecell.load_arms(cache)
    finally:statecell.inputs=old

def main(cache,out):
    gs,arm,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=matrix(cache)
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    subclass=np.array([z for z,n in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    rows=[]
    for group,mask in [('PV',ctx&pv),('Sst',ctx&(subclass=='053 Sst Gaba')),('E',ctx&exc)]:
        for bins in [5,1,10]:
            sets=support(mask,cat,a,d,bins)
            lt=np.unique([lit[s[0][0]]for s in sets])
            mice=set(src[s[0][0]]for s in sets)
            wt=np.array([min(map(len,z))for z in sets])
            if not sets:continue
            u=np.zeros((len(lt),3,len(gs)));raw=np.zeros((3,len(gs)))
            for w,h in zip(wt,sets):
                ind=np.where(lt==lit[h[0][0]])[0][0]
                for j,k in enumerate(h):
                    u[ind,j]+=w*(1e6*x[k]/d[k,None]).mean(0)
                    raw[j]+=x[k].sum(0)
            for i,g in enumerate(gs):
                allw=u[:,:,i].sum(0)
                for j,name in [(1,'non'),(2,'safe')]:
                    cuts=allw-u[:,:,i]
                    v=cuts[:,0]/cuts[:,j]
                    rows.append([group,bins,g,name,wt.sum(),len(mice),len(lt),int(raw[0,i]),int(raw[j,i]),allw[0]/wt.sum(),allw[j]/wt.sum(),allw[0]/allw[j],min(v),max(v)])
    dump(out/'wtransfer265.tsv','group bins feature reference weight mice litters reads_guide reads_reference cpm_guide cpm_reference ratio min_drop_litter max_drop_litter',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
