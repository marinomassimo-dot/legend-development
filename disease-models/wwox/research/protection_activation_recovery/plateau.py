"""Descriptive window means of Setzer et al. Figure 6. Run plateau.py SOURCE_ZIP OUT.
Source DOI 10.1038/s41467-022-33010-8, CC BY 4.0. No inference from interpolated samples.
"""
import csv
from statistics import mean
import zipfile,io,sys,hashlib
from pathlib import Path
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='68e0ed4c925e1cd1954247944642f3dd4213378b6c3108c4ed78d5eca930735e'
f=zipfile.ZipFile(src)
z=zipfile.ZipFile(io.BytesIO(f.read('zipped source data files/Fig 6 source data files.zip')))
import xml.etree.ElementTree as ET
book=zipfile.ZipFile(io.BytesIO(z.read('Fig 6 source data files/fig6b_ctx_thal_sus_vs_trans.xlsx')))
def xml(name):
 return ET.fromstring(book.read('xl/'+name+'.xml'))
strings=[''.join(e.itertext()) for e in xml('sharedStrings')] if 'xl/sharedStrings.xml' in book.namelist() else []
def rows(i):
 for line in xml('worksheets/sheet'+str(i)).find('{*}sheetData'):
  cells={}
  for c in line:
   v=c.findtext('{*}v')
   if v is not None:
    cells[c.get('r')]=strings[int(v)] if c.get('t')=='s' else float(v)
  yield cells

out=Path(sys.argv[2])
out.mkdir(exist_ok=True,parents=True)
tab=list(rows(1))
assert list(tab[0].values())==['time','thalamus_sustained','cortex_sustained','thalamus_transient','cortex_transient']
data=[[r[c+str(i)] for c in 'ABCDE'] for i,r in enumerate(tab[1:],2)]
assert len(data)==486 and all(a[0]<b[0] for a,b in zip(data,data[1:]))
with (out/'plateau.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('window start_s end_s samples thal_sustained thal_transient ctx_sustained ctx_transient thal_gap ctx_gap thal_minus_ctx_gap'.split())
 for label,start,stop in [('early',0,5),('late',12,20),('pre',-5,0),('late_a',12,16),('late_b',16,20)]:
  part=[r[1:] for r in data if start<=r[0]<stop]
  ts,cs,tt,ct=map(mean,zip(*part))
  w.writerow([label,start,stop,len(part),*map(lambda a:round(a,6),[ts,tt,cs,ct,ts-tt,cs-ct,ts-tt-cs+ct])])

