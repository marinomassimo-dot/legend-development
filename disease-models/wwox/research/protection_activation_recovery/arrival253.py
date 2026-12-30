"""Public PV basket axon source workbook. Descriptive paired effects, no animal independence.
python3 arrival253.py SOURCE.xlsx OUT
"""
import sys,hashlib,itertools
from pathlib import Path
import numpy as np
from cx241 import workbook
from ph242 import save
PIN='d1e76ccf189da44e6410dd11592b279c0f8057affd6c4b0ff94e43c62175d5f3'
def run(path,out):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==PIN
    wb=dict(workbook(path))
    def data(name,lo,hi,cols):
        assert np.array_equal([wb[name]['A'+str(k)]for k in range(lo,hi+1)],np.arange(hi-lo+1)+1)
        return np.array([[wb[name][c+str(i)]for c in cols]for i in range(lo,hi+1)],float)
    est=[]
    def pair(code,units,z):
        n=len(z)
        v=z[:,1]-z[:,0]
        lo=(v.sum()-v)/(n-1)
        est.append([code,units,n,*z.mean(0),v.mean(),np.median(v),v.min(),v.max(),int((v>1e-8).sum()),
            int((v< -1e-8).sum()),*np.quantile(v,[.25,.75]),lo.min(),lo.max()])
    def interaction(key,zz):
        pair(key+'_first','ms',zz[:,:2])
        pair(key+'_late','ms',zz[:,2:])
        pair(key+'_late_minus_first','ms',zz[:,2:]-zz[:,:2])
    distal=data('Figure 3e',6,12,'BCDEF')
    distance=data('Figure 3f',5,20,'BCD')
    # Repeated distal AP93 rows agree with the distance plot, so do not count twice.
    assert np.allclose(distal[:,[0,3,4]],distance[distance[:,0]>100])
    interaction('F3e_93',distal[:,1:])
    interaction('S3e_300',data('Figure S3',5,11,'CDEF'))
    interaction('S2d_IPSC93',data('Figure S2',6,11,'BCDE'))
    pair('S6e_hyper','ms',data('Figure S6',5,11,'BC'))
    trans=data('Figure 4',5,16,'BC')
    assert (trans[:,1]<1).sum()==7 and (trans[:,0]==1).all()
    pair('F4d_arrivals','fraction',trans)
    v=data('Figure 5',5,16,'BC')
    pair('F5c_axon','mV',v)
    cross=data('Figure 5',23,34,'BC')
    assert np.allclose(cross[:,1],v[:,1])
    pair('F5e_soma_axon','mV',cross)
    o=data('Figure 5',41,46,'BCD')
    pair('F5g_axon','mV',o[:,:2])
    pair('F5g_added_ouabain','mV',o[:,1:])
    pair('F5g_combined_vs_control','mV',o[:,[0,2]])
    pair('S5c','mV',data('Figure S5',5,15,'BC'))
    for tag,i,j,unit in [('soma_rest',5,26,'mV'),('axon_rest',31,43,'mV'),('soma_R',48,72,'MOhm'),('axon_R',77,96,'MOhm')]:
        pair('TS1_'+tag,unit,data('Table S1',i,j,'BC'))
    save(out/'arrival253.tsv','contrast unit recordings before after paired_diff median_diff min max increased decreased p25 p75 omit_min omit_max',est)
    # Series are paper fits for ONE pattern of 178 APs. Descriptive within-sequence summaries only.
    vels=data('Figure 3g',5,182,'BC')
    ini=data('Figure 3h',4,181,'BC')
    rows=[]
    for name,q in [('speed_m_s',vels),('site_um',ini)]:
        for i,j in [(1,1),(1,18),(1,89),(93,93),(90,178),(161,178),(1,178)]:
            p=q[i-1:j]
            rows.append([name,i,j,*p.mean(0),np.median(p[:,1]/p[:,0]),int((p[:,1]<p[:,0]).sum())])
    save(out/'train253.tsv','series first_AP last_AP mean_C mean_Z median_ratio n_decreased',rows)
    # Best- and worst-case pairing, conditional on F4d and F5c actually sharing all records.
    # No numeric IDs are propagated across sheets as if they were verified neuron identifiers.
    deficit=1-trans[:,1]
    outlier=np.sort(deficit)[::-1]
    bounds=[]
    for name,q in [('delta',v[:,1]-v[:,0]),('level',v[:,1])]:
        v1=np.sort(q)
        rv=[np.corrcoef(s,outlier)[0,1]for s in (v1,v1[::-1])]
        contrasts=[s[:7].mean()-s[7:].mean()for s in (v1,v1[::-1])]
        bounds.append([name,len(q),int((deficit>0).sum()),*rv,*contrasts,outlier[:2].sum()/deficit.sum(),outlier[:4].sum()/deficit.sum()])
    save(out/'identity253.tsv','voltage_measure records with_failure min_r max_r min_group_delta_mV max_group_delta_mV top2_deficit_share top4_deficit_share',bounds)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
