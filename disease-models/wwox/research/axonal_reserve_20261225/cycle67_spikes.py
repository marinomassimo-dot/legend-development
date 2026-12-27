"""Public group summary only. Bian et al., Fig 7 source data 1, sheets F and G.
Use a local copy of https://pmc-oa-opendata.s3.amazonaws.com/PMC10735228.1/elife-89317-fig7-data1.xlsx
Arguments: workbook and output directory.
"""
from pathlib import Path
import numpy as np
import sys,zipfile,hashlib
import xml.etree.ElementTree as ET
from pv_transfer import save
p,out=map(Path,sys.argv[1:])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='124a3ea1e9f076d44b0b12fdd86d70c72daeeebd125f5a119549239e97acae98'
with zipfile.ZipFile(p) as book:
    assert [s.get('name') for s in ET.fromstring(book.read('xl/workbook.xml')).findall('.//{*}sheet')][1:3]==['F','G']
    arrays=[]
    for j,n in [(2,16),(3,35)]:
        rows=ET.fromstring(book.read(f'xl/worksheets/sheet{j}.xml')).findall('.//{*}row')
        a=np.array([[float(c.findtext('{*}v')) for c in r.findall('{*}c') if c.findtext('{*}v') is not None] for r in rows[2:]])
        assert a.shape==(21,1+3*n)
        if j==2:current=a[:,0]
        assert np.array_equal(a[:,0],current)
        arrays.append(a[:,1:].reshape(21,3,n))
rows=[]
for tag,v in [('all',np.concatenate(arrays,axis=2)),('F',arrays[0]),('G',arrays[1])]:
    for level,y in [*zip(current,v),('sum',v.sum(0))]:
        a,b,c=y
        ch=b-a
        rows.append([tag,level,len(a),*y.sum(1),sum(ch<0),sum(ch==0),sum(ch>0),np.median(ch),np.mean(ch),np.mean(b-(a+c)/2)])
save(out/'cycle67_spikes.tsv','sheet pA cells control creatine wash lower equal higher median_change mean_change mean_vs_flanks',rows)
