"""Kcnc2 against Kcnc1 coding alternatives. Use python3 subtype193.py IG1_CACHE OUTPUT."""
from dpanel193 import *
from itertools import combinations
def run(path,out):
    check(path,'ig1.sha256')
    d={'ENSMUST00000025202':'a','ENSMUST00000160433':'b'}
    with gzip.open(path/'gtf.gz','rt') as f:
        for l in f:
            if '\ttranscript\t' in l and 'transcript_biotype "protein_coding"' in l:
                g=next((k for k in ['Kcnc2','Pvalb'] if 'gene_name "'+k+'"' in l),None)
                if g:d[l.split('transcript_id "')[1].split('"')[0]]=g
    rows=[]
    for region,num in [('CTX',2),('HPC',1)]:
        with gzip.open(next(path.glob('GSE15868'+str(num)+'*TPM*gz')),'rt')as f:
            rd=csv.reader(f,delimiter='\t')
            names=next(rd)[3:]
            counts={r[0].split('.')[0]:np.array(r[3:],float) for r in rd if r[0].split('.')[0] in d}
        assert set(d)==set(counts)
        groups=[('S',list(range(4)),[4,5,6])] if num==2 else [('S',[0,1],[2,3,4]),('N',[5,6],[7,8]),('global',[11,12,13],[9,10])]
        for mod,ctrl,loss in groups:
            ks=ctrl+loss
            assert all(('Ctrl' in names[i] or 'WT' in names[i]) for i in ctrl) and all('KO' in names[i] for i in loss)
            m=len(ctrl);n=len(ks)
            x={k:sum(counts[t][ks] for t,v in d.items() if v==k)for k in sorted(set(d.values()))}
            x['both']=x['a']+x['b']
            q=np.arange(n)
            for denom in ['a','b','both','Pvalb']:
                v=np.log2(x['Kcnc2']/x[denom])
                assert np.isfinite(v).all()
                ds=[v[(q>=m)&(q!=j)].mean()-v[(q<m)&(q!=j)].mean() for j in range(-1,n)]
                alt=[v[list(idx)].mean()-np.delete(v,idx).mean() for idx in combinations(range(n),n-m)]
                rows.append([region,mod,denom,2**v[:m].mean(),2**v[m:].mean(),2**ds[0],2**min(ds[1:]),2**max(ds[1:]),sum(abs(a)>=abs(ds[0])-1e-10 for a in alt),len(alt)])
    write_table(out/'subtype193.tsv','region model denominator ctrl loss fold omit_low omit_high as_extreme assignments',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
