"""SLC25A25 matched coding paths and source shifts, mouse P17 TPM estimates.
python3 balance196.py IG1_CACHE OUTPUT
"""
from pep196 import *
def annotate(cache):
    requested='Slc25a25 Slc25a23 Slc25a12 Slc25a13 Slc25a24 Slc25a4 Slc25a5 Slc25a31 Slc25a51 Pvalb Syn1 Snap25 Syt1 Map2 Gad1 Gad2 Slc32a1'.split()
    wanted={};filled={}
    with gzip.open(cache/'gtf.gz','rt') as f:
        for l in f:
            if '\ttranscript\t' not in l or 'gene_name "' not in l:continue
            g=l.split('gene_name "')[1].split('"')[0]
            if g in requested and 'transcript_biotype "protein_coding"' in l:
                t=l.split('transcript_id "')[1].split('"')[0]
                wanted[t]=g
                filled[t]=('cds_start_NF' not in l and 'cds_end_NF' not in l)
    return wanted,filled,requested
def run(cache,out):
    check(cache,'ig1.sha256')
    names,complete,genes0=annotate(cache)
    exact={int(m['exact'].split('-')[-1]):m['transcript'] for m in read('peptide196.tsv')}
    assert sorted(exact)==[1,2,3,4,5]
    assert set(exact.values())=={t for t,g in names.items() if g=='Slc25a25' and complete[t]}
    output=[];sample=[];dec=[];geneout=[]
    for num in (1,2):
        with gzip.open(next(cache.glob('GSE15868'+str(num)+'*TPM*gz')),'rt')as f:
            rd=csv.reader(f,delimiter='\t')
            ids=next(rd)[3:]
            counts={r[0].split('.')[0]:np.array(r[1:],float) for r in rd if r[0].split('.')[0] in names}
        for model,(nn,ctrl,loss) in models.items():
            if nn!=num:continue
            ix=ctrl+loss
            assert all(('Ctrl' in ids[i] or 'WT' in ids[i]) for i in ctrl) and all('KO' in ids[i] for i in loss)
            n=len(ix);m=len(ctrl)
            w=diffmat(n,m)
            for mode in ('TPM','mass_proxy'):
                d={t:a[2:][ix]*(a[1] if mode!='TPM' else 1)for t,a in counts.items()}
                v={i:d[t] for i,t in exact.items()}
                def pick(ts):return sum((d[t] for t in sorted(ts)),np.zeros(n))
                tot=sum(v.values())
                inc=v[3]+v[5]
                both=tot-v[1]
                extraA=d['ENSMUST00000127961']
                extraB=d['ENSMUST00000136361']+d['ENSMUST00000153886']
                for label,a,b in [('all',inc+extraA,tot+extraA+extraB),('complete',inc,tot),('paired',inc,both),('3_in_23',v[3],v[2]+v[3]),('5_in_45',v[5],v[4]+v[5]),('23_share',v[2]+v[3],tot),('1_share',v[1],tot),('incomplete',extraA+extraB,tot+extraA+extraB)]:
                    h=a/b if min(b)>0 else None
                    if h is None:
                        output.append([model,mode,label,min(b),*['NA']*7]);continue
                    delta=w@h
                    output.append([model,mode,label,min(b),np.mean(h[:m]),np.mean(h[m:]),delta[0],min(delta[1:n+1]),max(delta[1:n+1]),sum(abs(delta[n+1:])>=abs(delta[0])-1e-10),len(delta[n+1:])])
                for i,j in enumerate(ix):
                    sample.append([model,mode,ids[j],*[v[h][i] for h in range(1,6)],extraA[i],extraB[i]])
                # Exact symmetric decomposition of mean within-library complete-path shares.
                for omit in range(-1,n):
                    def group(indices):
                        q=np.mean(np.stack([v[j]/tot for j in range(1,6)])[:,[i for i in indices if i!=omit]],axis=1)
                        pool=np.array([q[0],sum(q[1:3]),sum(q[3:])])
                        assert min(pool[1:])>0
                        return pool,np.array([0,q[2]/pool[1],q[4]/pool[2]])
                    wt,wa=group(range(m));kt,ka=group(range(m,n))
                    within=(kt+wt)/2*(ka-wa)
                    mix=(ka+wa)/2*(kt-wt)
                    total=sum(kt*ka-wt*wa)
                    assert abs(sum(within+mix)-total)<1e-8
                    dec.append([model,mode,omit,total,sum(within),sum(mix),*within[1:],*mix[1:]])
                if mode!='TPM':continue
                for subset in ('coding','complete'):
                    x={g:pick([t for t,q in names.items()if q==g and t in d and (subset=='coding' or complete[t])]) for g in genes0}
                    x['syn']=np.prod([x[g]for g in ['Syn1','Snap25','Syt1','Map2']],0)**.25
                    x['inh']=np.prod([x[g]for g in ['Gad1','Gad2','Slc32a1']],0)**(1/3)
                    for g in [k for k in genes0 if k.startswith('Slc25')]:
                        for ref in ('syn','inh','Slc25a12','Slc25a23'):
                            if g==ref:continue
                            if min(x[g])<=0 or min(x[ref])<=0:
                                geneout.append([model,subset,g,ref,*(6*['NA'])]);continue
                            r=np.log2(x[g]/x[ref]);a=2**(w@r)
                            geneout.append([model,subset,g,ref,min(x[g]),min(x[ref]),a[0],min(a[1:n+1]),max(a[1:n+1]),sum(abs(np.log2(a[n+1:]))>=abs(np.log2(a[0]))-1e-10)])
    for name,cols,rr in [('fraction','model scale paths min_mass control loss difference omit_low omit_high as_extreme labels',output),
                           ('source','model scale library iso1 iso2 iso3 iso4 iso5 incomplete_in incomplete_out',sample),
                           ('decomp','model scale omit delta within mixture within23 within45 mix23 mix45',dec),
                           ('relative','model scope gene ref min_gene min_ref fold omit_low omit_high as_extreme',geneout)]:
        save(out,name,cols,[[round(float(v),7)if isinstance(v,(float,np.floating)) else v for v in r]for r in rr])
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
