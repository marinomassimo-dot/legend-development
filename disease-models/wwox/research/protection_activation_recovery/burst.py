"""Source data Figure 6. Heimburg et al., Nature Communications 2026."""
import re,zipfile,hashlib,sys
from pathlib import Path
from xml.etree import ElementTree as ET
import numpy as np

book='41467_2026_76581_MOESM9_ESM.xlsx'
digest='836031595e5a23c69d27a46242d69c4e148a6fb09fd8e191e38947ec80cbbd28'


def tables(cache):
    path=cache/book
    if not path.exists():
        from urllib.request import urlopen
        url='https://pmc-oa-opendata.s3.amazonaws.com/PMC13463074.1/'+book
        path.write_bytes(urlopen(url,timeout=50).read())
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
    with zipfile.ZipFile(path) as z:
        def xml(name):
            return ET.fromstring(z.read('xl/'+name+'.xml'))
        s=[''.join(t.itertext()) for t in xml('sharedStrings').findall('{*}si')] if 'xl/sharedStrings.xml' in z.namelist() else []
        out={}
        for i,k in enumerate(xml('workbook').findall('.//{*}sheet'),1):
            name=k.get('name')
            if not name.startswith('Figure 6'):continue
            data={}
            for c in xml('worksheets/sheet'+str(i)).findall('.//{*}c'):
                val=c.findtext('{*}v')
                if val:
                    data[c.get('r')]=s[int(val)] if c.get('t')=='s' else float(val)
            out[name]=data
        return out
from itertools import product,combinations
from statecell import save


def analyze(cache,out):
    d=tables(cache)
    f=d['Figure 6f']
    def block(row):
        return np.array([[f[col+str(i)] for col in 'CDEFGH'] for i in range(row,row+4)])
    assert all(f[col+'4']==f[col+'10']==f[col+'16'] for col in 'CDEFGH')
    z,ctrl,base=map(block,[5,11,17])
    rows=[]
    for title,y,x in [('Z944_DMSO',z,ctrl),('DMSO_pre',ctrl,base),('Z944_pre',z,base)]:
        change=(y-x).mean(0)
        loo=[np.delete(change,i).mean() for i in range(len(change))]
        vals=np.abs(np.array(list(product([-1,1],repeat=len(change))))@change)/len(change)
        rows.append([title,len(change),x.mean(),y.mean(),change.mean(),sum(change<0),
                     min(loo),max(loo),sum(vals>=abs(change.mean())-1e-10),len(vals)])
    save(out/'expert.tsv','condition mice reference test mean_diff lower omit_low omit_high tail total',rows)
    rows=[]
    for name,row,n in [('Figure 6d',17,5),('Figure 6g',16,4)]:
        t=d[name]
        y,x=[[t[col+str(r)] for col in 'CDEFG'[:n]] for r in (row,row+1)]
        group=np.array(y+x)
        def delta(q):
            return np.median(group[q])-np.median(np.delete(group,q))
        diffs=np.array([delta(list(q)) for q in combinations(range(n*2),n)])
        obs=np.median(y)-np.median(x)
        rows.append([name[-1],n,np.median(x),np.median(y),obs,int((np.subtract.outer(y,x)>0).sum()),n*n,
                     sum(abs(diffs)>=abs(obs)),len(diffs)])
    save(out/'learning.tsv','panel mice_per_group ref_median test_median difference test_higher pairs median_tail total',rows)


if __name__=='__main__':
    analyze(*map(Path,sys.argv[1:]))
