"""Restrict each end to a single technical analysis. Never add sequencing ends to n."""
from tools_vt import *
import numpy as np
from itertools import combinations
def run():
    x,y=[load(pref+'family_input_FG.tsv','unit')for pref in ('','mate_')]
    assert len(x)==len(y)==8
    units=sorted(x)
    for k in units:
        assert x[k]['run']==y[k]['run'] and x[k]['r1']==y[k]['r2']
    u,v=[load(pref+'family_units_FG.tsv','unit feature')for pref in ('','mate_')]
    out=[]
    for f in ('reads','Q20','five_words','twenty_words'):
        def a(g):return np.array([int(v[q,g][f])for q, in units])
        for kind,num,den in [('major',a('VHA14-1'),a('VHA36-1')),('family',a('VHA14-1')+a('VHA14-2'),a('VHA36-1')+a('VHA36-2')+a('VHA36-3'))]:
            assert min(den)>0 and min(num)>0
            d=np.log2(num/den)
            folds=[2**(np.delete(d[:4],i).mean()-d[4:].mean() if i<4 else d[:4].mean()-np.delete(d[4:],i-4).mean())for i in range(8)]
            diff=d[:4].mean()-d[4:].mean()
            tail=sum(abs(2*(d[list(k)].mean()-d.mean()))>=abs(diff)-1e-10 for k in combinations(range(8),4))
            out.append((kind,f,num[:4].sum(),num[4:].sum(),den[:4].sum(),den[4:].sum(),2**diff,min(folds),max(folds),tail))
    write('mate_rotor','class filter F_loss F_ref D_loss D_ref ratio omit_min omit_max of70',out)
    one,two=[load(pref+'family_result_FG.tsv','feature background filter denominator')for pref in ('','mate_')]
    rows=[]
    for key in sorted(set(one)&set(two)):
        z1,z2=[float(r[key]['ratio'])for r in (one,two)]
        rows.append([*key,z1,z2,z2/z1])
    write('mate_comparison','gene background filter denominator R1 R2 R2_over_R1',rows)
if __name__=='__main__':run()
