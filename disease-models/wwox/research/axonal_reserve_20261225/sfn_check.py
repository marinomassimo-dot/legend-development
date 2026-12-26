"""Audit locus identity, window alignment, replicate support and denominator dependence."""
import argparse
import csv
import gzip
from pathlib import Path
from statistics import geometric_mean as gm
from sfn_blocks import ANNOT,GENES,regions,blocks,Ranges,signal


def analyse(cache,out):
    loc=regions(cache)
    rows=[]
    with gzip.open(cache/ANNOT,'rt') as f:
        other=[(a[12],a[2],int(a[4]),int(a[5])) for a in csv.reader(f,delimiter='\t') if '_' not in a[2]]
    for gene,(c,lo,hi,tss) in loc.items():
        overlap=sorted({h for h,b,x,y in other if b==c and x<hi and y>lo and h!=gene})
        near=sorted({h for h,b,x,y in other if b==c and x<tss+2000 and y>tss-2000 and h!=gene})
        rows.append([gene,c,lo,hi,tss,','.join(overlap) or '-',','.join(near) or '-'])
    with (out/'sfn_loci.tsv').open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('gene chr lo hi tss body_overlap near_tss'.split())
        w.writerows(rows)
    with (out/'sfn_rna.tsv').open() as f:
        records=list(csv.DictReader(f,delimiter='\t'))
    masks={}
    for gene,(c,lo,hi,tss) in loc.items():
        segments=[(lo,hi)]
        for h,b,x,y in other:
            if b!=c or h==gene or x>=hi or y<=lo:continue
            segments=[(a,b) for i,j in segments for a,b in [(i,min(j,x)),(max(i,y),j)] if a<b]
        if segments!=[(lo,hi)]:
            masks[gene]=segments
    series=cache/'GSE237422_series_matrix.txt.gz'
    with gzip.open(series,'rt') as f:
        meta={t[0]:t[1:] for t in csv.reader(f,delimiter='\t') if t}
    ref={r['sample']:(r['treatment'],r['state'],int(r['rep'])) for r in records}
    clean={}
    for url in meta['!Sample_supplementary_file_1']:
        resource=Ranges(cache,url.replace('ftp://','https://'))
        obs=blocks(resource,loc,False)
        for g,intervals in masks.items():
            n=sum(y-x for x,y in intervals)
            if not n:continue
            clean[g,*ref[resource.tag]]=sum((b-a)*signal(obs[g],a,b) for a,b in intervals)/n
    with (out/'sfn_mask.tsv').open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('gene state before_bp after_bp ratio1 ratio2 geometric'.split())
        for g,pieces in masks.items():
            for state in ('NT','inflamm'):
                v=[clean[g,'SLF',state,i]/clean[g,'DMSO',state,i] for i in [1,2]] if pieces else []
                w.writerow([g,state,loc[g][2]-loc[g][1],sum(b-a for a,b in pieces),
                            *([round(x,6) for x in v+[gm(v)]] if v else ['NA']*3)])
    with (out/'sfn_balance.tsv').open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(('gene ref trim NT1 NT2 inflamm1 inflamm2 geom_NT geom_inflamm interaction1 interaction2 '
                    'interaction_geom infl_vs_NT_vehicle infl_vs_NT_SLF').split())
        for top,ref in [('Pgd','G6pdx'),('Slc7a11','Pgd'),('Slc7a11','Gsr'),('Slc7a11','Slc1a2'),
                        ('Slc7a11','Slc1a3'),('Slc7a11','Gclm'),('Slc16a1','Ldha'),
                        *[(g,'unit') for g in GENES]]:
            for band in [0,500,2000]:
                a={(r['gene'],r['treatment'],r['state'],int(r['rep'])):float(r['signal'])
                   for r in records if int(r['window'])==band}
                if (top,'SLF','NT',1) not in a:continue
                def norm(t,s,i):
                    return a[top,t,s,i]/(a[ref,t,s,i] if ref!='unit' else 1)
                vals=[norm('SLF',s,i)/norm('DMSO',s,i) for s in ('NT','inflamm') for i in [1,2]]
                x,y=gm(vals[:2]),gm(vals[2:])
                strata=[gm([norm(t,'inflamm',i)/norm(t,'NT',i) for i in [1,2]]) for t in ('DMSO','SLF')]
                assert abs(y/x-strata[1]/strata[0])<1e-8
                w.writerow([top,ref,band]+[round(z,6) for z in [*vals,x,y,vals[2]/vals[0],vals[3]/vals[1],y/x,*strata]])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    analyse(args.cache,args.out)
