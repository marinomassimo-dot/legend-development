"""Steady-state sign checks only. No fitted time courses or patient parameters.
Run python3 threshold260.py OUT. Concentrations in mM except protons in nM.
"""
from pathlib import Path
from math import log10,log,exp,inf,isfinite
from itertools import product
import sys
from interaction249 import dump
def h(ph):return 10**(9-ph)
def sat(y,k):return y/(y+k)
def passive(no=152,ni=15,po=7.3,pi=7.2,qo=.5):
    """1 Na + Q inward for 1 H outward. Ideal activities."""
    return qo*(no/ni)*h(pi)/h(po)
def product_eq(no=152,ni=15,po=7.3,pi=7.2,qo=.5,kg=1.57,kn=31,kh=100):
    """Solve Eq 1 for the zero of the difference of occupancy products, PMID 28272791."""
    x=sat(qo,kg)*sat(h(pi),kh)*sat(no,kn)/(sat(h(po),kh)*sat(ni,kn))
    return kg*x/(1-x) if x<1 else inf
def net(q,no,ni,po,pi,qo,kg=1.57,kn=31,kh=100):
    return sat(qo,kg)*sat(h(pi),kh)*sat(no,kn)-sat(q,kg)*sat(h(po),kh)*sat(ni,kn)
def direction(x):
    return 'near_zero' if abs(x)<1e-8 else 'out' if x>0 else 'in'
def reversal(o):
    signs=[];flip=[]
    h0=(152,15,7.3,7.2,.5)
    pub=product_eq(*h0);target=passive(*h0)
    assert round(pub,4)==3.8992
    for name,q in [('published_zero',pub),('ideal_zero',target)]:
        for ni,dhi,dho,qo in product([15,17,20,25],[0,.05,.12,.25],[-.04,0,.04],[.25,.5,.75]):
            for added in [0,(ni-15)/6]:
                if not added and ni==15 and any(z[:5]==[name,ni,dhi,dho,qo]for z in signs):continue
                args=(152,ni,7.3+dho,7.2-dhi,qo)
                th=passive(*args);kin=product_eq(*args)
                qi=q+added
                a=log(qi/th);b=-net(qi,*args)
                assert abs(a-log(qi*ni/(qo*152))+log(10)*(.1+dhi+dho))<1e-10
                if isfinite(kin):assert abs(net(kin,*args))<1e-11
                signs.append([name,ni,dhi,dho,qo,added,qi,th,kin,a,b,direction(a),direction(b),th-qi])
        for ni in [15,17,20,25]:
            for q1 in (.25,.5,.75):
                # equality pi=po-log10(qi*ni/qo/no)
                acid=7.2-7.3+log10(q*ni/(q1*152))
                flip.append([name,ni,q1,acid,passive(152,ni,7.3,7.08,q1)-q])
    dump(o/'phase260.tsv','initial Na_i pHi_fall pHo_rise Q_o added_Q_i Q_i ideal_zero product_zero dG_in_over_RT product_out_over_P ideal_direction product_direction ideal_Q_gap',signs)
    dump(o/'flip260.tsv','initial Na_i Q_o max_pHi_fall_for_outward extra_Q_i_to_equal_at_drop_012',flip)
    terms=[]
    for fac in (.1,.5,1,2,10,1e3,1e6):
        ks=(fac*1.57,fac*31,fac*100)
        t=product_eq(*h0,*ks)
        # denominator-only saturation leaves the mass action zero unchanged.
        terms.append([fac,t,passive(*h0),-net(target,*h0,*ks)])
    dump(o/'saturation260.tsv','all_Km_multiplier product_zero ideal_zero product_out_at_ideal_over_P',terms)
def independent(o):
    # PMID 11850497 Table 3. Row-wise values are separate oocyte preparations.
    tab=[]
    for no,ni,po,v in [(85,5,6,1),(85,5,7,10.5),(85,5,8,27),(96,5,7.3,10),(96,10,7.3,8),(96,30,7.3,2.7),(96,100,7.3,1.1)]:
        args=(no,ni,po,7.3,.01)
        tab.append([no,ni,po,v,passive(*args)/.01,product_eq(*args)/.01])
    dump(o/'static260.tsv','Na_o Na_i pH_o experimental_ratio ideal_ratio transferred_product_ratio',tab)
    # PMID 8757252 Table 1. Different cells and peak times, combine ONLY as boundary cases.
    t=[]
    for cond,h0,n0,dh,dn in [('Glu',54.6,15,15.6,13.2),('Asp',54.6,15,10.4,6.1),('Glu_HEPES',81.7,11.9,43.7,12)]:
        for title,frac in [('Na_peak_only',1),('both_peaks',1),('half_sodium',.5),('Na_recovered',0)]:
            hi=h0 if title=='Na_peak_only'else h0+dh
            min_dn=n0*(hi/h0-1)
            t.append([cond,title,h0,n0,hi,n0+frac*dn,log10(hi/h0),min_dn,min_dn/dn,hi/h0/(1+frac*dn/n0)])
    dump(o/'timing260.tsv','source scenario H_start Na_start H_case Na_case pHi_fall min_extra_Na_to_offset fraction_peak_Na needed_Q_relative',t)
def redistribute(o):
    t=[];no=152;qo=.5
    for q in (product_eq(),passive()):
        for acid,loss,rho,source,gain in product([0,.12,.25],[0,.25,.5],[1,4],[0,.5,1],[0,10/6]):
            # Na conserved across an activated volume and an aggregate neighboring volume.
            # loss = fraction of initial excess Na dispersed. Independent Q and H changes.
            na=15+10*(1-loss);nb=15+10*loss/rho
            assert abs(na-15+rho*(nb-15)-10)<1e-12
            # source is fraction of extra proton load transferred in the same proportion as Na.
            # identical linear buffering with respect to free proton concentration for illustration.
            p=7.2-log10(1+(10**acid-1)*(1-source*loss))
            u=7.2-log10(1+(10**acid-1)*source*loss/rho)
            th1=passive(no,na,7.3,p,qo);th2=passive(no,nb,7.3,u,qo)
            t.append([q,acid,loss,rho,source,gain,na,nb,p,u,th1,th2,direction(log((q+gain)/th1)),direction(log(q/th2))])
    dump(o/'share260.tsv','Q_i initial_acid Na_dispersed volume_ratio acid_share added_Q_i Na_local Na_neighbor pH_local pH_neighbor threshold_local threshold_neighbor local neighbor',t)
def compartments(o):
    tab=[]
    for label,q in [('published_zero',product_eq()),('ideal_zero',passive())]:
        for condition,qo in [('mouse_ISF',.08),('rat_hipp',.1934),('rat_cortico_striatal',.385),('study',.50),('mouse_CSF',.517)]:
            for ni,drop in [(15,0),(25,0),(25,.12)]:
                args=(152,ni,7.3,7.2-drop,qo)
                zero=passive(*args)
                tab.append([label,condition,q,qo,ni,drop,zero,product_eq(*args),direction(q-zero),direction(-net(q,*args)),q*qo/zero])
    dump(o/'compartments260.tsv','initial context Q_in Q_out Na_in acidification ideal_zero product_zero ideal product ideal_external_switch',tab)
if __name__=='__main__':
    out=Path(sys.argv[1]);reversal(out);independent(out);redistribute(out);compartments(out)
