"""Public mouse channel comparisons. Run sodium293.py CACHE OUT with Python, openpyxl, scipy and numpy."""
import sys,hashlib,urllib.request
from pathlib import Path
import numpy as np
from scipy.optimize import curve_fit
from interaction249 import dump
import openpyxl
files={
'pv':('11529981','jciinsight-9-181005-s114.xlsx','5fde6e78b611102c871359a220e51b05d74186897ab100671a8df5ff657ff671'),
'pw':('11696184','41467_2024_55554_MOESM4_ESM.xlsx','f94dac2bfe792be73242e332fb043aac850aea603e6ce44870a8e054a440739f')}
def get(folder,key):
    pmc,name,h=files[key];path=folder/(key+'293.xlsx')
    if not path.exists():path.write_bytes(urllib.request.urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC'+pmc+'.1/'+name,timeout=60).read())
    assert hashlib.sha256(path.read_bytes()).hexdigest()==h
    book=openpyxl.load_workbook(path,data_only=True,read_only=True)
    return lambda k:np.array(list(book['Figure '+k].values),object)
def diff(y,x):
    return [*list(np.delete(y,i).mean()-x.mean() for i in range(len(y))),*list(y.mean()-np.delete(x,i).mean() for i in range(len(x)))]
def summary(k,label,unit,x,y):
    x=np.array(x,float);y=np.array(y,float)
    x=x[np.isfinite(x)];y=y[np.isfinite(y)]
    assert min(len(x),len(y))>=3
    d=diff(y,x)
    return [k,label,unit,len(x),len(y),x.mean(),y.mean(),y.mean()-x.mean(),min(d),max(d),np.median(x),np.median(y)]
def boltz(v,a,b,mid,k):return a+(b-a)/(1+np.exp((v-mid)/k))
def mids(arm):
    v=arm[:,0];allvals=[]
    for y in arm[:,1:].T:
        assert np.isfinite(y).all()
        f,_=curve_fit(boltz,v,y,p0=[0,1,-60,6],bounds=([-.3,.5,-95,1],[.5,1.3,-25,25]))
        k=np.flatnonzero((y[:-1]>=.5)&(y[1:]<.5))[0]
        cross=v[k]+(.5-y[k])*(v[k+1]-v[k])/(y[k+1]-y[k])
        allvals.append([f[2],cross,f[3],np.sqrt(np.mean((y-boltz(v,*f))**2))])
    return np.array(allvals).T
def run(cache,out):
    r=[]
    w=get(cache,'pw');a=w('4');b=w('5')
    for grp,vrow,aa,ab,nv,ar,ax,ay,n1,n2 in [('WT',5,21,53,22,4,0,9,7,6),('KO',38,18,26,22,43,0,8,6,7)]:
        def curve(start):
            t=a[vrow:vrow+nv,start:start+7].astype(float)
            assert np.all(t[:,0]==np.arange(-105,1,5))
            return mids(t)
        x=curve(aa);y=curve(ab)
        for k,m in enumerate(['mid_mV','cross_mV','slope_mV','rmse']):r.append(summary('PW1028',grp,m,x[k],y[k]))
        def current(start,n):
            v=b[ar:ar+21,start:start+n+1].astype(float)
            assert np.all(v[:,0]==np.arange(0,201,10)) and np.isfinite(v).all()
            return v[:,1:]
        x=current(ax,n1);y=current(ay,n2)
        for measure,fun in [('step_mean_count',lambda f:f[1:].mean(0)),('final_count',lambda f:f[-1]),('maximum_count',lambda f:f.max(0))]:
            r.append(summary('PW1028',grp,measure,fun(x),fun(y)))
    w=get(cache,'pv');a=w('2E')[2:].astype(float)
    assert a.shape==(31,54)and np.isfinite(a).all()and np.all(a[:,0]==np.arange(0,1201,40))
    b=w('6G-L');t=w('6N')
    for tag,i,j,k in [('D',19,37,2),('W',37,54,3)]:
        x=a[:,1:19];y=a[:,i:j]
        for q,p in enumerate(a[:,0]):r.append(summary('PV',tag,'pA'+str(int(p)),x[q],y[q]))
        for metric,fun in [('lower',lambda v:v[1:11].mean(0)),('higher',lambda v:v[21:].mean(0)),('high_minus_low',lambda v:v[21:].mean(0)-v[1:11].mean(0))]:
            r.append(summary('PV',tag,metric,fun(x),fun(y)))
        for u,h in enumerate([5,10,20,40,80,120]):
            block=b[2+7*u:9+7*u]
            assert block[0,0].replace(' ','')==str(h)+'Hz'
            r.append(summary('uIPSC',tag,'failure_'+str(h),block[:,1],block[:,k]))
        r.append(summary('uIPSC',tag,'latency_ms',t[1:,1],t[1:,k]))
    dump(out/'sodium293.tsv','source group measure control_n comparison_n mean_control mean_comparison difference omit_low omit_high median_control median_comparison',r)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
