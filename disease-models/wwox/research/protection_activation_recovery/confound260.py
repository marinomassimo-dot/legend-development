"""Post hoc composition check for a sparse P17 Slc38a1 signal. No replicate inference."""
from pathlib import Path
import numpy as np
from pooled256 import Counts
from interaction249 import dump
from itertools import product
import sys
marker='RBFOX3 CAMK2A SLC17A7 SATB2 GAD1 GAD2 SLC32A1 SYN1 SNAP25 SYT1 MAP2'
other='SOX10 MOG PLP1 OLIG2 P2RY12 CX3CR1 TYROBP PECAM1 CLDN5 KDR FLT1 PDGFRB RGS5'
genes='SLC38A1 SLC38A3 ATP1A2 GLUL GLS SLC4A4 GJA1 SLC1A2 SLC1A3 WWOX'.split()
def main(o):
    d=Counts();gates=d.select();neu=d.calls(marker);rest=d.calls(other)
    a=d.arm
    counts=d.get('SLC38A1')[:,0]
    x=counts/d.depth*1e6
    support=[];out=[];mix=[]
    panels=('AQP4 ALDH1L1 HEPACAM SLC1A3','HEPACAM ALDH1L1 SOX9 GLUL','HEPACAM ALDH1L1 SOX9 AQP4')
    nm=d.get(marker).sum(1)/d.depth*1e6
    for name in ('Astro','A_alt','Exc','Inh','Myeloid','Oligo','Endo'):
        mask=gates[name]
        for c in (0,1):
            t=mask&(a==c)
            mix.append([name,c,t.sum(),counts[t].sum(),(counts[t]>0).sum(),np.mean(x[t])if t.any()else np.nan,np.mean(nm[t])if t.any()else np.nan])
    # Upper bound assuming all measured neuronal panel RNA is leakage
    # from mean Exc or Inh expression in the same arm. Selective capture or
    # another donor population can violate this intentionally simple model.
    ceilings=[]
    for arm in (0,1):
        highest=max(x[5]/x[6]for x in mix if x[1]==arm and x[0]in ('Exc','Inh'))
        for gate,n,_,_,_,signal,panel in mix:
            if n==arm and gate in ('Astro','A_alt'):
                ceiling=panel*highest
                ceilings.append([gate,n,signal,panel,highest,ceiling,signal/ceiling])
    dump(o/'ceiling260.tsv','gate loss observed_cpm neuronal_panel_cpm max_donor_ratio max_mixed_cpm min_selectivity',ceilings)
    for name,markers in zip(('Astro','A_alt','independent'),panels):
        # Exclude two or more markers in any competing gate, as in the two published masks.
        mask=(d.calls(markers)>=2)&np.stack([v<2 for k,v in d.broad.items()if k!='Astro']).all(0)
        if name!='independent':assert np.array_equal(mask,gates[name])
        for method,bins in product(('base','class','competing','exact_glia','low_neuron','zero_neuron','no_myeloid'),(1,5,10)):
            pattern=[np.minimum(4,neu)]
            sel=mask.copy()
            if method=='base':pattern=None
            if method=='competing':pattern.append(np.minimum(2,rest))
            if method=='exact_glia':pattern.extend((d.get(markers)>0).T)
            if method=='low_neuron':sel&=(neu<=1)
            if method=='zero_neuron':sel&=(neu==0)
            if method=='no_myeloid':sel&=(d.broad['Myeloid']==0)
            if not sel.any():continue
            u,w=d.weight(sel,bins,pattern)
            if u==0:continue
            z=d.layer(w,d.loc(' '.join(genes)))
            for j,g in enumerate(genes):
                l,h=[e[0][j]for e in z]
                out.append([name,bins,method,u,g,z[0][1][j],z[1][1][j],l,h,h/l if l>0 else np.nan])
            rows=[]
            for c in (0,1):
                take=(a==c)&(w>0)
                den=w[take];v=x[take];n=counts[take]
                full=den@v/den.sum()
                s=den @ np.sign(n)/den.sum()
                keep=den.sum()>den
                leave=((den@v-den[keep]*v[keep])/(den.sum()-den[keep]))if keep.any()else [np.nan]
                rows.extend([len(v),int((n>0).sum()),full,s,min(leave),max(leave),max(den*v)/sum(den*v) if full>0 else np.nan])
            support.append([name,bins,method,u,*rows,rows[11]/rows[5]if rows[5]>0 else np.nan])
    dump(o/'sparse260.tsv','gate bins method overlap ctrl_n ctrl_positive ctrl_mean ctrl_fraction ctrl_min ctrl_max ctrl_max_share loss_n loss_positive loss_mean loss_fraction loss_min loss_max loss_max_share worst_single_each',support)
    dump(o/'admixture260.tsv','gate bins method overlap gene raw_ctrl raw_loss mean_ctrl mean_loss ratio',out)
    dump(o/'enrichment260.tsv','class loss n UMI positive CPM neuronal_panel_CPM',mix)
if __name__=='__main__':main(Path(sys.argv[1]))
