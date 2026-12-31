"""Recompute source group means and unpaired differences of increments from two regional
diameter endpoints and a separate learning paradigm. Input public source ZIP. No pooling."""
from zipfile import ZipFile
from pathlib import Path
import numpy as np
import xlrd
import hashlib,sys,csv,re,itertools
from scipy.stats import t
from location369 import save

def run(src,out):
    assert hashlib.sha256(src.read_bytes()).hexdigest()=='f050bfe91c42d7ec69aa33c29c7521360e7479472ecad6853ec281a972302317'
    with ZipFile(src) as f:
        book=xlrd.open_workbook(file_contents=f.read('Source Data.xls'))
    def values(label,cols):
        tab,=[p for p in book.sheets() if re.match('^Fig[. ]+'+label+',',p.name)]
        return [np.array([a for a in tab.col_values(j)[1:] if isinstance(a,float)])for j in cols]
    d={k:values(k,[0,1,3,4]) for k in ('9d','9h','9e','9i','10h','10i')}
    for panel,left,right in [('9d','9b','9c'),('9h','9f','9g')]:
        for first,second in zip(d[panel],values(left,[1,6])+values(right,[1,6]),strict=True):
            assert np.array_equal(first,second)
    assert np.array_equal(d['9d'][3],d['9h'][3])
    assert np.array_equal(d['9e'][2],d['10i'][2])
    rows=[]
    def delta(groups):
        return np.mean(groups[1])-np.mean(groups[0])-np.mean(groups[3])+np.mean(groups[2])
    for key,g in d.items():
        means=np.array([v.mean()for v in g])
        n=np.array(list(map(len,g)))
        var=np.array([v.var(ddof=1) for v in g])/n
        df=var.sum()**2 / ((var**2)/(n-1)).sum()
        margin=t.ppf(.975,df)*np.sqrt(var.sum())
        effect=delta(g)
        drop=[delta([np.delete(a,i) if q==j else a for q,a in enumerate(g)])for j,v in enumerate(g)for i in range(len(v))]
        rows.append([key,'um'if key in ('9d','9h','10h') else 'pp',*n,
                     *[round(float(k),6)for k in [*means,*(means[1::2]-means[::2]),effect,df,effect-margin,effect+margin,min(drop),max(drop)]]])
    save(out/'vessel371.tsv','figure unit wt0_n wt1_n cond0_n cond1_n wt0 wt1 cond0 cond1 change_wt change_cond difference df lo95 hi95 leave1_low leave1_high',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
