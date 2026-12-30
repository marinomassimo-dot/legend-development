"""ATP6V0A1. Separate insert-compatible paths from observed short junctions."""
from annotation import *
from itertools import product
bases='TCAG'
amino=dict(zip(map(''.join,product(bases,repeat=3)),'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))
def aa(x):
    assert len(x)%3==0
    return ''.join(amino.get(x[i:i+3],'?') for i in range(0,len(x),3))
def omit(x,idx):
    # Contrast on each library's original scale. Keep zero even if a log ratio is undefined.
    y=np.asarray(x);a,b=idx
    if not np.all(np.isfinite(y[a+b])):return (np.nan,)*7
    f=lambda i:np.mean(y[i]); c,k=f(a),f(b)
    def cmp(a,b):
        if np.min(y[a+b])<=0:return np.nan
        return np.exp(np.mean(np.log(y[b]))-np.mean(np.log(y[a])))
    r=cmp(a,b)
    delta=[f([i for i in b if i!=j])-f([i for i in a if i!=j]) for j in a+b]
    loo=[cmp([i for i in a if i!=j],[i for i in b if i!=j]) for j in a+b]
    return c,k,r,min(loo),max(loo),min(delta),max(delta)
def panel(cache,species):
    return {t:b for t,b in json.loads((cache/(species+'.json')).read_text()).items() if b['g']=='ATP6V0A1' and b.get('complete')}
def annotate(cache):
    rows=[];mm={}
    for s,up,n,c in [('mouse',101021054,101026660,101049459),('human',42470090,42477639,42508572)]:
        for t,b in panel(cache,s).items():
            seq=b['cds'];protein=aa(seq)
            assert protein[0]=='M' and '*' not in protein
            idx={u:sum(y-x+1 for x,y in b['CDS'][:j]) for j,(u,v) in enumerate(b['CDS'])}
            p='extended' if n in idx else 'short' if n+21 in idx else 'no_site'
            q='C' if c in idx else 'alt18' if 101054831 in idx else 'skip'
            csite=c if q=='C' else 101054831
            pept=lambda x,l:protein[idx[x]//3:idx[x]//3+l] if x in idx else '-'
            rows.append([s,t,len(b['seq']),len(seq),int(up in idx),p,pept(n,7),idx.get(n,'-'),q,pept(csite,6),idx.get(csite,'-')])
            if s=='mouse':
                mm[t]=dict(Nplus=int(p=='extended'),Cplus=int(q=='C'),alt=int(q=='alt18'),skip=int(q=='skip'),both_skip=int(p=='short' and q=='skip'))
    save('a1_paths.tsv','species transcript length CDS up129 N Npeptide N_CDS_offset C Cpeptide C_CDS_offset',rows)
    return mm
def mouse(root,cache,mm):
    tab=[];raw=[]
    for acc,arms in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
        path=next((root/'geo'/acc).glob('*TPM_Table.txt.gz'))
        with gzip.open(path,'rt') as f:
            it=csv.reader(f,delimiter='\t');names=next(it)[3:]
            val={r[0]:np.array(r[3:],float) for r in it if r[0] in mm}
        assert set(val)==set(mm)
        cov={}; labels=list(next(iter(mm.values())))
        for t in mm:cov[t]=val[t]
        cov['total']=sum(val.values())
        for z in labels:
            cov[z]=sum(v*mm[t][z] for t,v in val.items())
            cov[z+'_frac']=cov[z]/cov['total']
        cov['C_over_skip']=cov['Cplus']/cov['skip']
        for lab,c,l in arms:
            ca,ko=([i for i,w in enumerate(names) if w.startswith(pref)] for pref in [c,l])
            for z,v in cov.items():
                tab.append([lab,len(ca),len(ko),z,*omit(v,(ca,ko))])
                for i in ca+ko:raw.append([lab,names[i],z,v[i]])
    save('a1_tpm.tsv','group sample category value',raw)
    save('a1_proxy.tsv','group nC nK category control_mean KO_mean geo_ratio loo_min loo_max diff_loo_min diff_loo_max',tab)
if __name__=='__main__':
    root,cache=map(Path,sys.argv[1:])
    mouse(root,cache,annotate(cache))
