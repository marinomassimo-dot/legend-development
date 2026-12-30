"""Chloride flux and the mixed reversal have separate boundaries.
Fixed-voltage illustrations only. No tissue time course, exposure or rate estimate."""
from math import exp,log
from synphys import write
from finite_drive import area


def main():
    rt=8.314462618*310.15/96485.33212*1000
    r=area(23.6)/area(14.4)
    def equilibrium(v):return 130*exp(v/rt)
    def factor(v):return v/rt/(exp(v/rt)-1)
    def relax(cl,v,q):return equilibrium(v)+(cl-equilibrium(v))*exp(-q*factor(v))
    out=[];bounds=[]
    for cl in (8,10.2,11.4821482,15):
        e=rt*log(cl/130)
        eg=rt*log((cl+3*10**(-.017))/135)
        for k in (3,6,9,12):
            ek=rt*log(k/140)
            for v in (-79.25,-75.51,-74,-73.62,-65,-55,-45,ek,ek+5,ek+10):
                out.append([cl,k,v,e,eg,ek,140*cl/130,cl-equilibrium(v),log(140*cl/(130*k)),eg-v])
    # Calibrate original relative permeability at -45 mV for 8 -> 10.2 mM.
    q=-log(1-2.2/(equilibrium(-45)-8))/factor(-45)
    assert abs(relax(8,-45,q)-10.2)<1e-10
    for v in (-80,-74,-70,-68,-65,-60,-55,-45):
        for during,after,label in ((r,r,'both'),(1,r,'gap'),(r,1,'train')):
            def delta(w):
                short=relax(10.2,v,w*q)
                long=relax(relax(8,-45,q*during),v,w*q*after)
                return long-short
            for w in (0,.1,.25,.5,1,2,4,8):
                limits=delta(w)
                bounds.append([v,label,w,equilibrium(v),relax(10.2,v,w*q),limits])
    write('direction','cl ko vm ecl egaba ek k_boundary passive_outward kcc_outward electrical_depolarizing',out)
    write('direction_gap','vm longer interval_relative_permeability eqcl short_cl added_mM',bounds)


if __name__=='__main__':main()
