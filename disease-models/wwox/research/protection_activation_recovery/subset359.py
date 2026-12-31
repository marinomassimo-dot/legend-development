"""Public tissue. Run from data checkout, python3 /path/to/subset359.py OUT."""
from transfer346 import sources, np, Path, sys, csv
mito='MDH2 SDHA COX4I1 NDUFS1 UQCRC2'.split()
targets='MPST SQOR TST ETHE1 SUOX CTH CBS KCNB1 KCNJ11 ABCC8 KCNQ2 KCNQ3 KCNQ5'.split()
y='DDX3Y KDM5D UTY EIF2S3Y'.split()
def screens(tag,scope,t,w,memory):
    yield 'all',w
    if tag not in ('GSE158681','GSE158682'): return
    if scope=='all':
        assert tag not in memory
        memory[tag]=(np.array(w),(t['XIST']<1)&(sum(t[g]>=1 for g in y)>=2))
    check,first=memory[tag]
    assert np.array_equal(w,check)
    pool=np.zeros_like(w)
    for name,keep in [('lowX_Y',first),('remaining',~first)]:
        c=(w<0)&keep
        k=(w>0)&keep
        assert c.any() and k.any()
        sub=k/k.sum()-c/c.sum()
        pool+=sub*min(c.sum(),k.sum())
        yield name,sub
    yield 'overlap',pool/pool[pool>0].sum()

def main(out):
    memory={}
    with (out/'subset359.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('study scope screen nC nK contrast ratio min_omit max_omit omissions'.split())
        for s,b,t,mat,w,sex in sources(mito+targets+y+['XIST']):
            good=mat.min(1)>0
            med=np.log2(mat[good]).T
            assert min(t[g].min() for g in mito)>0
            log={g:np.log2(t[g]) for g in targets+mito if t[g].min()>0}
            log['mito']=np.mean([log[g]for g in mito],axis=0)
            for screen,u in screens(s,b,t,w,memory):
                tests=[u]
                if screen=='all':
                    for j,v in enumerate(u):
                        z=(np.sign(u)==np.sign(v))&(sex==sex[j])
                        if z.sum()<2:continue
                        a=u.copy()
                        a[z]*=z.sum()/(z.sum()-1)
                        a[j]=0
                        tests.append(a)
                wts=np.stack(tests)
                assert np.allclose(wts.sum(1),0)
                changes={g:wts@x for g,x in log.items()}
                changes['median']=np.median(wts@med,axis=1)
                for gene in targets+['mito']:
                    for ref in ('median','mito','SQOR'):
                        if gene==ref:continue
                        z=2**(changes[gene]-changes[ref])if gene in changes and ref in changes else None
                        v=['NA']*3
                        if z is not None:
                            v[0]=round(z[0],6)
                            if len(tests)>1:v[1:]=[round(float(a),6)for a in (z[1:].min(),z[1:].max())]
                        write([s,b,screen,(u<0).sum(),(u>0).sum(),gene+'/'+ref,*v,len(tests)-1])
if __name__=='__main__':main(Path(sys.argv[1]))
