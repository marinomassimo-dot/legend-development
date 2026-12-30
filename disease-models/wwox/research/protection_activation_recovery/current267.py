"""Public pH traces projected onto two KCNQ2/3 scenarios. No neuronal fit.
python3 current267.py 41467_2020_18756_MOESM4_ESM.xlsx OUT
"""
from pathlib import Path
import sys
import csv
import numpy as np
from window243 import traces


def gates(p, v, method):
    # Prole et al. PMID 14638935 Fig 1B, C, D. Relative shifts re-anchored at 7.4.
    if method == 'fit':
        def shift(x):
            return 32.25 / (1 + 10**(0.67*(x-6.13)))
        vh = -36.4 + shift(p) - shift(7.4)
        scale = 1 - 0.60 / (1 + 10**(1.23*(p-6.68)))
        slope = 11.1
    elif method == 'knots':
        def ip(values):
            return np.interp(p, [5.9,6.4,7.4,8.4], values)
        vh = ip([-24.9,-32.6,-36.4,-40.5])
        slope = ip([10.5,9.7,11.1,11.7])
        scale = ip([.41,.71,1.,.99])
    else:
        raise KeyError(method)
    return scale/(1+np.exp((vh-v)/slope))


def table(path, rows):
    with path.open('w', newline='') as f:
        writer=csv.writer(f, delimiter='\t', lineterminator='\n')
        for row in rows:
            writer.writerow([f'{v:.7g}' if isinstance(v,(np.floating,float)) else v for v in row])


def run(source, out):
    t, y = traces(source)
    shifts = y - y[:,t<8].mean(axis=1,keepdims=True)
    # Idealized K activity and RT/F scenario, not the mouse electrode solution
    rt = 26.7
    ko = 3.5
    ek = rt*np.log(ko/140)
    def contrast(x):
        return x[:14].mean()-x[14:].mean()
    results = [['begin_s','end_s','pH0','V_mV','model','pH_difference','induced_pct','vehicle_pct',
                'diff_pp','omit_one_each_min','omit_one_each_max','delta_Ko_equal_mM_fixed_V',
                'delta_V_equal_mV_fixed_K','lambda_critical_baseline','Kminus0.1_Vfixed_pp',
                'Kminus0.1_half_tracking_pp','proxy5_unit_hill_pp']]
    animals=[['column','arm','start_s','pH_delta','fit_pct','knots_pct']]
    for begin, end in [(30,50),(70,90),(10,30),(26,36),(50,70),(90,100)]:
        z = shifts[:,(t>=begin)&(t<end)]
        for base in (7.4,7.3,7.2):
            ph=base+z
            assert np.min(ph)>6.4 and np.max(ph)<8.4
            # Mouse KCNQ5 abstract IC50, illustrative unit Hill only
            proxy=contrast(((1+10**(6.1-base))/(1+10**(6.1-ph))).mean(1))*100
            for v in (-60,-50,-40,-10):
                for method in ('fit','knots'):
                    def proj(dv=0.,dk=0.):
                        gf=gates(ph,v+dv,method)/gates(base,v,method)
                        return gf.mean(1)*(v+dv-ek-rt*np.log1p(dk/ko))/(v-ek)
                    currents=proj()
                    gain=(currents-1)*100
                    omit=[np.delete(gain[:14],i).mean()-np.delete(gain[14:],j).mean()
                          for i in range(14) for j in range(7)]
                    ratio=currents[14:].mean()/currents[:14].mean()
                    change_k=ko*np.expm1((1-ratio)*(v-ek)/rt)
                    def residual(dv,dk):
                        return 100*(proj(dv,dk)[:14].mean()-currents[14:].mean())
                    assert abs(residual(0,change_k))<1e-8
                    lo,hi=-5.,5.
                    assert residual(lo,0)<0<residual(hi,0)
                    for _ in range(36):
                        mid=(hi+lo)/2
                        if residual(mid,0)>0:
                            hi=mid
                        else:
                            lo=mid
                    beta=np.log(gates(base,v+.001,method)/gates(base,v-.001,method))/.002
                    crit=1/(1+beta*(v-ek))
                    results.append([begin,end,base,v,method,contrast(z.mean(1)),gain[:14].mean(),
                                    gain[14:].mean(),contrast(gain),min(omit),max(omit),change_k,
                                    mid,crit,residual(0,-.1),residual(.5*rt*np.log1p(-.1/ko),-.1),proxy])
                    if v==-60 and base==7.4 and method=='fit':
                        for j in range(21):
                            check=(gates(ph[j],v,'knots').mean()/gates(base,v,'knots')-1)*100
                            animals.append([chr(66+j),'induced' if j<14 else 'vehicle',
                                            begin,z[j].mean(),gain[j],check])
    table(out/'current267.tsv',results)
    table(out/'animal267.tsv',animals)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
