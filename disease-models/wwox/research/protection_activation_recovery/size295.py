"""Public P47T mouse, GSE215425 with mouse release 92 coding transcript lengths.
Run size295.py OUT from root with pinned inputs from 276 and 178.
"""
import re,sys,gzip
from collections import defaultdict
from pathlib import Path
import numpy as np
from interaction249 import dump
from variant178 import counts,labels,REGIONS
from branch276 import pinned
def lengths():
    ref=next(p for p in pinned()[1]if p.name.endswith('.fa.gz'))
    genes=defaultdict(set);s=defaultdict(list);key=''
    with gzip.open(ref,'rt')as f:
        for t in f:
            if t.startswith('>'):
                key=''
                match=re.search(r'gene_symbol:(\S+)',t)
                if match and ' transcript_biotype:protein_coding 'in t:
                    key=match[1].upper()
                    genes[key].add(re.search(' gene:(\\S+)',t)[1])
                    s[key].append(0)
            elif key:s[key][-1]+=len(t.strip())
    assert len(s)>15000
    return {k:x for k,x in s.items() if len(genes[k])==1}
def summarize(x,names):
    mut,male,w,q=labels(names)
    diffs=w@x;v=diffs[q]
    def d(m):return x[m&mut].mean()-x[m&~mut].mean()
    z=[.5*(d(m&male)+d(m&~male))for m in ~np.eye(len(x),dtype=bool) if all((t&m).any() for t in (male&mut,male&~mut,~male&mut,~male&~mut))]
    return [*np.exp2([v,d(male),d(~male),min(z),max(z)]),len(w),sum(abs(diffs)>=abs(v)-1e-10)]
def run(out):
    ids,dd=counts();sizes=lengths();r=[];checks=[];corr=[]
    targets='WWOX FGF14 SCN8A SCN1A SCN2A GABRG2 GABRB3 GABRA1 GABRD GABRA6 SLC6A1 GAD1 PVALB PCP2 GRID2 CBLN1 NPTN SYT2 RBFOX2 NOVA1'.split()
    omit=set(targets)
    for reg in REGIONS:
        take=np.array([i.startswith(reg+'_')for i in ids]);names=np.array(ids)[take]
        nameset=sorted(g for g in dd if min(dd[g][take])>0)
        x=np.log2(np.stack([dd[g][take]for g in nameset]))
        center=np.median(x-x.mean(axis=1,keepdims=True),axis=0)
        genes=np.array([g for g in nameset if g in sizes and g not in omit])
        values=np.log2(np.stack([dd[g][take]for g in genes]))-center
        level=values.mean(axis=1)
        for tag,fn in [('median',np.median),('max',max)]:
            span=np.log2([fn(sizes[g])for g in genes])
            shift=[]
            for idx in np.array_split(np.argsort(level,kind='stable'),10):
                pieces=np.array_split(idx[np.argsort(span[idx],kind='stable')],5)
                shift.append(np.median(values[pieces[-1]],axis=0)-np.median(values[pieces[0]],axis=0))
            b=np.median(np.stack(shift),axis=0)
            checks.append([reg,tag,len(genes),*summarize(b,names)])
            for key in targets:
                if key not in sizes or key not in nameset:continue
                length=fn(sizes[key]);y=np.log2(dd[key][take])-center
                # One log2 unit on either axis has equal weight. No genotype labels in selecting the neighborhood.
                dist=(level-y.mean())**2+(span-np.log2(length))**2
                idx=np.argsort(dist,kind='stable')[:200]
                y1=y-np.median(values[idx],axis=0)
                for k,v in [('all',y),('neighbor',y1)]:
                    r.append([reg,key,tag,k,length,np.median(np.sqrt(dist[idx])),*summarize(v,names)])
            if tag=='median':
                a={t:np.log2(dd[t][take])-center for t in targets if t in nameset}
                for label in ('FGF14','SCN8A','GABRG2','GABRB3','SLC6A1','NPTN','PVALB'):
                    if label not in a:continue
                    for typ,ts in [('neuronal','SYN1 SNAP25 SYT1 MAP2'),('purkinje','PCP2 ITPR1 CALB1 GRID2'),('granule','GABRA6 CBLN1 GRIN2C')]:
                        if reg!='CB' and typ!='neuronal':continue
                        data=np.mean([np.log2(dd[t][take])-center for t in ts.split()],axis=0)
                        corr.append([reg,label,typ,*summarize(a[label]-data,names)])
    cols='ratio male female drop_min drop_max assignments extreme'
    dump(out/'size295.tsv','region length genes '+cols,checks)
    dump(out/'neighbors295.tsv','region gene length baseline nt median_distance '+cols,r)
    dump(out/'markers295.tsv','region gene reference '+cols,corr)
if __name__=='__main__':run(Path(sys.argv[1]))
