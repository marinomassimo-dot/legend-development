"""Public group summary from PMC12222018 source data. Directory of supplements, OUT. No cell-level export."""
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
import re,sys,hashlib
from scipy.stats import t as student,ttest_ind
from work373 import dump
def weights(n,m,balance):
    # Every partition into m unnamed, nonempty animal sets gives a weighted mean.
    # By rearrangement, the largest and smallest possibilities use sorted values.
    def gen(left,k,mink):
        if k==1:
            if left>=mink:yield [left]
            return
        for s in range(mink,1+left//k):
            for a in gen(left-s,k-1,s):yield [s]+a
    return np.array([np.repeat(1/(m*np.array(s)),s) for s in gen(n,m,1) if not balance or max(s)-min(s)<=1])
def bounds(a,m,balance):
    w=weights(len(a),m,balance)
    assert np.allclose(w.sum(1),1)
    return (w @ np.sort(a)).min(),(w @ np.sort(a)[::-1]).max()
def run(q,out):
    sources={}
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        h,f=line.split();p=q/f
        assert hashlib.sha256(p.read_bytes()).hexdigest()==h
        for tab in load_workbook(p,data_only=True,read_only=True):
            sources[tab.title]=list(tab.values)
    def col(s,c):
        return np.array([r[ord(c)-65]for r in sources[s] if isinstance(r[ord(c)-65],(float,int))],float)
    for s,k,label in [('ED9e','D','D'),('ED9e','E','E'),('ED9g','D','I'),('ED9g','E','J')]:
        assert np.allclose(col(s,k),col('4f',label))
    for a,b,c in ['DEF','IJK']:
        assert np.allclose(col('4f',b)/col('4f',a),col('4f',c))
    rows=[]
    def test(name,control,treated,mc,mt):
        x,y=control,treated
        v=np.array([np.var(t,ddof=1)/len(t) for t in (x,y)])
        df=v.sum()**2/((v**2)/[len(x)-1,len(y)-1]).sum()
        change=y.mean()-x.mean()
        h=np.sqrt(v.sum())*student.ppf(.975,df)
        lim=[]
        for balance in [False,True]:
            a,b=bounds(x,mc,balance);c,d=bounds(y,mt,balance)
            lim.extend([c-b,d-a])
        rows.append([name,len(x),len(y),mc,mt,x.mean(),y.mean(),change,y.mean()/x.mean()if x.mean()>0 and y.mean()>0 else np.nan,change-h,change+h,ttest_ind(x,y).pvalue,*lim])
    test('4f_ratio',col('4f','F'),col('4f','K'),5,5)
    test('4f_density_delta',col('4f','E')-col('4f','D'),col('4f','J')-col('4f','I'),5,5)
    for key,tag in [('2d','PV')]:
        for a,b,measure in [('D','H','peak_pA'),('E','I','area_pA_ms')]:
            if key=='2d':test(key+'_'+tag+'_'+measure,col(key,a),col(key,b),7,7)
    for k,what in [('ED9i','mEPSC'),('ED9k','mIPSC')]:
        for a,b,v in [('D','H','amplitude_pA'),('E','I','frequency_Hz')]:
            test(k+'_'+what+'_'+v,col(k,a),col(k,b),4,4)
    for a,b,k in [('D','H','I'),('C','G','E'),('E','I','E_share')]:
        test('ED9l_'+k,col('ED9l',a),col('ED9l',b),4,4)
    test('ED9n_PPR',col('ED9n','D'),col('ED9n','G'),4,4)
    dump(out/'pv390.tsv','endpoint n_ctrl n_case mice_ctrl mice_case control case delta ratio independent_low independent_high student_p unbalanced_min unbalanced_max balanced_min balanced_max',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
