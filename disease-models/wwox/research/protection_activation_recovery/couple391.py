"""Public mouse mosaic, UCSC browser. CACHE OUT. Uses same inputs/arms as 347.
The extra hashes pin the additional features. Do not equate transcript with a membrane contact."""
import modifier347 as core
from pathlib import Path
import tempfile,hashlib,sys,json
PANEL='Kcnb1 Kcnb2 Vapa Vapb Ryr2 Atp2a2 Itpr1 Kcns3 Kcnc1 Syn2 Syt2 Syp Stx1a Vamp2 Gad2 Wwox'.split()
def acquire(c):
    core.statecell.inputs(c)
    idx=json.loads((c/'index.json').read_text())
    lines=[]
    for gene in PANEL:
        assert gene in idx,gene
        name=gene+'.bin'
        core.statecell.get(c,name,'exprMatrix.bin',idx[gene])
        lines.append(hashlib.sha256((c/name).read_bytes()).hexdigest()+'  '+name+'\n')
    return ''.join(lines)
def fetch(c):
    assert acquire(c)==Path(__file__).with_suffix('.sha256').read_text()
    old=core.statecell.inputs
    try:
        core.statecell.inputs=lambda p:PANEL
        return core.statecell.load_arms(c)
    finally:core.statecell.inputs=old
from work373 import dump
from pump239 import support
import numpy as np
def run(cache,out):
    gs,targets,arms,depth,x,source,litter,cat,ctx,hip,exc,inh,pv,th,nn=fetch(cache)
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    subclass=np.array([z for z,n in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    mg=subclass=='334 Microglia NN'
    astro=subclass=='319 Astro-TE NN'
    rows=[];effects=[]
    for group,mask in [('MG',mg),('HIP_MG',hip&mg),('CTX_MG',ctx&mg),('astro',astro),('HIP_A',hip&astro),('CTX_A',ctx&astro),('otherNN',nn&~(mg|astro)),('CTX_PV',pv&ctx),('HIP_glut',hip&exc),('CTX_glut',ctx&exc)]:
        for i,k in enumerate(targets):
            use=mask&(arms==i)
            for j,g in enumerate(gs):
                rows.append([group,k,len(np.unique(litter[use])),len(set(source[use])),sum(use),depth[use].sum(),g,(x[use,j]>0).sum(),x[use,j].sum()])
        for bins in [1,5,10]:
            keys=support(mask,cat,arms,depth,bins)
            if not len(keys):continue
            u=np.array([min(map(len,t)) for t in keys],float)
            rates=np.array([[np.mean(x[h]/depth[h,None],0)*1e6 for h in t]for t in keys])
            n=np.array([[np.sum(x[h],0)for h in t]for t in keys])
            for j,g in enumerate(gs):
                vals=np.average(rates[:,:,j],0,weights=u)
                effects.append([group,bins,g,len(keys),sum(u),*n[:,:,j].sum(0),*vals,*[vals[0]/v if v else 'NA'for v in vals[1:]]])
    dump(out/'arms391.tsv','group arm litters sources cells umi gene positive count',rows)
    dump(out/'couple391.tsv','group bins gene strata support count_w count_n count_s rate_w rate_n rate_s wn ws',effects)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
