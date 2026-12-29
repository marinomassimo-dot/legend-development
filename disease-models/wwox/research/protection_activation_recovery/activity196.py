"""Reanalysis of the original public Fig 3C supplement. No dose-response interpolation."""
import sys,hashlib
import numpy as np
from pathlib import Path
from iso181 import write_table
from itertools import product
from zipfile import ZipFile
from xml.etree import ElementTree as E
def table(path):
    with ZipFile(path) as z:
        sheets=[m.get('name')for m in E.fromstring(z.read('xl/workbook.xml')).iter() if m.tag.endswith('}sheet')]
        assert sheets[6]=='Fig 3C'
        ss=[''.join(k.itertext())for k in E.fromstring(z.read('xl/sharedStrings.xml'))]
        raw=E.fromstring(z.read('xl/worksheets/sheet7.xml'))
        cells={}
        for c in raw.findall('.//{*}c'):
            v=c.findtext('{*}v')
            if v is not None:cells[c.get('r')]=ss[int(v)] if c.get('t')=='s' else v
        return cells
def run(d,out):
    p=d/'s014.xlsx'
    if not p.exists():
        import requests
        url='https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.2005651.s014'
        r=requests.get(url,timeout=25)
        r.raise_for_status()
        assert len(r.content)<3000000
        p.write_bytes(r.content)
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='906642d9ed7c697333570d141cd654d6b5a27c4b42bc078d575bc6198860bf4c'
    d=table(p)
    assert d['B1']=='1 mM Calcium' and d['F1']=='0 mM Calcium'
    x=np.array([[float(d[c+str(i)]) for c in 'ABCDEFGHI']for i in range(2,13)])
    s=x[:,0]
    assert s[0]==0 and s[-1]==900 and (np.diff(s)>0).all()
    z=x[:,1:]-x[0,1:]
    def calc(v):
        a,b=v[:4],v[4:]
        ratio=a.mean()/b.mean()
        omit=[np.delete(a,i).mean()/np.delete(b,j).mean() for i,j in product(range(4),repeat=2)]
        return [a.mean(),b.mean(),ratio,min(omit),max(omit),min(a)-max(b)]
    tables=[]
    for i in range(1,len(x)):
        v=z[i]
        tables.append(['increment',s[i],*calc(v)])
        tables.append(['raw',s[i],*calc(x[i,1:])])
    tables.append(['area',s[-1],*calc(np.trapezoid(z,s,axis=0))])
    tables.append(['early_slope',s[3],*calc(np.polyfit(s[:4],z[:4],1)[0])])
    write_table(out/'activity196.tsv','statistic seconds added no_added ratio omit_min omit_max worst_gap',
      [[r[0],int(r[1]),*[round(y,6)for y in r[2:]]]for r in tables])
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
