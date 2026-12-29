"""Descriptive cross-context comparisons for conditional supply of terminal NAD.
See context_plan.md. Use single pool ratios without between-animal uncertainty.
Usage: OPENBLAS_NUM_THREADS=1 python3 -B context.py GEO_ROOT P47_ROOT CACHE
"""
from pathlib import Path
import numpy as np
from collections import defaultdict
import sys
import nuclei as nu
from other_models import build
from fraction_depth import process,aggregate
from fraction_tables import emit

# Explicit functional groups for sensitivity. A symbol can have other roles.
groups={
'uptake':'SLC16A7 SLC16A1 SLC16A3 SLC2A3 SLC2A1 BSG EMB NPTN',
'carbon':'MPC1 MPC2 PDHA1 PDHB PDK1 PDK2 PDP1 LDHA LDHB MDH1 MDH2 GOT1 GOT2 GPD1 GPD2',
'salvage':'NAMPT NMRK1 NMRK2 ADK SLC29A1 SLC29A2 PNP NAPRT NADSYN1 NMNAT1 NMNAT2 NMNAT3 QPRT NNT SLC25A51',
'consumers':'SARM1 CD38 PARP1 PARP2 SIRT1 SIRT2 SIRT3 BST1 NADK NADK2 ENPP1',
'control':'WWOX MAP3K12 MAPK8 MAPK9 MAPK10 JUN CREB1 FBXO45 SKP1 PAM UBE4B UBR4 MYCBP2 ZDHHC17 ZDHHC13',
'glycolysis':'HK1 GPI1 PFKL PFKM ALDOA TPI1 GAPDH PGK1 PGAM1 ENO1 ENO2 PKM',
'transport':'KIF1A KIF1B KIF5A KIF5B KIF5C KLC1 KLC2 DYNC1H1 DCTN1 DCTN2 TRAK1 TRAK2',
'vesicles':'SYN1 SYN2 SYP SNAP25 STX1A STX1B VAMP2 NSF SYT1 CPLX1 CPLX2 STXBP1',
'respiration':'NDUFS1 NDUFS2 NDUFV1 SDHA SDHB UQCRC1 UQCRC2 COX4I1 COX5A ATP5F1A ATP5F1B ATP5F1C',
'energy':'GAMT GATM SLC6A8 CKB CKMT1 AK1 AK2 AK3 SLC25A4 SLC25A5',
'redox':'SLC1A1 SLC7A11 GCLC GCLM GSS GSR GLRX GPX1 GPX4 G6PD PGD ME1 IDH1',
'activity':'ARC EGR1 FOS NPAS4 NPTX2 BDNF HOMER1 FOSB JUNB DUSP1 NR4A1',
}
groups={k:v.split() for k,v in groups.items()}
refs=groups['vesicles']
targets=sorted({g for v in groups.values()for g in v})
picks='WWOX SLC16A7 SLC2A3 MPC1 LDHA LDHB NMNAT2 NMRK1 ADK NAMPT NADSYN1 SARM1 PARP1 SLC25A51 CD38 SLC29A1 MAP3K12 GSS CKB'.split()
programs=['glycolysis','transport','respiration','vesicles','activity']
def fmt(x):
    return round(float(x),6) if np.isfinite(x) else ''
def cf(n,d):
    return np.divide(n,d,where=d>0,out=np.full_like(n,np.nan,dtype=float))
def extra_weights(a,idx,ko):
    # Balance marker detection count in addition to the pre-existing matched state.
    state=(a[[idx[x] for x in refs]]>0).sum(axis=0)
    for name,pick,code,w,u in nu.selections(a,idx,ko):
        if name=='others':continue
        yield name,pick,w,u
        if name in ['E_state','I_state','E_strict']:
            for block,z in [('band',state//3),('exact',state)]:
                s=code*16+z
                denom=np.array([np.bincount(s[pick&mask],minlength=s.max()+1) for mask in [~ko,ko]])
                mass=np.minimum(*denom)[s]/np.maximum(1,denom[ko.astype(int),s])*pick
                yield name+'_'+block,pick,mass,u
def compare(name,genes,X,usable,coverage):
    idx={g:j for j,g in enumerate(genes)}
    mean=X.mean(1)
    f=cf(X[:,1],X[:,0])
    exclude=set(targets)|nu.markers
    pool=usable & np.array([g not in exclude for g in genes]) & (X.min(1)>0)
    def neighbors(j):
        # Symmetrically defined similarity (average abundance and mean detection)
        ratio=np.abs(np.log2(mean[pool]/mean[j]))
        if coverage is not None:
            ratio+=np.abs(np.log2(coverage[pool]/coverage[j]))
        return np.flatnonzero(pool)[np.argsort(ratio,kind='stable')[:100]]
    center={}
    for k in programs:
        ids=[idx[g] for g in groups[k] if g in idx and usable[idx[g]] and X[idx[g]].min()>0]
        if len(ids)<5:continue
        # Same empirical set used for all comparisons in this panel.
        center[k]=np.median(f[ids])
        alt=np.array([f[neighbors(j)]for j in ids])
        draws=np.median(np.take_along_axis(alt,rng.integers(100,size=(len(ids),10000)),axis=1),axis=0)
        summary.append([name,k,len(ids),sum(f[ids]<1),fmt(center[k]),fmt(np.median(draws)),sum(draws<=center[k]),len(draws),','.join(genes[j]for j in ids)])
    for g in targets:
        if g not in idx:continue
        j=idx[g]
        a,b=X[j]
        p=neighbors(j) if min(a,b)>0 else []
        den=center.get('vesicles',np.nan)
        rows.append([name,g,fmt(a),fmt(b),fmt(f[j]),fmt(f[j]/den),len(p),sum(f[p]<=f[j]) if len(p)else '',fmt(np.median(f[p]))if len(p)else '',int(usable[j])])
    for g in picks:
        if g not in idx or not np.isfinite(f[idx[g]]):continue
        for r in ['SLC2A3','SLC16A1','SLC16A3','NMNAT2','NAMPT','SARM1','CKB','ADK','SLC29A1']:
            if r not in idx or g==r or not f[idx[r]]>0:continue
            checks.append([name,g,r,fmt(f[idx[g]]/f[idx[r]]),int(usable[idx[g]] and usable[idx[r]])])
def nuclei(root):
    genes,idx,a,ko,copies=nu.read(root/'GSE158684')
    sel=list(extra_weights(a,idx,ko))
    H=np.stack([m*v for _,_,m,u in sel for v in (~ko,ko)],axis=1)
    counts=nu.totals(a,H)
    positive=np.concatenate([(a[k:k+600]>0).astype(float)@H for k in range(0,len(a),600)])
    one=np.array([copies[g]==1 for g in genes])
    unit=[]
    for j,(nm,sel,m,depth) in enumerate(sel):
        M=H[:,j*2:j*2+2]
        n=M.sum(0)
        W=counts[:,j*2:j*2+2]
        d=positive[:,j*2:j*2+2]
        X=1e6*W/(depth@M)
        compare(nm,genes,X,one&(W.min(1)>=10), (d/n).mean(1))
        for g in picks:
            if g not in idx:continue
            q=idx[g]
            unit.append([nm,g,*np.sum(M>0,0),*np.round(n,4),*np.round(W[q],4),*np.round(d[q],4),*np.round(X[q],5)])
    emit('context_units','subset gene nC nK massC massK UMIc UMIk posC posK CPMc CPMk',unit)
def bulk(root,p47):
    for acc,group,unit,d,c,k in build(root,p47):
        genes=list(d)
        X=np.array([d[g]for g in genes])
        Y=np.stack([X[:,c].mean(1),X[:,k].mean(1)],axis=1)
        compare(acc+'_'+group,genes,Y,X[:,c+k].min(1)>0,None)
def protein(root):
    data=[]
    for kind in ['synaptosomes','tissue']:
        obj=process(root,kind)
        for tag in (['P2','P3']if kind!='tissue' else ['whole']):
            a=[v for k,v in obj.items() if tag=='whole' or '_'+tag+'_' in k]
            S=aggregate(a)
            for g in targets:
                data.append([tag,g,len(a),*S.get(g,(0,0,0,0,None))])
    emit('context_protein','fraction symbol runs unique_peptides detected two_or_more quantified center',data)
if __name__=='__main__':
    root,p47,cache=map(Path,sys.argv[1:])
    rng=np.random.default_rng(20261229)
    rows=[];summary=[];checks=[]
    nuclei(root)
    bulk(root,p47)
    emit('context_screen','series gene control loss FC rel_vesicles peers peers_as_low peer_median supported',rows)
    emit('context_modules','series module retained below_one median_FC reference_median draws_as_low draws symbols',summary)
    emit('context_pairs','series gene reference relative_FC supported',checks)
    protein(cache)

