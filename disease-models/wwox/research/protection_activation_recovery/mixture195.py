"""Broadest mixture envelope for independently reported mouse exon inclusion.
No common neuronal weights are assumed. Each tested exon gets its own unconstrained weights.
Usage python3 mixture195.py IG1_CACHE 193_SCRATCH 195_CACHE OUTPUT.
"""
from cellage195 import *
def run(cache,scratch,d,out):
    info=annotated(cache)
    data,_=get(d,'type',info);layers,_=get(d,'subtype',info)
    summary=[];focus=[];bylayer=[]
    target,good,reads=reference(scratch,'P7','P15')
    for model,scope,labels,m,y,t in source(cache):
        if model not in ('S_CTX','S_HIP'):continue
        region=regs[model=='S_HIP']
        means=np.stack([y[:,:m].mean(1),y[:,m:].mean(1)])
        early=off&good&(reads>=20)&(t>=5)&(np.abs(target)>=.1)
        if region=='VisCortex' and scope=='coding':
            for j in np.flatnonzero(np.isin(genes,['Nptn','Gabrg2','Grin1','Atp2b3','Slc25a25'])):
                for layer in ['ExciteL23','ExciteL4','ExciteL5','ExciteL6','InhibNeuron','Astrocytes','MOLs']:
                    bylayer.append([genes[j],info[j][0],layer,*[layers[age+'_VisCortex_'+layer][j] for age in points]])
        for age in ['P14','P21','P14+P21']:
            for n in [2,4]:
                mat=np.stack([data[a+'_'+region+'_'+k] for a,k in product(age.split('+'),cts[:n])])
                full=np.isfinite(mat).all(0)
                lo,hi=mat.min(0),mat.max(0)
                error=np.maximum(0,np.maximum(lo-means,means-hi))
                for kind,subset in [('primary',early),('background',off&(t>=5))]:
                    valid=subset&full
                    for tol in (0,.05,.1):
                        ok=(error<=tol+1e-10)&valid
                        summary.append([model,scope,age,n,kind,tol,sum(valid),sum(ok[0]),sum(ok[1]),sum(ok.all(0)),
                                        sum(valid&(abs(means[1]-means[0])>hi-lo+2*tol+1e-10))])
                for j in np.flatnonzero(np.isin(genes,['Nptn','Gabrg2','Grin1'])&full):
                    # Minimum reweighting in total variation if both are attainable at this level.
                    mv=np.nan
                    if hi[j]>lo[j] and max(error[:,j])<=1e-10:
                        mv=abs(means[1,j]-means[0,j])/(hi[j]-lo[j])
                    focus.append([model,scope,genes[j],info[j][0],age,n,lo[j],hi[j],*means[:,j],*error[:,j],mv])
    save(out,'mixture','model scope age classes set tolerance eligible control loss both delta_outside',summary)
    save(out,'reweight','model scope gene exon age classes low high control loss control_error loss_error min_TV',focus)
    save(out,'layers','gene exon layer '+' '.join(points),bylayer)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
