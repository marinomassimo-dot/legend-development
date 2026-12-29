"""Audit provenance and joint signs in two P17 nuclear pools.
From repository root, python3 cell238.py OUT
"""
import mix179 as m
from junction215 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def run(out):
    features='WWOX GSR GCLC GCLM GSS GPX1 SLC1A2 SLC7A11 NQO1 PGD IDH1 ME1 GJA1 ATP1A2 KCNJ10 SLC6A11 ALDH7A1 GLUL ALDOC SOX9 SYN1 SNAP25 SYT1 MAP2'.split()
    m.PANEL=features
    d,k,x,h=m.read()
    rows=[];rat=[]
    for threshold in (1,2,3):
        F=np.stack([z>=threshold for z in h.values()])
        for j,key in enumerate(h):
            base=(F.sum(0)==1)&F[j]
            for strict in (0,1):
                if strict and key in ('Inh','Exc'):continue
                mask=base & ((x[:,-4:].sum(1)==0)&(h['Exc']+h['Inh']==0) if strict else True)
                if mask.sum()==0:continue
                for nbin in (1,5,10):
                    bins=np.searchsorted(np.quantile(d[mask],np.arange(1,nbin)/nbin),d)
                    ct=np.bincount((bins*2+k)[mask],minlength=2*nbin).reshape(-1,2)
                    w=ct.min(axis=1)
                    if sum(w)==0:continue
                    cells=[];pos=[];v=[];mean=[]
                    for z in (0,1):
                        ix=np.flatnonzero(mask&(k==z))
                        cells.append(len(ix))
                        pos.append((x[ix]>0).sum(axis=0))
                        v.append(x[ix].sum(axis=0))
                        mean.append(np.average(x[ix]/d[ix,None]*1e6,axis=0,weights=w[bins[ix]]/ct[bins[ix],z]))
                    head=[key,threshold,strict,nbin,sum(w)]
                    for t,g in enumerate(features):
                        def arm(z):return [cells[z],pos[z][t],v[z][t],mean[z][t]]
                        rows.append([*head,g,*arm(0),*arm(1),mean[1][t]/mean[0][t] if mean[0][t] else np.nan])
                    for g,b in [('GSR','SLC1A2'),('SLC1A2','GLUL'),('SLC1A2','ALDOC'),('SLC1A2','ATP1A2'),('GSR','GSS')]:
                        a,t=features.index(g),features.index(b)
                        r=[l[a]/l[t] if l[t]>0 else np.nan for l in mean]
                        rat.append([*head,g,b,*r,r[1]/r[0] if r[0] else np.nan])
    save(out,'cell','class h strict bins overlap gene c_n c_pos c_umi c_cpm k_n k_pos k_umi k_cpm ratio',rows)
    save(out,'ratios','class h strict bins overlap numerator denominator control mutant ratio',rat)
if __name__=='__main__':run(Path(sys.argv[1]))
