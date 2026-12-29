"""Audit approximate digitization and what spontaneous event frequencies can identify.
Run python3 contrast202.py CACHE OUTPUT. No pseudo-replicates.
"""
from pathlib import Path
from itertools import product
import sys,csv
from fetch202 import fig

# Manual coordinates (nearest visible centre) on displayed 900 x 590 JPEG,
# 0-based x,y from upper left. Ambiguous overlapping marks at 0 and 10
# are included only as nominal 100% in the display.
pts=[(0,771,519,519),(10,793,518,518),(20,815,521,514),(30,837,511,498),
     (40,860,525,491),(50,882,540,478)]
def level(y,zero=556,three=444):
    return 3*(zero-y)/(zero-three)
def bounds(y):
    val=[level(y+q,556+i,444+j)for i,j,q in product([-1,1],[-1,1],[-3,3])]
    return min(val),max(val)
def out(path,header,rows):
    with open(path,'w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow(header.split());wr.writerows([[round(x,6)if type(x)==float else x for x in r]for r in rows])
def run(d,p):
    fig(d)
    rec=[]
    for t,x,y,v in pts:
        for group,r in [('Control',y),('G1D',v)]:
            rec.append([t,x,group,r,level(r),*bounds(r)])
    out(p/'chart202.tsv','minute x arm y fold low_visual high_visual',rec)
    assert bounds(498)[0]>1.16
    # Conditional counterfactual. Ratios normalized to separate baseline means,
    # only defined if their concentrations and sampling are comparable.
    ctrl_gluc=.282
    rr=[]
    for source,c,g in [('narrative',.46,2.),('plot',level(540),level(478)),
        ('visual_low_ctrl_high_G1D',bounds(540)[0],bounds(478)[1]),
        ('visual_high_ctrl_low_G1D',bounds(540)[1],bounds(478)[0])]:
        inc=c-ctrl_gluc
        for g0 in [.2,.4,.6,.8,1.,1.2,1.4,1.6,1.8,2.,2.2]:
            rr.append([source,c,g,ctrl_gluc,g0,inc,g-g0,g-g0-inc,g*ctrl_gluc/(c*g0),g-inc,g*ctrl_gluc/c])
    out(p/'missing202.tsv','basis control_with G1D_with control_no G1D_no_assumption control_delta G1D_delta DID_normalized relative_ratio additive_tie multiplicative_tie',rr)
    # Bounds are algebraic, not estimates of endpoint Hz. Event frequencies and
    # individual relative trajectories can covary. Magnitude is arbitrary for sensitivity.
    rows=[]
    for fraction in [.25,.5,.75,1,1.25,1.5]:
        # If both genotypes start at one control-baseline unit except mutant starts at fraction:
        rows.append([fraction,2*fraction,.46,2*fraction-.46,2*fraction-.46-(fraction-1)])
    out(p/'units202.tsv','G1D_baseline_relative_to_control terminal_G1D terminal_control difference change_difference',rows)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
