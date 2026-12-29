"""Denominator tests in bulk and postnatal mosaic.
From project root, python3 transport218.py PUBLIC_CACHE OUT
"""
import core207 as ix
from repeated216 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
markers='GAD1 GAD2 SLC32A1'.split()
targets='Slc6a1 Slc6a11 Slc32a1 Gad1 Gad2 Gabrd Gabrg2 Gabrb3 Wwox Syt1 Syn1 Snap25 Kcnc1 Pvalb'.upper().split()
pan={'INH':markers,'SYN':'SYN1 SNAP25 SYT1 MAP2'.split(),'SUB':'LHX6 ERBB4 DLX1'.split()}
def tissue(out):
    genes=sorted(set(targets+sum(pan.values(),[])))
    ratios=[];raw=[]
    def measure(name,kind,v,u):
        idx=[g for g in genes if np.min(v[g])>0]
        def contrast(a,b):
            return 2**(np.mean(a[~b])-np.mean(a[b]))
        y={g:np.log2(v[g])for g in idx}
        for z,ls in pan.items():
            if all(g in idx for g in ls): y[z]=np.mean([y[g]for g in ls],0)
        if name=='GSE156243':
            for j in range(len(u)):
                raw.extend([[j,'WT'if u[j]else 'KO',g,v[g][j]]for g in genes])
        for g in [*targets,*pan,*['LHX6','ERBB4']]:
            if g not in y:continue
            for m in ['Median',*(['GAD1','GAD2','SLC32A1','INH','SYN','SUB']if g in ['SLC6A1','GABRD']else [])]:
                if m=='Median':q=y[g]
                elif m in y:q=y[g]-y[m]
                else:continue
                f=contrast(q,u)
                om=[contrast(q[j!=np.arange(len(u))],u[j!=np.arange(len(u))])for j in range(len(u))]
                ratios.append([name,kind,g,m,f,min(om),max(om)])
    for name,kind,x,ctrl,total in readtissue(genes):
        positive=total[(total>0).all(1)]
        scale=np.median(positive/np.exp(np.log(positive).mean(1,keepdims=True)),0)
        measure(name,kind,{g:x[g]/scale for g in x},ctrl)
        if name=='GSE156243':
            for j in range(len(ctrl)):
                raw.extend([[j,'WT'if ctrl[j]else 'KO',g+'-input',x[g][j]]for g in genes])
    cols,m=counts();tags,cb=tagsets(cols)
    for region,t in [(REGIONS[:3],tags)]+[((s,),cb if s=='CB'else tags)for s in REGIONS]:
        use=design(cols,t,region)
        mutant=labels(['CTX_'+s for s in t])[0]
        a=np.log2(np.array([x[use]for x in m.values() if (x[use]>0).all()]))
        offset=np.median(a-a.mean(2,keepdims=True),axis=0)
        measure('P47T-'+(region[0]if len(region)==1 else 'combined'),'reads',{g:2**np.mean(np.log2(m[g][use])-offset,axis=0) if np.min(m[g][use])>0 else np.zeros(len(t))for g in genes},~mutant)
    save(out,'levels','study layer target reference fold low high',ratios)
    save(out,'organoid','column arm target value',raw)
def mosaic(cache,out):
    old=ix.statecell.inputs
    def inputs(path):
        old(path)
        ix.check(path,'gat218.sha256')
        names={z.upper():z for z in 'Slc6a1 Slc6a11 Slc32a1 Gad1 Gad2 Gabrd Gabrg2 Gabrb3 Wwox Syt1 Syn1 Snap25 Kcnc1 Pvalb'.split()}
        return [names[k] for k in targets]
    try:
        ix.statecell.inputs=inputs
        _,_,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=ix.statecell.load_arms(cache)
    finally:ix.statecell.inputs=old
    ix.genes=targets
    ix.pairs=['SLC6A1/'+k for k in markers]+['GABRD/GABRG2']
    records=[]
    for group,mask in [('Inh',ctx&inh),('Pv',ctx&pv),('nonPV',ctx&inh&~pv),('Glut',ctx&exc),('hipInh',hip&inh),('thGlut',th&exc),('thInh',th&inh)]:
        for k,bins in product([1,2],[1,5,10]):
            matched=ix.match(a,d,cat,mask,k,bins)
            if len(set(lit[p[0]]for p,q in matched))<3:continue
            rows=[(p,q,min(len(p),len(q)))for p,q in matched]
            mice=len(set(src[p[0]]for p,q in matched))
            f,g,h,r,s,l,n=ix.summarize(rows,x,d,lit)
            for i,gene in enumerate(targets+ix.pairs):
                v=h[:,i];ok=np.isfinite(v)
                records.append([group,k,bins,mice,l,s,n,gene,r[0][i],r[1][i],f[i],g[i],ok.sum(),min(v[ok],default=np.nan),max(v[ok],default=np.nan)])
    save(out,'cell','group control bins mice litters weight wwox_cells target wwox_umi ref_umi fold pooled drops low high',records)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    tissue(out);mosaic(cache,out)
