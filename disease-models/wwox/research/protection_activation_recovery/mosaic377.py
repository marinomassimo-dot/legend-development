"""Public postnatal mosaic, matched within public animal, batch and predicted subclass. CACHE OUT."""
from split368 import prep
from pv366 import context,aligned,np,Path,sys
from work373 import dump
def calc(cache,out):
    base,litter=prep(cache)
    ctx=next(context(cache,'mosaic377.sha256',['CTX_PV']))
    assert np.array_equal(base[5],ctx[5]) and np.array_equal(base[3],ctx[3])
    _,targets,names,depth,y,code,keys,ctrl,pools=ctx
    w=targets.index('Wwox')
    data=[]
    for bins in [3,5,10]:
        sel=np.ones(len(litter),dtype=bool)
        for omit in [-1,*range(8)]:
            sel[:]=litter!=omit
            partial=[a[sel[a]] if t==w else np.array([],int) for t,a in enumerate(pools)]
            one=(*ctx[:7],ctrl[sel[ctrl]],partial)
            (t,ix,a,weight),=list(aligned(one,bins))
            assert t==w
            support=weight.sum()/3
            vals=np.stack([weight[a==i]@y[ix[a==i]]/support for i in range(3)])
            n=np.stack([(y[ix[(a==i)&(weight>0)]]>0).sum(0) for i in range(3)])
            val=vals[0]/vals[1:].mean(0)
            for i,k in enumerate(names):
                data.append([bins,omit,support,k,*n[:,i],*vals[:,i],val[i],vals[0,i]/vals[1,i],vals[0,i]/vals[2,i]])
            for ref,gs in [('inhib','Gad1 Gad2 Slc32a1'),('state','Syt2 Acan Kcnc2 Kcns3'),('pv_only','Pvalb')]:
                for k in ['Pvalb','Kcnc1','Ethe1','Gpx1','Kcnq5']:
                    i=names.index(k)
                    if k in gs.split():continue
                    denom=np.exp(np.log(vals[:,[names.index(g)for g in gs.split()]]).mean(1))
                    v=vals[:,i]/denom
                    data.append([bins,omit,support,k+'_'+ref,*n[:,i],*v,v[0]/v[1:].mean(),v[0]/v[1],v[0]/v[2]])
    dump(out/'mosaic377.tsv','bins omit_litter support gene detected_W detected_NT detected_safe W NT safe ratio ratio_NT ratio_safe',data)
    rows=[]
    for k in sorted({v[3]for v in data}):
        rr=np.array([v[10:]for v in data if v[3]==k])
        z=rr[9]
        rows.append([k,*z,np.min(rr[10:18,0]),np.max(rr[10:18,0]),np.min(rr),np.max(rr)])
    dump(out/'sensitivity377.tsv','gene ratio NT safe omit_min omit_max overall_min overall_max',rows)
if __name__=='__main__':calc(*map(Path,sys.argv[1:]))
