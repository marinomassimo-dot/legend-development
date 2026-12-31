"""Ertunc et al. 2007 Figs. 1–2. No cell or slice independence beyond sensitivity assumptions."""
from tools_vt import *
import numpy as np
from math import sqrt,log,exp,erfc
from itertools import product
raw=[(.1,[303.1,22.9,276.8,27.5],[576.,15.9,503.8,19.4]),
     (1,[180.1,48.4,165.8,31.3],[222.,24.6,212.,54.1]),
     (10,[2.1,.3,1.33,.1],[2.86,.8,.90,.1]),
     (20,[1.7,.1,1.1,.1],[1.12,.1,.70,.1]),
     (30,[1.1,.2,.7,.1],[.70,.1,.30,.1])]
def run():
    out=[];profiles=[];thresholds=[]
    for f,e,i in raw:
        x,s=np.array([*e,*i]).reshape(4,2).T
        lr=np.log(x)@[1,-1,-1,1]
        z=s/x
        se=np.linalg.norm(z)
        pair=[z[0]**2+z[1]**2,z[2]**2+z[3]**2]
        out.append([f,*e,*i,x[1]/x[0],x[3]/x[2],exp(lr),se,exp(lr-1.96*se),exp(lr+1.96*se),erfc(abs(lr)/se/sqrt(2)),(x[0]-x[1])/np.hypot(*s[:2]),(x[2]-x[3])/np.hypot(*s[2:])])
        for gain,rho in product([1,1.25,1.5],[-.5,0,.5]):
            dev=gain*sqrt(sum(pair)-2*rho*sqrt(pair[0]*pair[1]))
            thresholds.append([f,gain,rho,exp(lr-1.96*dev),exp(lr+1.96*dev)])
        if f>=10:
            for j in (1,5,10,20,50,100,200):
                t=(j-1)/f
                d=np.exp(-t/x)
                profiles.append([f,j,t,*d,d[0]-d[1],d[2]-d[3]])
    write('depression','Hz E0 SE0 E1 SE1 I0 I0_SE I1 I1_SE ratio_E ratio_I I_over_E se_log approx_lo approx_hi approx_two_sided E_t I_t',out)
    write('depression_sensitivity','Hz SE_multiplier log_effect_correlation approx_lo approx_hi',thresholds)
    write('depression_shapes','Hz pulse seconds E0 E1 I0 I1 diff_E diff_I',profiles)
if __name__=='__main__':run()
