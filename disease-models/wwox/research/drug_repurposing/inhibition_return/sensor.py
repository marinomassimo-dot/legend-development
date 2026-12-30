"""Sensor joint detection and allocation. Input locations as for expression and perturb."""
import sys
from pathlib import Path
import numpy as np
from synphys import write
import expression as e
import perturb


def describe(label,j,w,genes,d,rows):
    a,b=genes['Syt1'][j],genes['Syt2'][j]
    l=w[j]
    den=l.sum()
    if not den:return
    frac=lambda a:float((a*l).sum()/den)
    cells=tuple(int(np.sum(z)) for z in [(a==0)&(b==0),(a>0)&(b==0),(a==0)&(b>0),(a>0)&(b>0)])
    assert sum(cells)==len(j)
    joint=(a>0)&(b>0)
    mx=lambda v: float(max(v*l)/(v*l).sum()) if (v*l).sum() else 'NA'
    rows.append([*label,len(j),float(den),*cells,frac(joint),int(sum(a)),int(sum(b)),mx(a),mx(b),
                 frac(1e6*a/d[j]),frac(1e6*b/d[j])])


def mosaic(cache,rows):
    targets,ids,tag,cat,litter,age,dep,c,sels=perturb.load(cache)
    result=[]
    for site in ('ctxPV','ctxOtherInh','hipPV','ctxEx'):
        ii=np.flatnonzero(sels[site])
        for setting,bins in (('unbinned',1),('depth',5),('maturity',5),('fine',10)):
            q=np.searchsorted(np.quantile(dep[ii],np.arange(1,bins)/bins),dep[ii])
            cols=[cat[ii],q]
            if setting=='maturity':cols.extend([c['Pvalb'][ii]>0,c['kv'][ii]>0])
            z,gi=np.unique(np.column_stack(cols),axis=0,return_inverse=True)
            gi=gi.ravel()
            ns=np.stack([np.bincount(gi[tag[ii]==i],minlength=len(z)) for i in ids])
            shared=np.min(ns,axis=0)
            w=np.zeros(len(dep))
            for i,n in zip(ids,ns):
                ok=tag[ii]==i
                w[ii[ok]]=shared[gi[ok]]/n[gi[ok]]
            assert all(np.isclose(w[tag==i].sum(),shared.sum()) for i in ids)
            for days in (0,37,42):
                valid=(w>0)&((age==days) if days else True)
                arm=[np.flatnonzero(valid&(tag==i)) for i in ids]
                if not len(arm[0]):continue
                for name,j in zip(perturb.NAMES,arm):
                    describe([site,setting,days,name],j,w,c,dep,rows)
                levels=np.unique(litter[arm[0]])
                assert all(set(np.unique(litter[j]))==set(levels) for j in arm)
                def counts(j):
                    panel=np.array([c[g][j] for g in ('Syt1','Syt2','presyn')])*1e6/dep[j]
                    return np.stack([np.r_[w[j][litter[j]==l].sum(),(w[j]*panel)[:,litter[j]==l].sum(1)] for l in levels])
                counts3=np.stack([counts(j) for j in arm])
                def ratios(a,j):
                    z=a.sum(1)
                    out=[]
                    for num,den in [(1,0),(2,0),(1,2),(1,3),(2,3)]:
                        if min(z[0,den],z[j,den],z[j,num])<=0:return None
                        out.append(z[0,num]*z[j,den]/(z[0,den]*z[j,num]))
                    return np.array(out)
                for k in (1,2):
                    v=ratios(counts3,k)
                    if v is None:continue
                    loo=[ratios(np.delete(counts3,m,axis=1),k) for m in range(len(levels))]
                    good=[z for z in loo if z is not None]
                    for m,marker in enumerate(('s1','s2','s1_s2','s1_panel','s2_panel')):
                        b=[r[m] for r in good]
                        result.append([site,setting,days,perturb.NAMES[k],len(arm[0]),float(counts3[0,:,0].sum()),len(np.unique(cat[arm[0],0])),len(levels),marker,float(v[m]),len(b),min(b) if b else 'NA',max(b) if b else 'NA'])
    write('sensor_balance','class match days comparator guides weight mice litters marker ratio omit_n omit_min omit_max',result)


def main(cache):
    rows=[]
    def joint(cell,strict,match,data):
        for name,(w,m) in zip(('ctrl','ko'),data):
            describe([cell,match,int(strict),name],np.flatnonzero(w>0),w,m,m['depth'],rows)
    def table(name,header,items):
        if name=='bulk':
            write('sensor_tissue',header,[r for r in items if r[1]=='Syt1' and r[2]=='Syt2'])
    e.write=table
    e.bulk(refs=('Syt2',))
    e.nuclei(refs=(),joint=joint)
    write('sensor_pools','class match strict group n weight neither only1 only2 both weighted_both umi1 umi2 max1 max2 rate1 rate2',rows)
    rows=[]
    mosaic(cache,rows)
    write('sensor_cells','class match days group n weight neither only1 only2 both weighted_both umi1 umi2 max1 max2 rate1 rate2',rows)


if __name__=='__main__':main(Path(sys.argv[2]))
