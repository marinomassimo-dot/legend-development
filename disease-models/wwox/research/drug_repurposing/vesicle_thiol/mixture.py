"""Sensitivity model, not deconvolution. RNA fractions are neither counts nor measurements of cell identity."""
from tools_vt import *
import numpy as np,gzip
from carrier import data
def human(files):
    _,labs,raw,_,a,b=next(data(files))
    labels=sorted([n for n in labs if n.startswith(a)])+sorted([n for n in labs if n.startswith(b)])
    assert len(labels)==6
    z={g:x[[labs.index(s)for s in labels]] for g,x in raw.items()}
    select='WWOX GAD1 GAD2 SLC32A1 SLC17A7 TUBB3 SOX2 VIM NES HES1 DCX NEUROD6 FOXP2 SATB2 STMN2 SYP NPTX2 AQP4 ALDH1L1 GFAP SLC1A2 SLC1A3 G6PD PGD PGLS GSR SLC25A39 PRDX2 GSS PFKFB3 ATP6V1A ATP6V0A1'.split()
    out=[]
    for g in select:
        if g not in z:continue
        y=z[g]
        out.append([g,*y,y[2:].mean()/y[:2].mean() if y[:2].sum() else None])
    write('organoid_mix','gene '+' '.join(labels)+' mean_fold',out)
    tests=[]
    # Restrict to simple models with two invariant RNA sources. The positive signature and the negative marker
    # are assumed exclusive, equal per unit source in all libraries. The implied fractions must satisfy both.
    for hi,lo in [('GAD1','SLC17A7'),('SLC32A1','SLC17A7'),('GAD2','SLC17A7'),('GAD1','SATB2'),('SLC32A1','NEUROD6')]:
        u,v=z[hi],z[lo]
        a=u[2:].mean()/u[:2].mean()
        b=v[2:].mean()/v[:2].mean()
        if not (a>1>b):continue
        f=(1-b)/(a-b)
        first=f*u/u[:2].mean()
        second=1-(1-f)*v/v[:2].mean()
        for g in 'G6PD PGD PGLS GSR SLC25A39 GSS ATP6V1A'.split():
            y=z[g];r=y[2:].mean()/y[:2].mean()
            # source ratio needed if group means alone are all that is known
            s=(r-b)*(1-f)/((a-r)*f)
            predicted=1+first*(s-1)
            pred_y=y[:2].mean()*predicted/(1+f*(s-1))
            tests.append([hi,lo,g,a,b,r,f,f*a,s,int(min(first.min(),second.min())>=0 and max(first.max(),second.max())<=1),
                          max(abs(first-second)),np.max(abs(pred_y-y))/y[:2].mean()])
    write('mixture_bound','positive negative target high_fold low_fold mean_fold inferred_wt_fraction inferred_ko_fraction high_low_needed all_in_bounds maximum_fraction_gap peak_resid_in_WT_mean',tests)
def cage(files):
    base=files/'geo/GSE126075'
    with gzip.open(next(base.glob('*TPMexpression_all_genes*.gz')),'rt')as f:
        it=csv.reader(f,delimiter='\t')
        assert next(it)==['Gene','hNSC','Neurons','hNSC_WWOX_del','Neurons_WWOX_del']
        z={}
        for r in it:
            if r[0] in z:raise ValueError(r[0])
            z[r[0]]=np.array(r[1:],float)
    a=np.stack(list(z.values()))
    out=[]
    for idx,group in enumerate(['precursors','neurons']):
        x,y=a[:,idx],a[:,idx+2]
        nz=np.minimum(x,y)>=1
        ref=2**np.median(np.log2(y[nz]/x[nz]))
        total=y.sum()/x.sum()
        for gene in 'WWOX G6PD PGD PGLS GSS SLC25A39 PRDX2 GSR GCLC GCLM GAD1 GAD2 SLC32A1 PFKFB3 ATP6V1A ATP6V0A1'.split():
            if gene not in z:continue
            u,v=z[gene][idx],z[gene][idx+2]
            rat=v/u if u else None
            out.append([group,gene,u,v,rat,int(nz.sum()),x.sum(),y.sum(),ref,rat/ref if u else None,rat/total if u else None])
    write('cage_scale','stage gene control silenced raw n_both_ge1 control_sum silenced_sum median_ratio rel_median rel_total',out)
if __name__=='__main__':human(Path(sys.argv[1]));cage(Path(sys.argv[1]))
