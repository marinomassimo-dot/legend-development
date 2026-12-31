"""Cross-model opportunity for transcriptional control of minor subunits. No target fitting."""
from tools_vt import *
import pde,prepare,paired,os,contextlib,numpy as np,expanded,carrier
from itertools import product
from nuclear_balance import gate
import h5py
from tian_link import mat,readv
extra='Atp6v0e Atp6v0e1 Atp6v0e2 Ppara Pparg Ppard Trpv1 Tfeb Tfe3 Fgf21 Atg16l1 Dmxl1'.split()
def cross(path,files,d):
    f=np.load(path);z,dp,names,arm=[f[j]for j in ('z','d','names','arm')]
    names=list(names);out=[];bulk=[];hu=[]
    for b,w in gate(z,dp,names,arm):
        for g in extra:
            k=g.upper()
            if names.count(k)!=1:continue
            u=z[names.index(k)]
            for j in range(2):
                use=w[:,j]>0
                out.append([*b,k,j,use.sum(),u[use].sum(),(u[use]>0).sum(),(u/dp*1e6)@w[:,j]])
    write('minor_nuclei','class depth state ctrl loss mass gene arm n UMI detected CPM',out)
    with h5py.File(d/'tian'/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
        target=readv(h['obs/perturbation']);guide=readv(h['obs/guide_id']);n=h['obs/ncounts'][:]
        for g in extra:
            if g.upper()not in names:continue
            for j in ('control','WWOX','WWOX_i3','WWOX_i4'):
                k=(target==j)|(guide==j)
                u=x[names==g.upper()][:,k].toarray()[0]
                hu.append([g,j,len(u),u.sum(),(u>0).sum(),u.sum()*1e6/n[k].sum(),(u*1e6/n[k]).mean()])
    write('minor_human','gene label cells UMIs detected bulkCPM meanCPM',hu)
    for name,labs,g,tr,wt,loss in carrier.data(files):
        a=[i for i,k in enumerate(labs)if k.startswith(wt)]
        b=[i for i,k in enumerate(labs)if k.startswith(loss)]
        features=[s for s in g if min(g[s][a+b])>0]
        arr=np.log2(np.array([g[s][a+b]for s in features]))
        dif=np.median(arr-arr.mean(1,keepdims=True),0)
        for f in extra:
            vals=g.get(f.upper())
            if vals is None:continue
            res=[None]*3
            if f.upper() in features:
                t=arr[features.index(f.upper())]-dif;j=np.arange(len(t));w=j<len(a)
                def val(q):return 2**(t[~w&q].mean()-t[w&q].mean())
                e=[val(j!=r)for r in j]
                res=[val(j>=0),min(e),max(e)]
            bulk.append([name,f,len(a),len(b),(vals[a]>0).sum(),(vals[b]>0).sum(),*res])
    write('minor_bulk','model gene ref loss refpos losspos ratio low high',bulk)
def mosaic(p,r,m,d):
    pde.extra=[g for g in extra if any((v/(g+'.bin')).exists()for v in [p,r,m])]
    # same code as for PDE opportunity, disjoint scratch directory
    pde.extra+=['Pde3a','Pde3b','Pde4b','Pde4d','Pde1a','Pde1b']
    t=d/'minor';t.mkdir(exist_ok=True)
    old=Path.cwd()
    with contextlib.chdir(t):
        pde.build(p,r,m,t);pde.profile(t)
        for f in t.glob('pde_*.tsv'):
            (old/f.name.replace('pde_','minor_')).write_bytes(f.read_bytes())
if __name__=='__main__':
    p,r,m,d,path,files,raw=map(Path,sys.argv[2:])
    if sys.argv[1]=='fetch':
        expanded.extra=[g for g in extra if not any((k/(g+'.bin')).exists()for k in (p,r))]
        expanded.fetch(p,m)
    else:
        cross(path,files,raw);mosaic(p,r,m,d)
