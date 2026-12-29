"""Descriptive sensitivity of pair ranking to how abundance comparators are chosen.
python3 robust200.py IG1_CACHE WORKBOOK_CACHE OUTPUT
"""
from panel200 import *
def run(cache,d,out):
    gs=panels();tgt=sum(gs.values(),[])
    p,r,a=proteome(d)
    proteins={g:h[0]for g,h in p.items()if len(h)==1}
    pair=gs['Proposed']
    rows=[];cross=[];ctx=[]
    for key,scope,m,data in [('Kir','unique',4,proteins),*countRNA(cache)]:
        n=len(next(iter(data.values())))
        w=diffmat(n,m)
        wp=diffmat(8,4)
        shared=sorted(set(tgt)&set(proteins)&set(data))
        for mode,gl in [('all',shared),('withoutMog',[s for s in shared if s!='Mog']),('noDrivers',[s for s in shared if s not in ['Mog','Kcnj10','Slc2a1','Slc16a1']])]:
            u=np.array([wp[0]@proteins[g]for g in gl])
            v=np.stack([w@data[g]for g in gl])
            corr=np.corrcoef(np.vstack((u[None,:],v.T)))[0,1:]
            sames=((u[:,None]*v)>0).sum(0)
            rlo=[np.corrcoef(np.delete(u,i),np.delete(v[:,0],i))[0,1]for i in range(len(u))]
            cross.append([key,scope,mode,len(u),corr[0],min(corr[1:n+1]),max(corr[1:n+1]),min(rlo),max(rlo),sames[0],sum(abs(corr[n+1:])>=abs(corr[0])-1e-10),len(corr[n+1:])])
        for pop in ['within','common']:
            pool=sorted(set(data)-set(tgt))
            if pop=='common':pool=[g for g in pool if g in proteins]
            X=np.stack([data[g]for g in pool])
            df=X@w[0]
            vals=[data[g]@w[0]for g in pair]
            for definition,b in [('both',n),('control',m)]:
                mean=X[:,:b].mean(1)
                for k in (50,200):
                    i,j=[np.argsort(abs(mean-data[g][:b].mean()),kind='stable')[:k]for g in pair]
                    mask=i[:,None]!=j[None,:]
                    s=(df[i,None]+df[j][None,:])/2
                    rows.append([key,scope,pop,definition,k,len(pool),mask.sum(),(s[mask]<=np.mean(vals)).sum(),
                              ((df[i,None]<=vals[0])&(df[j][None,:]<=vals[1])&mask).sum(),np.median(s[mask])])
        for g in pair:
            for ref in ('Myelin','Astrocyte','Axonal'):
                gene=[s for s in gs[ref]if s!='Mog'and s in shared]
                ratios=[2**(w[0]@(data[g]-data[s]))for s in gene]
                ctx.append([key,scope,g,ref,len(gene),np.exp2(np.mean(np.log2(ratios))),min(ratios),max(ratios),sum(x<1 for x in ratios)])
    save(out,'scope','model version pool reference k background ordered aslow jointly median',rows)
    save(out,'cross','model version genes n r rlib_low rlib_high rgene_low rgene_high concordant extreme labels',cross)
    save(out,'context','model version gene reference n ratio min max below',ctx)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
