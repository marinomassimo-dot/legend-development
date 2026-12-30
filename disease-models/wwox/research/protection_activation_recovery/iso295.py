"""Public human channel in cell line. Run iso295.py CACHE OUT with openpyxl, scipy and numpy.
Use supplementary set 1 and WT panels for Fig. 2 only. No human subject data.
"""
import sys,hashlib,urllib.request
from pathlib import Path
import numpy as np
from scipy.optimize import curve_fit
from interaction249 import dump
import openpyxl
files={101:'1bb50c96471ba8d72540db95ef326145562797edce16cf5b9841d7afa475c5eb',
       105:'6999722cf34d9c43e21a4bb160c7cf11b67dafbe9bbc0cf5b85caa5f0d15aba4'}
def fetch(cache,k):
    src=cache/('iso295_'+str(k)+'.xlsx')
    if not src.exists():src.write_bytes(urllib.request.urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC11383174.1/jciinsight-9-177530-s'+str(k)+'.xlsx',timeout=40).read())
    assert hashlib.sha256(src.read_bytes()).hexdigest()==files[k]
    return openpyxl.load_workbook(src,data_only=True,read_only=True)
def sigmoid(x,a,b,m,k):
    return a+(b-a)/(1+np.exp((m-x)/k))
def run(cache,out):
    base=np.array(list(fetch(cache,101)['Sheet1'].values),object)
    assert base[6,0]=='NaV1.6A'and base[8,0]=='NaV1.6N'
    terms='peak_density activation slope_act availability slope_avail retained tau window_area window_peak'.split()
    metrics=[];results={};fit=[];curves=fetch(cache,105)
    for i,k in enumerate(terms):
        col=i*12+2;a,b=base[[6,8],col].astype(float)
        results[k]=np.array([a,b])
        metrics.append([k,*base[[6,8],col+10],a,b,a-b,base[8,col+8]])
    for tag,sheet,low,hi,direction in [('activation','Fig. 2C',-100,40,1),('availability','Fig. 2D',-120,0,-1)]:
        matrix=np.array(list(curves[sheet].values),object)
        assert 'adult'in matrix[4,1] and 'neon'in matrix[4,4]
        grid=np.arange(low,hi+1,10)
        values=matrix[7:7+len(grid),[0,1,4]].astype(float)
        assert np.allclose(values[:,0],grid)
        for start,A,N,name in [(grid,values[:,1],values[:,2],'observed'),(*matrix[7:,[10,11,13]].astype(float).T,'source_fit')]:
            pars=[]
            for y in (A,N):
                beta,_=curve_fit(sigmoid,start,y,p0=[0,1,-15 if direction>0 else -55,5*direction],maxfev=10000)
                assert np.all(np.isfinite(beta))
                pars.append(beta)
            d=np.array(pars)[:,2];fit.append([tag,name,*d,d[0]-d[1],*np.array(pars)[:,3]])
        for i,row in enumerate(values):
            results[tag,int(row[0])]=row[1:]
    # A conditional sensitivity. Multiplication imposes separability of conditioning and test responses.
    impact=[]
    for mode in ('equal','density'):
        scales=np.ones(2) if mode=='equal' else results['peak_density']/results['peak_density'][1]
        for pre in [-120,-80,-70,-60,-50]:
            for test in [-30,-20,-10,0]:
                v=results['availability',pre]*results['activation',test]*scales
                impact.append([mode,pre,test,*v,v[0]-v[1],.05*(v[0]-v[1])])
    dump(out/'cell295.tsv','feature A_n N_n A N gap reported_p',metrics)
    dump(out/'mean295.tsv','feature group A_mV N_mV gap A_slope N_slope',fit)
    dump(out/'mix295.tsv','scale pre_mV test_mV A N gap change_at_5pp',impact)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
