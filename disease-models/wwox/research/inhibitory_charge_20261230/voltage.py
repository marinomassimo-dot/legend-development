"""Public source data PMID 32769979 Fig. 6. Run with cache_dir and output_dir."""
import hashlib,sys,zipfile,xml.etree.ElementTree as ET
from statistics import mean,median,stdev
from pathlib import Path
from math import sqrt,atan,cos
from itertools import product
from isoforms import emit

def analyze(cache,out):
    inputs=cache/'dorsal.xlsx'
    assert hashlib.sha256(inputs.read_bytes()).hexdigest()=='fdb86c8e865d52efa2af1e1733b5d22f39f0942cea10c76a29d66e2f4542379a'
    with zipfile.ZipFile(inputs) as book:
        def sheet(n):
            doc=ET.fromstring(book.read(f'xl/worksheets/sheet{n}.xml'))
            return {c.get('r'):float(c.findtext('{*}v')) for c in doc.findall('.//{*}c')
                    if c.get('t') in (None,'n') and c.findtext('{*}v')}
        b,c,d,g=map(sheet,[19,20,21,22])
    results=[];contrasts=[];unmatched=[]
    def gap(u,v):return mean(v)-mean(u)
    def contrast(label,a,h):
        for pop,m in [('I',a),('II',h)]:
            se=stdev(m)/sqrt(len(m))
            loo=[mean(m[:j]+m[j+1:]) for j in range(len(m))]
            results.append([label,pop,len(m),mean(m),median(m),se,sum(q>0 for q in m),min(loo),max(loo),mean(m)/se if se else None])
        loo=[gap(a[:j]+a[j+1:],h) for j in range(len(a))]+[gap(a,h[:j]+h[j+1:]) for j in range(len(h))]
        contrasts.append([label,gap(a,h),min(loo),max(loo)])
    for k,j in enumerate([1,5,10,15,20,25],3):
        v=[]
        for t,p,l,r,m in [(b,'B','CDEFGHIJKLM','OPQRSTUV','0'),(c,'A','BCDEFGHIJKL','NOPQRSTU','minus90')]:
            assert t[p+str(k)]==j
            a=[[t[z+str(k)] for z in col] for col in (l,r)]
            assert list(map(len,a))==[11,8]
            if j==1:assert all(x==1 for pop in a for x in pop)
            contrast(f'{m}mV_bin{j}',*a)
            v.append(a)
        # no cell-order assumption, component contrast, omit one at a time
        def dif(u):return gap(*u[0])-gap(*u[1])
        loo=[]
        for i in [0,1]:
            for h in [0,1]:
                for a in range(len(v[i][h])):
                    q=[[p[:] for p in s]for s in v]
                    q[i][h].pop(a)
                    loo.append(dif(q))
        unmatched.append([j,dif(v),min(loo),max(loo)])
    for idx,letters in enumerate(('BC','DE','FG')):
        pops=[[d[l+str(k)]for k in range(4,4+int(d[l+'16']))]for l in letters]
        contrast(['reported_D_control','reported_D_ANA','reported_D_CLP'][idx],*pops)
        if idx==0:
            checks=[]
            for h,m in enumerate(pops):
                component=mean(v[0][h])-mean(v[1][h])
                checks.append(['I' if h==0 else 'II',len(v[0][h]),component,len(m),mean(m),min(mean(m[:j]+m[j+1:])for j in range(len(m))),max(mean(m[:j]+m[j+1:])for j in range(len(m)))])
    charge=[[g[l+str(k)] for k in range(4,12)]for l in 'BC']
    contrast('deltaQ_pC',*charge)
    # t distribution with 7 df using the change of variables t=sqrt(7)*tan(x)
    def area(x):
        return sum(cos((k+.5)*x/8192)**6 for k in range(8192))*x/8192
    from math import pi
    test=[]
    for layer,z in zip(('I','II'),charge):
        t=mean(z)*sqrt(len(z))/stdev(z)
        p=1-area(atan(abs(t)/sqrt(7)))/area(pi/2)
        extreme=sum(abs(sum(a*b for a,b in zip(z,q)))>=abs(sum(z))-1e-8 for q in product([-1,1],repeat=8))
        test.append([layer,t,p,extreme,extreme/256])
    emit(out/'voltage_t.tsv','layer t7 two_sided sign_extreme_of_256 sign_fraction',test)
    emit(out/'voltage_units.tsv','endpoint layer cells avg median sem positive omit_low omit_high mean_over_sem',results)
    emit(out/'voltage_diff.tsv','endpoint II_minus_I omit_low omit_high',contrasts)
    emit(out/'voltage_gap.tsv','bin II_minus_I_0_less_minus90 omit_single_low omit_single_high',unmatched)
    emit(out/'voltage_map.tsv','layer cells_bc mean0_less_minus90 cells_d D_control D_omit_min D_omit_max',checks)
if __name__=='__main__':analyze(*map(Path,sys.argv[1:]))
