"""Two-source sensitivity, expression-weighted mixing, no cell fractions estimated.
From the repository root with pinned inputs (tissue176, variant178):
python3 mix182.py OUT [READS_OUT]. READS_OUT holds estimates from local182.py.
"""
from variant178 import counts, labels, np, itertools, Path, csv, sys, HERE
from tissue176 import readtissue
from iso181 import write_table
E=('SLC17A7','CAMK2A','SATB2')
I=('GAD1','GAD2','SLC32A1')
P=('PVALB','SYT2')
def masks(group):
    return [s for n in reversed(range(1,len(group)+1)) for s in itertools.combinations(group,n)]

def bounds(logs,w):
    # Allow every initial relative amount of transcript in each of two sources.
    # Grid steps are in natural log odds. The omitted tails and interpolation
    # jointly cost <0.026 percentage points even using the maximum class contrast.
    step=.002
    x=np.arange(-22-logs.max(),22-logs.min()+step,step)
    f=1/(1+np.exp(-x[:,None]-logs[None,:]))
    delta=f@w
    return 100*min(0,delta.min()),100*max(0,delta.max())

def shifts(study,table,w,targets):
    for group in (I,P):
        for a,b in itertools.product(masks(E),masks(group)):
            y=np.stack([table[g] for g in b])
            x=np.stack([table[g] for g in a])
            if min(y.min(),x.min())<=0:continue
            logodds=np.log(y).mean(0)-np.log(x).mean(0)
            lo,hi=bounds(logodds,w)
            for name,value in targets.items():
                direction='higher_I' if name=='N1' else 'either'
                l,h=(lo,hi) if direction=='higher_I' else (-max(-lo,hi),max(-lo,hi))
                gap=max(0,value-h,l-value)
                yield [study,name,'general' if group==I else 'PV_proxy','+'.join(b),'+'.join(a),
                       round(np.exp(logodds@w),6),direction,*[round(m,5) for m in (l,h,value,gap)],int(gap<=.026)]

def run(out,reads=None):
    rows=[]
    with (HERE/'iso181.tsv').open() as f:
        data={(r['region'],r['deletion'],r['feature']):float(r['delta_pp']) for r in csv.DictReader(f,delimiter='\t') if r['weighting']=='TPM'}
    mods={'GSE158681':('HPC','S'),'GSE158682':('CTX','S'),'GSE158681-nestin':('HPC','N'),'GSE158681-null':('HPC','global')}
    for study,scope,t,ctrl,_ in readtissue(E+I+P):
        if study not in mods:continue
        region,model=mods[study]
        targets={k:data[region,model,k] for k in ('N1','C1','U_full','U_all')}
        rows.extend(shifts(study+'_'+scope,t,(~ctrl)/(~ctrl).sum()-ctrl/ctrl.sum(),targets))
    if reads:
        names,counts_by_gene=counts()
        ix=[i for i,n in enumerate(names) if n.startswith('CTX_')]
        group=[names[i] for i in ix]
        _,_,perm,idx=labels(group)
        with (reads/'local182_samples.tsv').open() as f:
            items=list(csv.DictReader(f,delimiter='\t'))
        tt={}
        for name in ('N1','C1','U'):
            dat={r['group']:float(r['share']) for r in items if r['feature']==name and r['technical']=='both' and r['edge']=='mean' and r['share']!='NA'}
            if set(dat)==set(group):
                tt[name]=100*perm[idx]@np.array([dat[i] for i in group])
        assert 'N1' in tt
        rows.extend(shifts('GSE215425_CTX',{g:counts_by_gene[g][ix] for g in E+I+P},perm[idx],tt))
    write_table(out/'mix182.tsv','study target proxies I E ratio_fold sign_assumption min_pp max_pp change_pp gap_pp within',rows)
    summary=[]
    for study,k,group in sorted(set(tuple(r[:3]) for r in rows)):
        bucket=[r for r in rows if r[:3]==[study,k,group]]
        r=bucket[0]
        summary.append([study,k,group,r[5],r[7],r[8],r[9],sum(q[-1] for q in bucket),len(bucket)])
    write_table(out/'mix182_summary.tsv','study target proxies all_fold all_min_pp all_max_pp change_pp compatible total',summary)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
