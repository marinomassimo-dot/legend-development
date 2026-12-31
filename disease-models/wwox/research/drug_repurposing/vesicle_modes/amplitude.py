"""Sensitivity to published rounded SEMs and group assignment. No raw-data claim."""
from math import hypot,sqrt,gamma,pi
from tools_vt import write
import numpy as np
def s(t,nu):
    x=np.arange(0,10001)*(t/10000)
    y=(1+x*x/nu)**(-(nu+1)/2)
    return 1-2*gamma((nu+1)/2)/sqrt(pi*nu)/gamma(nu/2)*np.dot(y,np.r_[1,np.tile([4,2],4999),4,1])*(t/30000)
out=[]
for m,n in [(5,8),(8,5)]:
    for label,a,b in [('reported',.6,2.2),('low_sem',.55,2.15),('high_sem',.65,2.25)]:
        for mode in ('common','Welch'):
            if mode=='common':
                df=m+n-2
                se=sqrt(((m-1)*a*a*m+(n-1)*b*b*n)/df*(1/m+1/n))
            else:
                se=hypot(a,b)
                df=se**4/(a**4/(m-1)+b**4/(n-1))
            t=(17.8-13.6)/se
            out.append([m,n,label,mode,se,t,df,s(t,df),s(t,df)/2])
write('amplitude','n_smaller_mean n_larger_mean errors method se t df two_sided one_sided',out)
