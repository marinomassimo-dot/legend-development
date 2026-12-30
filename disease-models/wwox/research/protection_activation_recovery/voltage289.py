"""Partial check of published activation curve data. Public aggregate results only.
Run voltage289.py CACHE OUT with openpyxl, scipy and numpy. Input is a static .xlsx.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.special import expit
import sys,hashlib,urllib.request,openpyxl
from interaction249 import dump
SRC='https://pmc-oa-opendata.s3.amazonaws.com/PMC12669647.1/41467_2025_65852_MOESM6_ESM.xlsx'
HASH='bcf3d1556cbb5d6c7771329d79ff084dfe3f551d02355823e850f35f0cf1f95c'
def fit(v,c,method):
    ok=np.isfinite(v)&np.isfinite(c)
    v,y=v[ok],c[ok]
    assert len(v)>=6 and v.min()<v.max()and np.ptp(y)>0
    y=(y-y.min())/np.ptp(y)
    if method=='range':
        f=lambda t:expit((t[0]-v)/t[1])-y
        par=[v[np.argmin(abs(y-.5))],8];bounds=([min(v),1],[max(v),50])
    else:
        f=lambda t:t[2]+t[3]*expit((t[0]-v)/t[1])-y
        par=[v[np.argmin(abs(y-.5))],8,0,1];bounds=([min(v),1,-1,.1],[max(v),50,1,3])
    q=least_squares(f,par,bounds=bounds,max_nfev=2000)
    assert q.success
    return q.x[0],max(abs(q.active_mask)),np.mean(q.fun**2)**.5
def main(cache,out):
    fname=cache/'nb41467_2025_65852_MOESM6_ESM.xlsx'
    if not fname.exists():
        cache.mkdir(parents=True,exist_ok=True)
        urllib.request.urlretrieve(SRC,fname)
    assert hashlib.sha256(fname.read_bytes()).hexdigest()==HASH
    wb=openpyxl.load_workbook(fname,read_only=True,data_only=True)
    s=np.array(list(wb['Suppl. Fig. 4.'].values))
    # Row and column numbers as shown in the spreadsheet, starting at 1.
    info=[('rbHCN4',2,10,26,27,35,37,51,54,9,15,6.8),
          ('hHCN1',14,24,18,19,23,25,28,32,5,4,8.4),
          ('mHCN2',28,37,15,16,20,22,26,30,5,5,1.3)]
    result=[]
    for label,lo,hi,col,a,b,c,d,point,nc,nt,published in info:
        def array(L,H):
            v=s[lo-1:hi,L-1:H].copy()
            v[v=='--']=None
            return v.astype(float)
        v=array(col,col).ravel()
        arms=[array(a,b),array(c,d)]
        for mode in ['listed','range','floating','floating_distinct','floating_rounded']:
            estimates=[];counts=[];res=[];pinned=0
            for j,X in enumerate(arms):
                unique=[];use=[]
                for i,y in enumerate(X.T):
                    if any(np.array_equal(yy,y,equal_nan=True)for yy in unique):continue
                    unique.append(y);use.append(i)
                counts.append(X.shape[1]-len(use))
                if mode=='listed':
                    z=array(point+j,point+j).ravel();z=z[np.isfinite(z)]
                else:
                    xx=X[:,use]if mode=='floating_distinct' else X
                    volts=np.round(v/5)*5 if mode=='floating_rounded'else v
                    fits=[fit(volts,y,mode) for y in xx.T]
                    z=np.array([v[0]for v in fits])
                    pinned+=sum(q[1] for q in fits);res.extend(q[2]for q in fits)
                estimates.append(z)
            x,y=estimates
            result.append([label,mode,nc,nt,published,len(x),len(y),x.mean(),y.mean(),y.mean()-x.mean(),
                           *counts,pinned if res else 'NA',max(res)if res else 'NA'])
    dump(out/'voltage289.tsv','channel method published_n0 published_n1 published_shift n0 n1 V0 V1 shift duplicate_curves0 duplicate_curves1 constrained_fits max_rmse',result)
if __name__=='__main__':main(*map(Path,sys.argv[1:3]))
