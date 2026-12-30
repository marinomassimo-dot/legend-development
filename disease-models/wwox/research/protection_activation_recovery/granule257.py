"""Sorted mouse RNA, GSE74985. Run python3 granule257.py SOURCE_DIR OUT from root.
Use the public GSE74985 mergedCount and genes.read_group_tracking gz files as named.
Symbols via stable ID using the same P17 GSE158684 features files as in pooled256.py.
"""
from pathlib import Path
import numpy as np
from collections import defaultdict
import csv,gzip,sys,hashlib
from pooled256 import inputs,dump
PINS={'mergedCount.txt':'fc092d3ecf4f556b538cf54aeace8fea27e21f186565c3c060cb0689413250db',
      'genes.read_group_tracking.txt':'9151963bd0feee94579277f7d2a3422bea3d03a78fc9e776cd88d7d988e29115'}
GENES=('SLC4A4 SLC4A7 SLC4A8 SLC4A10 SLC9A1 PROX1 C1QL2 CALB1 DCX SOX11 WFS1 RBFOX3 CAMK2A '
       'WWOX GCLC GCLM GSS GSR SLC7A11 HCN1 HCN2 KCNQ2 KCNQ3 KCNJ11 ABCC8 ATP1A3 '
       'AQP4 ALDH1L1 SLC1A3 HEPACAM GLUL ALDOC ATP1A2 SLC1A2 SLC6A11 ALDH7A1 FGFR3 GJA1 '
       'GJB6 KCNJ10 SLC16A7 MPC1 SIRT3').split()
LABELS=['dg_d','dg_v','ca4','ca3_d','ca3_v','ca2','ca1_d','ca1_v']
def inputfile(src,s):
    p=src/('GSE74985_'+s+'.gz')
    assert hashlib.sha256(p.read_bytes()).hexdigest()==PINS[s]
    return gzip.open(p,'rt')
def run(src,o):
    feature=next(p for p in inputs() if '_ctrl_filtered_features' in p.name)
    mp={}
    for s in gzip.open(feature,'rt'):
        sid,name=s.split()[:2];name=name.upper()
        if name in GENES:
            assert name not in mp
            mp[name]=sid
    assert len(mp)==len(GENES)
    count={};den=np.zeros(24)
    with inputfile(src,'mergedCount.txt')as f:
        rows=csv.reader(f,delimiter='\t')
        header=next(rows)
        assert header[1:]==[name+'_'+str(i)for name in LABELS for i in [1,2,3]]
        for row in rows:
            x=np.asarray(row[1:],float);den+=x
            if row[0] in mp.values():
                assert row[0]not in count
                count[row[0]]=x
    fk=defaultdict(list)
    with inputfile(src,'genes.read_group_tracking.txt')as f:
        for row in csv.DictReader(f,delimiter='\t'):
            t=row['tracking_id'];g=row['condition']
            if t not in mp.values():continue
            fk[t,g].append((float(row['FPKM']),row['status']=='OK'))
    rows=[];rat=[];missing=[]
    for gene,sid in mp.items():
        if sid not in count:
            missing.append([gene,sid,'merged']);continue
        obs=count[sid]
        if not all(len(fk[sid,g])==3 for g in LABELS):missing.append([gene,sid,'fpkm_coverage']);continue
        values={'CPM':1e6*obs/den}
        values['FPKM']=np.array([a for g in LABELS for a,_ in fk[sid,g]])
        valid=np.array([v for g in LABELS for _,v in fk[sid,g]])
        for i,g in enumerate(LABELS):
            k=slice(i*3,i*3+3);z=values['CPM'][k];ff=values['FPKM'][k]
            rows.append([gene,sid,g,obs[k].sum(),den[k].sum(),min(z),z.mean(),max(z),
                         sum(valid[k]),min(ff),ff.mean(),max(ff)])
        for k,w in values.items():
            for i,g in enumerate(LABELS[:2]):
                x=w[i*3:i*3+3];y=w[6:]
                if min(x)<=0 or y.mean()<=0:continue
                div=x.mean()/y.mean()
                loo=[(x.sum()-u)/(len(x)-1)/y.mean() for u in x]
                loo.extend(x.mean()*(len(y)-1)/(y.sum()-v)for v in y if y.sum()>v)
                near=y.reshape(-1,3).mean(1)
                rat.append([gene,k,g,div,min(loo),max(loo),LABELS[2+int(near.argmax())],
                            x.mean()/near.max(),min(x)/max(y)])
    dump(o/'sorted257.tsv','gene id population reads library_total min_CPM mean_CPM max_CPM FPKM_OK min_FPKM mean_FPKM max_FPKM',rows)
    dump(o/'contrast257.tsv','gene measure granule over_other_mean omit_min omit_max highest_other over_highest_mean min_over_other_max',rat)
    dump(o/'unmatched257.tsv','gene id reason',missing)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
