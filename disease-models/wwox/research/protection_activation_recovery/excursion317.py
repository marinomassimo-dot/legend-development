"""Public group summaries and dimensioned counterfactuals. Run excursion317.py OUT.
Each trajectory is the exact linear solution sampled at <=0.2 ms. No action-potential model.
"""
import numpy as np
from pathlib import Path
from scipy.optimize import brentq
from functools import lru_cache
import sys
from interaction249 import dump
# PMID 34634460, Table 1. R (Mohm), tau (ms), sag, rebound, rest, threshold (mV), cells, animals.
DATA={'WT':(102.88,18.55,1.18,.96,-79.25,-43.77,13,5),
      'HT':(143.26,18.79,2.04,1.24,-75.51,-40.30,15,6),
      'KO':(143.03,21.25,2.57,1.86,-73.62,-41.32,40,15),
      'IC':(149.97,10.58,2.03,2.67,-67.11,-40.40,5,4),
      'IK':(118.32,10.03,2.41,2.70,-71.52,-42.97,6,5)}
def arithmetic(out):
    rows=[]
    for group,(r,t,s,b,v,thr,n,m) in DATA.items():
        ref=DATA['WT' if group in ('WT','HT','KO') else 'IC']
        for typ,y0,y in [('sag',ref[2],s),('rebound',ref[3],b)]:
            j=r/ref[0];rows.append([group,typ,n,m,r,y,y/y0,j,j*j,y0*j*j,y-y0*j*j,(y/y0)/(j*j),thr-v,thr-v-b])
    dump(out/'resistance317.tsv','group measure cells animals R value fold Rfold Rsquared predicted residual ratio threshold_gap gap_after_mean_rebound',rows)

@lru_cache(maxsize=384)
def basis(g0,cap,gh,tau,gs,duration,dt):
    # u is voltage displacement and w its delayed average. Currents in pA, conductance nS, C in pF.
    A=np.array([[-(g0+gs)/cap,-gh/cap],[1/tau,-1/tau]])
    assert g0>0 and gh>=0 and gs>=0 and cap>0 and tau>0
    q,v=np.linalg.eig(A)
    assert np.max(q.real)<0
    grid=np.linspace(0,duration,int(np.ceil(duration/dt))+1)
    mat=((v[None,:,:]*np.exp(q[None,:]*grid[:,None])[:,None,:])@np.linalg.inv(v))
    assert np.max(np.abs(mat.imag))<1e-8
    return mat.real
def run(g0,cap,gh,tau,stimulus,dt=.2):
    # duration, injected current, synaptic conductance, inhibitory reversal relative to baseline
    z=np.zeros(2);lo=0.;peak=0.
    for dur,current,gs,delta in stimulus:
        eq=(current+gs*delta)/(g0+gh+gs)
        b=basis(g0,cap,gh,tau,gs,dur,dt)
        u=b[:,0]@(z-eq)+eq
        lo=min(lo,u.min());peak=max(peak,u.max())
        z=b[-1]@(z-eq)+eq
    post=basis(g0,cap,gh,tau,0.,800.,dt)[:,0]@z
    top=post.argmax()
    return np.array([lo,z[0],z[0]-lo,post[top],top*800/(len(post)-1),peak])
def fit(out,dt):
    pulse=[(500,-200.,0.,0.)]
    r,t,s,_,_,_,_,_=DATA['WT']
    def pars(group,kind,h,tau):
        R,T=DATA[group][:2]
        return (1000/R-(h if kind=='steady' else 0),1000*T/R,h,tau)
    def calc(group,kind,h,tau,I=pulse):
        return run(*pars(group,kind,h,tau),I,dt)
    rows=[];syn=[]
    assert abs(calc('WT','fast',0.,70.)[3])<1e-7
    for kind in ['fast','steady']:
        for tau in [50.,100.,200.,400.]:
            h=brentq(lambda g:calc('WT',kind,g,tau)[2]-s,0.,5.)
            wt=calc('WT',kind,h,tau)
            assert abs(wt[2]-s)<1e-8
            for group in ['WT','HT','KO']:
                control=calc(group,kind,h,tau)
                for target,scale in [('current',1.),('excursion',wt[0]/control[0])]:
                    res=calc(group,kind,h,tau,[(500,-200*scale,0.,0.)])
                    if target=='excursion':assert abs(res[0]-wt[0])<1e-7
                    rows.append([kind,tau,group,target,h,-200*scale,*res[:5],*DATA[group][2:4]])
                rest,thr=DATA[group][4:6]
                for start_name,start in [('rest',rest),('held',-53.),('near',thr-1.)]:
                    for e in [-85.,-75.,-65.]:
                        for gs in [1.,5.,20.]:
                            for n in [1,6]:
                                pat=[(5.,0.,gs,e-start),(15.,0.,0.,0.)]*n
                                vmin,end,sag,rebound,lat,peak=calc(group,kind,h,tau,pat[:-1])
                                if start<e: assert peak>0.
                                if e<start: assert vmin<0.
                                syn.append([kind,tau,group,start_name,start,thr-start,e,gs,n,vmin,peak,end,
                                            rebound,lat,int(peak>=thr-start),int(rebound>=thr-start)])
    dump(out/'step317.tsv','R_proxy tau_feedback group match delayed_nS pA trough final sag rebound t_peak measured_sag measured_rebound',rows)
    dump(out/'train317.tsv','R_proxy tau_feedback group initial mV threshold_gap E nS pulses trough within_peak final post_peak t_peak within_hit post_hit',syn)
if __name__=='__main__':
    out=Path(sys.argv[1])
    arithmetic(out)
    fit(out,float(sys.argv[2]) if len(sys.argv)>2 else .2)
