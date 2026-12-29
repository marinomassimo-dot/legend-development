"""Descriptive contrasts on separate isoform pools. Run after balance196.py.
python3 path196.py IG1_CACHE OUTPUT
"""
from balance196 import *
def pools(cache,out):
    check(cache,'ig1.sha256')
    names,complete,_=annotate(cache)
    table=read('source196.tsv')
    rows=[]
    for num in (1,2):
        with gzip.open(next(cache.glob('GSE15868'+str(num)+'*TPM*gz')),'rt')as f:
            rd=csv.reader(f,delimiter='\t')
            ids=next(rd)[3:]
            counts={r[0].split('.')[0]:np.array(r[3:],float)for r in rd if r[0].split('.')[0]in names}
        for label,(nn,ctrl,loss) in models.items():
            if nn!=num:continue
            rec=[r for r in table if r['model']==label and r['scale']=='TPM']
            ix=ctrl+loss
            assert [r['library']for r in rec]==[ids[i]for i in ix]
            v={k:np.array([float(r[k])for r in rec])for k in list(rec[0])[3:]}
            def gene(g):
                return sum(counts[t][ix]for t in counts if complete[t]and names[t]==g)
            s=np.prod([gene(g)for g in ['Syn1','Snap25','Syt1','Map2']],0)**.25
            inc=v['iso3']+v['iso5']
            skip=v['iso1']+v['iso2']+v['iso4']
            assert np.allclose(gene('Slc25a25'),inc+skip,atol=1e-5)
            n=len(ix);m=len(ctrl)
            for key,x in list(v.items())+[('in',inc),('out',skip),('all_in',inc+v['incomplete_in']),('all_out',skip+v['incomplete_out'])]:
                for ref,den in [('TPM',1),('syn',s)]:
                    a=x/den
                    def f(j):
                        h=a[[i for i in range(m)if i!=j]].mean()
                        k=a[[i for i in range(m,n)if i!=j]].mean()
                        return k/h if h>0 else None
                    loo=[f(j)for j in range(n)]
                    good=all(x is not None for x in loo)
                    rows.append([label,key,ref,sum(a[:m]>0),sum(a[m:]>0),a[:m].mean(),a[m:].mean(),f(-1),min(loo)if good else None,max(loo)if good else None])
    save(out,'separate','model level ref nposcontrol nposloss mean_ctrl mean_loss ratio omit_low omit_high',
            [[('NA'if x is None else round(float(x),7)if isinstance(x,np.floating)else x)for x in r]for r in rows])
if __name__=='__main__':pools(*map(Path,sys.argv[1:]))
