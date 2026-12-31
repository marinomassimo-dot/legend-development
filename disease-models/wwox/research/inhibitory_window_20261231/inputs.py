"""GSE158684. Count marker combinations without assigning physiology.
python3 inputs.py MATRIX_DIRECTORY OUTPUT [local cached genes.npz]
"""
from pathlib import Path
import numpy as np,sys,csv,hashlib
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'presynaptic_nad_20261229'))
import nuclei as nu

def compare(data,out,cache=None):
    if cache:
        d=np.load(cache)
        i={g:k for k,g in enumerate(d['genes'])}
        a=d['counts']
        ko=d['ko']
    else:
        _,i,a,ko,_=nu.read(data)
    assert a.shape==(31017,6102) and ko.sum()==2920 and a.sum()==35140164
    read=lambda g:a[i[g]]
    h=lambda g:read(g)>0
    hit=lambda s:sum(h(g).astype(int) for g in s.split())
    n=a.sum(axis=0)
    inh=hit('GAD1 GAD2 SLC32A1')
    exc=hit('SLC17A7 CAMK2A SATB2 NEUROD6')
    base=(inh>=2)&(exc<2)
    tight=(inh>=2)&(exc==0)
    p=h('PVALB')
    c=h('CCK')
    fast=h('LHX6')&(hit('KCNC1 KCNC2')>0)&~h('SST')
    other=h('CNR1')&(hit('SNCG VIP HTR3A CXCL14')>0)
    state=(hit('DCX SOX11')>0)*1+2*h('CALB1')
    q=(p*1+c*2)
    caps={'all':np.ones_like(ko),'inhibitory':base,'tight':tight,'excitatory':(exc>=2)&(inh==0),
          'p_only':base&(q==1),'c_only':base&(q==2),'joint':base&(q==3),'neither':base&(q==0),
          'p_anchor':base&p&fast,'c_anchor':base&c&other,
          'fast_no_marker':base&fast&~other,'other_no_marker':base&other&~fast}
    keys='SYN2 PVALB CCK CNR1 KCNC1 SYT2 CPLX1 SYT1 SYT7 DOC2A DOC2B GAD1 GAD2 SLC32A1 SLC6A1 CACNA1A CACNA1B SNAP25 SYP PPARGC1A ATP2B2 WWOX'.split()
    with (out/'support.tsv').open('w')as f,(out/'profile.tsv').open('w') as f1:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        v=csv.writer(f1,delimiter='\t',lineterminator='\n').writerow
        fmt=lambda x:round(float(x),6)
        w('set balance ctrl ko mass ctrl_in ko_in strata ctrl_umi ko_umi'.split())
        v('set balance gene ctrl_nuc ko_nuc ctrl_raw ko_raw ctrl_cpm ko_cpm ratio ctrl_det ko_det'.split())
        for name,group in caps.items():
            dep=np.floor(2*np.log2(n)).astype(int)
            for mode,z in [('raw',dep*0),('depth',dep),('state',dep*4+state),('mix',16*dep+4*state+q)]:
                if mode=='mix' and name not in ('inhibitory','tight'):continue
                arms=[group&~ko,group&ko]
                tab=np.array([np.bincount(z[t],minlength=z.max()+1) for t in arms])
                support=np.min(tab,axis=0)
                weights=np.array([t.astype(float) if mode=='raw' else t*support[z]/np.maximum(1,k[z]) for k,t in zip(tab,arms)])
                sums=weights@n
                w([name,mode,*tab.sum(axis=1),int(support.sum()) if mode!='raw' else '',*(weights>0).sum(axis=1),sum(support>0),*map(fmt,sums)])
                if min(sums)<=0:continue
                for g in keys:
                    y=read(g)
                    aa=[(y[t]>0).sum() for t in arms]
                    v0=weights@y/sums*1e6
                    det=(weights@(y>0))/weights.sum(axis=1)
                    v([name,mode,g,*aa,*[y[t].sum() for t in arms],*map(fmt,v0),fmt(v0[1]/v0[0]) if v0[0]>0 else '',*map(fmt,det)])
if __name__=='__main__':compare(*map(Path,sys.argv[1:]))
