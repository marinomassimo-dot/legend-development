"""Public mosaic uptake/pump ratios and a separate P17 lineage sensitivity.
Run from project root. Retains only aggregate counts, no profile-level output.
"""
from pathlib import Path
import numpy as np
from balance227 import support
from contrast228 import comparable
from interaction249 import dump
from pooled256 import Counts
import statecell,sys,hashlib,json
def load(cache,manifest='transport260.sha256',extended=False):
    def features(folder):
        files={}
        folder.mkdir(parents=True,exist_ok=True)
        if not (folder/'index.json').exists():statecell.get(folder,'index.json','exprMatrix.json')
        for line in Path(__file__).with_name(manifest).read_text().splitlines():
            h,n=line.split();p=folder/n
            if not p.is_file():
                if n.endswith('.bin'):statecell.get(folder,n,'exprMatrix.bin',json.loads((folder/'index.json').read_text())[n[:-4]])
                elif n.endswith('.gz'):statecell.get(folder,n,'metaFields/'+n[:-3]+'.bin.gz')
                elif n=='media-3.xlsx':statecell.get(folder,n,'https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx')
                elif n=='index.json':statecell.get(folder,n,'exprMatrix.json')
                else:statecell.get(folder,n,n)
            assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==h,n
            if n.endswith('.bin'):files[n[:-4]]=None
        return list(files)
    old=statecell.inputs
    try:
        statecell.inputs=features
        g,labels,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=statecell.load_arms(cache)
    finally:statecell.inputs=old
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    subclass=np.array([z for z,n in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    ast=np.char.startswith(subclass,'319 Astro-TE')
    masks={'ctxPV':ctx&pv,'ctxOtherI':ctx&inh&~pv,'ctxE':ctx&exc,'ctxAstro':ctx&ast,'hipE':hip&exc,'hipI':hip&inh}
    if extended:masks.update(thE=th&exc,thI=th&inh)
    return g,a,d,x,src,lit,cat,masks
def ratio(a,b):
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.where(b>0,a/b,np.nan)
pairs='Slc38a1/Atp1a3 Slc38a1/Gls Slc38a1/Slc32a1 Slc38a1/Gad1 Slc38a1/Gad2 Slc38a2/Atp1a3 Slc12a5/Atp1a3 Slc38a3/Atp1a2 Slc38a3/Glul Slc38a3/Slc4a4 Slc1a2/Atp1a2 Gja1/Atp1a2 Slc4a4/Atp1a2 Gsr/Slc7a11 Gclc/Gss'.split()
def combined(g,m):
    return np.stack([ratio(m[...,g.index(k)],m[...,g.index(j)])for k,j in (p.split('/')for p in pairs)],-1)
def fold(g,z):
    return np.concatenate([ratio(z[...,0:1,:],z[...,1:,:]),ratio(combined(g,z[...,0:1,:]),combined(g,z[...,1:,:]))],-1)
def mosaic(cache,o):
    g,a,d,x,src,lit,cat,m=load(cache);depth=x*1e6/d[:,None]
    rows=[];items=[];units=[]
    for bins in [5,1,10]:
        blocks={k:support(mask,cat,a,d,bins)for k,mask in m.items()}
        views=[('all',k,[(v,min(map(len,v)))for v in b])for k,b in blocks.items()]
        for q,p in [('ctxPV','ctxAstro'),('ctxPV','ctxOtherI'),('ctxPV','ctxE')]:
            for key,vals in zip([q,p],comparable([blocks[q],blocks[p]],cat,'source')):
                views.append((q+'_'+p,key,vals))
        for test,key,sets in views:
            if not sets:continue
            w=np.array([w for b,w in sets])
            mice=np.array([src[b[0][0]]for b,w in sets]);families=np.array([lit[b[0][0]]for b,w in sets])
            raw=np.stack([[x[t].sum(0)for t in b]for b,w in sets]).sum(0)
            mean=np.stack([[depth[t].mean(0)for t in b]for b,w in sets])
            total=np.average(mean,0,weights=w)
            units.append([bins,test,key,len(sets),len(set(mice)),len(set(families)),w.sum(),*[sum(len(b[k])for b,w in sets)for k in range(3)]])
            for i,gene in enumerate(g):
                items.append([bins,test,key,gene,*raw[:,i],*total[:,i]])
            def omitted(group):
                folds=[]
                if len(set(group))>1:
                    for t in np.unique(group):
                        z=group!=t;folds.append(fold(g,np.average(mean[z],0,weights=w[z])))
                return np.stack(folds)if folds else np.full((1,2,len(g+pairs)),np.nan)
            minus=omitted(families);mouse=omitted(mice);answer=fold(g,total)
            for i,gene in enumerate(g+pairs):
                # Any undefined omission makes the corresponding range unavailable.
                for j,label in enumerate(['N','S']):
                    y=minus[:,j,i];z=mouse[:,j,i]
                    rows.append([bins,test,key,gene,label,answer[j,i],y.min(),y.max(),z.min(),z.max()])
    dump(o/'support260.tsv','bins comparison stratum blocks mice litters weight targeted non_target safe_target',units)
    dump(o/'intake260.tsv','bins comparison stratum gene UMI_T UMI_N UMI_S CPM_T CPM_N CPM_S',items)
    dump(o/'contrast260.tsv','bins comparison stratum target denominator fold omit_litter_lo omit_litter_hi omit_source_lo omit_source_hi',rows)
    return g
def pools(o,g):
    d=Counts();raw=[];records=[]
    for k,mask in d.select().items():
        if k not in ('Astro','A_alt','A_quiet','Inh','Exc','E_DG','E_other'):continue
        for bins in [5,1,10]:
            overlap,w=d.weight(mask,bins)
            z=d.layer(w,d.loc(' '.join(t.upper()for t in g)))
            c=np.array([t[0]for t in z]);y=fold(g,c[::-1])[0]
            for i,gene in enumerate(g):
                raw.append([k,bins,overlap,gene,z[0][1][i],z[1][1][i],*c[:,i]])
            for v,value in zip(g+pairs,y):records.append([k,bins,v,value])
    dump(o/'pooled260.tsv','gate bins overlap gene c_UMI k_UMI c_CPM k_CPM',raw)
    dump(o/'context260.tsv','gate bins target fold',records)
if __name__=='__main__':
    cache,o=map(Path,sys.argv[1:]);g=mosaic(cache,o);pools(o,g)
