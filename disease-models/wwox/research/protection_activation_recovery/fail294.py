"""Public Scn8a comparison. Run fail294.py CACHE OUT with the source file from sodium293.py."""
import itertools,sys
from pathlib import Path
import numpy as np
from interaction249 import dump
from sodium293 import get
import openpyxl

def weights(n,m):
    # All positive pair counts adding to n across m animals.
    a=set()
    for cuts in itertools.combinations(range(1,n),m-1):
        sizes=np.diff([0,*cuts,n])
        a.add(tuple(sorted(k for s in sizes for k in [1/(m*s)]*s)))
    return np.array(sorted(a))

def limits(terms,mice):
    n=len(terms[0][1]);w=weights(n,mice)
    assert all(len(v)==n for _,v in terms)
    z=sum(a*x.mean()for a,x in terms)
    # Unknown pair-to-mouse assignment and no guaranteed pairing across endpoints.
    extremes=sum(np.sort(a*v)for a,v in terms)
    upper=(w@extremes).max();lower=(w@extremes[::-1]).min()
    assert lower-1e-8<=z<=upper+1e-8
    return np.array([z,lower,upper])
def run(cache,out):
    curves=get(cache,'pv')('6G-L')
    book=openpyxl.load_workbook(cache/'pv293.xlsx',read_only=True,data_only=True)
    t=np.array(list(book['Table 3'].values),object)
    assert t.shape==(13,48)and t[1,9]=='1 Hz'
    def col(start,k):
        v=t[3:,start+k].astype(float)
        return v[np.isfinite(v)]
    rec=[]
    for i,hz in enumerate([5,10,20,40,80,120]):
        j=12+6*i
        assert t[0,j].replace(' ','')==str(hz)+'Hz'and t[1,j+3]=='Last'
        groups=[]
        for k,m in enumerate([3,5,5]):
            overall=col(j,k);last=col(j+3,k);slow=col(9,k)
            v=curves[2+7*i:9+7*i,1+k].astype(float)
            assert len(slow)==[4,7,6][k]and np.allclose(v[np.isfinite(v)],overall)
            tests={'overall':[(1,overall)],'last':[(1,last)],'single':[(1,slow)],'over_single':[(1,overall),(-1,slow)],'last_over_single':[(1,last),(-1,slow)]}
            if hz>=80:
                n={80:20,120:30}[hz]
                tests.update(earlier=[(n/(n-1),overall),(-1/(n-1),last)],extra_last=[(n/(n-1),last),(-n/(n-1),overall)])
            groups.append({tag:limits(v,m)for tag,v in tests.items()})
        for i1,key in enumerate(['global_D','PV_W'],1):
            for tag,x in groups[0].items():
                y=groups[i1][tag]
                rec.append([key,hz,tag,*x,*y,y[0]-x[0],y[1]-x[2],y[2]-x[1]])
    dump(out/'fail294.tsv','group Hz assessment C_mean C_low C_high G_mean G_low G_high contrast low high',rec)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
