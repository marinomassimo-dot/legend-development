"""Possible gain on newly used E vesicles. Algebraic bounds in normalized cargo units, no current scaling."""
from tools_vt import *
import numpy as np
def check():
    out=[]
    for n in ('4','16'):
        rows=[r for r in tsv('reserve_leak.tsv')if r['n']==n]
        a=np.array([float(r['normalE'])for r in rows])
        for frac in [0,.02,.05,.1,.15]:
            for delta in [0,.001,.005,.01,.02,.05]:
                # Ordinary subpopulation gain plus first use in the rotating complement.
                gain=frac*a+(1-frac)*delta
                out.append([n,frac,delta,len(rows),(gain<=.005).sum(),(gain<=0).sum(),min(gain),np.median(gain),max(gain)])
    write('reserve_headroom','bouts ordinary firstUseGain settings tolerated literal low median high',out)
if __name__=='__main__':check()
