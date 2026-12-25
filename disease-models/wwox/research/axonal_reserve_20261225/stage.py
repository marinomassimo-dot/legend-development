"""Orthogonal public human references. Detection and library-level summaries only."""
from pathlib import Path
import csv
import gzip
import argparse
import hashlib
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
import numpy as np
from pv_transfer import save

D=Path(__file__).parent
GENES=('NPY GAD1 GAD2 SLC17A6 SLC17A7 POU3F4 GAD1-AS1 SLC32A1 SST PVALB '
       'WWOX NMNAT2 SARM1 SLC25A51 MCART1 SIRT3 MPC1 BRP44L NADK2 NADKD1 SLC6A8 CKB '
       'NMRK1 NAMPT NPY1R NPY2R PRDM16 PAX6 GSS SLC1A1 SLC7A11 NPTX2 GPHN KCNC1 '
       'MAP2 DCX SOX11 DLX2 LHX6 RELN SNAP25 SYN1 SYT1 MKI67 FOXG1').split()


def inputs(path):
    path.mkdir(exist_ok=True,parents=True)
    for line in (D/'stage.sha256').read_text().splitlines():
        target,name=line.split()
        accession=name.split('_')[0]
        dest=path/name
        if not dest.exists():
            u=f'https://ftp.ncbi.nlm.nih.gov/geo/series/{accession[:-3]}nnn/{accession}/suppl/{name}'
            with urllib.request.urlopen(u,timeout=240) as r:
                body=r.read()
            if hashlib.sha256(body).hexdigest()!=target:
                raise ValueError(f'Check release for {name}')
            dest.write_bytes(body)
        with dest.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=target:
                raise ValueError(name)


def read(path,age):
    suffix=f'_{age}_month_organoids.csv.gz'
    with gzip.open(path/('GSE118697_sample_barcode_metadata'+suffix),'rt')as f:
        meta={r['']:r for r in csv.DictReader(f)}
    with gzip.open(path/('GSE118697_UMI_count'+suffix),'rt')as f:
        labels=next(csv.reader(f))[1:]
        assert len(labels)==len(set(labels))==len(meta) and set(labels)==meta.keys()
        use=np.array([meta[b].get('strain',meta[b].get('strain_id'))=='H9' for b in labels])
        sample=np.array([meta[b]['sample_id'] for b in labels])[use]
        depth=np.zeros(len(sample),dtype=np.int64)
        genes={}
        for line in f:
            name,row=line.rstrip().split('",',1)
            name=name.strip('"')
            y=np.fromstring(row,dtype=float,sep=',')
            assert np.all(abs(y-np.rint(y)) < 1e-6),(name,y.min(),y.max())
            y=np.rint(y).astype(np.int32)
            assert len(y)==len(labels) and y.min()>=0
            x=y[use]
            depth+=x
            if name in GENES:
                assert name not in genes
                genes[name]=x
    assert len(set(sample))==2
    return genes,depth,sample


def contrast(path,out,reader=read,name="stage.tsv"):
    young,l1,s1=reader(path,1)
    old,l5,s5=reader(path,5)
    data={g:np.r_[young[g],old[g]] for g in GENES if g in young and g in old}
    size=np.r_[l1,l5]
    lib=np.r_[s1,s5]
    order=['1','2','18054X1','18091X1']
    assert set(s1)==set(order[:2]) and set(s5)==set(order[2:])
    arm=np.array([order.index(l) for l in lib])
    positive=lambda g:data[g]>0
    ga,gb=positive('GAD1'),positive('GAD2')
    cx=positive('SLC17A7')|positive('SLC17A6')
    base=[ga,gb,positive('SOX11')|positive('DCX'),positive('SNAP25'),positive('MAP2')]
    extra=[positive(g)for g in 'SST RELN LHX6 SLC32A1 DLX2'.split()]
    gates={'GAD':(ga|gb)&~cx,'VGLUT':cx&~(ga|gb)}
    rows=[]
    for label,gate in gates.items():
        a=np.flatnonzero(gate&(size>=1000))
        v=arm[a]
        for tag,k,flags in [('raw',1,[]),('depth',10,[]),('identity',10,base),('extended',10,base+extra)]:
            j=np.searchsorted(np.quantile(size[a],np.arange(1,k)/k),size[a],side='right')
            for flag in flags:
                j=2*j+flag[a]
            f=np.bincount(j*4+v,minlength=(j.max()+1)*4).reshape(-1,4)
            w=f.min(1)
            weights=w[j]/f[j,v] if tag!='raw' else np.ones(len(a))
            total=np.bincount(v,weights=weights)
            if tag!='raw':
                assert np.allclose(total,w.sum())
            for g,x in data.items():
                det=np.bincount(v,weights=weights*(x[a]>0))
                avg=np.bincount(v,weights=weights*x[a]*1e4/size[a])
                for i in range(4):
                    if total[i]:
                        rows.append([label,tag,g,i+1,1 if i<2 else 5,int(round(total[i])),det[i],det[i]/total[i],avg[i]/total[i]])
    save(out/name,'gate method gene library month support detected_weight fraction per_10000',rows)


def second(path,out):
    f,=[x for x in path.glob('GSE239855_*.xlsx')]
    rows=[]
    with zipfile.ZipFile(f)as z:
        strings=[''.join(x.itertext())for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        for _,r in ET.iterparse(z.open('xl/worksheets/sheet1.xml')):
            if not r.tag.endswith('}row'):
                continue
            row={c.get('r').rstrip('0123456789'):strings[int(c[0].text)] if c.get('t')=='s' else c[0].text for c in r if len(c)}
            if r.get('r')=='1':
                for i,col in enumerate('BCDEFGHIJKLM'):
                    assert row[col].startswith('W3_' if i%6<3 else 'X95_')
                    assert row[col].endswith('.raw' if i<6 else '.normalized')
            g=row.get('A')
            if g in GENES:
                x=np.array([float(row[c]) for c in 'BCDEFGHIJKLM']).reshape(2,2,3)
                w,k=x[1]
                ratios=[k.mean()/w.mean()] if w.mean()>0 else []
                for i in range(3):
                    a,b=np.delete(w,i),np.delete(k,i)
                    if a.mean()>0:
                        ratios.append(k.mean()/a.mean())
                    if w.mean()>0:
                        ratios.append(b.mean()/w.mean())
                stats=[ratios[0],min(ratios),max(ratios)] if len(ratios)==7 else ['NA']*3
                rows.append([g,int(r.get('r')),*x[0].sum(1).astype(int),w.mean(),k.mean(),*stats])
            r.clear()
    assert len(rows)==len(set(r[0]for r in rows)) and 'NPY' in {r[0]for r in rows}
    save(out/'pattern.tsv','gene row wt_count mutant_count wt_normalized mutant_normalized ratio omit_min omit_max',rows)


if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('inputs',type=Path)
    a.add_argument('output',type=Path)
    args=a.parse_args()
    inputs(args.inputs)
    second(args.inputs,args.output)
    contrast(args.inputs,args.output)
