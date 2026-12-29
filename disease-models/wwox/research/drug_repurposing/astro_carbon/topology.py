"""Cross-check reaction support against the published astrocyte reconstruction.
Martín-Jiménez et al., DOI 10.3389/fnagi.2017.00023, DataSheet3.XLS (CC BY 4.0).
Output is a row-indexed audit, not the original workbook or a fit to its fluxes.
"""
import csv, hashlib, re, sys, xlrd
from pathlib import Path
from collections import Counter
P=Path(__file__).parent
file=Path(sys.argv[1])/'DataSheet3.XLS'
book=xlrd.open_workbook(str(file));sheet=book.sheet_by_name('RXNS')
genes=book.sheet_by_name('GENES')
ids=dict(zip(genes.col_values(1),genes.col_values(4)))
def rxn(i):
    row=sheet.row_values(i-1);name,text,genes=row[1],row[3],row[5]
    pieces=re.split(' <=> | => ',text)
    d=Counter()
    for sign,side in zip([-1,1],pieces):
        for s in side.split(' + '):
            q=re.fullmatch(r'(?:(\d+) )?(.+)',s)
            d[q[2]]+=sign*int(q[1] or 1)
    return name,sorted(set(ids.get(g) or g for g in genes.split(';') if g)),d
groups={'heptanoate_access':[27,28,29],'beta_oxidation':list(range(1612,1620)),
    'pcc_mcee_mmut':[1621,1623,1624],'alt2':[2202],'pdh':[2222],'pc':[2224],'substrate_ATP':[2227],
    'dicarboxylate':[2610,2619,2687],'pyruvate_entry':[2661],'alanine_entry':[2780],
    'neutral_exchange':[2944,2945,3074,3075]}
with open(P/'reaction_audit.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('group row reaction gene_field'.split())
    for name,I in groups.items():
        for i in I:
            label,terms,d=rxn(i)
            w.writerow([name,i,label,','.join(terms) or 'empty'])
# Check the actual net equation of a connected route, including the ATP cost of activation.
net=Counter()
for i in groups['heptanoate_access']+groups['beta_oxidation']+groups['pcc_mcee_mmut']:
    for met,n in rxn(i)[2].items():net[met]+=(-1 if i==28 else 1)*n
assert net['succinyl-CoA[m]']==1 and net['acetyl-CoA[m]']==2
assert net['heptylic acid[s]']==-1 and net['propanoyl-CoA[m]']==0
assert net['NADH[m]']==net['FADH2[m]']==2 and net['ATP[m]']==net['ATP[c]']==-1 and net['AMP[c]']==1
assert rxn(2202)[2]['pyruvate[m]']==1 and rxn(2202)[2]['alanine[m]']==-1
assert rxn(3074)[2]['glutamine[s]']==1 and rxn(3074)[2]['alanine[s]']==-1
print(file.name,hashlib.sha256(file.read_bytes()).hexdigest())
