"""Public mouse labelled paths. Keep one exact barcode+UMI per gene per library,
one-distinct-cell and near-UMI sensitivities. Never export barcode, UMI or raw read.
"""
from pathlib import Path
import gzip,sys,hashlib
from collections import Counter,defaultdict
from allinfo import genes,files
from paths import models,spec
from links import save
from resolution import edges
def classify(g,z):
    keys=models(g)
    pair={k:{edges[g][j] for j in rr}for k,rr in keys.items()}
    if g=='Atp2b2':
        for n in [55,58]:pair['second'+str(n)]={edges[g]['enter'],edges[g]['inner'],'113748848:'+str(113751691-n)}
    lo,hi=map(int,edges[g]['skip'].split(':'))
    out=set()
    for row in z.strip('%;').split(';%;'):
        if not row or row=='NA':continue
        w=row.split('_')
        if len(w)!=4:continue
        chrom,a,b,direction=w
        if chrom!='chr'+str(spec[g][0]) or direction!=spec[g][3]:continue
        x,y=int(a)-1,int(b)+1
        if lo<=x<y<=hi:out.add(str(x)+':'+str(y))
    return next((k for k,s in pair.items() if s==out),None)
def compact(v):
    # Stress test only. Connected components of distinct observed UMI strings within one
    # cell and path. One substitution joins two strings, including via intermediates.
    pool=set(v);count=0
    while pool:
        q=[pool.pop()];count+=1
        while q:
            w=q.pop()
            neighbors={t for t in pool if sum(a!=b for a,b in zip(w,t))<=1}
            pool-=neighbors;q.extend(neighbors)
    return count
def main(d,o,labels):
 audit=[];rows=[];pooled=[];owners=[]
 lookup={genes[g][0]:g for g in spec}
 for f in labels:
    info=(d/(f+'.audit')).read_text().strip().split()
    data=gzip.open(d/(f+'.tsv.gz'),'rb').read()
    assert info[0]==f and hashlib.sha256(data).hexdigest()==info[-1]
    units=defaultdict(set);metadata={};n=0;bad=0;reads=Counter()
    for line in data.decode().splitlines():
        n+=1
        _,name,classes,barcode,umi,z,_,_,_=line.split('\t')
        age,m,region,prop,typ,sub=classes.split('::')
        assert f==age+'_SC_'+m+'_HIPP' and region=='Hippocampus'
        g=lookup[name.split('.')[0][-5:]]
        assert metadata.setdefault(barcode,(typ,sub))==(typ,sub)
        k=classify(g,z)
        if not k:continue
        reads[g]+=1
        if len(barcode)!=16 or len(umi)!=12 or set(barcode+umi)-set('ACGT'):
            bad+=1;continue
        units[g,barcode,umi].add(k)
    assert n==int(info[3])
    audit.append([*info,bad,len(units),sum(len(x)>1 for x in units.values())])
    profiles=defaultdict(lambda:defaultdict(set))
    for (g,bc,u),t in units.items():
        if len(t)!=1:continue
        k=next(iter(t))
        typ,sub=metadata[bc]
        for group in ('All',typ,'sub_'+sub):
            profiles[g,group,k][bc].add(u)
            if k in ('second55','second58','both'):profiles[g,group,'tail'][bc].add(u)
    for (g,group,k),v in sorted(profiles.items()):
        a=[len(x)for x in v.values()]
        rows.append([f,g,group,k,sum(a),sum(compact(x)for x in v.values()),len(v),max(a),sum(a)-max(a)])
    for g in spec:
        cats=['only172','tail','skip']if g=='Atp2b2'else ['incl','skip','alt']
        for group in ('All','ExciteNeuron','InhibNeuron','Oligo','Astro','sub_InhibNeuron'):
            maps=[profiles[g,group,c]for c in cats]
            bcs=set().union(*(m.keys()for m in maps))
            if not bcs:continue
            v=[[len(m.get(b,()))for m in maps]for b in bcs]
            a,b,c=map(sum,zip(*v))
            pooled.append([f,g,group,a,b,c,len(v),sum(x>0 for x,y,z in v),sum(y>0 for x,y,z in v),sum(x>0 and y>0 for x,y,z in v),sum(x/(x+y+z)for x,y,z in v)/len(v),max(x for x,y,z in v)])
 save(o/'allinfo.tsv','label member_bytes input_rows target_rows member_sha256 target_sha256 invalid_barcode_or_umi units ambiguous',audit)
 save(o/'cell_paths.tsv','sample gene group path tags components cells max_one remaining',rows)
 save(o/'cell_by_sample.tsv','sample gene group A B C cells cells_A cells_B both_AB equal_cell_A max_A',pooled)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3:]or files)
