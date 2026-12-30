"""Descriptive timing contrasts only. No subject-level reconstruction.
Source PMID 30357826, rat hippocampus. Means and SEM from figure captions.
python3 time251.py OUT
"""
import sys
import math
from pathlib import Path
from ph242 import save
# Fig 5F-J seconds after stimulation began, Fig 1K per-second return constant,
# Fig 4F peak alkalinization. Numbers of slices and animals from Figs 1,3,4.
DATA=[
('P3-4',9.1,1.2,11.8,.8,3,.2,.06,.01,.058,.006,6,6,5,5,5,5),
('P7-8',4.8,.6,4,.9,2.6,.1,.07,.01,.074,.013,9,9,7,7,6,6),
('P10-11',3.5,.5,3.2,.3,2,.4,.10,.01,.054,.011,6,6,6,6,5,5),
('P13-14',3.1,.1,4.2,.7,2.5,.3,.19,.02,.040,.009,7,6,8,8,7,7),
('P21plus',3,.04,3.5,.1,3.4,.1,.41,.02,.057,.006,7,4,8,7,9,6)]
def run(out):
    data=[]
    for row in DATA:
        label,k,sk,e,se,p,sp,r,sr,amp,sa,*counts=row
        # The half value is for the fitted excess above plateau. Do not equate to half
        # the absolute concentration. Inverting a mean rate differs from averaging half-lives.
        t=math.log(2)/r
        data.append([*row,k-3,e-3,p-3,k-p,e-p,t,k-3+t,
                     math.log(2)/(r+sr),math.log(2)/(r-sr)])
    save(out/'time251.tsv','age K_t K_SEM ECS_t ECS_SEM pH_t pH_SEM k_per_s k_SEM peak_pH peak_SEM K_slices K_animals ECS_slices ECS_animals pH_slices pH_animals K_from_end ECS_from_end pH_from_end K_minus_pH ECS_minus_pH K_half_from_peak K_half_from_end K_half_fast K_half_slow',data)
if __name__=='__main__':run(Path(sys.argv[1]))
