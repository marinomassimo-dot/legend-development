"""Partial restoration. Functional gain over each active component under equal inputs."""
from pathlib import Path
import numpy as np
from synphys import write
import sys


def main(folder):
    data=[];each=[];cost=[]
    for fit,shape in enumerate(('primary','ordinary')):
        a=np.genfromtxt(folder/f'rebuilt_{fit}.tsv',names=True,dtype=None,encoding='utf-8').reshape(96,2,2,3,10)
        z=np.loadtxt(folder/f'partial_{fit}.tsv',skiprows=1).reshape(96,2,3,2,2,5,9,11)
        assert np.array_equal(a[:,0,0,0,0]['id'],z[:,0,0,0,0,0,0,0])
        assert (z[...,8]==8192).all() and (z[...,10]<=z[...,9]).all()
        assert np.all(z[...,5]==np.arange(5)[:,None]/4) and np.all(z[...,6]==np.arange(9)/8)
        assert np.all(z[...,3]==np.arange(2)[:,None,None,None]) and np.all(z[...,4]==np.arange(2)[:,None,None])
        assert np.all(z[...,1]==np.array([1,4])[:,None,None,None,None,None])
        assert np.all(z[...,2]==np.array([1,4,12])[:,None,None,None,None])
        # Counts can only rise at a more positive reversal.
        assert (np.diff(z[...,9:11],axis=-2)>=0).all() and (np.diff(z[...,9:11],axis=-3)<=0).all()
        for h,t,g,i in [(0,0,0,5),(1,0,0,6),(1,0,8,7),(0,4,0,8),(1,4,0,9)]:
            for j,name in enumerate(('any','pre')):
                diff=z[:,:,:,h,:,t,g,9+j].swapaxes(2,3)-a[name][...,i]*8192
                assert np.max(abs(diff))<.01
        base0=a['any'][:,:,0,:,0]
        ref=base0-a['any'][:,:,0,:,1]
        high_ref=a['by15'][:,:,1,:,1]
        def response(long,step,extra):
            q=z[:,:,:,long,:,step,extra,:]
            return base0-q[...,0,9]/8192,(q[...,1,9]-q[...,1,10])/8192
        v0,h0=response(0,0,0)
        eligible=(ref>=.10)&(high_ref>=.8)
        deficit=eligible&(v0<=ref-.10)
        def useful(x,y):
            v,h=x;w,r=y
            return (v>=w+.05)&(h>=.80)&(h>=high_ref-.05)&(h>=r-.05)
        def recovery(x):
            return deficit&useful(x,(v0,h0))&(x[0]>=ref-.05)
        for t in range(5):
            single=response(0,t,0)
            for load in (0,4,8):
                kinetics=response(1,0,load)
                for removal in ('fixed','coupled'):
                    left=load if removal=='fixed' else load*(4-t)//4
                    both=response(1,t,left)
                    f=recovery(single);k=recovery(kinetics);b=recovery(both)
                    over=useful(both,single)&useful(both,kinetics)
                    for j,n in enumerate((1,4,12)):
                        head=[shape,n,t/4,load/8,removal,left/8]
                        def report(what):
                            a0,a1,x,y,w,c=[what(m[:,:,j]) for m in (eligible,deficit,f,k,b,over)]
                            return [int(sum(z)) for z in (a0,a1,x,y,x|y,w,w&~(x|y),w&~(x|y)&c,(x|y)&~w)]
                        data.append(head+report(lambda m:m.all(axis=1)))
                        for l,q in enumerate((1,4)):
                            each.append(head+[q]+report(lambda m:m[:,l]))
                        # Compare the kinetic counterfactual to the same fixed load after restoration.
                        failed=(both[1]<.8)|(both[1]<high_ref-.05)|(both[1]<h0-.05)
                        count=lambda r:int(sum(np.any((r&deficit)[:,:,j],axis=1)))
                        cost.append(head+[count(f&~b),count(f&~b&failed),count(f&~b&(both[0]<=single[0]-.05)),count(b&~f)])
    h='shape contacts restored initial_load law remaining_load '
    cols='eligible deficit shift kinetic either pair unique passes_both lost'
    write('partial_common',h+cols,data)
    write('partial_each',h+'probe '+cols,each)
    write('partial_cost',h+'lost_position failed_cue veto_drop gained_position',cost)


if __name__=='__main__':main(Path(sys.argv[1]))
