"""Cross-check conserved exon coordinates before reading group differences. python3 coordinates.py CACHE OUT"""
import csv,sys,gzip,hashlib
from collections import defaultdict
from pathlib import Path
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src/'vesicle_recovery_20261230'))
from event_map import lift
sites={'NPTN':('chr9',58618663,58619010),'ATP2B3':('chrX',73559864,73560017),'GABRG2':('chr11',41913970,41913993)}
def bounds(ch,a,b):return ((ch,a-1,a),(ch,b-1,b))
def main(d,out):
    inputs=['mm10ToHg38.over.chain.gz','hg38ToMm10.over.chain.gz','tags.tsv','accepted.tsv']
    with (out/'map.sha256').open('w') as f:
        for i in inputs:
            with (d/i).open('rb') as r:print(hashlib.file_digest(r,'sha256').hexdigest(),i,sep='  ',file=f)
    p=[t for s in sites.values() for t in bounds(*s)]
    forward=lift(d,p,'mm10ToHg38')
    back=lift(d,set(forward.values()),'hg38ToMm10')
    paths=defaultdict(set)
    counts=defaultdict(int)
    for line in (d/'accepted.tsv').read_text().splitlines():
        t=line.split()[0]
        g,c,l,r,strand,cd,allcd=t.split(':')
        if g not in sites:continue
        paths[g].add((int(l),int(r),strand,t))
        counts[t]+=1
    with (out/'exon_map.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w('gene mouse_1based human_1based reciprocal exon_length side site tags'.split())
        for g,site in sites.items():
            first,last=bounds(*site)
            print(g,forward.get(first),forward.get(last))
            if first not in forward or last not in forward:continue
            u,v=sorted([forward[first],forward[last]])
            reciprocal=all(back.get(forward[k])==k for k in (first,last))
            assert u[0]==v[0]
            a,b=u[1]+1,v[2]
            for l,r,strand,t in sorted(paths[g]):
                if r!=a:continue
                for l2,r2,s2,t2 in sorted(paths[g]):
                    if l2!=b:continue
                    for l3,r3,s3,t3 in sorted(paths[g]):
                        if (l3,r3)!=(l,r2):continue
                        for z,side in zip((t,t2,t3),('left','right','skip')):
                            w([g,':'.join(map(str,site)),f'{u[0]}:{a}:{b}',int(reciprocal),b-a+1,side,z,counts[z]])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
