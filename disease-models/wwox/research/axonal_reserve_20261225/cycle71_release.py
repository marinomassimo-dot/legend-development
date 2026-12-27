"""Public aggregate contrast. Arguments are local Fig 5 data workbook and existing destination.
https://pmc-oa-opendata.s3.amazonaws.com/PMC10735228.1/elife-89317-fig5-data1.xlsx
"""
import sys,hashlib,zipfile
from pathlib import Path
import numpy as np
from xml.etree import ElementTree as ET
from pv_transfer import save
p,out=map(Path,sys.argv[1:])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='5e9f784da20a4c010a47c17415f6b74271181fd24c7abf4f5e54c00504b88543'
rows=[]
with zipfile.ZipFile(p) as z:
    for j in range(1,7):
        doc=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%j))
        a=np.array([[float(v.text) for v in r.findall('.//{*}v')] for r in doc.findall('.//{*}row')[1:] if r.findall('.//{*}v')])
        assert a.shape==((7 if j<=3 else 5),6)
        k=0 if j<=3 else 1
        b=a[:,k+1]-a[:,k]
        c=a[:,k+4]-a[:,k+3]
        delta=[c.mean()-np.delete(b,i).mean() for i in range(len(b))]+[np.delete(c,i).mean()-b.mean() for i in range(len(c))]
        rows.append(['BCDEFG'[j-1],['Glu','GABA','Cr'][(j-1)%3],'evoked_minus_basal' if j<=3 else 'calcium_increment',len(b),b.mean(),c.mean(),c.mean()-b.mean(),min(delta),max(delta)])
save(out/'cycle71_release.tsv','panel analyte contrast n_each wt loss loss_minus_wt omit_low omit_high',rows)
