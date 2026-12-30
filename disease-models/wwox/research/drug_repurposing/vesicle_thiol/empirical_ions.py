"""Simultaneous ion controls. Measurement context only. Neighbors are not independent metabolites."""
from tools_vt import *
import numpy as np
from assign import sample,groups
from traces import mapping
from ion_effects import test
from peaks import cor
def run(d,cache):
    samples=sample(d)
    terms=load('substrate_peak_areas.tsv','mode ion peak assay')
    results=[];discovery=[];raw=[]
    for mode in ['neg','pos']:
        with np.load(cache/(mode+'.npz'))as c:
            mz,t,tag=c['mz'],c['center'],c['tags']
        files=list(mapping(d,mode))
        data=[];coverage=[]
        for name in files:
            with np.load(cache/(mode+'_'+name+'.npz'))as v:
                data.append(v['area']);coverage.append(v['n'])
        data=np.array(data);coverage=np.array(coverage)
        for k,r in enumerate(tag):
            if r.startswith('pool'):continue
            for i,f in enumerate(files):
                exp=float(terms[mode,r,'1',f]['area'])
                assert abs(data[i,k]-exp)<max(.002,exp*1e-6),(mode,r,f,data[i,k],exp)
        ex=np.array(['Exp'in k for k in files])
        blank=np.array([k.startswith('Matrix_') for k in files])
        pool1,pool2=(np.array([k.startswith(p) for k in files]) for p in ['Pool1','Pool2'])
        qc=pool1|pool2
        cv=lambda w:np.std(data[w],axis=0,ddof=1)/np.maximum(np.mean(data[w],axis=0),1e-14)
        val=np.median(data[qc],axis=0)
        clean=(cv(pool1)<=.3)&(cv(pool2)<=.3)&(data[blank].max(0)<.2*np.median(data[ex],axis=0))&((coverage[ex]>=3).mean(0)>=.9)&(data[ex].min(0)>0)
        # No missing values for logs. Keep controls selected by pooled technical rules.
        valid=clean&np.array([k.startswith('pool') for k in tag])
        ix=np.flatnonzero(valid)
        v=data[ex,:]
        labs=[samples[n]for n in np.array(files)[ex]]
        cells=[groups(labs,p,b) for p,b in [('KD','LacZ'),('KD','AB42'),('gain','LacZ'),('gain','AB42')]]
        lv=np.log2(np.maximum(v,1e-24))
        effects=np.array([lv[b].mean(0)-lv[a].mean(0) for a,b in cells])
        for j in ix:discovery.append([mode,tag[j],mz[j],t[j],val[j],*effects[:,j]])
        for name in ['GSH','Glu','Gln','Gly','MetO','Met','Abu','GluAlaGly']:
            k=list(tag).index(name)
            assert clean[k]
            # exclude the anchor, isotope partners and nearby adducts with the same across-sample profile
            same=np.abs(mz/mz[k]-1)<20e-6
            rho=np.array([cor(v[:,k],x) if ok else np.nan for x,ok in zip(v.T,valid)])
            for radius in [10,30,90,600]:
                for relative in [0,1]:
                    match=valid&~same&(abs(t-t[k])<=radius)
                    if relative:match=match&(val>=val[k]/10)&(val<=val[k]*10)
                    for collapse in [0,1]:
                        support=match&(abs(rho)<.95) if collapse else match
                        J=np.flatnonzero(support)
                        if len(J)==0:continue
                        normalizer=np.median(lv[:,J]-np.median(lv[:,J],axis=0),axis=1)
                        for i,(a,b) in enumerate(cells):
                            e=effects[i,k]
                            h=effects[i,J]
                            z=2**(lv[:,k]-normalizer)
                            ratio,lo,hi,_,ext,_=test(z,a,b)
                            results.append([mode,name,radius,relative,collapse,i,len(J),2**e,2**np.median(h),
                                  sum(h>=e),sum(h<=e),ratio,lo,hi,ext])
            raw.append([mode,name,t[k],mz[k],val[k],*effects[:,k]])
    write('ion_controls','mode tag mz apex median_qc KD_LacZ KD_AB42 gain_LacZ gain_AB42',discovery)
    write('ion_anchor','mode tag apex mz median_qc KD_LacZ KD_AB42 gain_LacZ gain_AB42',raw)
    write('ion_neighbors','mode tag radius decade trim contrast n fold control_geomedian higher_equal lower_equal adjusted omit_min omit_max as_extreme',results)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
