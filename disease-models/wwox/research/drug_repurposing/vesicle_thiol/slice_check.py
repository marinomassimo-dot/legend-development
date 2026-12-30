"""Recompute the nonhuman V1D and assembly measurements from the matched source workbook."""
from tools_vt import *
import zipfile,xml.etree.ElementTree as ET
import numpy as np
from itertools import combinations
from math import gamma,pi,sqrt,comb

def student_2(t,nu):
    # y = t/(nu+t*t)^.5 gives an even polynomial on [0,1] under Student for even df.
    assert nu%2==0
    y=abs(t)/sqrt(nu+t*t)
    k=nu//2-1
    mass=sum(comb(k,j)*(-1)**j*y**(2*j+1)/(2*j+1) for j in range(k+1))
    return max(0,1-2*gamma((nu+1)/2)/sqrt(pi)/gamma(nu/2)*mass)

def read(path,sheets):
    with zipfile.ZipFile(path) as z:
        st=[''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        names=[i.get('name')for i in ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')]
        for num in sheets:
            x=ET.fromstring(z.read(f'xl/worksheets/sheet{num}.xml'))
            values={}
            for c in x.findall('.//{*}c'):
                v=c.findtext('{*}v')
                if v:values[c.get('r')]=st[int(v)] if c.get('t')=='s' else float(v)
            yield names[num-1],values
def run(path):
    assert sha(path)=='2735a0fc8f4cbd28300ebada134a409da4d22bb49fe9ffb47e61812a90145811'
    (a,x),(b,y),(c,z)=read(path,[21,22,30])
    assert (a,b,c)==('Fig 6A','Fig 6B','sFig 6')
    assert 'V1D' in x['C4'] and 'mouse brain slices' in x['C4'] and 'assembled' in y['C3'] and 'mouse brain slices' in y['C3']
    arms=['vehicle','challenge','lower','upper']
    terms={'V1D':[np.array([x['D'+str(k+i)] for i in range(3)])for k in (5,8,11,14)]}
    terms['assembled']=[]
    for col,n in zip('DEFG',(5,5,3,3)):
        v=np.array([y[col+str(i+5)] for i in range(n)])
        alt=np.array([y[col+str(i+10)]for i in range(n)])
        assert np.allclose(v+alt,100,atol=.0002)
        terms['assembled'].append(v)
    for col in 'DEFGHIJK':
        terms[z[col+'4']]=[np.array([z[col+str(k+i)] for i in range(3)]) for k in (5,8,11,14)]
    out=[];tests=[]
    for key,groups in terms.items():
        for arm,v in zip(arms,groups):
            omit=[np.delete(v,i).mean() for i in range(len(v))]
            out.append((key,arm,len(v),v.mean(),v.std(ddof=1),min(omit),max(omit)))
        if key not in ('V1D','assembled'):continue
        df=sum(len(v)-1 for v in groups)
        mse=sum(np.sum((v-v.mean())**2) for v in groups)/df
        for i,j in combinations(range(4),2):
            u,v=groups[i],groups[j]
            diff=v.mean()-u.mean()
            t=diff/sqrt(mse*(1/len(v)+1/len(u)))
            p=student_2(t,df)
            allv=np.r_[u,v]
            alts=[(allv[list(ij)].mean()-allv.mean())*len(allv)/len(v) for ij in combinations(range(len(allv)),len(u))]
            tests.append((key,arms[i],arms[j],diff,t,df,p,min(1,p*6),len(alts),sum(abs(s)>=abs(diff)-1e-10 for s in alts)))
    write('slice_groups','measure arm n mean sd omit_min omit_max',out)
    write('slice_check','measure first second second_minus_first t df tail bonferroni_six allocations two_sided',tests)
if __name__=='__main__':run(Path(sys.argv[1]))
