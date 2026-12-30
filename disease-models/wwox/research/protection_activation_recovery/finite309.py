"""Finite-volume thought experiment. Run finite309.py OUT. No fitted rates or intervention estimates."""
from pathlib import Path
import numpy as np
from itertools import product
from scipy.integrate import solve_ivp
from interaction249 import dump
import sys

K=35.; C=31.; R=C/K   # common concentration units, basal K outside = 1

def trace(a,b,g,h,r,t):
    # Input Cl and K loads already present at t=0. Only extracellular K has a sink.
    # c = Cl_i/R - 1, y = K_o - 1, q = net K transferred into sink per external volume.
    def f(u,z):
        c,y,q=z
        dc=g*np.log((1+y)*(C-r*R*(c-a))/((K+R*(c-a))*R*(1+c)))
        return [dc,-r*R*dc-h*y,h*y]
    sol=solve_ivp(f,(0,t[-1]),[a,b,0.],rtol=1e-10,atol=1e-12,t_eval=t,method='DOP853',max_step=.15)
    assert sol.success
    c,y,q=sol.y
    ci=R*(1+c);co=C-r*R*(c-a);ki=K+R*(c-a)
    assert min(min(ci),min(co),min(ki),min(1+y))>0
    np.testing.assert_allclose(r*ci+co,r*R*(1+a)+C,atol=1e-9,rtol=0.)
    np.testing.assert_allclose(r*ki+1+y+q,r*K+1+b,atol=1e-9,rtol=0.)
    if not r:np.testing.assert_allclose(y,b*np.exp(-h*t),atol=1e-9)
    return c,y,ci,co

def main(out):
    t=np.array([0.,.1,.25,.5,1.,2.,4.,8.])
    result=[]
    for a,b,h,r in product([.5,1.],[0.,.5,1.,2.],[.25,1.,4.],[0.,.5,2.,4.]):
        c,y,u,v=trace(a,b,1.,h,r,t)
        d,z,U,V=trace(a,b,2.,h,r,t)
        # chloride only, then HCO3 permeability .2, outside 6, inside 3.75 in K-rest units.
        # p = intracellular pH difference at equal CO2 necessary to match the reference.
        x=np.log(U/V)-np.log(u/v)
        target=((u+.75)*(V+1.2)/(v+1.2)-U)/.75
        for j,s in enumerate(t):
            eq=np.log10(target[j]) if target[j]>0 else np.nan
            e=[np.log((U[j]+.75*10**p)/(V[j]+1.2))-np.log((u[j]+.75)/(v[j]+1.2))for p in (0,-.1,.1)]
            result.append([a,b,h,r,s,c[j],d[j],y[j],z[j],x[j],*e,eq])
    dump(out/'finite309.tsv','cl_load k_load sink volume_ratio time cl_ref cl_fast k_ref k_fast e_cl_delta e_mix_delta e_acid_delta e_base_delta pH_cancel',result)
if __name__=='__main__':main(Path(sys.argv[1]))
