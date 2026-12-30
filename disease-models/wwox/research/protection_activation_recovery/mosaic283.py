"""Public UCSC mosaic. Same atlas and reader as 265. Run python3 mosaic283.py CACHE OUT from the repository root."""
import sys

if __name__ == "__main__" and any(arg in ("-h", "--help") for arg in sys.argv[1:]):
    print(__doc__)
    raise SystemExit(0)

import hashlib,json
from pathlib import Path
import numpy as np
from balance227 import support
import statecell
from interaction249 import dump
def matrix(cache):
    def features(folder):
        assert cache==folder
        manifest=Path(__file__).with_name('mosaic283.sha256')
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

def div(x,y):
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.where(y>0,np.divide(x,y),np.nan)
def main(cache,out):
    gs,arm,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=matrix(cache)
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    subclass=np.array([z for z,n in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    groups={'CI':ctx&inh,'HI':hip&inh,'PV':ctx&pv,'SST':ctx&(subclass=='053 Sst Gaba'),'CE':ctx&exc,'HE':hip&exc}
    for t in ('319','334','333','326','327'):
        groups[t]=ctx&np.char.startswith(subclass,t+' ')
    rows=[]
    for group,mask in groups.items():
        for bins in [5,1,10]:
            sets=support(mask,cat,a,d,bins)
            lt=np.unique([lit[s[0][0]] for s in sets])
            mice=set(src[s[0][0]] for s in sets)
            wt=np.array([min(map(len,z))for z in sets])
            if not sets:continue
            u=np.zeros((len(lt),3,len(gs)));raw=np.zeros((3,len(gs)));n=np.zeros(3)
            hit=np.zeros_like(raw);total=np.zeros_like(raw);depth=np.zeros(3)
            for w,h in zip(wt,sets):
                ind=np.where(lt==lit[h[0][0]])[0][0]
                for j,k in enumerate(h):
                    u[ind,j]+=w*(1e6*x[k]/d[k,None]).mean(0)
                    raw[j]+=x[k].sum(0);n[j]+=len(k)
                    hit[j]+=w*(x[k]>0).mean(0)
                    total[j]+=w*x[k].mean(0);depth[j]+=w*d[k].mean()
            allw=u.sum(0)
            pooled=total/depth[:,None]
            cuts=allw-u
            for j,k in [(0,1),(0,2),(2,1)]:
                ratio=div(allw[j],allw[k])
                v=div(cuts[:,j],cuts[:,k])
                for i,g in enumerate(gs):
                    pos=v[:,i][np.isfinite(v[:,i])]
                    rows.append([group,bins,g,arm[j],arm[k],wt.sum(),len(mice),len(lt),*map(int,[n[j],n[k],raw[j,i],raw[k,i]]),
                                 allw[j,i]/wt.sum(),allw[k,i]/wt.sum(),ratio[i],div(pooled[j],pooled[k])[i],
                                 div(hit[j],hit[k])[i],len(pos),min(pos,default=np.nan),max(pos,default=np.nan)])
    dump(out/'mosaic283.tsv','group bins feature arm ref weight mice litters n_a n_b umi_a umi_b cpm_a cpm_b ratio pooled detection omit_defined omit_min omit_max',rows)
    from profiles177 import reference,CELL
    g,m=reference();r=[]
    for name in gs:
        gene='CTGF' if name=='Ccn2' else name.upper()
        if gene not in g: continue
        z=m[g.index(gene)]
        top=z.mean(1).argmax()
        r.append([gene,CELL[top],CELL[z[:,0].argmax()],CELL[z[:,1].argmax()],*z.mean(1)])
    dump(out/'reference283.tsv','feature largest first second '+' '.join(CELL),r)
    # Sensitivity only, T=one observation window. No rate constants fitted.
    def retained(k,delay=0,duration=1):
        return duration if k==0 else np.exp(-k*delay)*(-np.expm1(-k*duration))/k
    r=[]
    for k in [0,.5,1,2,4,8]:
        for f in [0,.25,.5,1]:
            b=retained(k);e=f*k
            r.append([k,f,retained(e)/b,2*retained(e,.5,.5)/b,2*retained(e,0,.5)/b,1/b])
    dump(out/'net283.tsv','base_kT factor constant early_only late_only max_gain',r)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
