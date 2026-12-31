"""Re-read grouped public animal source workbooks at recording level. No cross-panel pairings."""
from slice_check import read
from tools_vt import *
import numpy as np
from itertools import product
def run(path):
    (n,d),(m,a),(b,t)=read(path,[7,8,11])
    assert (n,m,b)==('Figure 4','Figure 5','Figure S3')
    assert d['A1']=='Fig. 4d' and a['A37']=='Fig. 5g' and t['A1']=='Fig. S3e'
    out=[];unit=[]
    def record(label,units,arr):
        x,y=np.array(arr).T
        for j,(u,v)in enumerate(arr):unit.append([label,units,j+1,u,v,v-u])
        delta=y-x;est=delta.mean()
        loo=(delta.sum()-delta)/(len(x)-1)
        null=np.array(list(product([-1,1],repeat=len(x))))@delta/len(x)
        out.append([label,units,len(x),x.mean(),y.mean(),est,np.median(delta),(delta>0).sum(),(delta==0).sum(),(delta<0).sum(),loo.min(),loo.max(),(abs(null)>=abs(est)-1e-10).mean()])
    def cols(data,start,end,cc):
        return np.array([[data[c+str(i)]for c in cc]for i in range(start,end+1)])
    r=cols(d,5,16,'BC');assert np.all(r[:,0]==1)
    record('4d_block','AP_fraction',r)
    v=cols(a,41,46,'BCD')
    record('5g_block','mV',v[:,[0,1]])
    record('5g_both_vs_block','mV',v[:,[1,2]])
    w=cols(t,5,11,'CDEF')
    record('S3e_first','ms',w[:,:2])
    record('S3e_last','ms',w[:,2:])
    record('S3e_last_minus_first','ms',w[:,2:]-w[:,:2])
    write('axon_summary','panel unit n before after change median rises ties falls omit_min omit_max pair_signflip',out)
    write('axon_units','panel unit index_in_panel before after delta',unit)
    write('axon_input','url sha256',[['https://pmc-oa-opendata.s3.amazonaws.com/PMC7206118.1/41467_2020_15791_MOESM4_ESM.xlsx',sha(path)]])
if __name__=='__main__':run(Path(sys.argv[1]))
