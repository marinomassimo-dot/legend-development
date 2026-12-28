"""python3 check.py [GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz]"""
import csv,gzip,sys,hashlib
from pathlib import Path
from statistics import geometric_mean as gm
genes='TKT TALDO1 RPIA RPE PRPS1 RBKS RRM1 RRM2 TYMS TK1 DCK DGUOK SLC23A2 GCLC GSS'.split()
ref='MKI67 PCNA MCM2 MCM5 TOP2A'.split()
if len(sys.argv)>1:
    p=Path(sys.argv[1])
    print('source sha256',hashlib.sha256(p.read_bytes()).hexdigest(),file=sys.stderr)
    with gzip.open(p,'rt') as f:
        it=csv.reader(f,delimiter='\t')
        header=next(it)
        assert header[1:]==['cko1','cko2','cko3','cko4','cwt1','cwt2']
        data={'sum':[0.]*6}
        for gene,*xs in it:
            v=list(map(float,xs))
            data['sum']=[i+j for i,j in zip(data['sum'],v)]
            if gene in genes+ref:
                assert gene not in data
                data[gene]=v
    with open('panel.tsv','w') as f:
        print(*header,sep='\t',file=f)
        for k,v in data.items():print(k,*v,sep='\t',file=f)
with open('panel.tsv') as f:
    rows=csv.reader(f,delimiter='\t')
    next(rows)
    d={k:list(map(float,v)) for k,*v in rows}
assert all(min(d[g])>0 for g in ref)
print('gene','ref','fold','loo_min','loo_max','minimum_count','KO_lower_pairs_of_8',sep='\t')
for g in genes:
    if g not in d or min(d[g])<=0:
        print(g,'unavailable_or_zero',sep='\t')
        continue
    for name,v in [('library',d['sum']),('cycle',[gm(row) for row in zip(*(d[x] for x in ref))])]:
        a=[x/y for x,y in zip(d[g],v)]
        def fold(i):
            return gm(a[k] for k in range(4) if k!=i)/gm(a[k] for k in (4,5) if k!=i)
        loo=[fold(i) for i in range(6)]
        print(g,name,*[round(v,4) for v in (fold(None),min(loo),max(loo),min(d[g]))],sum(x<y for x in a[:4] for y in a[4:]),sep='\t')
