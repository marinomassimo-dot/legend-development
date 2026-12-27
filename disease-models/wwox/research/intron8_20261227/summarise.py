"""Summarise aggregate exact-hit counts only after each input has passed verification."""
import csv
from pathlib import Path
src=Path('ena.tsv')
r=sorted(csv.DictReader(src.open(),delimiter='\t'),key=lambda c:c['run_accession'])
rows=[];summary=[]
for i,d in enumerate(r):
    name=d['run_accession']
    label=['cwt1','cwt2','cko1','cko2','cko3','cko4'][i]
    values={}
    for line in Path(name+'.tsv').read_text().splitlines():
        key,*v=line.split()
        n,h,q,longer,plus,minus,offset=map(int,v)
        assert n==int(d['read_count']) and h==plus+minus and q<=h and longer<=h
        values[key]=[h,q,longer,plus,minus,offset]
        rows.append([name,label,key,n,*values[key]])
    assert len(values)==21
    j=values['J8_9']
    other=sum(values['J%d_%d'%(k,k+1)][0] for k in range(1,8))
    summary.append([name,label,n,*j,round(j[0]*1e6/n,4),other,round(7*j[0]/other,4) if other else 'NA'])
cols=['hits32','hits32_Q20','hits48','forward','reverse','offsets32']
for dest,h,rr in [('reads',['run','library','target','read_count',*cols],rows),('junction',['run','library','read_count',*cols,'per_million','other7','vs_mean_other7'],summary)]:
    with open(dest+'.tsv','w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(h);out.writerows(rr)
