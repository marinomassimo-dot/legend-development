"""Find annotation-defined bypasses of short cassettes before using group labels."""
from tools_vt import *
import numpy as np,json,gzip
from collections import defaultdict, Counter
from itertools import combinations
def catalog(cache,sp):
    sets=defaultdict(set);ex=defaultdict(set)
    models=json.loads((cache/(sp+'_paths.json')).read_text())
    for k,b in models.items():
        edges=[]
        for (start,end),(s0,e0)in zip(b['exon'],b['exon'][1:]):
            u,v=(end,s0) if b['strand']=='+' else(start,e0)
            h=(b['g'],b['chrom'],u,v);sets[h].add(k);edges.append(h)
        for a,t in zip(edges,edges[1:]):
            exon=abs(t[2]-a[3])+1
            if exon>120:continue
            ex[(a,t,(a[0],a[1],a[2],t[3]),exon)].add(k)
    full={k:b['pep'] for k,b in models.items() if b['complete'] and b['pep'] and '*' not in b['pep']}
    sites=load(cache/'extension_archived_junctions.tsv','feature') if sp=='human' else {}
    name=lambda a:':'.join(map(str,a))
    for (a,t,s,size),inc in sorted(ex.items()):
        if not sets.get(s):continue
        skipped=sets[s]
        if inc&skipped:continue
        paths=[name(r)for r in (a,t,s)]
        if sites and not all(sites.get((u,),{}).get('valid_words')=='10' for u in paths):continue
        if sets[a]!=inc or sets[t]!=inc:continue
        marks=set()
        l=sorted(inc&full.keys());r=sorted(skipped&full.keys())
        for u in l:
            for v in r:
                x,y=full[u],full[v]
                if len(x)*3!=len(y)*3+size:continue
                for j in range(len(y)+1):
                    if x[:j]+x[j+size//3:]==y:marks.add(x[j:j+size//3])
        yield [sp,a[0],size,*paths,','.join(sorted(marks)) or '-',len(inc),len(skipped),len(l),len(r)],l,r
def main(cache,files):
    cat=[];effects=[];measure=[]
    for sp in ('human','mouse'):
        for p,l,r in catalog(cache,sp):
            cat.append(p)
            if sp=='mouse' and l and r:measure.append((p,l,r))
    write('cassettes','species gene bases entry exit skip insertion annotated_long annotated_short full_long full_short',cat)
    targets=set(k for p,l,r in measure for k in l+r)
    unit=[]
    for acc,prefix in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        fn=next((files/'geo'/acc).glob('*TPM_Table.txt.gz'))
        with gzip.open(fn,'rt')as f:
            data=csv.reader(f,delimiter='\t');names=next(data)[3:]
            val={a[0]:np.array(a[3:],float) for a in data if a[0] in targets}
        assert val.keys()==targets
        for site,c,k in prefix:
            ix=[j for p in (c,k) for j,a in enumerate(names)if a.startswith(p)]
            nc=sum(a.startswith(c)for a in names)
            for p,l,r in measure:
                u=sum(val[t]for t in l)[ix];v=sum(val[t]for t in r)[ix];a=u+v
                if min(a)<=0:continue
                if p[1]=='TBC1D24':
                    for j,i in enumerate(ix):unit.append([site,p[3],names[i],u[j],v[j],u[j]/a[j]])
                ratio=lambda x:x[nc:].mean()/x[:nc].mean() if x[:nc].mean()>0 else None
                x=u/a
                def dif(s,z):return z[~s].mean()-z[s].mean()
                masks=[np.isin(np.arange(len(ix)),q)for q in combinations(range(len(ix)),nc)]
                y=[dif(s,x)for s in masks]
                oo=[dif(np.delete(masks[0],i),np.delete(x,i))for i in range(len(x))]
                effects.append([site,p[1],p[2],p[3],p[6],min(a),ratio(a),ratio(u),x[:nc].mean(),x[nc:].mean(),y[0],min(oo),max(oo),sum(abs(t)>=abs(y[0])-1.e-10 for t in y),len(y)])
    write('cassette_effects','site gene bases entry peptide min_TPM total_fold long_fold mean_C mean_K shift omit_min omit_max abs_ge assignments',effects)
    write('cassette_units','site entry label long_TPM short_TPM long_fraction',unit)
if __name__=='__main__':main(*map(Path,sys.argv[1:3]))
