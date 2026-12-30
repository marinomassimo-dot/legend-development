"""Finite chloride driving force under fixed pre-probe voltage.
The duration/charge transfer is hypothetical. No exposure or transporter kinetics inferred.
"""
from math import log,exp
from synphys import write


def area(tau):
    r=.45
    peak=log(tau/r)/(1/r-1/tau)
    return (tau-r)/(exp(-peak/tau)-exp(-peak/r))


def main():
    out=[];r=area(23.6)/area(14.4)
    mv=8.314462618*310.15/96485.33212*1000
    for v in [-60,-55,-45,-35,-25,-15]:
        # Zero net influx at 130*exp(V/RT) in the constant field equation.
        gap=130*exp(v/mv)-8
        assert gap>2.2
        a=-log(1-2.2/gap)
        for label,q in [('duration',r),('duration_times_frequency',r*5.6/6.4),('duration_times_both',r*5.6/6.4*55.1/54.2)]:
            for fraction in [0,.10,.25,.5,.75,1]:
                effective=1+fraction*(q-1)
                cl=gap*(1-exp(-effective*a))
                out.append([v,label,float(q),fraction,float(effective),float(gap+8),float(cl-2.2),float(2.2*(effective-1))])
    write('finite_drive','voltage scenario ratio fraction effective equilibrium added_mM fixed_force_added',out)
    limits=[]
    for d in (0,.05,.1,.13,.14,.25,.5,.66,.84,1,1.2821482,2):
        c=10.2+d
        h=3*10**(-.017)
        shift=mv*log((c+h)/(10.2+h))
        # Equal shift imposed via extra bicarbonate or CO2 at fixed pH.
        limits.append([d,shift,log(1+d/h,10),100*d/h,d/(2.2*(r-1))])
    write('finite_equivalence','extra_mM delta_E extra_pH fixed_pH_CO2_pct fixed_force_fraction',limits)


if __name__=='__main__':main()
