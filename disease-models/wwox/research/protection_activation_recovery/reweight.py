"""Decompose selection and control reweighting for cycle 127."""
from cosk import panel,match,save,np,Path,sys


def run(cache,out):
    a,arms,depth,litter,cat,sel,gu=panel(cache)
    rows=[]
    for mode,extra in [('guide',[gu>10]),('types',[a['Spp1']>0,a['Ecel1']>0]),
                       ('both',[gu>10,a['Spp1']>0,a['Ecel1']>0])]:
        ix,w,st=match(sel,5,arms,depth,cat)
        jx,v,ss=match(sel,5,arms,depth,np.column_stack([cat,*extra]))
        target=np.zeros(len(arms))
        target[jx]=v*(arms[jx]==0)
        ref=np.bincount(st,weights=target[ix])
        assert np.isclose(ref.sum(),target.sum())
        old=np.zeros(len(st))
        old[arms[ix]==0]=target[ix][arms[ix]==0]
        for j in (1,2):
            q=arms[ix]==j
            old[q]=ref[st[q]]/np.bincount(st[q])[st[q]]
        assert np.allclose(np.bincount(arms[ix],weights=old),target.sum())
        def means(idx,weights):
            def calc(x):
                y=x[idx]*1e6/depth[idx]
                m=np.array([np.average(y[q],weights=weights[q]) for j in range(3)
                            for q in [arms[idx]==j]])
                return np.array([m[0],m[1:].mean()])
            k=list('Wwox Pvalb Kcnn2 Cacna1i Cacna1h Slc32a1 Syt2 Gclc Gclm Gss Gsr Slc23a2'.split())
            d={g:calc(a[g]) for g in k}
            d['Gad']=calc(a['Gad1']+a['Gad2'])
            d['Kv3']=calc(a['Kcnc1']+a['Kcnc2'])
            for num,den in [('Kcnn2','Cacna1i'),('Kcnn2','Pvalb'),('Pvalb','Gad'),
                            ('Pvalb','Slc32a1'),('Pvalb','Syt2'),('Pvalb','Kv3'),
                            ('Gss','Gclc'),('Gss','Gsr')]:
                if min(d[den])>0:d[num+'/'+den]=d[num]/d[den]
            return d
        base,fixed,matched=means(ix,w),means(ix,old),means(jx,v)
        for k,r in base.items():
            if k not in fixed or k not in matched:continue
            u,t=fixed[k],matched[k]
            assert np.isclose(u[0],t[0])
            if min(r[1],u[1],t[1])<=0:continue
            xv,yv,zv=[x[0]/x[1] for x in (r,u,t)]
            rows.append([mode,k,sum(arms[jx]==0),target.sum(),*r,*u,t[1],xv,yv,zv,yv-xv,zv-yv])
    save(out/'reweight.tsv','match metric n weight W_base control_base W_fixed control_old control_new base fixed matched selection_change control_change',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
