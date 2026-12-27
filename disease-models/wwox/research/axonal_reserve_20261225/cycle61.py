"""Clock and nutritional state counterexamples. Inputs from GSE168724 and cycle60.py."""
import csv, gzip, hashlib, sys, itertools
import numpy as np
from pathlib import Path
from pv_transfer import save
root,out=map(Path,sys.argv[1:3])
def read(name,sha):
    path=root/name
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    with gzip.open(path,'rt') as stream:
        yield from csv.reader(stream,delimiter='\t')
matrix=read('GSE168724_fasting.tsv.gz','5c4c5099be1331a6eb2c39c158c5847f98f0575cd774d5dfe41b5715ca5ac4cf')
meta=read('GSE168724_series_matrix.txt.gz','00b35de6730e7e07bbefa3d48a3b993074d29434cc6a7dbd11a520e73ebd4447')
metadata=list(meta)
titles=next(row[1:] for row in metadata if row and row[0]=='!Sample_title')
assert next(matrix)[1:]==[t.split()[0] for t in titles]
assert ['!Sample_characteristics_ch1']+['treatment: Ad libitum feeding']*4+['treatment: 48 hours fasting']*4 in metadata
d={}
duplicate=set()
for line in matrix:
    if line[0] in d: duplicate.add(line[0])
    d[line[0]]=np.array(line[1:],float)
for gene in duplicate: del d[gene]
print(len(duplicate))
pos=np.stack([x for x in d.values() if min(x)>0])
panel='Nptx1 Nptx2 Nptxr Arc Egr1 Fos Npas4 Gria4 Kcnc1 Pvalb Lrp1 Plat Wwox Slc7a11 Atp1a2 Slc1a2 Sirt3 Nampt Nmnat2 Sarm1 Slc6a8 Ckb Mpc1 Pgk1 Per2 Dbp Homer1 Syn1 Snap25 Syt1 Map2 Slc16a7 Slc16a1 Bdh1 Oxct1 Acat1 Slc2a1 Slc2a3 Pdk4 Gclm Gclc Gss'.split()
print(len(pos),len(d),set(panel)-set(d))
groups=np.arange(8)>=4
perms=np.stack([np.isin(np.arange(8),a) for a in itertools.combinations(range(8),4)])
rows=[]
for gene in panel:
    if gene not in d or d[gene].min()<=0:continue
    for ref in ['raw','scale']+(['Fos Arc Egr1','Syn1 Snap25 Syt1 Map2','Fos','Arc','Egr1'] if gene=='Nptx2' else []):
        def vector(keep):
            z=np.log2(d[gene][keep])
            if ref=='raw': return z
            if ref=='scale':
                m=np.log2(pos[:,keep])
                return z-np.median(m-m.mean(1,keepdims=True),axis=0)
            return z-np.stack([np.log2(d[g][keep]) for g in ref.split()]).mean(0)
        def delta(z,a):return z[a].mean()-z[~a].mean()
        z=vector(np.ones(8,bool))
        val=delta(z,groups)
        loo=[delta(vector(k),groups[k]) for k in ~np.eye(8,dtype=bool)]
        rows.append([gene,ref,2**z[:4].mean(),2**z[4:].mean(),2**val,2**min(loo),2**max(loo),sum(abs(delta(z,p))>=abs(val)-1e-10 for p in perms),len(perms)])
save(out/'cycle61_fast.tsv','gene ref fed fast ratio loo_min loo_max extreme assignments',rows)
