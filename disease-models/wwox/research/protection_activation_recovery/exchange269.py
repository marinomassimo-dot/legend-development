"""Run at the repo root. Python+NumPy. See exchange269.md for public provenance."""
from pathlib import Path
import numpy as np
import hashlib,json,sys
from interaction249 import dump
from balance227 import support
from pooled256 import Counts
import statecell


def load(cache, target):
    assert cache==target
    cache.mkdir(parents=True,exist_ok=True)
    names=[]
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        h,n=line.split()
        if n.endswith('.bin'):
            names.append(n[:-4])
            remote='exprMatrix.bin'
            bounds=json.loads((cache/'index.json').read_text())[n[:-4]]
        else:
            bounds=None
            if n.endswith('.gz'):
                remote='metaFields/'+n[:-3]+'.bin.gz'
            elif n=='index.json':
                remote='exprMatrix.json'
            elif n=='media-3.xlsx':
                remote='https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx'
            else:
                remote=n
        if not (cache/n).exists():
            statecell.get(cache,n,remote,bounds)
        assert hashlib.sha256((cache/n).read_bytes()).hexdigest()==h,n
    return names


def run(cache,out):
    old=statecell.inputs
    try:
        statecell.inputs=lambda folder: load(folder,cache)
        genes,_,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,_,_=statecell.load_arms(cache)
    finally:
        statecell.inputs=old
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    subclass=np.array([z for z,n in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    ast=np.char.startswith(subclass,'319 Astro-TE')
    masks={'ctxPV':ctx&pv,'ctxOtherI':ctx&inh&~pv,'ctxE':ctx&exc,'hipE':hip&exc,
           'hipI':hip&inh,'hipPV':hip&pv,'ctxAstro':ctx&ast,'hipAstro':hip&ast}
    rows=[];scope=[]
    for name,m in masks.items():
        for bins in [5,1,10]:
            layers=support(m,cat,a,d,bins)
            lt=np.unique([lit[s[0][0]]for s in layers])
            size=np.array([min(map(len,z))for z in layers])
            scope.append([name,bins,sum(m&(a==0)),len(layers),len(set(src[s[0][0]]for s in layers)),len(lt),
                          int(size.sum()),*[sum(len(z[j]) for z in layers) for j in range(3)]])
            if not layers:continue
            val=np.zeros((len(lt),3,len(genes)))
            raw=np.zeros((3,len(genes)),dtype=int)
            for w,h in zip(size,layers):
                ln=np.where(lt==lit[h[0][0]])[0][0]
                for j,k in enumerate(h):
                    assert len(set(src[k]))==1 and np.all(a[k]==j)
                    val[ln,j]+=w*(1e6*x[k]/d[k,None]).mean(0)
                    raw[j]+=x[k].sum(0).astype(int)
            vals=np.concatenate([val.sum(0)[None],val.sum(0)[None]-val],axis=0)
            for i,g in enumerate(genes):
                ratios=[]
                for j in (1,2):
                    with np.errstate(divide='ignore',invalid='ignore'):
                        r=vals[:,0,i]/vals[:,j,i]
                    ratios.extend([r[0],np.min(r[1:]),np.max(r[1:])])
                rows.append([name,bins,g,*raw[:,i],*vals[0,:,i]/size.sum(),*ratios])
    dump(out/'exchange269.tsv','mask bins gene W_umi N_umi S_umi W_cpm N_cpm S_cpm W_N low_N high_N W_S low_S high_S',rows)
    dump(out/'support269.tsv','mask bins W_all strata n_source litters weight W N S',scope)
    z=Counts()
    ids=z.loc(' '.join(genes));masks=z.select();rows=[]
    for name in ('E_DG','E_other','Exc','Inh','Astro','E_quiet','A_quiet'):
        for bins in [5,1,10]:
            mask=masks[name]
            for fine in [False,True]:
                cond=[(z.calls(g)>0).astype(int)for g in ('Dcx Sox11','Calb1','Prox1 C1ql2','Wfs1','Grik4')] if fine else None
                n,w=z.weight(mask,bins,cond)
                if n==0:continue
                ctrl,ko=z.layer(w,ids)
                for i,g in enumerate(genes):
                    ratio=ko[0][i]/ctrl[0][i] if ctrl[0][i]>0 else np.nan
                    rows.append([name,bins,int(fine),g,n,ctrl[1][i],ko[1][i],ctrl[0][i],ko[0][i],ratio])
    dump(out/'compare269.tsv','mask bins substate gene weight C_umi K_umi C_cpm K_cpm K_C',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
