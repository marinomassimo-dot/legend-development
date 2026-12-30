"""Partial identification of deletion plus heterogeneous attenuation, Fig 4H1.
r and k are assumptions, not measurements. Positive event magnitudes throughout.
"""
from tools_vt import *

def bound(points,r,k,px):
    # For threshold between Q_loss(q) and k*Q_ctrl(p), at most p/r matched
    # loss events can originate from controls and retain >=k of their magnitude.
    # Take the strongest such witness. Pixel sensitivity on both axes.
    h=px*150/314
    w=px/412
    candidates=[(0,0,0,0,0)]
    for q,_,y in points:
        for p,x,_ in points:
            if y+h<k*(x-h):
                candidates.append((q-w-(p+w)/r,q,p,y+h,k*(x-h)))
    return max(candidates)

def run():
    data={}
    for rec in tsv(Path('../vesicle_loading/quantiles.tsv')):
        if rec['endpoint']=='magnitude_pA':
            data.setdefault((rec['source'],rec['threshold']),[]).append(tuple(float(rec[c]) for c in ('quantile','control','ko')))
    assert len(data)==6
    rows=[]
    for (name,t),z in sorted(data.items()):
        assert len(z)==19 and all(x[0]<y[0] and x[1]<=y[1] and x[2]<=y[2] for x,y in zip(z,z[1:]))
        for r in (.2,.25,.4,.5,.6,.75,8.4/10.3,1):
            for k in (.4,.5,.6,.7,.8,.9,1):
                for px in (0,2,4,6):
                    rows.append((name,t,r,k,px,*bound(z,r,k,px)))
    write('event_bounds','render threshold assumed_fraction assumed_min_gain px min_exceptions mutant_q ctrl_q separator_low_pA separator_high_pA',rows)
if __name__=='__main__':run()
