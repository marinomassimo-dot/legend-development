"""Public aggregate only. Run matched337.py CACHE OUT with the cycle 331 archive."""
from drive331 import np,sys,Path,baseline,data,dump,pop,csv
def run(cache,out):
    d=data(cache);rows=[];results=[]
    for keys in [('mouse',),('mouse','rec_day'),('mouse','rec_day','channel')]:
        axes=['mouse','day','channel'][len(keys)-1]
        tables=[];refs={v['class']:v for v in csv.DictReader(open(Path(__file__).with_name('drive331.tsv')),delimiter='\t')if(v['width'],v['base'],v['late_start'],v['late_end'])==('12','12','50','300')}
        for c in 'IE':
            t,a,m=pop(d,c);u=d['dynamics_'+c]
            mean=lambda s,e:a[:,(t>=s)&(t<=e)].mean(1)
            y=np.stack([mean(1,12)-mean(-12,-1),mean(50,300)-mean(-251,-1)],axis=1)
            src=list(zip(*(u[k]for k in keys)))
            v={k:(y[[j for j,z in enumerate(src)if z==k]])for k in sorted(set(src))}
            tables.append(v)
            if axes=='mouse':
                for i,tag in enumerate(['balanced_early','balanced_late']):
                    baseline(tag,np.mean([w[:,i].mean()for w in v.values()]),float(refs[c][tag]),axes=[('units',len(a))],reference_axes=[('units',int(refs[c]['units']))],settings=c,reference_settings=c,atol=1.1e-7)
        overlap=sorted(set(tables[0])&set(tables[1]));assert overlap
        for need in [1,2,3]:
            ok=[k for k in overlap if min(len(v[k])for v in tables)>=need]
            if not ok:continue
            groups=sorted(set(k[0]for k in ok))
            x=np.array([[v[k].mean(0) for v in tables]for k in ok])
            g=np.array([k[0]for k in ok])
            mass=[sum(len(v[k])for k in ok)for v in tables]
            same=(x[:,0,1]<0)&(x[:,1,1]<0)
            early=(x[:,0,0]>0);opp=(x[:,1,0]<0)
            z=np.stack([x[g==j].mean(0)for j in groups]).mean(0)
            rows.append([axes,need,len(tables[0]),len(tables[1]),len(ok),len(groups),*mass,sum(early),sum(opp),sum(same),sum(early&same),sum(early&opp&same),*z.ravel()])
    dump(out/'matched337.tsv','axis minimum I_sets E_sets shared mice I_units E_units I_up E_down late_both_down I_up_and_late_all_down all_three_plus_early_E_down I_early I_late E_early E_late',rows)
    with Path(__file__).with_name('matched305.tsv').open()as f:
        store={}
        for r in csv.DictReader(f,delimiter='\t'):
            key=tuple(r[t]for t in ('threshold','bins','state'))
            store.setdefault(key,{})[r['group'],r['gene']]=float(r['ratio'])
    for n,g in [('inh','KCNC1'),('inh','KCNC2'),('exc','SLC12A5'),('exc','NPTN'),('exc','GABRG2')]:
        units=[r[n,g]for r in store.values()if (n,g) in r]
        assert np.isfinite(units).all()
        results.append([n,g,len(units),min(units),max(units),sum(y<1 for y in units)])
    assert {k for k in store if ('inh','KCNC1') in store[k]}=={(str(i),str(b),'0')for i in [2,3]for b in [3,5,10]}
    for name in ['KCNC1','KCNC2']:
        joint=[r['inh',name]<1 and r['exc','SLC12A5']<1 for r in store.values()if ('inh',name)in r and ('exc','SLC12A5')in r]
        results.append(['joint',name+'_and_SLC12A5',len(joint),'NA','NA',sum(joint)])
    dump(out/'linked337.tsv','group gene conditions min max below',results)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
