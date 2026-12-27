"""Public references of glial development, projected only for probe selection. Aggregate outputs."""
import csv, gzip, hashlib, sys, re
from collections import Counter
import numpy as np
from pathlib import Path
from pv_transfer import save
import stage
cache,zfile,out,age=map(Path,sys.argv[1:5])
# https://ftp.ncbi.nlm.nih.gov/geo/series/GSE73nnn/GSE73721/suppl/GSE73721_Human_and_mouse_table.csv.gz
assert hashlib.sha256(zfile.read_bytes()).hexdigest()=='140f376a5162b4d739a0e4224ce5757e7399b24fb2fce1c5f9bf0eb438d2fcef'
with gzip.open(zfile,'rt',encoding='latin-1',newline='') as f:
    tab=csv.reader(f)
    h=[v.strip() for v in next(tab)[1:]]
    zdata=[(l[0].upper(),l[1:]) for l in tab if l]
names=Counter(k for k,v in zdata)
z={}
for k,v in zdata:
    if names[k]>1:continue
    try:z[k]=np.array(v,dtype=float)
    except ValueError:continue
zidx=[[i for i,s in enumerate(h) if re.search(p,s)] for p in [r'^Fetal ctx',r'yo ctx( [12])? astro$',r'ctx neuron$',r'ctx.*oligo$',r'ctx myeloid$',r'ctx endo$']]
assert list(map(len,zidx))==[6,12,1,5,3,2]
s={}
for line in Path(__file__).with_name('nrfwindow.sha256').read_text().splitlines():
    sha,name=line.split()
    assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==sha
    if not name.startswith('GSM'):continue
    gsm,src,tag,_,day=name.split('.')[0].split('_')
    with gzip.open(cache/name,'rt') as f:
        reader=csv.reader(f)
        assert next(reader)==['Gene','FPKM']
        pairs=[(g.upper(),float(v)) for g,v in reader]
    freq=Counter(g for g,v in pairs)
    s[gsm]=(src,tag,int(day.rstrip('b')),{g:v for g,v in pairs if freq[g]==1})
def select(line,lo,hi):
    return [k for k,(src,tag,day,data) in s.items() if tag=='Hepa' and lo<=day<=hi and (not line or src==line)]
sel=[select(src,lo,hi) for src in [None,'2242-1'] for lo,hi in [(80,150),(250,500)]]
focus='P2RX7 P2RX4 PANX1 ABCC1 SLC7A11 TXNRD1 GSR GCLM GCLC GPX1 ADORA1 ENTPD1 NT5E ADK ADA SLC29A1 SLC29A2 SLC1A2 GJA1 ATP1A2 HEPACAM AIF1 C1QA P2RY12 CX3CR1 TMEM119'.split()
rows=[]
for g in focus:
    zv=[np.median(z[g][ix]) if g in z else 'NA' for ix in zidx]
    sv=[np.median([s[k][-1][g] for k in ks]) if all(g in s[k][-1] for k in ks) else 'NA' for ks in sel]
    rows.append([g]+zv+sv)
save(out/'cycle91_primary.tsv','gene fetal postnatal neuron oligo myeloid endo early late same_early same_late',rows)
for line in Path(stage.__file__).with_name('stage.sha256').read_text().splitlines():
    sha,name=line.split()
    if '_5_month_' in name:
        assert hashlib.sha256((age/name).read_bytes()).hexdigest()==sha
with gzip.open(age/'GSE118697_sample_barcode_metadata_5_month_organoids.csv.gz','rt') as f:
    meta={r['']:r for r in csv.DictReader(f)}
with gzip.open(age/'GSE118697_UMI_count_5_month_organoids.csv.gz','rt') as f:
    labels=next(csv.reader(f))[1:]
    cl=np.array([meta[b]['cluster_name'] for b in labels if meta[b]['strain_id']=='H9'])
stage.GENES=focus
x,d,lib=stage.read(age,5)
assert len(d)==len(cl)
rows=[]
for sample in sorted(set(lib)):
    for label in ['all',*sorted(set(cl))]:
        use=(lib==sample)&((cl==label) if label!='all' else True)
        if not use.any():continue
        for g in focus:
            vals=['NA']*4
            if g in x:
                y=x[g][use]
                vals=[sum(y>0),y.sum(),1e6*y.sum()/d[use].sum(),1e6*np.mean(y/d[use])]
            rows.append([sample,label,g,int(use.sum()),d[use].sum(),*vals])
save(out/'cycle91_organoids.tsv','sample cluster gene cells depth detected UMIs pooled_CPM mean_cell_CPM',rows)
