"""One-substrate sensitivity. No RNA-to-protein transformation or in vivo fit."""
import argparse
from pathlib import Path
from pv_transfer import save


def sim(out):
    rows=[]
    # Mouse recombinant, PMID 16081425 Tables 1 and 2, equation 1.
    # Km(ATP), kcat, K_is(GSH), K_ii(GSH). mM and s^-1.
    mouse={'free':(5.,1.9,1.3,0.4),'bound':(.87,8.2,6.5,3.9)}
    def rate(enz,a,h):
        k,v,ks,ki=mouse[enz]
        return v*a/(k*(1+h/ks)+a*(1+h/ki))
    for a0,a1 in [(3.,2.7),(3.,2.),(3.,1.),(2.,1.),(1.,.5)]:
        for h0,h1 in [(0.,0.),(1.,1.),(3.,3.),(5.,5.),(3.,2.),(3.,1.),(5.,3.)]:
            def velocities(f):
                return [(1-f)*rate('free',a,h)+f*rate('bound',a,h) for a,h in [(a0,h0),(a1,h1)]]
            for f in [0,.10,.25,.5,1.]:
                u,v=velocities(f)
                # Compare two hypothetical enzyme compositions calibrated to equal initial activity.
                x,y=velocities(1.)
                rows.append([a0,a1,h0,h1,f,u,v,v/u,(v/u)/(y/x)])
    save(out/'gclreserve_mouse.tsv','atp_pre atp_load gsh_pre gsh_load assumed_bound pre load retained relative_to_fully_bound_retention',rows)
    # Human recombinant illustration, PMID 21657237, Tables 1-2.
    # Simple saturation versus a sensitivity only with the reported possible common substrate inhibition range.
    rows=[]
    for a0,a1 in [(3.,2.7),(3.,2.),(3.,1.),(2.,1.),(1.,.5)]:
        for ki in [None,2.,3.,4.]:
            def retained(k):
                v=lambda a:a/(k+a+(a*a/ki if ki else 0))
                return v(a1)/v(a0)
            for name,k0,k1 in [('central',2.68,.44),('narrow',2.49,.52),('wide',2.87,.36)]:
                u,v=retained(k0),retained(k1)
                rows.append([a0,a1,ki if ki else 'none',name,k0,k1,u,v,u/v])
    save(out/'gclreserve_human.tsv','atp_pre atp_load ki_stress scenario Km_free Km_bound free_retained bound_retained relative_retained',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    sim(p.parse_args().out)
