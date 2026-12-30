"""Audit whether the two public views are nested by read ID and local Atp2b2 chain."""
from pathlib import Path
import gzip,sys
from collections import defaultdict,Counter
from links import save
from lineage import classify
from bedwindows import files
def main(d,r,o,labels):
 rows=[];cross=[];sens=[]
 keep=('only172','second55','second58','both','skip')
 for f in labels:
    a={};b={}
    with gzip.open(d/(f+'_Atp2b2.bed.gz'),'rt')as h:
        for l in h:
            v=l.split()
            assert v[3]not in b
            lo=int(v[1])
            starts=list(map(int,v[11].strip(',').split(',')))
            sizes=list(map(int,v[10].strip(',').split(',')))
            z=';%;'.join(f'chr6_{lo+x+t+1}_{lo+y}_-'for x,t,y in zip(starts,sizes,starts[1:]))
            b[v[3]]=classify('Atp2b2',z)
    with gzip.open(r/(f+'.tsv.gz'),'rt')as h:
        for l in h:
            rid,name,c,bc,u,z,*_=l.split('\t')
            if name.split('.')[0]!='ENSMUSG00000030302':continue
            assert rid not in a
            a[rid]=(classify('Atp2b2',z),bc,u,c.split('::')[4])
    for path in keep:
        bi={i for i in b if b[i]==path}
        ai={i for i in a if a[i][0]==path}
        rows.append([f,path,len(bi),len(ai),len(bi&ai),len(bi-a.keys()),len(ai-b.keys()),len(bi&a.keys()-ai),len(ai&b.keys()-bi)])
    for key in ('all','both'):
        t=defaultdict(set)
        for i,(p,c,u,k)in a.items():
            if p not in keep or key=='both' and b.get(i)!=p:continue
            t[k,c,'tail' if p in keep[1:4] else p].add(u)
        for k in ('All','InhibNeuron','ExciteNeuron'):
            z={j:w for j,w in t.items()if k=='All'or j[0]==k}
            for p in ['only172','tail','skip']:
                h=[len(w) for j,w in z.items() if j[2]==p]
                cross.append([f,key,k,p,sum(h),len(h),max(h,default=0)])
            for p in ('only172','tail'):
                groups=[(j[0],j[1]) for j in z if j[2]==p]
                sens.append([f,key,k,p,len(groups),sum((x,y,'skip')in z for x,y in groups),sum(len(z[x,y,p])for x,y in groups if (x,y,'skip')in z)])
 save(o/'read_ids.tsv','sample path window labelled agree window_missing_id labelled_missing_id window_other labelled_other',rows)
 save(o/'dual.tsv','sample selection class path units cells max_cell',cross)
 save(o/'skip_check.tsv','sample selection class path cells with_skip units_in_skip_cells',sens)
if __name__=='__main__':main(*map(Path,sys.argv[1:4]),sys.argv[4:]or files)
