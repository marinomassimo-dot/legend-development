"""Public GSE140345. Match clock phase with the baseline day in the submitted cortical matrix."""
import csv, gzip, hashlib, re, sys, itertools
import numpy as np
from pathlib import Path
from pv_transfer import save
root,out=map(Path,sys.argv[1:3])
def read(name,sha):
    path=root/name
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    with gzip.open(path,'rt') as stream:
        yield from csv.reader(stream,delimiter='\t')
matrix=read('GSE140345_RNA_level_all_genes.txt.gz','86a9c4d3b9f8aad7fa1aab0974b01764afa048f4a2c2668ed947b2a2294e3fc5')
meta=read('GSE140345_series_matrix.txt.gz','a27f918923c5ce3f5606130fb0c9bc707a428c88c9de04bce3eb33eef870605a')
titles=next(row[1:] for row in meta if row and row[0]=='!Sample_title')
header=next(matrix)
print(len(header),len([s for s in titles if s.startswith('RNA')]),[k for k in header if k not in titles][:4])
t=np.array([int(re.match(r'RNA_T(\d+)_',v)[1]) for v in header])
dep=np.array(['_SD_' in v for v in header])
assert len(set(header))==len(header)
assert all((v in titles or v.split(',')[0] in titles) for v in header)
panel='Nptx1 Nptx2 Nptxr Arc Egr1 Fos Npas4 Gria1 Gria4 Kcnc1 Kcnc2 Pvalb Plat Lrp1 Serpini1 Hapln1 Bcan Slc7a11 Atp1a2 Slc1a2 Wwox Sirt3 Nampt Nmnat2 Sarm1 Slc6a8 Ckb Mpc1 Pgk1 Per2 Dbp Homer1 Syn1 Snap25 Syt1 Map2'.split()
z={}
for row in matrix:
    if row[0] in panel:
        assert len(row)==len(header)+1 and row[0] not in z
        z[row[0]]=np.array(row[1:],float)
print('outside filtered table',set(panel)-set(z))
for group in ['Fos Arc Egr1','Syn1 Snap25 Syt1 Map2']:
    if set(group.split())<=set(z):
        z['Nptx2_over_'+group.replace(' ','_')]=z['Nptx2']-np.mean([z[g] for g in group.split()],axis=0)
rows=[]
for time in sorted(set(t[dep])):
    for baseline in ([0,24] if time%24==0 else [time%24]):
        ca=(t==baseline)&~dep
        ta=(t==time)&dep
        assert min(ca.sum(),ta.sum())>=2
        for g,v in z.items():
            a,b=v[ca],v[ta]
            val=b.mean()-a.mean()
            loo=[b.mean()-np.delete(a,i).mean() for i in range(len(a))]+[np.delete(b,i).mean()-a.mean() for i in range(len(b))]
            rows.append([time,baseline,time-30,g,len(a),len(b),a.mean(),b.mean(),val,2**val,2**min(loo),2**max(loo)])
save(out/'cycle60_wake.tsv','time baseline hours_after_end gene n_base n_challenge mean_base mean_challenge delta ratio omit_min omit_max',rows)
