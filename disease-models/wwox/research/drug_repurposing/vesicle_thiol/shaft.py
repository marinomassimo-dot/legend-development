"""Post hoc rotor contrast with family-wise alternatives. One ratio per library."""
from tools_vt import *
import numpy as np
from carrier import data
from slice_check import read
from itertools import permutations,combinations
import perturb

genes=['ATP6V'+x for x in '0A1 0C 0D1 1A 1B2 1C1 1D 1E1 1F 1H'.split()]
shaft=['ATP6V1F','ATP6V1D']
def mosaic(cache):
    perturb.selected=[s.capitalize() for s in genes]
    perturb.extra=['Atp6v1f_'+s for s in perturb.selected+['Syp','Gad2','Slc32a1'] if s!='Atp6v1f']
    def sink(k,head,rows):
        if k=='matched_effects':write('shaft_cells',head,[r for r in rows if r[4] in perturb.selected+perturb.extra])
    perturb.write=sink
    perturb.main(cache)
def summary(group,labs,z,c,k,triples):
    sel=c+k
    sex=np.array([labs[i].split('_')[-1][0] if group.startswith('adult') else 'all' for i in sel])
    arm=np.array([int(i in k)for i in sel])
    vals=np.stack([z[g][sel] for g in genes])
    assert np.min(vals)>0,(group,vals.min())
    def vec(i):
        w=np.arange(len(sel))!=i
        return np.mean([(np.log2(vals[:,w&(arm==1)&(sex==s)]).mean(1)-np.log2(vals[:,w&(arm==0)&(sex==s)]).mean(1)) for s in np.unique(sex)],axis=0)
    scores=np.stack([vec(-1)]+[vec(i)for i in range(len(sel))if ((sex==sex[i])&(arm==arm[i])).sum()>1])
    out=[]
    for j,g in enumerate(genes):
        for ref in ['size','other8']+genes:
            if g==ref:continue
            base=0 if ref=='size' else scores[:,[xx for xx,s in enumerate(genes)if s not in shaft]].mean(1) if ref=='other8' else scores[:,genes.index(ref)]
            ratio=2**(scores[:,j]-base)
            out.append((group,g,ref,len(c),len(k),ratio[0],ratio[1:].min(),ratio[1:].max()))
    triples[group]=scores[0]
    return out
def run(files,path,cache):
    out=[];triples={}
    for group,labs,z,tr,a,b in data(files):
        c,k=[[i for i,n in enumerate(labs) if n.startswith(p)]for p in (a,b)]
        out+=summary(group,labs,z,c,k,triples)
    runs=[r['run']for r in tsv('archived_counts.tsv')]
    scale=np.array([int(r['reads'])/1e6 for r in tsv('archived_counts.tsv')])
    d=load('human_unit.tsv','feature run')
    for f in ('reads','five_words','Q20','twenty_words'):
        z={g:np.array([int(d[g,r][f])for r in runs])/scale for g in genes}
        out+=summary('raw_'+f,runs,z,[0,1],[2,3,4,5],triples)
    write('shaft_ratio','group num den ref_n test_n ratio omit_min omit_max',out)
    pairs=[]
    for a,b in permutations(range(len(genes)),2):
        groups=['Syn_H','Syn_C','Nestin_H','global_H','raw_reads']
        v=np.array([triples[u][a]-triples[u][b]for u in groups])
        pairs.append((genes[a],genes[b],*2**v,2**np.max(v),2**np.max(v[[0,1,4]])))
    write('shaft_alternatives','num den Syn_H Syn_C Nestin_H global_H raw worst worst_primary',sorted(pairs,key=lambda r:r[-2]))
    (_,w),=read(path,[11])
    rows=[]
    for a,b in zip('CEGIKMOQS','DFHJLNPRT'):
        x,y=[np.array([w[col+str(i)]for i in range(6,n+6)])for col,n in ((a,6),(b,5))]
        t=np.r_[x,y];mu=t.mean()
        splits=np.array([(t[list(ix)].mean()-mu)*len(t)/len(y) for ix in combinations(range(len(t)),len(x))])
        delta=x.mean()-y.mean()
        rows.append([w[a+'4'],x.mean(),y.mean(),delta,np.sqrt((x.var(ddof=1)*5+y.var(ddof=1)*4)/9*(1/6+1/5)),len(splits),sum(np.abs(splits)>=abs(delta)-1e-8)])
    write('shaft_protein','gene nonTg FAD diff pooled_se assignments absolute_ge',rows)
    mosaic(cache)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
