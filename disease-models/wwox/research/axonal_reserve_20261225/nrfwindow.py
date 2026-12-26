"""Small public human developmental references and WWOX transfer, retaining assay separation."""
import argparse
import csv
import gzip
import hashlib
from pathlib import Path
import tempfile
import numpy as np
from pv_transfer import save
import redox_fork
import h9
import stage

PANEL=('NFE2L2 KEAP1 NQO1 HMOX1 SRXN1 GCLC GCLM GSS GSR PGD ME1 IDH1 SLC7A11 SLC1A2 SLC1A3 '
       'SLC2A1 SLC2A3 SLC23A2 TTPA GPX4 SLC16A1 LDHA LDHB WWOX TXNRD1 G6PD').split()


def spheroids(cache,out):
    info=[]
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        sha,name=line.split()
        path=cache/name
        assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
        if not name.startswith('GSM'):continue
        gsm,source,kind,_,day=name.split('.')[0].split('_')
        with gzip.open(path,'rt') as f:
            reader=csv.reader(f)
            assert next(reader)==['Gene','FPKM']
            data={}
            for g,v in reader:
                if g in PANEL:
                    assert g not in data
                    data[g]=float(v)
        info.append((source,kind,int(day.rstrip('b')),data))
    assert len(info)==22
    def select(group,kind,lo,hi):
        return [r for source,k,d,r in info if (not group or group==source) and k==kind and lo<=d<=hi]
    rows=[]
    for name,a,b in [
        ('line1_early_Hepa_vs_Thy1',select('2242-1','Hepa',90,110),select('2242-1','Thy1',90,110)),
        ('line1_mid_Hepa_vs_Thy1',select('2242-1','Hepa',150,180),select('2242-1','Thy1',150,180)),
        ('line1_later_Hepa_vs_Thy1',select('2242-1','Hepa',220,300),select('2242-1','Thy1',220,300)),
        ('line1_Hepa_late_vs_early',select('2242-1','Hepa',250,500),select('2242-1','Hepa',80,150)),
        ('all_Hepa_late_vs_early',select(None,'Hepa',250,500),select(None,'Hepa',80,150)),
        ('all_Hepa_vs_Thy1',select(None,'Hepa',80,500),select(None,'Thy1',80,500))]:
        for g in PANEL:
            if not all(g in r for r in a+b):continue
            u,v=([r[g] for r in s] for s in (a,b))
            i,j=np.median(u),np.median(v)
            rows.append([name,g,len(a),len(b),i,j,min(u),max(u),min(v),max(v),i/j if j>.1 and i>.1 else 'NA'])
    save(out/'nrfwindow_glia.tsv','comparison gene n_A n_B median_A median_B min_A max_A min_B max_B A_over_B',rows)


def transfer(age,out):
    def read(path):
        with path.open() as f:
            return list(csv.DictReader(f,delimiter='\t'))
    old=stage.GENES,h9.GENES,redox_fork.PANEL
    try:
        stage.GENES=h9.GENES=sorted(set(stage.GENES+PANEL))
        with tempfile.TemporaryDirectory() as tmp:
            t=Path(tmp)
            stage.contrast(age,t,h9.read,'age.tsv')
            a=read(t/'age.tsv')
            obs=[]
            for gate in ('GAD','VGLUT'):
                for measure in ['raw','depth','identity','extended']:
                    for g in PANEL:
                        sub=[r for r in a if r['gene']==g and r['gate']==gate and r['method']==measure]
                        if not sub:continue
                        assert [int(r['library']) for r in sub]==[1,2,3,4]
                        v=np.array([float(r['per_10000']) for r in sub])
                        h=np.array([float(r['detected_weight']) for r in sub])
                        obs.append([gate,measure,g,*[r['support'] for r in sub],*h,*v,
                                    sum(v[:2])/sum(v[2:]) if sum(v[2:]) else 'NA'])
            save(out/'nrfwindow_h9.tsv','gate method gene n1 n2 n3 n4 detect1 detect2 detect3 detect4 early1 early2 late1 late2 early_over_late',obs)
            redox_fork.PANEL=PANEL
            redox_fork.line(t)
            redox_fork.mouse(t)
            rows=[]
            for r in read(t/'redox_fork_line.tsv'):
                if r['denominator'] in ('CPM','syn'):
                    rows.append(['GSE156243','bulk',r['denominator'],r['gene'],r['fold'],r['omit_min'],r['omit_max'],'NA','NA'])
            for r in read(t/'redox_fork_mouse.tsv'):
                rows.append(['GSE158684',r['class'],r['mode'],r['gene'],r['fold'],'NA','NA',r['ctrl_UMI_support'],r['ko_UMI_support']])
            save(out/'nrfwindow_transfer.tsv','source class method gene fold min max ctrl_umi ko_umi',rows)
    finally:
        stage.GENES,h9.GENES,redox_fork.PANEL=old


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('age',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    spheroids(args.cache,args.out)
    transfer(args.age,args.out)
