"""Recheck transcriptional balance and promoter windows in mouse astrocytes."""
from pathlib import Path
import tempfile,shutil,csv,gzip,argparse
from statistics import geometric_mean as gm
import sfn,sfn_blocks as s
from carbon import GENES
from pv_transfer import save


def analyse(cache,out):
    old=s.GENES
    try:
        s.GENES=GENES
        loc=s.regions(cache)
    finally:
        s.GENES=old
    with tempfile.TemporaryDirectory() as work:
        work=Path(work)
        for tag in ['rna','chip']:
            shutil.copyfile(out/f'carbon_{tag}.tsv',work/f'sfn_{tag}.tsv')
        sfn.analyse(work)
        for tag in ['rna','chip']:
            shutil.copyfile(work/f'sfn_{tag}_folds.tsv',out/f'carbon_{tag}_folds.tsv')
    with gzip.open(cache/s.ANNOT,'rt')as f:
        other=[(a[12],a[2],int(a[4]),int(a[5])) for a in csv.reader(f,delimiter='\t') if '_' not in a[2]]
    masks={}
    rows=[]
    for gene,(c,lo,hi,tss) in loc.items():
        cuts=[(h,x,y) for h,k,x,y in other if c==k and h!=gene and x<hi and y>lo]
        seg=[(lo,hi)]
        for h,x,y in cuts:
            seg=[(a,b) for i,j in seg for a,b in [(i,min(j,x)),(max(i,y),j)] if a<b]
        masks[gene]=seg
        rows.append([gene,c,hi-lo,sum(b-a for a,b in seg),','.join(sorted({h for h,x,y in cuts})) or '-'])
    save(out/'carbon_overlap.tsv','gene chromosome total_bp unique_bp overlaps',rows)
    with (out/'carbon_rna.tsv').open()as f:
        records=list(csv.DictReader(f,delimiter='\t'))
    ref={r['sample']:(r['treatment'],r['state'],int(r['rep'])) for r in records}
    clean={}
    with gzip.open(cache/'GSE237422_series_matrix.txt.gz','rt')as f:
        meta={t[0]:t[1:] for t in csv.reader(f,delimiter='\t') if t}
    for url in meta['!Sample_supplementary_file_1']:
        resource=s.Ranges(cache,url.replace('ftp://','https://'))
        obs=s.blocks(resource,loc,False)
        for g,intervals in masks.items():
            n=sum(y-x for x,y in intervals)
            if n:clean[g,*ref[resource.tag]]=sum((b-a)*s.signal(obs[g],a,b) for a,b in intervals)/n
    returns='Tkt Taldo1 Rpia Rpe'.split()
    groups={g:[g] for g in GENES}
    groups['nonox']=returns
    outrows=[]
    for state in ['NT','inflamm']:
        def ratio(names,i,j):
            a=[clean.get((g,'SLF',state,i),0) for g in names]
            b=[clean.get((g,'DMSO',state,j),0) for g in names]
            return gm(a)/gm(b) if min(a+b)>0 else None
        for tag,names in groups.items():
            v=[ratio(names,i,j) for i in [1,2] for j in [1,2]]
            if None in v:continue
            summary=gm(v)
            rel=[summary/gm([ratio(r,i,i) for i in [1,2]]) for r in [['Pgd'],['Slc7a11'],returns]]
            outrows.append([tag,state,v[0],v[-1],summary,min(v),max(v),*rel])
    save(out/'carbon_mask.tsv','target state fold1 fold2 fold cross_min cross_max vs_Pgd vs_Slc7a11 vs_return_genes',outrows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    analyse(a.cache,a.out)
