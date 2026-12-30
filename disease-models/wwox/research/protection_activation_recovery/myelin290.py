"""Recheck published summaries and denominators from two papers on cortical PV cells.
Run myelin290.py CACHE OUT with Python 3 and numpy, scipy, BeautifulSoup + lxml, openpyxl.
"""
from pathlib import Path
import sys,hashlib,urllib.request
import numpy as np
from bs4 import BeautifulSoup
import openpyxl
from scipy.stats import chi2_contingency,fisher_exact,mannwhitneyu,pearsonr
from interaction249 import dump
def target(cache,name,url):
    p=cache/name
    if not p.exists():p.write_bytes(urllib.request.urlopen(url,timeout=60).read())
    return p
def core(book,out):
    base=np.array([r[2:4] for r in list(book['Fig. 3c'].values)[2:4]],int)
    assert np.array_equal(base,[[14,11],[29,49]])
    checks=[]
    for mode,c in [('label',base),('total',np.array([base[0],base[1]-base[0]]))]:
        a,b=c[0]/c.sum(axis=0)
        checks.append([mode,c.sum(),a,b,b-a,chi2_contingency(c,correction=False).pvalue,fisher_exact(c).pvalue])
    dump(out/'denom290.tsv','meaning pairs control exposed delta Pearson_p Fisher_p',checks)
    res=[]
    for nm in ['3e','3f','3g','3h']:
        z=list(book['Fig. '+nm].values)
        if nm=='3h':
            c=np.array([r[2:8] for r in z[1:6]],float)
            d=np.array([r[10:14]for r in z[1:6]],float)
            sets=[(nm+'_'+str(i+1),x,y)for i,(x,y)in enumerate(zip(c,d))]
        else:sets=[(nm,*[np.array([r[j]for r in z[2:]if r[j]!=None],float)for j in [1,2]])]
        for k,a,b in sets:
            assert np.isfinite(np.r_[a,b]).all()
            u=mannwhitneyu(a,b,method='auto')
            delta=np.array([np.delete(b,j).mean()-a.mean()for j in range(len(b))]+[b.mean()-np.delete(a,i).mean()for i in range(len(a))])
            res.append([k,len(a),len(b),a.mean(),b.mean(),np.median(a),np.median(b),b.mean()-a.mean(),delta.min(),delta.max(),u.statistic,u.pvalue])
    dump(out/'pair290.tsv','panel n_control n_exposed mean_control mean_exposed median_control median_exposed mean_difference omit_low omit_high U descriptive_p',res)
def scatter(page,out):
    tables=BeautifulSoup(page.read_bytes(),'lxml').select('article table')
    def data(table):
        return [[' '.join(c.text.split())for c in row.select('td')]for row in table.select('tr')[1:]]
    q=data(tables[2]);v=data(tables[3]);assert len(q)==len(v)==14
    assert all(x[0].rstrip('*')==y[0].rstrip('*')and x[7]==y[7] for x,y in zip(q,v))
    keep=[j for j,y in enumerate(v)if y[-1]!='n.a.']
    pyr=np.array([q[i][5]=='Pyramidal'for i in keep])
    lat,l,m,speed=np.array([v[i][-4:]for i in keep],float).T
    assert np.all(abs(l/(lat-.25)*.001-speed)<.006)
    report=[]
    intact=np.array([v[i][0].rstrip('*')!='MK180814'for i in keep]);assert intact.sum()==12
    for name,mask in [('including_tentative',np.ones(len(lat),bool)),('reported',intact),('pyramidal',pyr)]:
        for lag in (0,.15,.25,.30):
            # Estimates only. One common delay or direct latency, no pair-specific calibration.
            x=m[mask];y=l[mask]/(lat[mask]-lag)
            path=l[mask];cov=np.stack([np.ones(len(x)),path],1)
            def resid(z):return z-cov @ np.linalg.lstsq(cov,z,rcond=None)[0]
            for label,u,w in [('velocity',x,y),('length_residual',resid(x),resid(y)),('fraction',x/path,y),('observed_latency',x,lat[mask])]:
                r=pearsonr(u,w);omit=[]
                for i in range(len(x)):
                    ii=np.arange(len(x))!=i
                    if label=='length_residual':
                        cc=cov[ii]
                        def re(z):return z[ii]-cc @ np.linalg.lstsq(cc,z[ii],rcond=None)[0]
                        a,b=re(x),re(y)
                    else:a,b=u[ii],w[ii]
                    omit.append(np.corrcoef(a,b)[0,1])
                report.append([name,len(x),lag,label,r.statistic,r.statistic**2,r.pvalue if label!='length_residual'else np.nan,min(omit),max(omit)])
    dump(out/'myelin290.tsv','subset n assumed_ms compare r r_squared simple_p omit_low omit_high',report)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    x=target(cache,'73827.xlsx','https://pmc-oa-opendata.s3.amazonaws.com/PMC8887893.1/elife-73827-data1.xlsx')
    assert hashlib.sha256(x.read_bytes()).hexdigest()=='ba082f83cf1b12749b34f7ef2dff7a98c813fc56e25f2e10f7ab4023d0874097'
    core(openpyxl.load_workbook(x,data_only=True),out)
    scatter(target(cache,'PMC8196249.html','https://pmc.ncbi.nlm.nih.gov/articles/PMC8196249/'),out)
