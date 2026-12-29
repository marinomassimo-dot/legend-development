"""Audit sample link and test published cutoffs on the deposited matrix."""
from cross import *
from extract import parse
import gzip,hashlib
E=Path(sys.argv[1])
def opena(ext):
    p=E/('GSE306031_'+ext+'.gz')
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    assert h==dict(list(csv.reader(open(P/'input_checks.tsv'),delimiter='\t'))[1:])[p.name]
    return gzip.open(p,'rt' if ext in ('cell_metadata.csv','barcodes.tsv') else 'rb')
d,z,ix=parse(opena('features.tsv'),opena('matrix.mtx'))
meta=list(csv.DictReader(opena('cell_metadata.csv')))
assert [r['barcode'] for r in meta]==[r.strip() for r in opena('barcodes.tsv')]
qc=np.array([float(i['percent.mt'])<=5 and int(i['nCount_RNA'])>=500 and int(i['nFeature_RNA'])>=200 for i in meta])
labels=np.array([r['sample_ID'] for r in meta])
D=d-z[:,ix['Ttr']]
xx=np.stack([z[:,ix[g]] if g in ix else np.zeros(len(z),int) for g in panel],axis=1)
base=gates(xx)['base']&(D>=500)
allrows=[r for r in csv.DictReader(open(P/'models.tsv'),delimiter='\t') if r['geo']=='GSE306031']
raw={r['sample']:int(r['n']) for r in csv.DictReader(open(P/'original.tsv'),delimiter='\t') if r['gate']=='base'}
rows=[]
for rule,subset in [('checked',qc),('trim',qc&(D<=np.quantile(D[base],.99)))]:
 for arm in ('3_weeks','6_weeks'):
    group=[r for r in allrows if r['condition']==arm]
    assert all(raw[r['sample']]==sum(base&(labels==r['sample'])) for r in group)
    sample=np.stack([table((labels==r['sample'])&base&subset,xx,D) for r in group])[:,None]
    for g in ['Atp1a2/Atp1b2','Atp1a2/Slc1a2','Ckb/Atp1a2','Fxyd1/Atp1a2']:
        val,leave=reduce(group,vec(sample,g))
        rows.append([arm,rule,len(qc),qc.sum(),base.sum(),(base&subset).sum(),g,*np.round([val[0],np.min(leave),np.max(leave)],5)])
with (P/'quality.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('condition rule matrix_size qc_count base_n retained_all target fold omit_low omit_high'.split())
    w.writerows(rows)
