"""Symmetric detection and component references. From repository root python3 ranks238.py OUT"""
from cell238 import *
import importlib.util,gzip
def run(out):
    spec=importlib.util.spec_from_file_location('public_reader',m.READER)
    r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r);paths=r.check_inputs()
    d,k,x,h=m.read()
    flags=np.stack([z>=2 for z in h.values()])
    tags={key:(flags.sum(0)==1)&flags[j] for j,key in enumerate(h)}
    raw={};adj={};rows=[];cells=[]
    for arm,group in enumerate(('ctrl','ko')):
        def source(suffix):
            return gzip.open(next(p for p in paths if f"_{group}_filtered_{suffix}" in p.name),'rt')
        with source("features") as src:
            names=[a.split('\t')[1].upper() for a in src]
        if arm==0:base=names
        else:assert names==base
        with source("matrix") as src:
            ng,n,nz=map(int,next(t for t in src if not t.startswith("%")).split())
            ids,col,y=np.fromstring(src.read(),dtype=np.int32,sep=" ").reshape(-1,3).T
        assert np.all(np.bincount(col-1,weights=y,minlength=n)==d[k==arm])
        for key in ['Astro','Exc','Inh','Oligo','Myeloid','Endo']:
            mask=tags[key];ix=mask[k==arm]
            q=np.searchsorted(np.quantile(d[mask],np.arange(1,10)/10),d)
            nbin=np.bincount((q*2+k)[mask],minlength=20).reshape(-1,2)
            weight=nbin.min(1)/np.maximum(1,nbin[:,arm])
            w=weight[q[k==arm]]*ix
            f=ix[col-1]
            raw[key,arm]=np.bincount(ids[f]-1,weights=y[f],minlength=ng)
            adj[key,arm]=np.bincount(ids[f]-1,weights=y[f]*(w/d[k==arm])[col[f]-1],minlength=ng)*1e6/sum(w)
    for key in ['Astro','Exc','Inh','Oligo','Myeloid','Endo']:
        v,t=adj[key,0],adj[key,1]
        z=np.divide(t,v,out=np.full_like(v,np.nan),where=v>0)
        for g in 'WWOX ATP1A2 SLC1A2 GSR GSS XIST DDX3Y KDM5D'.split():
            if g not in names:continue
            i=names.index(g)
            for minimum in [10,50,100]:
                valid=(raw[key,0]+raw[key,1]>=minimum)&(v>0)
                rows.append([key,g,minimum,raw[key,0][i],raw[key,1][i],v[i],t[i],z[i],int(valid[i]),sum(valid),sum(valid&(z<=z[i]))])
        if key in ['Astro','Oligo','Exc']:
            cells.append((z,raw[key,0]+raw[key,1]))
    for minimum in [10,50,100]:
        ix=names.index('WWOX')
        ok=np.logical_and.reduce([(n>=minimum)&np.isfinite(v) for v,n in cells])
        le=np.logical_and.reduce([v<=v[ix] for v,n in cells])
        print('shared',minimum,ok.sum(),(ok&le).sum(),[names[i]for i in np.flatnonzero(ok&le)][:9])
    save(out,'ranks','group gene minimum ctrl_umi ko_umi ctrl_cpm ko_cpm ratio eligible universe at_or_below',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
