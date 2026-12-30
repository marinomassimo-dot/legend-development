"""Reconcile single-end public organoid libraries. Reads are technical support, not biological n."""
from iso import *
from libraries import read,validate
from validate import sites,feature
def div(x,y):return x/y if y else np.nan
def mapping(root):
    p=root/'geo/GSE156243'
    meta=gzip.open(p/'GSE156243_family.soft.gz','rt').read()
    names=['cwt1','cwt2','cko1','cko2','cko3','cko4'];runs=read('runs.tsv')
    for i,r in enumerate(runs):
        g='GSM'+str(4727525+i)
        s=meta.split('^SAMPLE = '+g+'\n')[1].split('^')[0]
        assert int(r['run_accession'][3:])==12453540+i
        assert r['experiment_accession'] in s and r['sample_title'] in s
        assert 'age: 15 weeks' in s and 'release 99' in s
        assert r['sample_title'].endswith(('untreated ' if i<2 else 'KO/WWOX ')+names[i][-1])
        r.update(gsm=g,name=names[i])
    fn=next(p.glob('*Salmon*gz'))
    with gzip.open(fn,'rt') as f:
        it=csv.DictReader(f,delimiter='\t')
        y={};total=np.zeros(6)
        for t in it:
            a=np.array([float(t[n]) for n in names])
            total+=a
            if t['gene'] in wanted:
                assert t['gene'] not in y
                y[t['gene']]=a
    return runs,y,total
def marginal(u):
    v=lambda k:u[k]
    nl=v('Nminus');ne=v('Nplus');skip=v('prior_skip')
    l=v('Cleft');r=v('Cright');s=v('Cskip');c=(l+r)/2
    alt=(v('CotherL')+v('CotherR'))/2
    f=div(c,c+s);n=div(ne,nl+ne+skip)
    return dict(C=f,Cleft=div(l,s+l),Cright=div(r,s+r),C_alt_in_den=div(c,c+s+alt),N_ext_all=n,
                N_ext_after129=div(ne,nl+ne),prior_skipped=div(skip,nl+ne+skip),
                Cpos_coverage=div(c,(v('C_up')+v('C_down'))/2),C_total_coverage=div(c+s+alt,(v('C_up')+v('C_down'))/2),
                N_total_coverage=div(nl+ne+skip,v('N_down')),low=max(0.,f-n) if np.isfinite(n+f) else np.nan,
                high=min(f,1.-n) if np.isfinite(n+f) else np.nan)
def run(root,cache):
    runs,y,total=mapping(root)
    assert len(runs)==6
    proc=[];count=defaultdict(list);assay=[];checks=[];local=[];marg=[];ratios=defaultdict(list)
    for i,r in enumerate(runs):
        k=r['run_accession'];name=r['name'];n=int(r['read_count']);amb=validate(r,cache)
        fn=cache/(k+'.counts');z={w['feature']:w for w in read(fn)}
        proc.append([k,r['gsm'],name,n,amb,digest(fn)])
        shared=sorted(set(z)&set(y))
        for g in shared:
            obs=z[g];reads=int(obs['reads']);a=float(y[g][i])
            count[g].append([a,reads,int(obs['Q20']),int(obs['five_words']),int(obs['twenty_words'])])
            assay.append([name,g,a,reads,int(obs['Q20']),int(obs['five_words']),int(obs['twenty_words'])])
        for method in ['reads','Q20','five_words','twenty_words']:
            m=np.array([int(z[g][method]) for g in shared])
            # Compare log counts among positive genes in all seven relevant vectors.
            use=(m>0)&np.array([min(y[g])>0 for g in shared])
            for j,h in enumerate(runs):
                t=np.array([y[g][j] for g in shared])
                corr=np.corrcoef(np.log(m[use]),np.log(t[use]))[0,1]
                err=np.log2(m[use]/t[use]);mad=np.median(abs(err-np.median(err)))
                checks.append([name,method,h['name'],int(use.sum()),corr,mad])
        for t in sites:
            w=z[feature(t)]
            local.append([name,t,*[int(w[g]) for g in ['reads','forward','Q20','starts']]])
        for m in ['reads','Q20']:
            h={t:int(z[feature(t)][m]) for t in sites}
            for cat,f in marginal(h).items():
                marg.append([name,m,cat,f]);ratios[m,cat].append(f)
    save('human_verified.tsv','run GSM sample reads ambiguous count_sha256',proc)
    save('human_counts.tsv','sample gene salmon reads Q20 five twenty',assay)
    save('human_reconcile.tsv','sample metric vs n log_corr log2_MAD',checks)
    save('junctions.tsv','sample junction reads forward Q20 offsets',local)
    save('shares.tsv','sample method feature fraction',marg)
    idx=([0,1],[2,3,4,5]);foo=[]
    for (m,key),v in ratios.items():
        c,k,*o=omit(v,idx)
        foo.append([m,key,c,k,k-c,*o[3:]])
    save('share_deltas.tsv','method feature ctrl KO diff diff_loo_min diff_loo_max',foo)
    bound=[]
    for m in ['reads','Q20']:
        lo,hi=[np.array(ratios[m,p]) for p in ['low','high']]
        for j in [-1,0,1,2,3,4,5]:
            c,k=[[i for i in q if i!=j]for q in idx]
            bound.append([m,runs[j]['name'] if j>=0 else '-',lo[k].mean()-hi[c].mean(),hi[k].mean()-lo[c].mean()])
    save('phase_bounds.tsv','metric omitted delta_low delta_high',bound)
    agg=[]
    for g,v in sorted(count.items()):
        arr=np.array(v)
        for j,s in enumerate(['salmon','reads','Q20','five','twenty']):
            depth=total if not j else np.array([int(r['read_count']) for r in runs])
            agg.append([g,s,*omit(arr[:,j]*1e6/depth,idx)[:5]])
    save('human_direction.tsv','gene method ctrl_cpm KO_cpm ratio loo_min loo_max',agg)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
