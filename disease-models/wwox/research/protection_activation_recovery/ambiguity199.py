"""Two intentionally simplified accounts of the same two summary statistics.
No patient data or fits to unobserved potentials. python3 ambiguity199.py OUTPUT.
"""
import math,sys
from pathlib import Path
from iso181 import write_table
# Public mouse Tc-MEP means, Fig. 2 of PMID 32000863.
s={'WT':(1.39,59.2),'Het':(2.13,59.6),'Null':(2.44,11.8)}
def run(out):
    rr=[]
    for group,(lag,amp) in s.items():
        ratio=amp/s['WT'][1]
        # Fixed derivative of Gaussian convolved with Gaussian latency jitter.
        # Relative gain g and effective width w give peak ratio g/w^2 and
        # full rectified area ratio g/w. Align each positive peak independently.
        for mode,w in [('fixed_width',1),('intermediate',ratio**(-.25)),('fixed_gain',ratio**(-.5))]:
            if w<1:continue
            g=ratio*w*w
            y=g/w**2
            assert abs(y-ratio)<1e-8
            rr.append([group,mode,lag,amp,ratio,w,math.sqrt(max(0,w*w-1)),g,y,g/w])
    write_table(out/'ambiguous199.tsv','group condition peak_time_ms amplitude_uV observed_ratio width_ratio jitter_over_base_width gain peak_ratio rectified_area_ratio',
                [[round(k,7)if isinstance(k,float)else k for k in r]for r in rr])
if __name__=='__main__':run(Path(sys.argv[1]))
