"""GSE215425 animal-only experimental design checks. Run library295.py CACHE OUT."""
import sys,csv,gzip,collections,re
from pathlib import Path
import numpy as np
from variant178 import counts,REGIONS
from interaction249 import dump
from reads292 import panel,fasta

def run(cache,out):
    names,dd=counts()
    with gzip.open(cache/'215425matrix.gz','rt')as f:rows=list(csv.reader(f,delimiter='\t'))
    titles=next(s[1:]for s in rows if s and s[0]=='!Sample_title')
    assert set(names)==set(titles)
    g=next(s[1:]for s in rows if s and s[0]=='!Sample_characteristics_ch1' and s[1].startswith('genotype:'))
    assert all(('P47T'in s)==('P47T'in t)for s,t in zip(titles,g))
    assert all(re.fullmatch(r'(HPC|CTX|CB|PFC)_(WT/WT|P47T/P47T)_[MF][0-9]+',t)for t in titles)
    checkpoints=[]
    for reg in ['all',*REGIONS]:
        use=np.array([reg=='all'or n.startswith(reg+'_')for n in names])
        m=np.array(['_M'in n for n in names]);k=np.array(['P47T'in n for n in names])
        for gene in ['XIST','KDM5D','DDX3Y','EIF2S3Y']:
            x=dd[gene];a=x[m&use];b=x[~m&use]
            checkpoints.append([reg,gene,*[sum(use&g&s)for g in (~k,k)for s in (m,~m)],a.min(),a.max(),b.min(),b.max(),int(a.min()>b.max()or b.min()>a.max())])
    dump(out/'library295.tsv','region marker c_m c_f g_m g_f m_min m_max f_min f_max separated',checkpoints)
    # Idealized 76-nt sequences, count each distinct start once per target word.
    probes,ref=panel(cache)
    support=[]
    for tid,seq in fasta(ref):
        if tid not in ['ENSMUST%011d'%x for x in (70735,177292,108909,82209,26631,95529)]:continue
        tag=lambda s:{probes[y]for i in range(len(s)-29)if (y:=s[i:i+30])in probes}
        words=tag(seq.encode())
        starts=collections.defaultdict(set)
        for i in range(len(seq)-75):
            for name in tag(seq[i:i+76].encode()):starts[name].add(i)
        for first in sorted(words):
            for last in sorted(words):
                if first>=last:continue
                if first.split('_')[0]!=last.split('_')[0]:continue
                union=starts[first]|starts[last];both=starts[first]&starts[last]
                support.append([tid,first,last,len(starts[first]),len(starts[last]),len(both),len(union)])
    dump(out/'overlap295.tsv','transcript first last n_first n_last common union',support)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
