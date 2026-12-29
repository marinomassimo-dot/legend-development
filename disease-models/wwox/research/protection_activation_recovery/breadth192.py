"""Rare postnatal PV and SST signals under additional matching sensitivity.
Use across controls on all shared or single-class sources. Inputs from 186 and 191."""
import itertools
from null192 import *
import comp186
def run(cache,out,tmp):
    names,tag,d,meta,gu,cat,v,lit=begin(cache)
    a,quality=comp186.features(cache,tag,cat)
    quality=quality>np.where(cat,np.median(quality[cat&(tag<4)]),np.median(quality[~cat&(tag<4)]))
    choices={'guide':gu>10,'genes':quality,'identity':np.where(cat,a['Pvalb'],a['Sst']),
      'state':a['Dcx']|a['Sox11'],'calcium':a['Calb1'],'peptide':a['Npy'],
      'calb2':a['Calb2'],'mixed':np.where(cat,a['Sst'],a['Pvalb']),'hpse':a['Hpse'],
      'contact':np.where(cat,a['Syt2'],a['Elfn1']),'other':np.where(cat,a['Tac1'],a['Hpse']|a['Cbln4'])}
    t=names.index('Wwox');use=np.flatnonzero((tag==t)|(tag<4))
    records=[];omits=[]
    for bins in [3,5,10]:
        for k in range(4):
            for keys in itertools.combinations(choices,k):
                extra=np.column_stack([meta,*(choices[g]for g in keys)])
                for mask,name in [(cat,'PV'),(~cat,'SST')]:
                    pop=population(t,use,tag,d,extra,mask,bins)
                    q=subset(pop,np.ones(len(pop[0]),bool))
                    if q is None:continue
                    ix,w,s,arm,src=q
                    c=len(set(src));m=len(set(lit[src]))
                    vals,fold=observed(q,v)
                    records.append([bins,'+'.join(keys) or 'base',name,c,m,sum(arm==0),
                        *[z if np.isfinite(z) else 'NA' for z in fold]])
                    if bins==5 and k<2:
                        for g,j in zip(genes[:6],range(6)):
                            est=[]
                            for l in set(lit[src]):
                                sub=subset(pop,lit[pop[-1]]!=l)
                                est.append(observed(sub,v)[1][j])
                            omits.append(['+'.join(keys) or 'base',name,c,m,sum(arm==0),g,*vals[:,j],
                                fold[j],min(est),max(est)])
    save(out/'breadth192.tsv','bins condition class mice litters targeted '+' '.join(genes),records)
    save(out/'litters192.tsv','condition class mice litters targeted gene target_cpm non_cpm safe_cpm fold omit_low omit_high',omits)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
