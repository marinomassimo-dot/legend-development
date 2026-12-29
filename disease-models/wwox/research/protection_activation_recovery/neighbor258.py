"""Post hoc specificity of a within-gene contrast against other cortical expression estimates.
No new discovery family, no p-value. Selection only uses pooled libraries and annotation.
"""
import numpy as np
from pathlib import Path
import csv,gzip,sys,itertools,re,hashlib
from collections import defaultdict
from interaction249 import dump
from transfer251 import fold
target=('ENSMUST00000148750','ENSMUST00000156238')
def inputs(src):
    pins=Path(__file__).with_name('ig1.sha256').read_text().splitlines()[1:3]
    for line in pins:
        h,n=line.split()
        assert hashlib.file_digest(open(src/n,'rb'),'sha256').hexdigest()==h
    counts={};lengths={};pool={};gene={};totals=defaultdict(float);exons=defaultdict(list);index=defaultdict(list)
    with gzip.open(src/pins[0].split()[1],'rt')as f:
        keys=next(f).rstrip().split('\t')[3:]
        for line in f:
            k,n,l,*v=line.rstrip().split('\t');k=k.split('.')[0]
            m=sum(map(float,v))/len(v)
            if m>0:
                counts[k]=tuple(map(float,v));lengths[k]=int(n);pool[k]=m
    with gzip.open(src/'gtf.gz','rt')as f:
        for line in f:
            if not ('\ttranscript\t' in line or '\texon\t' in line):continue
            k=line.split('transcript_id "')[1].split('"')[0]
            if k not in pool:continue
            v=line.split('\t');attr=v[8]
            if v[2]=='transcript':
                g=attr.split('gene_id "')[1].split('"')[0]
                gene[k]=g;totals[g]+=pool[k]
                if 'transcript_biotype "protein_coding"'in attr:index[g].append(k)
            elif 'transcript_biotype "protein_coding"'in attr:exons[k].append((int(v[3]),int(v[4])))
    assert len(keys)==7 and [k.startswith('CRTX_S_Ctrl')for k in keys]==[True]*4+[False]*3
    return counts,lengths,pool,gene,totals,index,exons
def matching(src):
    counts,lengths,means,gene,totals,index,exons=inputs(src)
    g0=gene[target[0]]
    def feature(a,b):return np.array([means[a],means[b],lengths[a],lengths[b],(means[a]+means[b])/totals[gene[a]]])
    anchor=feature(*target)
    def score(a,b):return np.linalg.norm(np.log2(feature(a,b)/anchor))
    segments={k:sorted(path) for k,path in exons.items()}
    direct={k:set((l[1],r[0]) for l,r in zip(path,path[1:]))for k,path in segments.items()}
    skips={k:set((l[1],r[0]) for l,r in zip(path,path[2:]))for k,path in segments.items()}
    assert skips[target[0]]&direct[target[1]]
    v={'cassette':[],'any':[]}
    for g,items in index.items():
        if g==g0:continue
        pairs=[(score(a,b),a,b) for a,b in itertools.permutations(items,2) if lengths[a]>lengths[b]]
        if not pairs:continue
        winner=min(pairs)
        v['any'].append(winner)
        subset=[(z,a,b) for z,a,b in pairs if skips.get(a,set())&direct.get(b,set())]
        if subset:v['cassette'].append(min(subset))
    return counts,gene,feature,v
def contrasts(pairs,counts,n,ctrl):
    x=np.array([counts[a]for _,a,b in pairs[:n]]);y=np.array([counts[b]for _,a,b in pairs[:n]])
    positive=(x.min(1)>0)&(y.min(1)>0)
    with np.errstate(divide='ignore',invalid='ignore'):
        v=np.log2(x/y)
        geo=2**(v[:,~ctrl].mean(1)-v[:,ctrl].mean(1))
        aggregate=(x[:,~ctrl].sum(1)*y[:,ctrl].sum(1))/(x[:,ctrl].sum(1)*y[:,~ctrl].sum(1))
    return positive,geo,aggregate
def run(src,o):
    counts,gene,feature,v=matching(src)
    ctrl=np.arange(7)<4
    _,ratio,agg=contrasts([(0,*target)],counts,1,ctrl);ratio=ratio[0];agg=agg[0]
    data=[];partial=[];perm=[]
    for coding,pairs in v.items():
        pairs.sort();sample=pairs[:250]
        ok,z,r=contrasts(sample,counts,250,ctrl)
        for i,(ds,a,b) in enumerate(sample):
            data.append([coding,i+1,gene[a],a,b,ds,*feature(a,b),int(ok[i]),z[i],r[i]])
        for n in (25,100,250):
            t=ok[:n];s=z[:n][t];p=r[:n];ar=p[~np.isnan(p)]
            partial.append([coding,len(pairs),len(t),sample[len(t)-1][0],int(t.sum()),np.median(s),sum(s>=ratio),sum(s<=1/ratio),ratio,len(ar),np.median(ar),sum(ar>=agg),sum(ar<=1/agg),agg])
    for ix in itertools.combinations(range(7),4):
        c=np.isin(np.arange(7),ix)
        _,geo,ar=contrasts([(0,*target)],counts,1,c)
        perm.append([''.join(str(i+1)for i in ix),int(np.array_equal(ctrl,c)),geo[0],ar[0]])
    dump(o/'anchors258.tsv','family neighbor gene included_or_long skipped_or_short distance inc_mean sk_mean inc_length sk_length pair_share positive geometric aggregate',data)
    dump(o/'reference258.tsv','family genes n max_distance positive median higher lower_reflected target comparable median_aggregate higher_aggregate lower_reflected_aggregate target_aggregate',partial)
    dump(o/'layouts258.tsv','control_columns observed geometric aggregate',perm)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))

