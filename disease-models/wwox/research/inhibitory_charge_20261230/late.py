"""Recompute published source data, public PMC6420604. No inference of mouse ID across time bins."""
from pathlib import Path
import sys,hashlib,zipfile,urllib.request,xml.etree.ElementTree as ET
from statistics import mean,median,stdev
from math import comb,sqrt
from itertools import combinations
from isoforms import emit
url='https://pmc-oa-opendata.s3.amazonaws.com/PMC6420604.1/41467_2019_8933_MOESM6_ESM.xlsx'
def source(d):
    p=d/'late.xlsx'
    if not p.exists():urllib.request.urlretrieve(url,p)
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='08efd1603ea3037d0611368463624e32a7470b3a1874e8d14dfd7e657935f49f'
    with zipfile.ZipFile(p) as book:
        ss=[''.join(t.itertext()) for t in ET.fromstring(book.read('xl/sharedStrings.xml')).findall('{*}si')]
        def cells(j):
            a=ET.fromstring(book.read('xl/worksheets/sheet%d.xml'%j))
            vals={}
            for c in a.findall('.//{*}c'):
                v=c.findtext('{*}v')
                if v:vals[c.get('r')]=ss[int(v)] if c.get('t')=='s' else float(v)
            return vals
        return cells(4),cells(10)
def records(s,first,stop,columns,kind):
    c,u,v=columns
    ans=[]
    for row in range(first,stop):
        if str(s.get(c+str(row),'')).strip().startswith(kind):
            x=s[u+str(row)]; y=s[v+str(row)]
            assert x>0 and y>0
            ans.append((x,y))
    return ans
def stats(v):
    x,y=zip(*v)
    r=[100*b/a for a,b in v];dt=[b-a for a,b in v]
    avg=mean(r)
    lo=[(sum(r)-t)/(len(r)-1) for t in r]
    return [len(r),mean(x),mean(y),mean(dt),median(dt),100*mean(y)/mean(x),avg,stdev(r)/sqrt(len(r)),median(r),sum(a<100-1e-8 for a in r),sum(a>100+1e-8 for a in r),min(lo),max(lo)]
def delta(x,y):
    # y minus x, independent animal summary units assuming exchangeability for the descriptive reference
    v=x+y;n=len(x);k=len(y);ab=mean(y)-mean(x)
    omit=[((sum(y)-u)/(k-1)-mean(x))for u in y]+[mean(y)-(sum(x)-u)/(n-1) for u in x]
    score=sum(abs((sum(v)-sum(c))/k-sum(c)/n)>=abs(ab)-1e-9 for c in combinations(v,n))
    return [ab,min(omit),max(omit),score,comb(n+k,n),score/comb(n+k,n)]
def main(d,out):
    mainfig,s=source(d)
    overall=[];compare=[];check=[]
    for i,(l,r,delay) in enumerate([(7,102,'0'),(109,175,'0.5'),(181,218,'2'),(225,275,'gt2')]):
        dat=[]
        for j,g in enumerate(['GFP','KCC2']):
            v=records(s,l,r,['JKL','NOP'][j],'Animal')
            a=records(s,l,r,['BCD','FGH'][j],'Seizure')
            dat.append(v)
            for spec,b in [('mouse',v),('pair',a)]:overall.append([delay,g,spec,*stats(b)])
            key,col=['BC','DE','GH','IJ','LM','NO','QR','ST'][2*i+j]
            t=[mainfig[col+str(o)] for o in range(47,57) if str(mainfig.get(key+str(o),'')).startswith('Animal')]
            rr=[100*y/x for x,y in v]
            assert len(t)==len(v)
            cell=[('C55','E57'),('H55','J54'),('M52','O54'),('R53','T55')][i][j]
            value=mainfig[cell]
            check.append([delay,g,len(t),mean(t),len(v),mean(rr),max(abs(x-y)for x,y in zip(sorted(t),sorted(rr))),cell,value,value-mean(t),value-stats(v)[5]])
        for z,fun in [('percent',lambda a,b:100*b/a),('change_s',lambda a,b:b-a),('off_s',lambda a,b:a),('on_s',lambda a,b:b)]:
            compare.append([delay,z,*delta(*[[fun(a,b) for a,b in v] for v in dat])])
    emit(out/'late_units.tsv','delay group unit n off_s on_s delta_s median_delta_s ratio_of_means_pct mean_pct sem_pct median_pct shorter longer omit_min_pct omit_max_pct',overall)
    emit(out/'late_contrast.tsv','delay endpoint KCC2_minus_GFP omit_low omit_high tail_count possibilities tail_fraction',compare)
    emit(out/'late_check.tsv','delay group main_n main_pct suppl_n suppl_pct max_abs_sorted_gap_pp summary_cell reported_pct minus_mean_ratios minus_ratio_means',check)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
